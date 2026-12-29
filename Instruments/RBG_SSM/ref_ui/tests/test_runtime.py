"""Run selected REF script paths with explicit station and design inputs. No game process."""

from collections import Counter
from fractions import Fraction
import operator
from math import ceil
from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from catalog import MOD, OPTIONS, Expansion, MemoryTemplates, children, fields, one, parsed, require
from dictionary import NS, walk
from verify_editor import verify

OPS = {"=": operator.eq, ">": operator.gt, "<": operator.lt, ">=": operator.ge, "<=": operator.le}
WRITE = {"set_variable": None, "change_variable": operator.add, "subtract_variable": operator.sub,
         "multiply_variable": operator.mul, "divide_variable": operator.truediv}


def expand(s, args):
    return re.sub(r"\$(\w+)\$", lambda m: args[m[1].lower()], s)


def native_precision(value):
    """Fixed-point arithmetic for the order hull's daily rate."""
    return Fraction(int(value * 100000), 100000)


class Station:
    def __init__(self, scripts):
        self.effects, self.triggers, self.values = scripts
        self.owner, self.base = {}, {}
        self.locked, self.owned = set(), True
        self.family = 0
        self.hull = None
        self.outpost = False
        self.nebula = False
        self.system_modules = Counter()
        self.storm_center = True
        self.storm_station = False
        self.planet, self.resources, self.events = {}, {}, []
        self.installed, self.modifiers = Counter(), Counter()
        self.origin = None
        self.space, self.busy = 6, 0
        self.tech = {"tech_interstellar_fleet_traditions", "tech_storm_manipulation"}
        self.designs, self.targets, self.design = [], {}, None
        self.station_designs = Counter()
        self.ship, self.native, self.orders = {}, {}, []
        self.presets, self.created, self.tip = set(), None, None
        self.order_ship, self.defense_fleet = {}, {}
        self.slot_writes, self.notifications, self.logs = [], [], []
        self.empire_unique, self.drop_ship, self.missing_base = False, False, False
        self.defense_fraction = Fraction(0)
        self.captions = []
        self.remove_immediately = False
        self.visible, self.flags, self.encounters = None, set(), set()

    def number(self, key, scope):
        if key == "trigger:used_defense_platform_capacity_percent":
            require(scope is self.base, "The native fraction needs the station scope")
            limits = [scope[NS+k] for k in ("work_limit","v_limit","scan_limit") if NS+k in scope]
            if not limits:
                limits = [v for k,v in scope.items() if re.fullmatch(NS+r"q[0-9]+_limit",k) and v > 0]
            require(limits and all(limit > 0 for limit in limits), "Do not query a zero capacity")
            return self.defense_fraction
        if key.startswith("fleet.value:"):
            require(scope is self.base, "Missing station context")
            if "|" not in key:
                return self.number(key.removeprefix("fleet."), scope)
            name, param, target, _ = key.removeprefix("fleet.value:").split("|")
            rule = one(children(self.values[name], "complex_trigger_modifier"))
            require(fields(rule)["trigger"] == "count_owned_ship" and param == "REF", name)
            limit = one(children(one(children(rule, "parameters")), "limit"))
            test = one(children(one(children(limit, "design")), "is_same_value"))
            if "@" in target:
                require(target.endswith("@prev.owner"), "Resolve the design by the counted ship's owner")
                target = target.replace("@prev.owner", "@this")
            link = self.target(expand(test[3], {"ref":target}))
            return self.station_designs[self.targets[link]]
        if key.startswith("ship.modifier:"):
            require(scope is self.base, "Ship modifier needs the station scope")
            return self.modifiers[key]
        if key.startswith("owner.modifier:"):
            return self.modifiers[key.split(":")[1]]
        if key.startswith("owner."):
            return self.owner[key[6:]]
        if key.startswith("prev."):
            return self.base[key[5:]]
        if key.startswith("value:"):
            name, *params = key[6:].strip("|").split("|")
            args = dict(zip((x.lower() for x in params[::2]), params[1::2], strict=True))
            if name == "rbg_ess_capacity":
                return self.space
            if name == "rbg_ess_count_committed":
                return self.busy + self.number("value:" + NS + "installed|KIND|" + args["count"][15:-1], scope)
            total = Fraction(0)
            def evaluate(row):
                nonlocal total
                for n in children(row):
                    k = n[1]
                    if k == "complex_trigger_modifier":
                        parameters = fields(one(children(n, "parameters")))
                        if fields(n)["trigger"] == "count_owned_ship":
                            require(fields(n)["mode"] == "add", name)
                            limit = one(children(one(children(n, "parameters")), "limit"))
                            kind = one(children(limit, "is_ship_size"))[3]
                            total += sum(qty for design, qty in self.station_designs.items() if design[0] == kind)
                        elif "type" in parameters:
                            total += self.installed[expand(parameters["type"], args)]
                        else:
                            if args.get("kind") and name == NS+"installed":
                                from editor_ui import equipment
                                if not hasattr(self, "kinds"):
                                    self.kinds = {r["key"]:r["kind"] for r in equipment().values()}
                                total += sum(v for k,v in self.installed.items()
                                             if self.kinds.get(k,args["kind"]) == args["kind"])
                            else:
                                total += sum(self.installed.values())
                    elif k == "modifier":
                        ops = [op for op in children(n) if op[1] in {"add", "subtract", "mult", "divide"}]
                        require(len(ops) <= 1, "Only one operation per script value modifier")
                        if self.condition(one(children(n, "owner")), args, scope):
                            evaluate(n)
                    elif k == "owner":
                        continue
                    elif k == "floor":
                        total = Fraction(int(total))
                    elif k == "ceiling":
                        total = Fraction(ceil(total))
                    else:
                        v = self.number(expand(n[3], args), scope)
                        total = {"base":v, "add":total+v, "subtract":total-v,
                                 "mult":total*v, "max":min(total,v), "min":max(total,v)}[k]
            evaluate(self.values[name])
            return total
        return Fraction(key) if re.fullmatch(r"-?\d+(?:\.\d+)?", key) else scope[key]

    def condition(self, n, args, scope):
        k = expand(n[1], args)
        value = expand(n[3], args) if isinstance(n[3], str) else None
        if k in ("check_variable", "check_variable_arithmetic"):
            left, *operations, right = children(n)
            number = self.number(expand(left[3], args), scope)
            for op in operations:
                amount = self.number(expand(op[3], args), scope)
                if op[1] == "modulo":
                    number %= amount
                elif op[1] == "divide":
                    number = native_precision(number / amount)
                else:
                    require(op[1] == "multiply", op)
                    number = native_precision(number * amount)
            return OPS[right[2]](number, self.number(expand(right[3], args), scope))
        if k == "is_variable_set":
            return value in scope
        if k.startswith(NS + "open_") and self.visible is not None:
            return (int(k.rsplit("_", 1)[1]) in self.visible) == (value == "yes")
        if k.startswith("has_encountered_"):
            return k.removeprefix("has_encountered_") in self.encounters
        if k == "has_country_flag":
            return value in self.flags
        if k == "has_fleet_flag":
            return value == scope.get("flag")
        if k == "num_ships":
            return scope["ships"] == int(value)
        if k == "is_scope_valid":
            return (scope is not None) == (value == "yes")
        if k == "has_modifier":
            return value in self.native
        if k == "custom_tooltip":
            tip = fields(n)
            ok = self.run(n, args, scope)
            label = expand(tip["success_text" if ok else "fail_text"], args)
            if label != "none":
                self.tip = label
            return ok
        if k == "has_ship_flag":
            return scope.get("flag") == value
        if k == "count_starbase_buildings":
            require(scope is self.owner and fields(n)["type"] == "recruitment_office", n)
            return not self.empire_unique and not self.installed["recruitment_office"]
        if k == "exists":
            if value in ("root.owner", "root.solar_system"):
                return True
            if value == "fleet.starbase":
                return not self.missing_base
            if value == "last_created_design":
                return self.created is not None
            if scope is None:
                return False
            if value in ("owner","leader") and "ships" in scope:
                return value in scope
            if value == "planet":
                return self.family == 1 and self.planet is not None
            return value in ("owner", "fleet", "ship") or self.target(value) in self.targets
        if k == "resource_stockpile_compare":
            key = expand(fields(n)["resource"], args)
            limit = one(children(n, "value"))
            amount = self.number(expand(limit[3], args), scope)
            if key.startswith(NS+"reserve_"):
                balance = self.resources.get(key, 1000000) - int(key in self.locked)
            else:
                balance = self.resources.get(key, 1000000)
            return OPS[limit[2]](balance, amount)
        if k == "is_owned_by":
            owner = self.owner if value in ("from", "root.owner") else self.targets[self.target(value)]
            return self.owned and scope is self.base and owner is self.owner
        if k == "is_scope_type":
            if value == "country":
                return scope is self.owner
            if value == "fleet":
                return "ships" in scope
            return value == "starbase" and scope is self.base
        if k in ("is_ai", "is_multiplayer"):
            return value == "no"
        if k == "has_starbase_size":
            if n[2] == ">=" and value == "starbase_starport":
                return not self.outpost and self.family == 0
            if self.hull and n[2] == "=":
                return value == self.hull
            if self.outpost:
                return value == "starbase_outpost"
            return value == ("starbase_citadel", "orbital_ring_tier_2", "starbase_deep_space_citadel_2")[self.family]
        if k == "last_created_design":
            current, self.design = self.design, self.created
            try:
                return self.run(n, args, scope)
            finally:
                self.design = current
        if k in ("any_owned_design", "count_owned_design"):
            require(scope is self.owner, "The registry belongs to the country")
            current = self.design
            try:
                limit = n if k == "any_owned_design" else one(children(n, "limit"))
                matches = 0
                for self.design in self.designs + self.orders:
                    if self.run(limit, args, scope):
                        if k == "any_owned_design":
                            return True
                        matches += 1
                return k == "count_owned_design" and matches == int(fields(n)["count"])
            finally:
                self.design = current
        if k == "is_same_value":
            if value in ("event_target:" + NS + "player", "event_target:" + NS + "planet"):
                return self.targets[self.target(value)] is scope
            if value == "prevprev":
                return scope is self.owner
            return self.targets[self.target(value)] == self.design
        if k == "is_ship_size":
            return (self.design[0] if self.design else scope["size"]) == value
        if k == "has_ship_owner_type":
            return self.design[1] == value
        if k.startswith("event_target:"):
            if self.target(k) in (NS+"player", NS+"focus") or self.target(k).startswith((NS+"caption", NS+"payer_")):
                return self.run(n, args, self.targets[self.target(k)])
            current = self.design
            self.design = self.targets[self.target(k)]
            result = self.run(n, args, scope)
            self.design = current
            return result
        if k == "has_technology":
            require(scope is self.owner, "Technology checks need country scope")
            return value in self.tech
        if k == "has_origin":
            return value == self.origin
        if k == "star":
            return self.run(n, args, self.base)
        if k == "is_inside_nebula":
            return self.nebula == (value == "yes")
        if k == "star.solar_system":
            return False  # Test system has no fauna origin flags.
        if k in ("has_starbase_module", "has_starbase_building"):
            return bool(self.installed[value])
        if k == "solar_system?":
            key = fields(one(children(n)))["type"]
            return self.installed[key] + self.system_modules[key] == 0
        if k == "solar_system":
            if children(n, "NOT"):
                return not self.storm_station
            if fields(n) == {"system_has_storm_attraction_tech": "no"}:
                return not (self.storm_center or self.storm_station or self.installed["storm_attraction_computer"])
            return fields(n) == {"system_has_storm_repelling_tech": "no"}
        if k in ("is_orbital_ring", "is_space_citadel"):
            return (value == "yes") == (self.family == (1 if k == "is_orbital_ring" else 2))
        if k in ("always", "has_cosmic_storms_dlc", "is_normal_starbase"):
            return value == "yes"
        if k == "planet?":
            if children(n, "has_holding"):
                holding = fields(one(children(n, "has_holding")))
                return (self.family == 1 and self.planet is not None and
                        holding["owner"] == "owner.overlord" and
                        self.planet.get("overlord_holding") == holding["holding"])
            return False
        if k == "planet":
            return self.run(n, args, self.planet)
        if k in ("owner", "owner?", "prev", "from"):
            if k.startswith("owner") and scope is None:
                require(k == "owner?", "Invalid owner context")
                return False
            return self.run(n, args, self.owner if k != "prev" or self.design else self.base)
        if k in ("OR", "NOR"):
            return any(self.condition(x, args, scope) for x in children(n)) == (k == "OR")
        if k in ("AND", "NOT"):
            return self.run(n, args, scope) == (k == "AND")
        opts = {} if value else {a: expand(v,args) for a,v in fields(n).items()}
        return self.run(self.triggers[k], opts, scope) == (value != "no")

    @staticmethod
    def target(key):
        return key.removeprefix("event_target:").replace("@prev", "@this")

    def run(self, row, args, scope, write=False):
        taken = False
        for n in children(row):
            k = expand(n[1], args)
            if k in ("limit", "fail_text", "success_text") or (k == "count" and row[1] == "while"):
                continue
            if k in ("if", "else_if", "else"):
                if k == "if":
                    taken = False
                if not taken and (k == "else" or self.run(one(children(n, "limit")), args, scope)):
                    taken = True
                    if not self.run(n, args, scope, write):
                        return False
            elif k == "switch":
                require(one(children(n, "trigger"))[3] == "is_scope_type" and scope is self.base, k)
                if not self.run(one(children(n, "starbase")), args, scope, write):
                    return False
            elif not write:
                if not self.condition(n, args, scope):
                    return False
            elif k.startswith("event_target:"):
                self.run(n, args, self.targets[self.target(k)], True)
            elif k == "fleet.starbase":
                self.run(n, args, self.base, True)
            elif k == "fleet":
                self.run(n, args, self.defense_fleet, True)
            elif k == "set_ship_flag":
                scope["flag"] = expand(n[3], args)
            elif k == "delete_ship":
                require(scope is self.order_ship and fields(n) == {"target":"root", "kill_leader":"no"}, n)
                scope["deleted"] = True
            elif k == "add_resource":
                require(scope is self.owner, "Wrong payer")
                resource = one(children(n))
                key = expand(resource[1], args)
                require(resource[3] == "1", "Refund exactly one reservation")
                if key in self.locked:
                    self.locked.remove(key)
                else:
                    self.resources[key] += 1
            elif k == "log":
                self.logs.append(n[3])
            elif k == "create_message":
                require(scope is self.owner, "Wrong recipient")
                self.notifications.append(expand(fields(n)["localization"], args))
            elif k in ("set_starbase_module", "set_starbase_building"):
                require(scope is self.base, k)
                kind = k.removeprefix("set_starbase_")
                key = expand(fields(n)[kind], args)
                self.slot_writes.append((kind, int(fields(n)["slot"]), key))
                self.installed[key] += 1
            elif k == "create_ship":
                require(scope is self.defense_fleet, k)
                target = fields(n)["design"]
                require(target.endswith("@owner") and fields(n)["graphical_culture"] == "owner", n)
                design = self.targets[self.target(target.replace("@owner", "@this"))]
                require(design in self.designs, "Wrong defense revision")
                if not self.drop_ship:
                    self.station_designs[design] += 1
            elif k in ("owner", "prev", "root.owner"):
                self.run(n, args, self.owner, True)
            elif k == "ship":
                require(scope is self.base, "Missing station")
                self.run(n, args, self.ship, True)
            elif k == "add_global_ship_design":
                require(n[3] == "$DESIGN$", "Pass the entire preset name as one argument")
                self.presets.add(expand(n[3], args).strip('"'))
            elif k == "create_ship_design":
                require(fields(n)["design"] == "$DESIGN$", "Do not interpolate inside quoted design names")
                name = expand(fields(n)["design"], args).strip('"')
                require(name in self.presets, "Unknown order design")
                path = MOD / "common/global_ship_designs" / (NS+"orders.txt")
                designs = parsed(path.read_text("utf-8-sig"), path.name)
                item = one([row for row in designs if fields(row)["name"].strip('"') == name])
                self.created = (fields(item)["ship_size"], "country", name)
            elif k == "last_created_design":
                require(fields(n)["set_auto_upgrade_components"] == "no", "Unexpected upgrade")
            elif k == "add_ship_design":
                require(n[3] == "last_created_design" and self.created, "No order design")
                self.orders.append(self.created)
            elif k == "add_modifier":
                f = fields(n)
                key = expand(f["modifier"], args)
                require(scope is self.base and key not in self.native and f["clear_on_owner_change"] == "yes"
                        and f["days"] == "-1", "Invalid or duplicate station modifier")
                self.native[key] = self.number(expand(f["multiplier"], args), scope)
            elif k == "remove_modifier":
                del self.native[expand(n[3], args)]
            elif k == "create_fleet":
                carrier = {"ships":0}
                self.captions.append(carrier)
                self.run(one(children(n, "effect")), args, carrier, True)
            elif k == "set_fleet_flag":
                scope["flag"] = expand(n[3], args)
            elif k == "set_name":
                scope["source"] = self.targets[self.target(expand(n[3], args))]
            elif k == "delete_fleet":
                f = fields(n)
                key = self.target(expand(f["target"], args))
                fleet = self.targets[key]
                require(fleet is self.captions[-1] and fleet["ships"] == 0 and "owner" not in fleet
                        and "leader" not in fleet and "source" in fleet and fleet["flag"].startswith(NS)
                        and f["kill_leader"] == f["destroy_template"] == "no", "Unsafe caption cleanup")
                fleet["deleted"] = True
                if self.remove_immediately:
                    del self.targets[key]
            elif k == "every_owned_design":
                for self.design in self.designs + self.orders:
                    if self.run(one(children(n,"limit")), args, scope):
                        self.run(n, args, scope, True)
                self.design = None
            elif k == "while" and children(n, "count"):
                count = self.number(expand(fields(n)["count"], args), scope)
                require(0 <= count <= 300 and count == int(count), "Invalid frozen quantity")
                for _ in range(int(count)):
                    self.run(n, args, scope, True)
            elif k == "while":
                steps = 0
                while self.run(one(children(n,"limit")), args, scope):
                    steps += 1
                    require(steps <= 117, "Unbounded loop")
                    self.run(n, args, scope, True)
            elif k == "clear_global_event_target":
                del self.targets[self.target(expand(n[3], args))]
            elif k in ("save_global_event_target_as", "save_event_target_as"):
                self.targets[self.target(expand(n[3], args))] = self.design if self.design is not None else scope
            elif k == "planet":
                self.run(n, args, self.planet, True)
            elif k == "set_resource":
                self.resources[fields(n)["resource"]] = int(fields(n)["value"])
            elif k == "country_event":
                require(scope is self.owner, "Event must be sent to the player")
                self.events.append(fields(n)["id"])
            elif k == "clear_variable":
                scope.pop(expand(n[3], args), None)
            elif k in ("set_country_flag", "remove_country_flag"):
                action = self.flags.add if k.startswith("set_") else self.flags.discard
                action(expand(n[3], args))
            elif k == "clear_variables":
                for key in list(scope):
                    if expand(n[3], args) in key:
                        del scope[key]
            elif k in WRITE:
                opts = fields(n)
                key = expand(opts["which"], args)
                value = self.number(expand(opts["value"], args), scope)
                scope[key] = WRITE[k](scope[key], value) if WRITE[k] else value
                if k == "divide_variable" and re.fullmatch(NS+r"q\d+_speed",key):
                    scope[key] = native_precision(scope[key])
            else:
                opts = {a:expand(v,args) for a,v in fields(n).items()} if isinstance(n[3],list) else {}
                self.run(self.effects[k], opts, scope, True)
        return True

    def effect(self, name, scope, **args):
        self.run(self.effects[NS + name], args, scope, True)

    def allowed(self):
        return self.run(self.triggers[NS+"same_equipment_s1"], {}, self.base)

    def quote(self, rows, preview=False):
        rec, z = ("pass", "v") if preview else ("s1", "q1")
        prefix = NS + rec + "_"
        for k in list(self.owner):
            if k.startswith(prefix):
                del self.owner[k]
        self.owner[prefix + "n"] = len(rows)
        for pos, (code, qty) in enumerate(rows, 1):
            self.owner[prefix + f"pos{code}"] = pos
            self.owner[prefix + f"qty{code}"] = qty
        self.effect("equipment_" + rec, self.base)
        dst = self.owner if preview else self.base
        return {k.removeprefix(NS+z+"_"):v for k,v in dst.items() if k.startswith(NS+z+"_")}


class Runtime(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scripts = verify()

    def setUp(self):
        self.s = Station(self.scripts)

    def test_station(self):
        s = self.s
        rows = [(1,2), (4,1)]
        base = s.quote(rows)
        self.assertEqual(base["module_base_alloys"] + base["building_base_alloys"], 200)
        self.assertEqual(base["module_work"] + base["building_work"], 720)
        self.assertTrue(s.allowed())
        s.installed["shipyard"] = 1
        self.assertFalse(s.allowed())
        for kind in ("module","building"):
            s.modifiers["starbase_"+kind+"s_cost_mult"] = Fraction(-1,10)
            s.modifiers["starbase_"+kind+"_build_speed_mult"] = 1
        preview = s.quote(rows, preview=True)
        self.assertEqual(s.base[NS + "q1_due1"], 2)
        self.assertFalse(any(x.startswith(NS + "v_") for x in s.base))
        self.assertEqual(preview,s.quote(rows))
        self.assertEqual(preview["module_base_alloys"] + preview["building_base_alloys"],150)
        self.assertEqual(preview["module_net_alloys"] + preview["building_net_alloys"],135)
        self.assertEqual(preview["module_days"] + preview["building_days"],540)
        self.assertEqual(preview["module_work"] + preview["building_work"],270)
        before = dict(s.base), dict(s.owner)
        self.assertTrue(s.allowed())
        self.assertEqual(before,(s.base,s.owner))
        s.busy = 1
        self.assertFalse(s.allowed())
        s.busy, s.space = 0, 1
        self.assertFalse(s.allowed())
        s.space = 6
        s.modifiers["starbase_module_build_speed_mult"] = -1
        self.assertEqual(s.quote(rows)["reason"],14)

    def test_dependency_and_technology(self):
        s = self.s
        self.assertEqual(s.quote([(4,1),(1,2)])["why4"],4)
        self.assertFalse(s.allowed())
        self.assertEqual(s.quote([(4,1)])["ok"],0)
        s.installed["shipyard"] = 1
        s.effect("begin_technologies",s.owner)
        self.assertEqual(s.owner[NS+"pass_tech29"],1)
        s.tech.clear()
        self.assertEqual(s.quote([(4,1)])["ok"],1)
        s.effect("end_technologies",s.owner)
        self.assertFalse(s.allowed())
        self.assertEqual(s.quote([(4,1)])["why4"],21)
        s.installed["fleet_academy"] = 1
        self.assertEqual(s.quote([(4,1)])["why4"],19)
        self.assertNotIn("due4",s.quote([]))

    def test_conditional_cost(self):
        self.assertEqual(self.s.quote([(64,1)])["building_base_rare_crystals"],25)
        self.s.origin = "origin_storm_chasers"
        self.assertEqual(self.s.quote([(64,1)])["building_base_rare_crystals"],0)

    def test_draft(self):
        s = self.s
        s.effect("bind", s.base)
        s.effect("load_gear_s1",s.owner)
        self.assertEqual(s.owner[NS + "pass_error"],0)
        original = s.quote([(1,2),(4,1)])
        s.effect("load_gear_s1",s.owner)
        self.assertEqual(s.owner[NS + "d_gear1"],1)
        self.assertEqual(s.owner[NS + "d_qty1"],2)
        self.assertEqual(s.owner[NS + "d_gear2"],4)
        s.effect("draft_index",s.owner)
        self.assertEqual(s.owner[NS + "pass_error"],0)
        s.effect("equipment_pass",s.base)
        self.assertEqual({k.removeprefix(NS+"v_"):v for k,v in s.owner.items() if k.startswith(NS+"v_")},original)
        for key,value in (("gear2",1),("gear1",114),("gear1",Fraction(3,2)),("qty2",2),("qty1",300),("qty1",0)):
            s.effect("load_gear_s1",s.owner)
            s.owner[NS+"d_"+key] = value
            s.effect("draft_index",s.owner)
            self.assertEqual(s.owner[NS+"pass_error"],3,key)
        s.quote([(4,1),(1,2)])
        s.effect("load_gear_s1",s.owner)
        s.effect("draft_index",s.owner)
        self.assertEqual(s.owner[NS+"pass_error"],4)
        s.owner[NS+"s1_pos1"] = 1
        s.effect("load_gear_s1",s.owner)
        self.assertEqual(s.owner[NS+"pass_error"],3)
        del s.owner[NS+"s1_pos4"]
        s.effect("load_gear_s1",s.owner)
        self.assertEqual(s.owner[NS+"pass_error"],3)

    def editor(self, visible=None):
        root = MOD / "common/inline_scripts"
        templates = MemoryTemplates({p.relative_to(root).as_posix(): p.read_text("utf-8")
                                     for p in (root / (NS + "commands")).glob("*.txt")}, OPTIONS)
        raw_buttons = (MOD / "common/button_effects" / (NS + "controls.txt")).read_text("utf-8")
        s = self.s
        s.visible = {1, 4} if visible is None else visible
        station = (MOD / "common/button_effects" / (NS + "station.txt")).read_text("utf-8")
        launch = one([b for b in parsed(station, "station", Expansion(templates, OPTIONS))
                      if b[1] == NS + ("launch_b" if s.family == 2 else "launch_m")])
        for check in ("potential", "allow"):
            self.assertTrue(s.run(one(children(launch, check)), {}, s.base))
        s.run(one(children(one(children(launch, "effect")), "hidden_effect")), {}, s.base, True)
        self.assertIs(s.targets.pop(NS + "station"), s.base)
        self.assertEqual(s.events[-1], "rbg_ssm_4k_ref.1")

        def command(key):
            if key == "price_back":
                event = MOD / "events" / (NS+"manual_price.txt")
                source = one([n for n in parsed(event.read_text("utf-8-sig"), event.name)
                              if n[1] == "country_event"])
                self.assertEqual(s.events[-1], fields(source)["id"])
                body = one(children(one(children(source, "after")), "hidden_effect"))
            elif key == "save":
                raw = f"action = {{ inline_script = {NS}commands/{key} }}"
                body = one(parsed(raw, key, Expansion(templates, OPTIONS)))
            else:
                # Expand actual activation logic, including the common navigation and save commands.
                chunk = re.search("^" + NS + key + r" = \{.*?^\}", raw_buttons, re.S | re.M)[0]
                button = one(parsed(chunk, key, Expansion(templates, OPTIONS)))
                if not all(s.run(one(children(button,k)), {}, s.owner) for k in ("potential", "allow")):
                    return False
                action = one(children(button, "effect"))
                if key == "catalog_heading":
                    self.assertFalse(children(action, "hidden_effect"))
                    return True
                body = one(children(action, "hidden_effect"))
            s.run(body, {}, s.owner, True)
            return True

        return command

    def test_launch_and_lost_target(self):
        s = self.s
        for attempt in range(2):
            click = self.editor()
            self.assertIs(s.targets[NS+"focus"], s.base)
            self.assertIs(s.targets[NS+"player"], s.owner)
            self.assertTrue(click("catalog_heading"))
            self.assertEqual([s.owner[NS+"cat_"+col+"_n"] for col in "mb"], [1, 1])
            self.assertTrue(click("m2"))
            self.assertEqual([s.owner[NS+k] for k in ("v_base_alloys","v_base_days")], [50,180])
            if attempt:
                del s.targets[NS+"focus"]
                self.assertFalse(click("catalog_heading"))
            else:
                s.owned = False
            self.assertFalse(click("next"))
            self.assertFalse(click("m2"))
            click("save")
            self.assertNotIn(NS+"s1_rev", s.owner)
            s.effect("catalog", s.owner)
            self.assertEqual([s.owner[NS+"cat_"+col+"_n"] for col in "mb"], [0, 0])
            s.effect("release", s.owner)
            self.assertFalse(s.targets)
            s.owned = True

    def test_station_status(self):
        click = self.editor()
        s = self.s
        controls = (MOD / "common/button_effects" / (NS + "controls.txt")).read_text("utf-8")
        statuses = [one(parsed(re.search("^" + NS + key + r" = \{.*?^\}", controls, re.S | re.M)[0], key))
                    for key in ("status", "status_outpost", "status_lost")]
        text = (MOD / "common/scripted_loc" / (NS + "controls.txt")).read_text("utf-8")
        # The localization context can read country fields without the button's targets.
        self.assertNotIn(NS + "session", text)
        self.assertNotIn("event_target:", text)
        selectors = {fields(n)["name"]: n for n in parsed(text, "controls")}

        def expect(expected):
            button = one([b for b in statuses if s.run(one(children(b, "potential")), {}, s.base)])
            key = button[1]
            if key == NS + "status_lost":
                self.assertEqual(expected, "lost")
                return
            selector = selectors[NS + "get_" + key.removeprefix(NS) + "_text"]
            targets, s.targets = s.targets, {}
            try:
                message = next(fields(t)["localization_key"] for t in children(selector, "text")
                               if not children(t, "trigger") or s.run(one(children(t, "trigger")), {}, s.owner))
            finally:
                s.targets = targets
            self.assertEqual(message, NS + "status_" + expected)

        expect("empty")
        self.assertTrue(click("m2"))
        self.assertTrue(click("v1_plus"))
        expect("dirty")
        s.outpost = True
        expect("outpost")
        s.locked.add(NS + "reserve_1")
        expect("locked")
        s.owned = False
        expect("lost")
        s.owned, s.outpost = True, False
        s.locked.clear()
        expect("dirty")
        del s.targets[NS + "focus"]
        expect("lost")
        del s.targets[NS + "player"]
        expect("lost")

    def test_tooltip_optional_reads(self):
        class TooltipStation(Station):
            def condition(self, n, args, scope):
                # Inspect all alternatives as a tooltip can, even after a match.
                if n[1] in ("AND", "OR"):
                    results = [self.condition(x, args, scope) for x in children(n)]
                    return all(results) if n[1] == "AND" else any(results)
                return super().condition(n, args, scope)

            def number(self, key, scope):
                if re.fullmatch(NS+r"s\d+_rev", key):
                    reads.append(key)
                return super().number(key, scope)

        reads = []
        s = TooltipStation(self.scripts)
        d = s.owner
        session = s.triggers[NS+"session"]
        for family in (0, 2, 1):
            s.family = family
            s.effect("bind", s.base)
            self.assertTrue(s.run(session, {}, d))
        planet = s.targets.pop(NS+"planet")
        self.assertFalse(s.run(session, {}, d))
        s.targets[NS+"planet"] = planet
        s.planet = None
        self.assertFalse(s.run(session, {}, d))

        revision = s.triggers[NS+"same_revision"]
        self.assertFalse(s.run(revision, {}, d))
        for n in range(1,31):
            family, slot = divmod(n-1, 10)
            key = NS+f"s{n}_rev"
            d.update({NS+"ui_id":n, NS+"ui_family":family, NS+"ui_slot":slot+1, NS+"d_rev":0})
            reads.clear()
            self.assertTrue(s.run(revision, {}, d))
            d[NS+"d_rev"] = n
            self.assertFalse(s.run(revision, {}, d))
            self.assertEqual(reads, [])
            d[key] = n
            self.assertTrue(s.run(revision, {}, d))
            self.assertEqual(reads, [key])
            d[key] += 1
            self.assertFalse(s.run(revision, {}, d))
            d[key] = n
            d[NS+"ui_slot"] = slot+2
            self.assertFalse(s.run(revision, {}, d))
        d[NS+"ui_slot"] = 10
        d[NS+"ui_family"] = 0
        self.assertFalse(s.run(revision, {}, d))
        d[NS+"ui_id"] = 31
        self.assertFalse(s.run(revision, {}, d))

    def test_ring_target(self):
        s = self.s
        s.family = 1
        s.effect("bind", s.base)
        self.assertIs(s.targets[NS+"planet"], s.planet)
        session = s.triggers[NS+"session"]
        self.assertTrue(s.run(session, {}, s.owner))
        s.planet = {}
        self.assertFalse(s.run(session, {}, s.owner))
        s.family = 2
        s.effect("bind", s.base)
        self.assertNotIn(NS+"planet", s.targets)
        self.assertTrue(s.run(session, {}, s.owner))
        s.family = 0
        self.assertFalse(s.run(session, {}, s.owner))

    def test_count_required(self):
        s = self.s
        for rec in ("pass", "s1"):
            for present in (False, True):
                if present:
                    s.owner[NS+rec+"_n"] = 0
                s.effect("start_equipment", s.base, z="v")
                s.effect("finish_rows", s.base, rec=rec, z="v")
                self.assertEqual(s.base[NS+"v_ok"], int(present))
                self.assertEqual(s.base[NS+"v_reason"], 0 if present else 3)

    def test_equipment_controls(self):
        click = self.editor()
        s, d = self.s, self.s.owner
        self.assertEqual(d[NS+"d_dirty"], 0)
        self.assertTrue(click("m2"))
        click("v1_plus")
        click("b2")
        self.assertEqual([d[NS+k] for k in ("d_n","d_gear1","d_qty1","d_gear2","d_qty2")], [2,1,2,4,1])
        self.assertFalse(click("v2_plus"))
        self.assertEqual([d[NS+k] for k in ("v_base_alloys","v_base_days","ui_due1","ui_due2")],
                         [200,720,2,1])
        click("hb1")
        self.assertFalse(click("b2"))
        self.assertEqual(d[NS+"ui_has4"], 1)
        click("hb1")
        click("v1_down")
        self.assertEqual(d[NS+"ui_invalid"], 4)
        self.assertEqual(d[NS+"ui_why1"], 4)
        click("save")
        self.assertNotIn(NS+"s1_n", d)
        click("next")
        self.assertFalse(click("save_switch"))
        self.assertFalse(click("v1_delete"))
        click("stay")
        click("v2_up")
        click("visibility")
        click("next")
        self.assertTrue(click("save_switch"))
        self.assertEqual([d[NS+k] for k in ("s1_n","s1_rev","s1_show","ui_slot","d_n")], [2,1,1,2,0])
        self.assertEqual(s.base[NS+"q1_module_units"],2)
        self.assertEqual([s.base[NS+k] for k in ("q1_base_alloys","q1_days","q1_rev")],[200,720,1])
        click("prev")
        self.assertEqual([d[NS+k] for k in ("d_rev","d_dirty","d_qty1","d_gear2")], [1,0,2,4])
        click("visibility")
        click("save")
        self.assertEqual(d[NS+"s1_rev"], 1)
        self.assertEqual(d[NS+"s1_show"], 0)
        click("v1_delete")
        self.assertNotIn(NS+"d_gear2", d)
        self.assertEqual(d[NS+"d_gear1"],4)
        click("b2")
        self.assertEqual(d[NS+"d_n"],0)
        click("prev")
        click("discard")
        self.assertEqual(d[NS+"ui_slot"],10)
        click("next")
        self.assertEqual(d[NS+"d_n"],2)
        click("v1_minus")
        click("v1_minus")
        click("v1_delete")
        click("save")
        self.assertEqual(d[NS+"s1_rev"],2)
        self.assertNotIn(NS+"s1_qty4", d)
        self.assertNotIn(NS+"q1_ok",s.base)

    def test_catalog_matrix(self):
        from editor_ui import equipment
        items, covered = equipment(), set()
        for number, family in enumerate("srd"):
            self.s = s = Station(self.scripts)
            s.family = number
            visible = {c for c, item in items.items() if family in item["families"]}
            self.editor(visible)
            d = s.owner
            s.effect("draft_index", d)
            initial = d.copy()
            found = set()
            for col in "mb":
                for y in range(1, int(initial[NS+f"ui_{col}_height"]) // 56 + 1, 2):
                    if initial[NS+f"ui_{col}{y}"] < 0:
                        continue
                    code = int(initial[NS+f"ui_{col}{y}"])
                    self.assertNotIn(code, found)
                    found.add(code)
                    d.clear()
                    d.update(initial)
                    d[NS+"ui_selected"] = code
                    s.effect("choose", d)
                    self.assertEqual(d[NS+"d_n"] == 1, NS+f"ui_{col}_stop{y}" not in initial, (family, code))
            self.assertEqual(visible, found)
            covered.update(found)
        self.assertEqual(covered, set(items))

    def test_storm_source(self):
        from editor_ui import equipment, feedback
        ids = feedback(equipment())[1]
        s = self.s
        for origin in ("planet", "system", "installed"):
            s.storm_center = origin == "planet"
            s.storm_station = origin == "system"
            s.installed["storm_attraction_computer"] = int(origin == "installed")
            click = self.editor({65})
            self.assertFalse(click("b2"))
            self.assertEqual(s.owner[NS+"ui_stop65"], ids[origin+"_64"])
            s.effect("release", s.owner)

    def test_catalog_feedback(self):
        from editor_ui import equipment, feedback
        ids = feedback(equipment())[1]
        s, d = self.s, self.s.owner
        click = self.editor({1, 4, 13})
        self.assertEqual([d[NS + k] for k in ("ui_m3", "ui_m5", "ui_b3")], [1, 13, 4])
        self.assertFalse(click("b2"))
        self.assertEqual(d[NS+"ui_b_stop3"], ids["needs_1"])
        self.assertTrue(click("m2"))
        self.assertEqual(d[NS+"ui_m_stop5"], ids["conflict_1"])
        self.assertFalse(click("m4"))
        self.assertTrue(click("b2"))
        self.assertEqual(d[NS+"ui_b_tick3"], 1)
        click("v1_down")
        self.assertEqual(d[NS+"ui_detail1"], ids["needs_1"])
        self.assertNotIn(NS+"ui_b_stop3", d)
        click("v2_up")
        d[NS+"d_qty1"] = 298
        self.assertTrue(click("v1_plus"))
        self.assertEqual(d[NS+"d_qty1"], 299)
        self.assertFalse(click("v1_plus"))
        self.assertFalse(click("m2"))
        self.assertEqual(d[NS+"ui_m_stop3"], ids["total"])
        self.assertTrue(click("b2"))  # Removing a checked building frees a unit.
        self.assertNotIn(NS+"ui_b_tick3", d)
        self.assertTrue(click("v1_delete"))
        self.assertTrue(click("m4"))
        self.assertFalse(click("m2"))
        self.assertEqual(d[NS+"ui_m_stop3"], ids["conflict_13"])
        s.installed["shipyard"] = 1
        click("v1_delete")
        self.assertEqual(d[NS+"ui_m_stop5"], ids["installed_1"])
        s.installed.clear()
        s.system_modules["shipyard"] = 1
        click("m2")
        click("v1_delete")
        self.assertEqual(d[NS+"ui_m_stop5"], ids["system_1"])
        self.assertFalse(click("m4"))

    def text_reader(self):
        s, d = self.s, self.s.owner
        text = (MOD / "common/scripted_loc" / (NS + "controls.txt")).read_text("utf-8")

        def show(key):
            name = NS + "get_" + key
            start = text.index("defined_text = {\n\tname = " + name + "\n")
            selector = one(parsed(text[start:text.index("\n}", start)+2], name))
            return next(fields(t)["localization_key"].removeprefix(NS) for t in children(selector, "text")
                        if not children(t, "trigger") or s.run(one(children(t, "trigger")), {}, d))

        return show

    def test_skip_feedback(self):
        s, d = self.s, self.s.owner
        click = self.editor({1, 4, 18, 41})
        show = self.text_reader()

        def card(code):
            start = min(y for y in range(1, 10) if d.get(NS+f"ui_b{y}") == code)
            self.assertTrue(click(f"b{start}"))

        card(41)
        self.assertEqual([d[NS+k] for k in ("ui_skipped", "ui_due1", "v_base_days", "v_base_alloys")], [1,0,0,0])
        self.assertEqual(show("plan1_text"), "hint_skip_nebula")
        self.assertEqual(show("plan1_tip"), "hint_skip_nebula_tip")
        self.assertEqual(show("status_text"), "status_skipped")
        card(18)
        self.assertEqual(d[NS+"ui_skipped"], 2)
        self.assertEqual(show("plan2_text"), "hint_skip_fauna")
        click("v2_up")
        self.assertEqual([show(f"plan{i}_text") for i in (1,2)], ["hint_skip_fauna", "hint_skip_nebula"])
        self.assertEqual([show(f"skip{i}") for i in (1,2,3)], ["skipline1", "skipline2", "BLANK_STRING"])
        click("m2")
        card(4)
        click("v4_up")
        self.assertEqual(show("status_text"), "status_order")
        self.assertEqual(show("tip_skipped"), "tip_skipped")
        self.assertEqual(show("plan3_text"), "hint_needs_1")
        click("v3_delete")
        s.installed["nebula_refinery"] = 1
        click("v1_delete")
        self.assertEqual(show("plan1_text"), "reason19")
        self.assertEqual(d[NS+"ui_skipped"], 0)
        self.assertEqual(show("tip_skipped"), "BLANK_STRING")
        s.installed.clear()
        click("v2_plus")
        self.assertEqual(show("plan1_text"), "hint_skip_nebula")
        s.nebula = True
        click("v2_minus")
        self.assertEqual(show("plan1_text"), "reason0")
        self.assertEqual(d[NS+"ui_due1"], 1)
        s.nebula = False
        click("v2_plus")
        click("next")
        click("discard")
        self.assertEqual([d[NS+"ui_slot"], d[NS+"ui_skipped"]], [2, 0])
        self.assertNotIn(NS+"ui_detail1", d)
        self.assertEqual(show("skip1"), "BLANK_STRING")

    def test_editor_protection(self):
        click = self.editor()
        s, d = self.s, self.s.owner
        click("m2")
        s.base.update({NS+"q1_ok":7,NS+"q2_ok":8,NS+"q11_ok":9})
        s.locked.add(NS+"reserve_1")
        self.assertFalse(click("v1_delete"))
        click("save")
        self.assertNotIn(NS+"s1_rev",d)
        s.effect("refresh",s.base)
        self.assertNotIn(NS+"q1_ok",s.base)  # No binding or queued hull at this station.
        self.assertNotIn(NS+"q2_ok",s.base)
        self.assertEqual(s.base[NS+"q11_ok"],9)
        s.locked.clear()
        d[NS+"s1_rev"] = 9
        click("save")
        self.assertEqual(d[NS+"s1_rev"],9)
        del d[NS+"s1_rev"]
        s.owned = False
        click("save")
        self.assertNotIn(NS+"s1_rev",d)
        self.assertNotIn(NS+"q1_ok",s.base)  # No binding or queued hull at this station.
        s.owned = True
        d[NS+"d_qty1"] = 300
        click("v1_plus")
        self.assertEqual(d[NS+"d_qty1"],300)
        click("save")
        self.assertEqual(d[NS+"s1_qty1"],300)
        self.assertEqual(s.base[NS+"q1_ok"],0)
        s.effect("release",d)
        self.assertEqual(d[NS+"s1_qty1"],300)
        self.assertFalse(any(k.startswith((NS+"ui_", NS+"d_",NS+"pass_",NS+"v_")) for k in d))
        self.assertNotIn(NS+"open",s.flags)

    def test_menu_engine_constraints(self):
        s = self.s
        # Construction checks also compile for megastructures. The general
        # editor helper contains a country-only branch and cannot run here.
        rule = s.triggers[NS+"same_saved_plan"]
        self.assertFalse(any(n[1] == NS+"titans_known" for n in walk(children(rule))))
        self.assertTrue(any(fields(n).get("has_technology") == "tech_titans"
                            for n in walk(children(rule)) if n[1] == "owner"))
        # The native engine keeps just the last operation in a modifier block.
        query = "value:"+NS+"missing|REC|s1|CODE|1|KIND|module|KEY|shipyard|"
        s.owner[NS+"s1_qty1"] = 3
        for installed, expected in ((0,3),(1,2),(3,0),(4,0)):
            s.installed["shipyard"] = installed
            self.assertEqual(s.number(query,s.base),expected)
        del s.owner[NS+"s1_qty1"]
        self.assertEqual(s.number(query,s.base),0)
        # The button tooltip may evaluate limits without executing assignments.
        speed = s.effects[NS+"menu_speed"]
        guard = one(children(one(children(speed,"if")), "limit"))
        self.assertFalse(s.run(guard, {"n":"1"}, s.base))
        for days, rate in ((360,"59"),(14,"1541.85715"),(21600,"0")):
            s.base.update({NS+"q1_days":days, NS+"q1_class":1})
            s.effect("menu_speed",s.base,n="1")
            self.assertEqual(s.base[NS+"q1_speed"],Fraction(rate))

    def test_menu(self):
        s = self.s
        # No station bound during a hidden UI evaluation.
        s.effect("refresh", None)
        s.effect("scan_design", None, r="1")
        self.assertFalse(s.base or s.owner or s.native or s.targets)
        s.effect("reserve_init", s.owner)
        root = MOD / "common"

        def table(folder):
            path = root / folder / (NS+"orders.txt")
            return parsed(path.read_text("utf-8-sig"), path.name)

        hulls = {row[1]:row for row in table("ship_sizes")}
        sections = {fields(row)["key"]:fields(row)["ship_size"] for row in table("section_templates")}
        categories = {row[1]:fields(row)["modifier_category"] for row in table("economic_categories")}
        effects = {row[1]:fields(row) for row in table("static_modifiers")}
        self.assertEqual([len(t) for t in (hulls, sections, categories, effects)], [30,30,30,360])

        def check(n, block):
            s.tip = None
            return s.run(one(children(hulls[NS+f"template_{n:02}"], block)), {}, s.base)

        def visible():
            return [n for n in range(1,31) if check(n,"potential_construction")]

        def preview(n, tip):
            self.assertEqual(check(n,"possible_construction"), tip.startswith("menu_summary_"))
            self.assertEqual(s.tip, NS+tip)

        for block in ("potential_construction", "possible_construction"):
            self.assertFalse(s.run(one(children(hulls[NS+"template_01"],block)), {}, None))

        for family in range(3):
            s.family = family
            s.effect("prepare_menu", s.base)
            s.effect("prepare_menu", s.base)
            self.assertEqual(len(s.orders), 10*(family+1))
            self.assertEqual(s.presets, {NS+f"design_{n:02}" for n in range(1,11+10*family)})
            for hull, owner_type, name in s.orders:
                self.assertEqual((hull, owner_type),(name.replace("design_", "template_"), "country"))
            self.assertFalse(visible())
            for number in range(10*family+1, 10*family+11):
                ident = f"{number:02}"
                hull = NS+"template_"+ident
                row = hulls[hull]
                self.assertEqual(sections[NS+"section_"+ident],hull)
                self.assertEqual(fields(row)["is_designable"], "no")
                self.assertEqual(fields(row)["enable_default_design"], "no")
                resources = one(children(row,"resources"))
                self.assertEqual(categories[fields(resources)["category"]],"starbase")
                self.assertEqual(fields(one(children(resources,"cost"))),{"alloys":"0", NS+f"reserve_{number}":"1"})
                self.template(number)
                self.assertFalse(visible())
                s.owner[NS+f"s{number}_show"] = 1
                self.assertEqual(visible(),[number])
                preview(number,"status_empty")
                s.owner[NS+f"s{number}_show"] = 0

        s.family = 0
        s.visible = {1,4}
        s.owner.update({NS+"s1_show":1,NS+"s1_n":1,NS+"s1_pos1":1,NS+"s1_qty1":2})
        s.orders.append(s.orders[0])
        self.assertFalse(visible())
        s.orders.pop()
        self.assertEqual(visible(),[1])
        preview(1,"menu_refresh")
        s.outpost = True
        preview(1,"status_outpost")
        s.outpost = False
        s.modifiers["shipclass_military_station_build_speed_mult"] = 1
        s.effect("refresh",s.base)
        preview(1,"menu_summary_1")
        self.assertEqual(s.ship[NS+"q1_module_units"],2)
        self.assertEqual(s.ship[NS+"q1_days"],360)
        self.assertEqual(s.native, {NS+"cost_01_alloys":100,NS+"speed_01":28})
        self.assertEqual(effects[NS+"cost_01_alloys"],{NS+"order_01_alloys_cost_add":"1"})
        self.assertEqual(effects[NS+"speed_01"],{"shipsize_"+NS+"template_01_build_speed_mult":"1"})
        self.assertIs(s.targets[NS+"payer_1@this"],s.owner)
        s.owner[NS+"s1_rev"] += 1
        preview(1,"menu_refresh")
        s.effect("refresh",s.base)
        preview(1,"menu_summary_1")
        s.installed["shipyard"] = 1
        preview(1,"menu_refresh")
        s.installed.clear()
        s.modifiers["shipclass_military_station_build_speed_mult"] = -1
        s.effect("refresh",s.base)
        preview(1,"status_speed")
        self.assertFalse(s.native or s.ship)
        s.modifiers.clear()
        s.effect("refresh",s.base)
        preview(1,"menu_summary_1")
        self.assertEqual(s.native[NS+"speed_01"],59)
        s.locked.add(NS+"reserve_1")
        s.defense_fraction = Fraction(1,s.base[NS+"q1_limit"])
        before = dict(s.native), dict(s.ship), dict(s.base)
        del s.owner[NS+"s1_show"]
        s.effect("refresh",s.base)
        self.assertEqual(before,(s.native,s.ship,s.base))
        s.locked.clear()
        s.effect("refresh",s.base)
        self.assertFalse(s.ship or s.native or visible())
        self.assertNotIn(NS+"payer_1@this",s.targets)

    def test_refresh_family(self):
        # Keep the generic level predicate true even for rings and deep space citadels.
        s = self.s
        for family in range(3):
            s.family = family
            s.base = {NS+f"q{n}_rev": n for n in range(1,31)}
            s.owner = {NS+f"last{family}": 9}
            s.effect("refresh",s.base)
            self.assertEqual(s.base,{NS+f"q{n}_rev": n for n in range(1,31) if (n-1)//10 != family})
            self.assertEqual(s.owner,{NS+f"last{family}": 9})

    def test_saved_quote_shape(self):
        s = self.s
        s.visible = {1,4}
        d = s.owner
        d.update({NS+"s1_n":2, NS+"s1_rev":17, NS+"s1_show":0, NS+"s1_pos1":1, NS+"s1_qty1":1,
                  NS+"s1_pos4":2, NS+"s1_qty4":1})
        s.modifiers["starbase_module_build_speed_mult"] = 6
        s.effect("refresh",s.base)
        self.assertEqual(s.base[NS+"q1_work"], Fraction(180,7)+360)
        self.assertEqual(s.base[NS+"q1_days"],386)
        for field, value in (("n", 3), ("pos4", 1), ("qty1", 300), ("qty1", Fraction(3,2))):
            key = NS+"s1_"+field
            original = d[key]
            d[key] = value
            s.effect("refresh",s.base)
            self.assertEqual(s.base[NS+"q1_ok"],0)
            self.assertEqual(s.base[NS+"q1_reason"],3)
            d[key] = original
        del d[NS+"s1_show"]
        s.effect("refresh",s.base)
        self.assertFalse(any(k.startswith((NS+"q1_",NS+"work_")) for k in s.base))
        self.assertFalse(any(k.startswith((NS+"ui_",NS+"d_",NS+"pass_")) for k in d))

    def price(self, key, alloys=0, **amounts):
        from registry_bindings import RESOURCES
        prefix = NS + key + "_"
        self.s.owner.update({prefix + res: amounts.get(res, 0) for res in RESOURCES})
        self.s.owner[prefix+"alloys"] = alloys
        if key.startswith("d_price"):
            self.s.owner[prefix+"set"] = 1

    def record(self, r, design, alloys=0):
        self.s.owner[NS+f"r{r}_kind"] = 8 if design[0] == "ion_cannon" else 1
        self.s.targets[NS+f"r{r}_design@this"] = design
        self.price(f"r{r}_price", alloys)

    def template(self, n, *arms):
        prefix = NS + f"s{n}_"
        self.s.owner.update({prefix+"arms":len(arms), prefix+"rev":1, prefix+"n":0, prefix+"show":0})
        for j, (r, goal) in enumerate(arms, 1):
            self.s.owner.update({prefix+f"reg{j}":r, prefix+f"goal{j}":goal})

    def saved_state(self):
        return [{k:v for k,v in src.items() if re.match(NS+r"[rs]\d+_", k)}
                for src in (self.s.owner, self.s.targets)] + [dict(self.s.base)]

    def current(self, n=1):
        s = self.s
        before = dict(s.base), dict(s.owner), dict(s.targets)
        result = s.run(s.triggers[NS+f"same_quote_s{n}"], {}, s.base)
        self.assertEqual(before, (s.base, s.owner, s.targets))
        return result

    def prepare_order(self, rows, *arms, n=1):
        s = self.s
        s.effect("reserve_init",s.owner)
        s.family = (n-1)//10
        self.template(n,*arms)
        rec = NS+f"s{n}_"
        s.visible = {c for c,_ in rows}
        s.owner.update({rec+"show":1, rec+"n":len(rows)})
        for i,(code,qty) in enumerate(rows,1):
            s.owner[rec+f"pos{code}"] = i
            s.owner[rec+f"qty{code}"] = qty
        s.effect("refresh",s.base)
        self.assertEqual(s.base[NS+f"q{n}_reason"],0)
        self.assertTrue(self.can_order(n), s.tip)

    def can_order(self,n=1):
        s = self.s
        args = {"n":str(n), "id":f"{n:02}", "current":NS+f"same_quote_s{n}"}
        return s.run(s.triggers[NS+"menu_preview"],args,s.base)

    def complete(self, n=1):
        s = self.s
        path = MOD / "events" / (NS+"order_bindings.txt")
        event = one([row for row in parsed(path.read_text("utf-8-sig"),path.name) if row[1] == "ship_event"])
        gate = one(children(event,"trigger"))
        s.design = ("military_station_small","country",0)
        self.assertFalse(s.run(gate,{},s.order_ship))
        s.design = (NS+f"template_{n:02}","country",0)
        self.assertTrue(s.run(gate,{},s.order_ship))
        s.design = None
        # The event's ship size is independent of the current design iterator.
        s.order_ship["size"] = NS+f"template_{n:02}"
        s.run(one(children(event,"immediate")),{},s.order_ship,True)
        self.assertTrue(s.order_ship["deleted"])
        self.assertFalse(s.run(gate,{},s.order_ship))
        self.assertFalse(any(k.startswith(NS+"job_") for k in s.base))
        self.assertEqual(len(s.notifications),1)
        return s.notifications[0]

    def test_order_gate(self):
        s = self.s
        self.prepare_order([(1,2)])
        for key in ("net_alloys","days","module_net_alloys","work"):
            field = NS+"q1_"+key
            s.base[field] += 1
            self.assertFalse(self.can_order(),key)
            s.base[field] -= 1
        for key in ("speed_01","cost_01_alloys"):
            old = s.native.pop(NS+key)
            self.assertFalse(self.can_order(),key)
            s.native[NS+key] = old
        s.modifiers["starbase_defense_platform_capacity_add"] = 1
        self.assertFalse(self.can_order())
        self.assertEqual(s.tip,NS+"menu_refresh")
        s.modifiers.clear()
        s.resources["alloys"] = 99
        self.assertFalse(self.can_order())
        self.assertEqual(s.tip,NS+"short_alloys")
        s.resources["alloys"] = 100
        self.assertTrue(self.can_order())
        s.defense_fraction = 1
        self.assertFalse(self.can_order())
        self.assertEqual(s.tip,NS+"order_full")
        s.defense_fraction = 0
        s.resources[NS+"reserve_1"] = 0
        self.assertFalse(self.can_order())

    def test_order_stockpiles(self):
        from menu_bindings import COSTS
        s = self.s
        stock = s.triggers[NS+"order_stock"]
        self.assertEqual(len(COSTS),11)
        for key in COSTS:
            s.base[NS+"q19_net_"+key] = 0
            s.resources[key] = 0
        for key in COSTS:
            field = NS+"q19_net_"+key
            s.base[field] = Fraction(1,4)
            self.assertFalse(s.run(stock,{"n":"19"},s.base))
            self.assertEqual(s.tip,NS+"short_"+key)
            s.resources[key] = Fraction(1,4)
            self.assertTrue(s.run(stock,{"n":"19"},s.base))

    def test_order_lock(self):
        s = self.s
        self.prepare_order([(1,2)])
        s.locked.add(NS+"reserve_1")
        old = dict(s.base)
        s.installed["shipyard"] = 1
        s.defense_fraction = Fraction(1,s.base[NS+"q1_limit"])
        s.effect("refresh",s.base)
        self.assertEqual(old,s.base)
        # A larger live limit lowers the occupied fraction. The old limit
        # would see only a quarter of a slot and overwrite the paid quantity.
        s.modifiers["starbase_defense_platform_capacity_add"] = 45
        s.defense_fraction = Fraction(1,60)
        s.effect("refresh",s.base)
        self.assertEqual(old,s.base)
        # On another base a country debit alone does not lock the price.
        s.defense_fraction = 0
        s.effect("refresh",s.base)
        self.assertEqual(s.base[NS+"q1_due1"],1)
        self.assertEqual(s.base[NS+"q1_limit"],60)
        self.assertTrue(self.can_order())
        self.assertEqual(s.tip,NS+"order_gaps")
        s.locked.clear()  # Native cancellation.
        s.installed.clear()
        s.defense_fraction = Fraction(1,s.base[NS+"q1_limit"])
        s.effect("refresh",s.base)
        self.assertEqual(s.base[NS+"q1_due1"],2)
        self.assertEqual(s.resources[NS+"reserve_1"],1000000)

    def test_order_academy(self):
        s = self.s
        s.installed["shipyard"] = 1
        for kind in ("module","building"):
            s.modifiers["starbase_"+kind+"s_cost_mult"] = Fraction(-1,10)
            s.modifiers["starbase_"+kind+"_build_speed_mult"] = 1
        self.prepare_order([(1,2),(4,1)])
        self.assertEqual([s.base[NS+"q1_"+k] for k in ("net_alloys","days")],[135,270])
        s.locked.add(NS+"reserve_1")
        self.assertEqual(self.complete(), NS+"completed_1")
        self.assertEqual(s.slot_writes,[("module",2,"shipyard"),("building",1,"fleet_academy")])
        s.effect("refresh",s.base)
        self.assertEqual([s.base[NS+"q1_"+k] for k in ("have4","due4")],[1,0])
        self.assertFalse(self.can_order())
        self.assertEqual(s.tip,NS+"status_done")

    def test_order_delivery(self):
        s = self.s
        a, gun = ("military_station_small","country",17), ("ion_cannon","country",99)
        s.designs = [a,gun]
        s.tech.add("tech_titans")
        self.record(27,a,1050)
        self.record(3,gun,5706)
        s.station_designs[a] = 1
        s.defense_fraction = Fraction(1,15)
        self.prepare_order([(2,2),(1,1),(4,1)], (27,3), (3,1))
        s.resources[NS+"reserve_1"] -= 2
        s.defense_fraction = Fraction(2,15)
        self.assertEqual(self.complete(), NS+"completed_1")
        self.assertEqual(s.slot_writes,[("module",1,"anchorage"),("module",2,"anchorage"),
                                        ("module",3,"shipyard"),("building",1,"fleet_academy")])
        self.assertEqual(s.station_designs,{a:3,gun:1})
        self.assertEqual(s.resources[NS+"reserve_1"],999999)
        self.assertFalse(self.can_order())

    def test_order_refusal(self):
        for reason in ("positions","stale","station","payer","lost","full"):
            self.setUp()
            s = self.s
            self.prepare_order([(1,1),(2,1)])
            if reason != "full":
                s.locked.add(NS+"reserve_1")
            if reason == "positions":
                s.owner[NS+"s1_pos2"] = 1
            elif reason == "stale":
                s.owner[NS+"s1_rev"] += 1
            elif reason == "station":
                s.family = 1
            elif reason == "payer":
                del s.targets[NS+"payer_1@this"]
            elif reason == "lost":
                s.missing_base = True
            expected = reason if reason in ("positions","stale") else "station"
            self.assertEqual(self.complete(), NS+"order_"+expected)
            self.assertEqual(bool(s.locked),reason in ("payer","lost"))
            self.assertTrue(s.logs)
            self.assertFalse(s.station_designs or s.slot_writes)

    def test_order_unique(self):
        for occupied in (True,False):
            self.setUp()
            s = self.s
            s.empire_unique = occupied
            self.prepare_order([(1,1),(45,1)])
            self.assertEqual(s.base[NS+"q1_due45"],int(not occupied))
            s.locked.add(NS+"reserve_1")
            s.empire_unique = not occupied
            self.assertEqual(self.complete(),NS+("completed_1" if occupied else "order_unique"))
            self.assertEqual(s.slot_writes,[("module",1,"shipyard")])
            self.assertFalse(s.locked)

    def test_order_quantity(self):
        s = self.s
        s.space = 300
        self.prepare_order([(1,300)])
        s.locked.add(NS+"reserve_1")
        self.assertEqual(self.complete(),NS+"completed_1")
        self.assertEqual(s.slot_writes,[("module",i,"shipyard") for i in range(1,301)])

    def test_order_replaced_design(self):
        s = self.s
        unit = ("military_station_small","country",9)
        s.designs = [unit]
        self.record(13,unit,500)
        self.prepare_order([], (13,1), n=11)
        s.locked.add(NS+"reserve_11")
        s.designs = [(unit[0],unit[1],10)]
        self.assertEqual(self.complete(11), NS+"order_stale")
        self.assertFalse(s.locked or s.station_designs)

    def test_order_defense_failure(self):
        s = self.s
        unit = ("military_station_small","country",9)
        s.designs = [unit]
        self.record(13,unit,500)
        self.prepare_order([], (13,1), n=30)
        s.locked.add(NS+"reserve_30")
        s.drop_ship = True
        self.assertEqual(self.complete(30),NS+"order_partial")
        self.assertFalse(s.locked)
        self.assertTrue(s.logs)

    def test_saved_mixed_bill(self):
        # Worked example from the editor layout, with non-sequential registry keys.
        s, d = self.s, self.s.owner
        a, b = [("military_station_small", "country", i) for i in (1, 2)]
        gun = ("ion_cannon", "country", 3)
        s.designs = [a, b, gun]
        s.tech.add("tech_titans")
        for i, design, alloys, gas in [(7,a,2324,15), (30,b,1656,5), (1,gun,5250,10)]:
            self.record(i, design, alloys)
            d[NS+f"r{i}_price_exotic_gases"] = gas
        self.template(1, (7,13), (30,2), (1,2))
        d[NS+"s1_n"] = 3
        for j, code in enumerate((1,55,37), 1):
            d[NS+f"s1_pos{code}"] = j
            d[NS+f"s1_qty{code}"] = 1
        s.station_designs[a] = 10
        s.modifiers["starbase_defense_platform_capacity_add"] = 25
        s.defense_fraction = Fraction(1,4)
        for prefix in ("starbase_module", "starbase_building"):
            s.modifiers[prefix+"s_cost_mult"] = Fraction(-1,10)
            s.modifiers[prefix+"_build_speed_mult"] = 1
        s.modifiers["ship.modifier:shipclass_military_station_build_cost_mult"] = Fraction(-1,10)
        s.modifiers["shipclass_military_station_build_speed_mult"] = 1
        click = self.editor({1,55,37})
        self.assertTrue(click("defense"))
        q = {k.removeprefix(NS+"q1_"):v for k,v in s.base.items() if k.startswith(NS+"q1_")}
        self.assertEqual([q[k] for k in ("ok","base_alloys","net_alloys","net_exotic_gases",
                                         "base_days","days","extra","used","limit","n1","n8")],
                         [1,21054,Fraction("18948.6"),Fraction("67.5"),1980,990,21,10,40,5,2])
        for k in q:
            if NS+"v_"+k in d:
                self.assertEqual(q[k], d[NS+"v_"+k], k)
        self.assertTrue(self.current())
        click("arm3_price")
        click("price_plus1")
        self.assertEqual(d[NS+"v_base_alloys"],21056)
        before = dict(d), dict(s.base)
        s.effect("refresh", s.base)
        self.assertEqual(before, (d, s.base))
        self.assertTrue(self.current())
        for ledger, key in ((s.modifiers,"ship_military_station_small_cost_mult"),
                            (s.modifiers,"ship.modifier:shipsize_ion_cannon_build_speed_mult"),
                            (s.modifiers,"starbase_module_build_time_mult"),
                            (s.modifiers,"starbase_buildings_alloys_cost_mult"),
                            (s.modifiers,"starbase_defense_platform_capacity_mult"),
                            (s.installed,"defense_grid"), (s.station_designs,a),
                            (d,NS+"s1_goal2"), (d,NS+"s1_rev")):
            ledger[key] += 1
            self.assertFalse(self.current(), key)
            ledger[key] -= 1
        s.designs.remove(gun)
        self.assertFalse(self.current())
        s.designs.append(gun)
        s.defense_fraction = Fraction(1,2)
        self.assertFalse(self.current())
        s.defense_fraction = Fraction(1,4)
        s.tech.remove("tech_titans")
        self.assertFalse(self.current())
        s.tech.add("tech_titans")
        self.assertTrue(self.current())

    def test_saved_defense_only(self):
        s, d = self.s, self.s.owner
        s.designs = [("military_station_small", "country", i) for i in range(31)]
        gun = ("ion_cannon","country",42)
        unit = s.designs[-1]
        s.designs.append(gun)
        self.record(30, unit, 100)
        self.record(4, gun, 5706)
        s.tech.add("tech_titans")
        s.modifiers["ship_military_station_small_cost_mult"] = Fraction(-1,10)
        for n in range(1,31):
            self.template(n, (30,2))
            d[NS+f"s{n}_show"] = n % 2
        for family in range(3):
            s.family = family
            s.base.clear()
            start = family * 10 + 1
            s.locked = {NS+f"reserve_{start+4}"}
            s.base[NS+f"q{start+4}_rev"] = 71
            s.effect("refresh", s.base)
            for n in range(start, start+10):
                self.assertEqual(s.base[NS+f"q{n}_rev"], 1)  # A country debit alone is insufficient.
                self.assertTrue(self.current(n), n)
                self.assertEqual(s.base[NS+f"q{n}_net_alloys"], 180)
            self.assertTrue(all(k.startswith(NS+"q") for k in s.base))
        s.family = 0
        s.locked.clear()
        d.clear()
        self.record(30, unit, 100)
        self.record(4, gun, 5706)
        self.template(1, (30,1), (4,1))
        self.template(2, (30,1), (30,2))
        self.template(3, (4,1))
        self.template(4, (4,0))
        self.template(5, (31,1))
        self.template(6, (30,1))
        d[NS+"s6_reg2"] = 30
        self.template(7, (30,1))
        d[NS+"s7_arms"] = 31
        s.effect("refresh", s.base)
        self.assertEqual(s.base[NS+"q1_net_alloys"],5796)
        self.assertEqual(s.base[NS+"q3_net_alloys"],5706)
        for n in (2,4,5,6):
            self.assertEqual(s.base[NS+f"q{n}_reason"],3)
            self.assertFalse(self.current(n))
        self.assertFalse(any(k.startswith(NS+"q7_") for k in s.base))
        s.hull = "starbase_starport"
        self.assertFalse(self.current())
        s.effect("refresh", s.base)
        self.assertTrue(self.current())
        self.assertEqual(s.base[NS+"q1_why_d2"],10)
        self.assertEqual(s.base[NS+"q3_reason"],19)
        self.assertFalse(self.current(3))

    def test_saved_ring_resources_and_rounding(self):
        from registry_bindings import RESOURCES
        s, d = self.s, self.s.owner
        s.family, s.visible = 1, {84}
        unit = ("military_station_small","country",7)
        s.designs = [unit]
        self.record(15,unit)
        for i, u in enumerate(RESOURCES, 1):
            d[NS+"r15_price_"+u] = i
        self.template(11,(15,1))
        d.update({NS+"s11_n":1,NS+"s11_pos84":1,NS+"s11_qty84":1})
        s.modifiers["starbase_module_build_speed_mult"] = 6
        s.modifiers["shipclass_military_station_build_speed_mult"] = 10
        s.modifiers["ship_military_station_small_cost_mult"] = -1
        s.modifiers["starbase_modules_influence_cost_mult"] = Fraction(-1,10)
        s.effect("refresh", s.base)
        q = {k.removeprefix(NS+"q11_"):v for k,v in s.base.items() if k.startswith(NS+"q11_")}
        self.assertEqual(q["base_influence"],25)
        self.assertEqual(q["net_influence"],Fraction("22.5"))
        for i,u in enumerate(RESOURCES,1):
            gear = 200 if u == "alloys" else 0
            self.assertEqual(q["base_"+u], gear+i)
            self.assertEqual(q["net_"+u], gear)
        self.assertEqual(q["work"], Fraction(360,7)+Fraction(60,11))
        self.assertEqual(q["days"],57)
        self.assertTrue(self.current(11))
        self.assertEqual(s.native[NS+"cost_11_influence"],Fraction("22.5"))
        self.assertEqual(s.ship[NS+"q11_net_influence"],Fraction("22.5"))
        self.assertNotIn(NS+"cost_11_minerals",s.native)
        s.modifiers["ship_military_station_small_cost_mult"] = 0
        s.effect("refresh",s.base)
        for resource in (*RESOURCES,"influence"):
            self.assertEqual(s.native[NS+"cost_11_"+resource],s.ship[NS+"q11_net_"+resource])
        self.assertEqual(len(s.native),12)
        self.assertTrue(self.current(11))
        s.planet["overlord_holding"] = "holding_orbital_assembly_complex"
        self.assertFalse(self.current(11))

    def test_saved_defense_recheck(self):
        s, d = self.s, self.s.owner
        unit, gun = ("military_station_small","country",1), ("ion_cannon","country",2)
        s.designs = [unit, gun]
        self.record(1, unit, 100)
        self.record(2, gun, 500)
        self.template(1, (1,2), (2,1))
        def expect(reason):
            s.effect("refresh", s.base)
            self.assertEqual(s.base[NS+"q1_reason"],reason)
            self.assertEqual(self.current(), reason == 0)
        expect(21)
        s.tech.add("tech_titans")
        expect(0)
        s.modifiers["shipclass_military_station_build_speed_mult"] = -1
        expect(14)
        s.modifiers.clear()
        s.defense_fraction = Fraction(1,2)
        expect(11)
        s.defense_fraction = 0
        d[NS+"r1_price_alloys"] = 0
        expect(9)
        self.assertEqual(s.base[NS+"q1_priced"],0)
        self.assertEqual(s.base[NS+"q1_days"],600)
        s.station_designs[unit] = 2
        s.defense_fraction = Fraction(2,15)
        expect(0)
        self.assertEqual(s.base[NS+"q1_priced"],1)
        s.designs.remove(unit)
        expect(8)
        self.assertNotIn(NS+"q1_due_d1",s.base)
        self.assertEqual(s.base[NS+"q1_have_d1"],2)
        del s.targets[NS+"r1_design@this"]
        expect(8)
        self.assertNotIn(NS+"q1_have_d1",s.base)
        self.template(1)
        expect_empty = NS+"q1_"
        s.effect("refresh",s.base)
        self.assertFalse(any(k.startswith(expect_empty) for k in s.base))

    def test_registry_save_switch(self):
        from registry_bindings import RESOURCES
        s, d = self.s, self.s.owner
        s.designs = [("military_station_small","country",55), ("ion_cannon","country",44)]
        click = self.editor()
        d.update({NS+"d_arms":2, NS+"d_key1":32, NS+"d_goal1":7, NS+"d_key2":31, NS+"d_goal2":17})
        self.price("d_price31", **dict(zip(RESOURCES, range(1,11))))
        s.effect("diff", d)
        self.assertEqual(d[NS+"d_dirty"], 1)
        self.assertTrue(click("next"))
        self.assertTrue(click("save_switch"))
        self.assertEqual([d[NS+k] for k in ("ui_slot","d_arms","s1_arms","s1_rev","r1_kind","r2_kind")],
                         [2,0,2,1,1,8])
        for i, design in enumerate(s.designs, 1):
            self.assertEqual(s.targets[NS+f"r{i}_design@this"], design)
            self.assertEqual([d[NS+f"r{i}_price_"+u] for u in RESOURCES],
                             list(range(1,11)) if i == 1 else [0]*10)
        self.assertTrue(click("prev"))
        self.assertEqual([d[NS+k] for k in ("d_dirty","d_arms","d_key1","d_goal1","d_key2","d_goal2")],
                         [0,2,2,7,1,17])
        click("visibility")
        click("save")
        self.assertEqual([d[NS+k] for k in ("s1_rev","s1_show")], [1,1])
        d[NS+"d_arms"] = 0
        for j in ("1","2"):
            for key in ("d_key","d_goal"):
                del d[NS+key+j]
        click("save")
        self.assertEqual([d[NS+k] for k in ("s1_rev","s1_arms","r1_price_alloys")], [2,0,1])
        for key in ("s1_goal1","s1_reg2","r2_kind","r2_price_alloys"):
            self.assertNotIn(NS+key, d)
        self.assertNotIn(NS+"r2_design@this", s.targets)
        s.effect("release", d)
        click = self.editor()
        self.price("d_price1")
        click("save")
        self.assertNotIn(NS+"r1_kind", d)
        self.assertNotIn(NS+"r1_design@this", s.targets)
        self.assertEqual(d[NS+"s1_rev"], 2)

    def test_registry_replace(self):
        s, d = self.s, self.s.owner
        self.record(7, ("military_station_small","country",1), 2324)
        self.template(1, (7,20))
        self.template(11, (7,12))
        current = ("military_station_small","country",2)
        s.designs = [current, ("ion_cannon","country",3)]
        click = self.editor()
        self.assertEqual([d[NS+k] for k in ("use7_count","use7_state","use7_busy")], [2,2,0])
        d.update({NS+"d_replace7":31, NS+"d_key1":31})
        s.effect("diff", d)
        click("next")
        click("discard")
        click("prev")
        self.assertNotIn(NS+"d_replace7", d)
        self.assertEqual(d[NS+"d_key1"], 7)
        self.assertTrue(click("m2"))
        before = self.saved_state()
        for target, error in [(32,6),(31,2),(31,6)]:
            d.update({NS+"d_replace7":target, NS+"d_key1":target})
            if error == 2:
                s.locked.add(NS+"reserve_11")
            elif target == 31:
                s.locked.clear()
                s.designs[0] = (current[0],"country",4)
            click("save")
            self.assertEqual([d[NS+k] for k in ("ui_action","ui_registry_error","d_replace7")], [1,error,target])
            self.assertEqual(self.saved_state(), before)
            self.assertFalse(any(k.startswith(NS+"save") for k in d))
        s.designs[0] = current
        click("save")
        self.assertEqual([d[NS+k] for k in ("ui_action","s1_reg1","s11_reg1","s1_rev","s11_rev",
                                             "s1_goal1","s11_goal1","s1_n","r7_price_alloys")],
                         [0,7,7,2,2,20,12,1,0])
        self.assertEqual(s.targets[NS+"r7_design@this"], current)

    def test_registry_merge(self):
        s, d = self.s, self.s.owner
        self.record(7, ("military_station_small","country",1), 2000)
        current = ("military_station_small","country",2)
        self.record(9, current, 500)
        self.template(1, (7,20))
        self.template(11, (7,12), (9,5))
        self.template(25, (9,7))
        s.designs = [current]
        click = self.editor()
        d.update({NS+"d_replace7":9, NS+"d_key1":9})
        before = self.saved_state()
        click("save")
        self.assertEqual(d[NS+"ui_registry_error"], 5)
        self.assertEqual(self.saved_state(), before)
        d[NS+"s11_arms"] = 1
        del d[NS+"s11_reg2"], d[NS+"s11_goal2"]
        click("save")
        self.assertEqual([d[NS+k] for k in ("ui_action","s1_reg1","s11_reg1","s1_rev","s11_rev",
                                             "s25_rev","s11_goal1","r9_price_alloys")], [0,9,9,2,2,1,12,500])
        self.assertNotIn(NS+"r7_kind", d)
        self.assertNotIn(NS+"r7_design@this", s.targets)
        s.effect("release", d)
        s.locked.add(NS+"reserve_11")
        click = self.editor()
        self.assertEqual(d[NS+"use9_busy"], 1)
        d[NS+"d_goal1"] = 23
        self.price("d_price9", 1200)
        before = self.saved_state()
        click("save")
        self.assertEqual(d[NS+"ui_registry_error"], 2)
        self.assertEqual(self.saved_state(), before)
        del d[NS+"d_price9_set"]
        click("save")
        self.assertEqual([d[NS+k] for k in ("ui_action","s1_rev","s11_rev","s25_rev","s1_goal1")], [0,3,2,1,23])
        s.effect("release", d)
        click = self.editor()
        s.locked.clear()
        self.price("d_price9", 1200)
        click("save")
        self.assertEqual([d[NS+k] for k in ("s1_rev","s11_rev","s25_rev","r9_price_alloys")], [4,3,2,1200])

    def test_registry_full(self):
        s, d = self.s, self.s.owner
        s.designs = [("military_station_small","country",i) for i in range(31)]
        for i in range(1,31):
            self.record(i, s.designs[i], 100+i)
        self.template(30, (30,11))  # Current, outside the first 30 results.
        click = self.editor()
        self.assertEqual([d[NS+k] for k in ("use30_state","use30_count","cat1_key")], [1,1,31])
        d.update({NS+"d_arms":1, NS+"d_key1":31, NS+"d_goal1":7})
        s.effect("diff", d)
        self.assertTrue(click("next"))
        before = self.saved_state()
        self.assertTrue(click("save_switch"))
        self.assertEqual(self.saved_state(), before)
        self.assertEqual([d[NS+k] for k in ("ui_registry_error","ui_slot","d_goal1")], [7,1,7])
        self.assertEqual(d[NS+"ui_next"], 0)
        self.price("d_price13")
        self.assertTrue(click("next"))
        self.assertTrue(click("save_switch"))
        self.assertEqual([d[NS+k] for k in ("ui_slot","s1_reg1","r13_price_alloys","s30_rev")], [2,13,0,1])
        self.assertEqual(s.targets[NS+"r13_design@this"], s.designs[0])
        self.assertEqual(s.targets[NS+"r30_design@this"], s.designs[30])

    def test_registry_shared_source(self):
        s, d = self.s, self.s.owner
        s.designs = [("military_station_small","country",i) for i in range(31)]
        for i in range(1,31):
            self.record(i, s.designs[i], 100+i)
        self.template(1, (17,21))
        self.template(21, (6,8))
        s.designs.remove(s.targets[NS+"r17_design@this"])
        s.designs.remove(s.targets.pop(NS+"r6_design@this"))
        click = self.editor()
        self.assertEqual([d[NS+k] for k in ("use6_state","use17_state")], [3,2])
        d[NS+"d_goal1"] = 22
        click("save")
        self.assertEqual(d[NS+"ui_registry_error"], 8)
        d.update({NS+"d_replace17":31, NS+"d_replace6":31, NS+"d_key1":31})
        self.price("d_price31", 99)
        click("save")
        self.assertEqual([d[NS+k] for k in ("ui_action","s1_reg1","s21_reg1","s1_rev","s21_rev",
                                             "s1_goal1","s21_goal1","r6_price_alloys")], [0,6,6,2,2,22,8,99])
        self.assertEqual(s.targets[NS+"r6_design@this"], s.designs[0])
        self.assertNotIn(NS+"r17_kind", d)
        self.assertNotIn(NS+"r17_design@this", s.targets)

    def test_registry_corruption(self):
        s, d = self.s, self.s.owner
        s.designs = [("military_station_small","country",1)]
        self.record(30, s.designs[0], 9)
        self.template(30, (30,11))
        click = self.editor()
        self.assertTrue(click("m2"))
        for key, value in (("s30_goal1",0), ("s30_goal1",None), ("s30_reg1",31),
                           ("r30_kind",8), ("r30_price_minerals",None), ("r30_price_alloys",Fraction(3,2))):
            with self.subTest(key=key, value=value):
                original = d.pop(NS+key)
                if value is not None:
                    d[NS+key] = value
                before = self.saved_state()
                click("save")
                self.assertEqual(d[NS+"ui_registry_error"], 3)
                self.assertEqual(self.saved_state(), before)
                d[NS+key] = original
        self.record(3, s.designs[0])
        before = self.saved_state()
        click("save")
        self.assertEqual(d[NS+"ui_registry_error"], 5)
        self.assertEqual(self.saved_state(), before)

    def test_defense_preconditions(self):
        # Evaluate the limits alone, before any assignments in the button effect.
        s, d = self.s, self.s.owner
        s.design = ("military_station_small", "country", 1)
        s.targets[NS+"cat1_design@this"] = s.design
        d[NS+"cat1_key"] = d[NS+"ui_card_1_1"] = 31

        def first_limit(name):
            return one(children(children(s.effects[NS+name], "if")[0], "limit"))

        release = first_limit("forget_design")
        self.assertFalse(s.run(release, {"k":"1"}, {}))
        self.assertTrue(s.run(release, {"k":"1"}, d))
        match = first_limit("match_bound")
        self.assertFalse(s.run(match, {"k":"1"}, {}))
        d[NS+"work_r"] = 0
        self.assertTrue(s.run(match, {"k":"1"}, {}))
        choose = first_limit("select_arm")
        args = {"b":"1", "p":"1"}
        self.assertFalse(s.run(choose, args, d))
        d[NS+"ui_expected"] = 32
        self.assertFalse(s.run(choose, args, d))
        d[NS+"ui_expected"] = 31
        self.assertTrue(s.run(choose, args, d))
        changed = one([n for n in walk(children(s.effects[NS+"start_slot"]))
                       if n[1] == "limit" and children(n, "NOT") and NS+"work_final" in str(n)])
        self.assertFalse(s.run(changed, {}, d))
        d[NS+"work_final"] = 1
        self.assertFalse(s.run(changed, {}, d))
        d[NS+"work_arms"] = 0
        self.assertTrue(s.run(changed, {}, d))

    def test_defense_capacity(self):
        s, d = self.s, self.s.owner
        click = self.editor()
        self.assertTrue(click("defense"))
        self.assertEqual(d[NS+"v_limit"], 15)
        self.assertEqual(d[NS+"d_arms"], 0)
        for hull, expected in (("starbase_outpost",3), ("starbase_starport",6),
                               ("starbase_starhold",9), ("starbase_starfortress",12),
                               ("starbase_citadel",15), ("orbital_ring_tier_1",2),
                               ("orbital_ring_tier_2",4), ("orbital_ring_tier_3",6),
                               ("starbase_deep_space_citadel_1",9),
                               ("starbase_deep_space_citadel_2",12),
                               ("starbase_deep_space_citadel_3",15)):
            s.hull = hull
            s.effect("defense_levels", s.base)
            self.assertEqual(s.base.pop(NS+"work_hull"), expected, hull)
        s.hull = None
        # Hamkad, 2210.06.17. Omitting the hull gives ceil(5 * 11.5) = 58.
        s.modifiers["starbase_defense_platform_capacity_add"] = 5
        s.modifiers["starbase_defense_platform_capacity_mult"] = Fraction(21, 2)
        s.effect("draw_defense", d)
        self.assertEqual(d[NS+"v_limit"], 230)
        s.installed.update({"archaeo_rampart":2, "defense_grid":1, "reloading_bay":1})
        s.modifiers["starbase_defense_platform_capacity_add"] = 3
        s.modifiers["starbase_defense_platform_capacity_mult"] = Fraction(1,10)
        def rerun(rows):
            s.quote(rows, preview=True)
            # As in commands/preview, capture current equipment totals before defense.
            s.effect("totals", d, z="v")
            s.effect("gear_bill", d)
            s.effect("draw_defense", d)

        rerun([(8,4)])
        # ceil((15 + 2*2 + 8 + 2 + 3) * 1.1), excluding the two planned ramparts.
        self.assertEqual(d[NS+"v_limit"], 36)
        self.assertFalse(any(k.startswith(NS+"work_") for k in s.base))
        s.modifiers["starbase_defense_platform_capacity_mult"] = -2
        s.effect("draw_defense", d)
        self.assertEqual(d[NS+"v_limit"], 0)
        s.modifiers.clear()
        s.installed.clear()
        s.family = 1
        s.installed["orbital_ring_hangar_bay"] = 2
        for holding, expected in (("",4), ("holding_orbital_assembly_complex",6)):
            s.planet["overlord_holding"] = holding
            rerun([])
            self.assertEqual(d[NS+"v_limit"], expected)

    def test_defense_space(self):
        s, d = self.s, self.s.owner
        platform = ("military_station_small", "country", 1)
        cannon = ("ion_cannon", "country", 2)
        old = ("military_station_small", "country", 3)
        s.designs = [platform, cannon]
        self.record(1, platform, 100)
        self.record(2, cannon, 700)
        self.template(1, (1, 5), (2, 1))
        s.station_designs.update({platform:2, old:2, cannon:1, ("starbase_citadel","country",4):1})
        s.defense_fraction = Fraction(12, 15)
        click = self.editor()
        message = self.text_reader()

        # A replaced design occupies space without satisfying the current design's goal.
        self.assertEqual([d[NS+"v_"+k] for k in ("used","limit","free","extra","have_d1","ok")],
                         [12,15,3,3,2,1])
        self.assertEqual(message("defense_room"), "free_slots")
        self.assertTrue(click("defense"))
        self.assertTrue(click("arm1_plus"))
        self.assertEqual([d[NS+"v_"+k] for k in ("extra","ok","reason","bill_net_alloys")], [4,0,11,400])
        self.assertEqual(message("status_text"), "status_defense_short")
        self.assertEqual(message("tip_defense_short"), "tip_defense_short")
        self.assertTrue(click("equipment"))
        self.assertEqual(message("status_text"), "status_defense_short")
        self.assertTrue(click("defense"))
        self.assertTrue(click("arm1_minus"))
        self.assertEqual(d[NS+"v_ok"], 1)
        self.assertNotIn(NS+"v_short", d)
        s.tech.add("tech_titans")
        self.assertTrue(click("arm2_plus"))
        self.assertEqual(d[NS+"v_extra"], 11)
        self.assertEqual(d[NS+"v_bill_net_alloys"], 1000)
        self.assertTrue(click("next"))
        self.assertTrue(click("save_switch"))
        self.assertEqual(d[NS+"s1_goal2"], 2)
        self.assertNotIn(NS+"v_short", d)
        self.assertFalse(any(k.startswith(NS+"work_") for k in s.base))
        s.effect("release", d)
        self.assertFalse(any(k.startswith(NS+"v_") for k in d))

    def test_defense_fraction(self):
        s, d = self.s, self.s.owner
        platform = ("military_station_small", "country", 1)
        s.designs = [platform]
        self.record(1, platform, 100)
        self.template(1, (1, 3))
        s.station_designs[platform] = 2
        s.modifiers["starbase_defense_platform_capacity_add"] = 5
        s.defense_fraction = Fraction(1,10)
        click = self.editor()
        message = self.text_reader()
        self.assertTrue(click("defense"))
        for gap in ("0.49", "0.5", "-0.5", "-0.49", "1", "0"):
            s.defense_fraction = (2 + Fraction(gap)) / 20
            s.effect("draw_defense", d)
            valid = abs(Fraction(gap)) < Fraction(1,2)
            self.assertEqual(d[NS+"v_ok"], int(valid), gap)
            self.assertEqual(d[NS+"v_reason"], 0 if valid else 11)
            self.assertEqual(NS+"v_mismatch" in d, not valid)
            self.assertEqual(d.get(NS+"v_free"), 18 if valid else None)
            self.assertEqual(message("defense_room"), "free_slots" if valid else "DASH")
            self.assertEqual(message("status_text"), "status_arms" if valid else "status_defense_mismatch")
            self.assertNotIn(NS+"work_gap", d)
        # A conflicting native reading must not block a completed line or equipment alone.
        s.defense_fraction = Fraction(1,2)
        self.assertTrue(click("arm1_minus"))
        self.assertEqual([d[NS+"v_"+k] for k in ("extra","ok")], [0,1])
        self.assertNotIn(NS+"v_mismatch", d)
        self.assertEqual(message("tip_defense_mismatch"), "BLANK_STRING")
        self.assertTrue(click("equipment"))
        self.assertTrue(click("m2"))
        self.assertEqual(d[NS+"v_ok"], 1)
        self.assertTrue(click("defense"))
        self.assertTrue(click("arm1_plus"))
        self.assertIn(NS+"v_mismatch", d)
        for add in (-14, -15):
            s.modifiers["starbase_defense_platform_capacity_add"] = add
            s.effect("draw_defense", d)
            self.assertEqual([d[NS+"v_"+k] for k in ("free","short","reason","ok")], [0,1,11,0])
            self.assertNotIn(NS+"v_mismatch", d)
        s.effect("release", d)

    def test_price_steps(self):
        from registry_bindings import RESOURCES
        s, d = self.s, self.s.owner
        s.designs = [("military_station_small","country",1), ("ion_cannon","country",2)]
        click = self.editor()
        click("defense")
        self.assertTrue(click("card_1_1_price"))
        self.assertEqual(s.events[-1], NS[:-1]+".2")
        self.assertFalse(click("card_1_1"))
        self.assertFalse(click("next"))
        self.assertFalse(click("equipment"))
        amounts = {u:0 for u in RESOURCES}
        for i, u in enumerate(RESOURCES, 1):
            self.assertTrue(click("price_"+u))
            self.assertEqual(d[NS+"ui_resource"], i)
            for delta in (-1,1000,100,10,1,-1000,-100,-10,-1,10,10,-1,-1,-1,-1,-100,1,0,10):
                name = "zero" if not delta else ("minus" if delta < 0 else "plus") + str(abs(delta))
                self.assertTrue(click("price_"+name))
                amounts[u] = max(0,amounts[u]+delta) if delta else 0
                self.assertEqual({k:d[NS+"ui_price_value_"+k] for k in RESOURCES}, amounts)
                self.assertEqual(d[NS+"d_dirty"], int(any(amounts.values())))
                if any(amounts.values()):
                    self.assertEqual({k:d[NS+"d_price31_"+k] for k in RESOURCES}, amounts)
                else:
                    self.assertFalse(any(k.startswith(NS+"d_price31_") for k in d))
        self.assertTrue(click("price_back"))
        self.assertEqual(d[NS+"d_arms"], 0)
        self.assertFalse(click("price_plus1"))
        self.assertTrue(click("card_8_1_price"))
        self.assertEqual([d[NS+k] for k in ("ui_resource","ui_price","ui_price_value_alloys")],[1,32,0])
        click("price_plus100")
        click("price_back")
        self.assertTrue(click("card_1_1_price"))
        self.assertEqual([d[NS+"ui_price_value_"+k] for k in RESOURCES],[10]*10)
        click("price_back")
        click("next")
        self.assertEqual(d[NS+"ui_next"],2)
        click("save_switch")
        self.assertEqual([d[NS+k] for k in ("ui_slot","r1_price_alloys","r2_price_alloys")],[2,10,100])
        self.assertFalse(any(k.startswith(NS+"ui_price") or k.startswith(NS+"d_price") for k in d))

    def test_price_editor(self):
        s, d = self.s, self.s.owner
        a, b = [("military_station_small","country",i) for i in (1,2)]
        s.designs = [a,b]
        self.record(7,a,2324)
        self.record(8,b,100)
        self.template(1,(7,13))
        self.template(11,(7,21))
        s.station_designs[a] = 10
        s.modifiers["shipclass_military_station_build_cost_mult"] = Fraction(-1,10)
        click = self.editor()
        click("defense")
        saved = self.saved_state()
        self.assertEqual(d[NS+"v_net_alloys"],Fraction("6274.8"))
        s.locked.add(NS+"reserve_11")
        for button in ("card_1_2_price","arm1_price"):
            self.assertTrue(click(button))
            self.assertIn(NS+"ui_price_busy",d)
            self.assertEqual(d[NS+"ui_price_value_alloys"],2324)
            self.assertTrue(click("price_exotic_gases"))
            self.assertFalse(click("price_plus1"))
            click("price_back")
        self.assertTrue(click("card_1_1_price"))
        self.assertEqual(d[NS+"ui_price_value_alloys"],100)
        self.assertTrue(click("price_plus1"))
        click("price_minus1")
        click("price_back")
        self.assertEqual(d[NS+"d_dirty"],0)
        s.locked.clear()
        click("card_1_2_price")
        click("price_zero")
        self.assertEqual([d[NS+k] for k in ("v_why_d1","v_net_alloys","v_priced")],[9,0,0])
        self.assertEqual(d[NS+"d_price7_alloys"],0)
        click("price_back")
        click("arm1_price")
        self.assertEqual(d[NS+"ui_price_value_alloys"],0)
        for step in [1000]*2+[100]*3+[10]*2+[1]*4:
            click("price_plus"+str(step))
        self.assertEqual(d[NS+"d_dirty"],0)
        self.assertNotIn(NS+"d_price7_set",d)
        click("price_exotic_gases")
        click("price_plus10")
        for _ in range(6):
            click("price_plus1")
        click("price_back")
        click("card_1_2_price")
        self.assertEqual([d[NS+k] for k in ("ui_price_value_exotic_gases","ui_price_value_alloys",
                                            "ui_resource","d_goal1","v_base_exotic_gases")],[16,2324,1,13,48])
        click("price_back")
        self.assertEqual(saved,self.saved_state())
        s.locked.add(NS+"reserve_11")
        click("save")
        self.assertEqual(d[NS+"ui_registry_error"],2)
        self.assertEqual(saved,self.saved_state())
        s.locked.clear()
        click("save")
        self.assertEqual([d[NS+k] for k in ("r7_price_exotic_gases","r8_price_alloys","s1_rev","s11_rev",
                                            "s1_goal1","s11_goal1")],[16,100,2,2,13,21])

    def test_price_totals(self):
        s, d = self.s, self.s.owner
        a, b = [("military_station_small","country",i) for i in (1,2)]
        c = ("ion_cannon","country",3)
        s.designs = [a,b,c]
        s.tech.add("tech_titans")
        for i, design, alloys, gas in [(1,a,2324,15),(2,b,1656,5),(3,c,5250,10)]:
            self.record(i,design,alloys)
            d[NS+f"r{i}_price_exotic_gases"] = gas
        self.template(1,(1,13),(2,2),(3,2))
        s.station_designs[a] = 10
        s.modifiers["ship.modifier:shipclass_military_station_build_cost_mult"] = Fraction(-1,10)
        s.modifiers["shipclass_military_station_build_speed_mult"] = 1
        click = self.editor()
        click("defense")
        self.assertEqual([d[NS+"v_bill_"+k] for k in ("base_alloys","base_exotic_gases","net_alloys",
                         "net_exotic_gases","base_days","days")],
                         [20784,75,Fraction("18705.6"),Fraction("67.5"),1260,630])
        click("equipment")
        click("m2")
        gear = d[NS+"v_gear_base_alloys"]
        self.assertGreater(gear,0)
        click("defense")
        self.assertEqual(d[NS+"v_base_alloys"],20784+gear)
        s.modifiers["ship_military_station_small_alloys_cost_mult"] = -2
        s.modifiers["ship.modifier:shipsize_ion_cannon_build_speed_mult"] = -2
        click("arm1_price")
        self.assertEqual(d[NS+"v_bill_net_alloys"],9450)
        self.assertEqual(d[NS+"v_bill_net_exotic_gases"],Fraction("67.5"))
        self.assertEqual(d[NS+"v_reason"],14)
        self.assertEqual(d[NS+"v_priced"],1)
        click("price_plus1")
        click("price_back")
        self.assertEqual(d[NS+"v_base_alloys"],20787+gear)
        s.modifiers["ship.modifier:shipsize_ion_cannon_build_speed_mult"] = 0
        s.modifiers["ship_military_station_small_alloys_cost_mult"] = 0
        # Combine the reference equipment subtotal with live defense data.
        d.update({NS+"v_gear_base_alloys":270, NS+"v_gear_net_alloys":243,
                  NS+"v_gear_base_days":720, NS+"v_gear_work":360})
        click("arm1_price")
        click("price_minus1")
        self.assertEqual([d[NS+"v_"+k] for k in ("base_alloys","net_alloys","net_exotic_gases",
                                                  "base_days","days")],
                         [21054,Fraction("18948.6"),Fraction("67.5"),1980,990])
        d[NS+"v_gear_work"] = Fraction(1,4)
        s.modifiers["shipclass_military_station_build_speed_mult"] = 7
        click("price_plus1")
        self.assertEqual(d[NS+"v_days"],158)
        click("price_back")
        s.effect("release",d)
        self.assertEqual(d[NS+"r1_price_alloys"],2324)
        self.assertNotIn(NS+"d_price1_alloys",d)

    def test_defense_catalog(self):
        s, d = self.s, self.s.owner
        gun = ("ion_cannon", "country", 1)
        a, b = [("military_station_small", "country", i) for i in (2, 3)]
        s.designs = [gun, a, b]
        s.station_designs.update({a:5, b:1})
        click = self.editor()
        self.assertTrue(click("m2"))
        self.assertFalse(click("card_1_1"))
        self.assertTrue(click("defense"))
        self.assertFalse(click("m2"))
        self.assertFalse(click("arm1_plus"))
        self.assertEqual([d[NS+k] for k in ("ui_card_1_1","ui_card_1_2","ui_card_8_1")], [33,32,31])
        for h, design in enumerate(s.designs,31):
            self.assertEqual(s.targets[NS+f"caption{h}"]["source"], design)
        self.assertTrue(click("card_1_1"))
        self.assertTrue(click("card_8_1"))
        self.assertTrue(click("card_1_1"))
        self.assertTrue(click("card_1_2"))
        self.assertEqual([d[NS+k] for k in ("d_n","d_arms","d_key1","d_goal1","d_key2","d_goal2","d_key3",
                                           "ui_platforms","ui_cannons","ui_weight","v_extra")],
                         [1,3,33,2,31,1,32,3,1,11,9])
        self.assertEqual([d[NS+k] for k in ("v_have_d1","v_due_d1","v_why_d1","v_why_d2",
                                           "v_have_d3","v_due_d3","v_why_d3")], [1,1,9,21,5,0,19])
        self.assertTrue(click("equipment"))
        self.assertFalse(click("arm1_delete"))
        self.assertTrue(click("m2"))
        self.assertEqual([d[NS+k] for k in ("v_key1","v_have_d1","v_due_d1","v_extra")], [33,1,1,9])
        self.assertTrue(click("defense"))
        self.assertTrue(click("arm1_plus"))
        self.assertTrue(click("arm2_minus"))
        self.assertEqual([d[NS+k] for k in ("d_arms","d_key2","d_goal1","ui_weight")], [2,32,3,4])
        self.assertNotIn(NS+"d_key3",d)
        self.assertEqual(len(s.captions),3)
        self.assertTrue(all(f["deleted"] for f in s.captions))
        click("next")
        self.assertTrue(click("save_switch"))
        self.assertEqual([d[NS+k] for k in ("ui_tab","ui_slot","d_arms","s1_arms","s1_n")], [1,2,0,2,1])
        self.assertTrue(click("prev"))
        self.assertEqual([d[NS+k] for k in ("d_goal1","d_arms","v_have_d1","v_have_d2")], [3,2,1,5])
        self.assertTrue(click("arm1_delete"))
        self.assertEqual(d[NS+"d_goal1"],1)
        s.effect("release",d)
        self.assertTrue(all(k.startswith(NS+"r") for k in s.targets))
        self.assertEqual(len(s.targets),2)

    def test_defense_rebind(self):
        s, d = self.s, self.s.owner
        old, current, other = [("military_station_small","country",i) for i in range(3)]
        s.designs = [("ion_cannon","country",3),current,other]
        self.record(7,old,200)
        self.record(5,current,100)
        self.template(1,(7,20))
        self.template(11,(7,12),(5,1))
        s.station_designs[old] = 9
        click = self.editor()
        click("defense")
        self.assertEqual([d[NS+k] for k in ("v_why_d1","ui_arm_1_uses","v_have_d1")], [8,2,9])
        self.assertNotIn(NS+"v_due_d1",d)
        self.assertFalse(click("arm1_plus"))
        self.assertFalse(click("arm1_price"))
        self.assertTrue(click("arm1_rebind"))
        self.assertFalse(click("arm1_delete"))
        self.assertFalse(click("card_1_2"))
        self.assertFalse(click("card_8_1"))
        self.assertEqual([d[NS+k] for k in ("ui_rebind","ui_card_1_2_stop","ui_card_8_1_stop")], [7,5,22])
        self.assertTrue(click("pick_back"))
        self.assertNotIn(NS+"d_replace7",d)
        self.assertEqual(d[NS+"d_dirty"],0)
        click("arm1_rebind")
        s.locked.add(NS+"reserve_11")
        self.assertTrue(click("card_1_1"))
        self.assertNotIn(NS+"d_replace7",d)
        self.assertEqual(d[NS+"ui_card_1_1_stop"],2)
        self.assertTrue(click("pick_back"))
        s.locked.clear()
        click("defense")
        self.assertTrue(click("arm1_rebind"))
        self.assertTrue(click("card_1_1"))
        self.assertEqual([d[NS+k] for k in ("ui_rebind","d_key1","d_goal1","d_replace7","v_have_d1")],
                         [0,33,20,33,0])
        self.assertEqual(s.targets[NS+"r7_design@this"], old)
        click("save")
        self.assertEqual([d[NS+k] for k in ("ui_action","s1_goal1","s11_goal1","s11_reg2","s11_rev")], [0,20,12,5,2])
        self.assertEqual(s.targets[NS+"r7_design@this"], other)

    def test_defense_boundary(self):
        s, d = self.s, self.s.owner
        s.designs = [("ion_cannon","country",n) for n in range(31)]
        self.record(2,s.designs[30])
        self.template(1,(2,8))
        s.outpost = True
        s.remove_immediately = True
        click = self.editor()
        click("defense")
        self.assertEqual([d[NS+k] for k in ("cat_total","cat_shown","ui_card_8_1","ui_card_8_30",
                                           "ui_arm_1_live","v_why_d1","v_due_d1")], [31,30,60,31,1,10,0])
        self.assertNotIn(NS+"ui_project60_named",d)
        self.assertTrue(click("arm1_price"))
        self.assertEqual(d[NS+"ui_price"], 2)
        click("price_back")
        self.assertFalse(click("card_1_1"))
        self.assertTrue(click("arm1_plus"))
        self.assertEqual(d[NS+"d_goal1"],9)
        s.designs.pop(29)
        click("card_8_1")
        self.assertEqual(d[NS+"d_arms"],1)
        self.assertEqual(d[NS+"ui_card_8_1_stop"],6)
        self.assertFalse(click("card_8_1"))
        self.assertFalse(click("card_8_1_price"))
        s.owned = False
        self.assertFalse(click("card_8_2"))
        self.assertFalse(click("arm1_minus"))
        self.assertEqual(len(s.captions),31)

    def test_designs(self):
        for count in (0, 1, 29, 30, 31, 45):
            for kinds in (("military_station_small","ion_cannon"), ("ion_cannon",), ("military_station_small",)):
                with self.subTest(count=count,kinds=kinds):
                    s = self.s
                    chosen = [(kinds[i%len(kinds)],"country",i) for i in range(count)]
                    s.designs = [("corvette","country",0), ("ion_cannon","other",1)] + chosen
                    s.owner[NS+"r2_kind"] = 8 if chosen and chosen[-1][0]=="ion_cannon" else 1
                    if chosen:
                        s.targets[NS+"r2_design@this"] = chosen[-1]
                    s.effect("designs",s.owner,fill="yes")
                    self.assertEqual(s.owner[NS+"cat_total"],count)
                    self.assertEqual(s.owner[NS+"cat_shown"],min(30,count))
                    if chosen:
                        self.assertEqual(s.owner[NS+"use2_state"],1)
                    for b,kind in ((1,"military_station_small"),(8,"ion_cannon")):
                        order = [i for i,v in enumerate(chosen[:30],1) if v[0]==kind][::-1]
                        self.assertEqual(s.owner[NS+f"cat_{b}_n"],len(order))
                        for p,k in enumerate(order,1):
                            self.assertEqual(s.owner[NS+f"cat_{b}_{p}"], k)
                            self.assertEqual(s.targets[NS+f"cat{k}_design@this"],chosen[k-1])
                            self.assertEqual(s.owner[NS+f"cat{k}_key"],2 if k==count else 30+k)
                    s.designs = []
                    s.effect("designs",s.owner,fill="no")
                    if chosen:
                        self.assertEqual(s.owner[NS+"use2_state"],2)
                        self.assertNotIn(NS+"cat1_current",s.owner)
                        self.assertEqual(s.targets[NS+"cat1_design@this"],chosen[0])
                        del s.targets[NS+"r2_design@this"]
                        s.effect("designs",s.owner,fill="no")
                        self.assertEqual(s.owner[NS+"use2_state"],3)
                    s.effect("release_designs",s.owner)
                    self.assertFalse(s.targets)

    def test_filtered_catalog(self):
        s = self.s
        s.effect("bind", s.base)
        s.visible, s.encounters = {55, 52, 1, 4, 70, 71}, {"crystalline_entity"}
        s.effect("catalog",s.owner)
        self.assertEqual(s.owner[NS+"ui_variant70"],0)
        self.assertEqual(s.owner[NS+"ui_variant71"],1)
        self.assertEqual([s.owner[NS+f"ui_m{y}"] for y in range(1,9)],[-3,55,55,52,52,-6,1,1])
        def select():
            s.effect("pick",s.owner,col="m",y="2",next="3")
            return s.owner[NS+"ui_selected"]
        self.assertEqual(select(),55)
        s.visible.remove(55)
        s.effect("catalog",s.owner)
        self.assertEqual(select(),52)
        s.effect("fold",s.owner,col="m",y="1")
        self.assertEqual(s.owner[NS+"cat_m1"],52)
        self.assertEqual(s.owner[NS+"ui_m2"],-6)
        self.assertEqual(s.owner[NS+"ui_selected"],52)
        s.effect("fold",s.owner,col="m",y="1")
        del s.owner[NS+"ui_m3"]
        self.assertEqual(select(),0)
        s.visible.clear()
        s.effect("catalog",s.owner)
        self.assertEqual(s.owner[NS+"cat_m_n"],0)
        self.assertNotIn(NS+"ui_m1",s.owner)
        s.effect("release_catalog",s.owner)
        self.assertEqual(s.flags, {NS+"open"})
        s.effect("release",s.owner)
        self.assertFalse(s.flags)


if __name__ == "__main__":
    unittest.main()
