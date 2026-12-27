"""Check the emitted 4K probe and exercise its exact-object gates offline."""
from pathlib import Path
import re
from types import SimpleNamespace as Scope

from sources import MOD_4K, fields, one, parse_text, project, syntax, window
from target_probe import GUI, HEADERS, KEY, LANES, LEVELS, PINS, WORK, stage

MOD = WORK / "mod"


def read(path):
    path = MOD / path
    doc = parse_text(path.read_text("utf-8-sig"), syntax, path.name, role="template")
    return [project(item, path.name) for item in doc.items]


def records(kind):
    return read(f"common/{kind}/{KEY}.txt")


def payload(folder):
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


def check_routes(effects, designs, branches):
    # Inspect real grant arguments, including the quoted name passed to the shared effect.
    assert len(branches) == len(LANES)
    for (lane, kind), branch in zip(LANES.items(), branches):
        name = f"{KEY}_{lane}"
        choose = one(effects, f"{KEY}_{kind}_select")
        calls = [fields(t) for t in choose[3][1] if t[1] in ("if", "else_if")]
        assert {name+"_pin": "yes"} in calls and {name+"_prepare": "yes"} in calls
        pin = one(effects, name+"_pin")
        assert fields(pin)[name+"_prepare"] == "yes"
        for attr in PINS:
            scope = pin if attr == "station" else one(pin[3][1], attr)
            assert fields(scope)["save_global_event_target_as"] == name+"_"+attr
        prepare = one(effects, name+"_prepare")
        grants = one(prepare[3][1], "owner")[3][1]
        assert [t[1] for t in grants] == ["rbg_ssm_4k_grant"] * 2
        for grant, target in zip(grants, (lane, "echo")):
            size = KEY+"_"+target
            assert fields(grant) == {"label": "probe_"+target, "hull": size, "design": designs[size]}
        assert fields(one(branch[3][1], "limit")) == {"is_ship_size": name}
        assert fields(branch) == {name+"_finish": "yes"}
        finish = one(effects, name+"_finish")
        success = one(finish[3][1][-2][3][1], "fleet.starbase")
        assert fields(success) == {name+"_spawn": "yes"}
        assert one(effects, name+"_spawn")


def verify():
    stage(WORK / "verify")
    data, base = payload(MOD), payload(MOD_4K)
    assert data == payload(WORK / "verify")
    assert len(data) == 77 and all(data[path] == raw for path, raw in base.items()
                                   if path not in (Path(GUI), Path("descriptor.mod")))
    assert data[Path("descriptor.mod")] == base[Path("descriptor.mod")].replace(b'0.3.0', b'0.3.2')
    for path in data.keys() - base.keys():
        if path.suffix == ".txt":
            assert read(path)
    gui = window(window(one(read(GUI), "guiTypes"), "starbase_view"), "starbase_tab")
    for kind, header in HEADERS.items():
        controls = window(gui, header)[3][1]
        ident = f"{KEY}_{kind}_launch"
        assert sum(row[1] == "effectButtonType" and fields(row).get("effect") == ident for row in controls) == 1
        button = one(records("button_effects"), ident)
        for gate in ("potential", "allow"):
            assert fields(one(button[3][1], gate))[f"{KEY}_{kind}_selected"] == "yes"
    expected = {KEY+"_"+lane for lane in (*LANES, "echo")}
    labels = {KEY+"_"+suffix for suffix in ("help", "ready", "busy")}
    designs = {}
    for size in expected:
        hull = one(records("ship_sizes"), size)
        assert fields(hull)["components_add_to_cost"] == "no"
        assert fields(hull)["construction_type"] == "starbase_defenses"
        cost = one(one(hull[3][1], "resources")[3][1], "cost")
        assert fields(cost) == {"alloys": "0"}
        for gate in ("potential_construction", "possible_construction"):
            rules = fields(one(hull[3][1], gate))
            if size.endswith("_echo"):
                assert rules == {"always": "no"}
            else:
                assert rules[size+"_visible"] == "yes"
        design, = [obj for obj in records("global_ship_designs") if fields(obj)["ship_size"] == size]
        section, = [obj for obj in records("section_templates") if fields(obj)["ship_size"] == size]
        assert fields(design)["name"] == size+"_design"
        designs[size] = fields(design)["name"]
        assert fields(one(design[3][1], "section"))["template"] == fields(section)["key"] == size+"_section"
        labels.update(size+suffix for suffix in ("", "_plural", "_design", "_section"))
    for lang in ("russian", "english"):
        loc = data[Path(f"localisation/{lang}/{KEY}_l_{lang}.yml")].decode("utf8")
        assert loc.startswith("\ufeffl_"+lang+":")
        keys = re.findall(r'(?m)^ (\w+): "', loc)
        assert len(keys) == len(labels) and set(keys) == labels
        assert set(re.findall(r"\$(\w+)\$", loc)) <= labels | {"orbital_ring","STARBASE_DEFENSES_TAB","STARBASE_DEFENSES"}
    event = one(read(f"events/{KEY}.txt"), "ship_event")
    assert fields(event)["id"] == KEY+".1"
    assert one(one(records("on_actions"), "on_ship_built")[3][1], "events")[3][1] == [KEY+".1"]
    triggers = one(event[3][1], "trigger")[3][1]
    assert {row[3] for row in one(triggers, "OR")[3][1]} == expected - {KEY+"_echo"}
    assert fields(one(triggers, "NOT"))["has_ship_flag"] == KEY+"_processed"
    immediate = one(event[3][1], "immediate")[3][1]
    assert fields(immediate[-1]) == {"target": "root", "kill_leader": "no"}
    raw = data[Path(f"common/scripted_effects/{KEY}.txt")]
    assert b"$" not in raw and b"@LANE@" not in raw
    check_routes(records("scripted_effects"), designs, immediate[1:-1])
    print("Repeat build, 65 unchanged files, both headers, 6 literal grants, 4 designs, 2 languages and ship event OK")


def model():
    # Compare the actual references even when two stations share a level.
    player = Scope(is_ai="no", is_multiplayer="no", designs=set())
    refs = {"from": player}
    scripts = {row[1]:row[3][1] for row in records("scripted_triggers")}

    def station(size):
        obj = Scope(kind="starbase", size=size, owner=player)
        obj.fleet = Scope(kind="fleet", starbase=obj)
        obj.ship = Scope(kind="ship", starbase=obj, fleet=obj.fleet)
        return obj

    def evaluate(obj, rows):
        def target(key):
            if key in refs or key.startswith("event_target:"):
                return refs.get(key)
            result = obj
            for part in key.split("."):
                result = getattr(result, part, None)
            return result

        def rule(t):
            if t == "optimize_memory":
                return True
            _, key, _, v, *_ = t
            if key in scripts:
                return evaluate(obj, scripts[key]) == (v == "yes")
            if key == "exists":
                return target(v) is not None
            if key == "is_same_value":
                return obj is target(v)
            if key == "is_owned_by":
                return obj.owner is target(v)
            if key == "has_starbase_size":
                return obj.size == v
            if key == "switch":
                assert one(v[1], "trigger")[3] == "is_scope_type"
                case = next((row for row in v[1] if row[1] == obj.kind), one(v[1], "default"))
                return evaluate(obj, case[3][1])
            if key == "OR":
                return any(rule(child) for child in v[1])
            if key == "NOT":
                return not evaluate(obj, v[1])
            if key == "count_owned_design":
                assert one(v[1], "count")[3] == "1"
                return fields(one(v[1], "limit"))["is_ship_size"] in obj.designs
            if key == "always":
                return v == "yes"
            if key in ("is_ai", "is_multiplayer"):
                return getattr(obj, key) == v
            if key in ("owner", "ship", "fleet", "starbase", "fleet.starbase"):
                return target(key) is not None and evaluate(target(key), v[1])
            raise ValueError(key)

        return all(rule(t) for t in rows)

    for kind, stem in LEVELS.items():
        select = scripts[KEY+"_"+kind+"_selected"]
        for level in (1, 2, 3):
            base = station(stem+str(level))
            assert all(evaluate(scope, select) for scope in (base,base.fleet,base.ship))
            assert not evaluate(Scope(kind="ship",starbase=base), select)
            assert not evaluate(Scope(kind="fleet",starbase=base), select)
            assert not evaluate(Scope(kind="galactic_object",starbase=base), select)
            base.owner = Scope(is_ai="no",is_multiplayer="no")
            assert not evaluate(base, select)
        for size in ("starbase_outpost","starbase_citadel","starbase_waystation_3",stem+"4"):
            assert not evaluate(station(size), select)
        for flag in ("is_ai","is_multiplayer"):
            setattr(player,flag,"yes")
            assert not evaluate(station(stem+"1"), select)
            setattr(player,flag,"no")
    effects = records("scripted_effects")
    buttons = records("button_effects")

    def blocked(obj, kind):
        button = one(buttons, f"{KEY}_{kind}_launch")
        checks = [t for t in one(button[3][1], "allow")[3][1] if t[1] == "custom_tooltip"]
        return [fields(t)["fail_text"] for t in checks if not evaluate(obj, [one(t[3][1], "switch")])]

    objects = [station(LEVELS[k]+"3") for k in LANES.values()]
    for (lane, kind), obj in zip(LANES.items(), objects):
        assert not blocked(obj, kind)
        pin = f"event_target:{KEY}_{lane}_"
        for attr in PINS:
            refs[pin+attr] = obj if attr == "station" else getattr(obj,attr)
        assert not blocked(obj, kind)
        player.designs.update((KEY+"_"+lane, KEY+"_echo"))
        for scope in (obj, obj.ship, obj.fleet):
            assert blocked(scope, kind) == [KEY+"_ready"]
        def accepted(fleet, owner=player):
            return evaluate(Scope(fleet=fleet,owner=owner), rules)
        finish = one(effects, f"{KEY}_{lane}_finish")
        rules = one(finish[3][1][-2][3][1], "limit")[3][1]
        assert [accepted(other.fleet) for other in objects] == [other is obj for other in objects]
        assert not accepted(obj.fleet, Scope()) and not accepted(None)
        for attr in PINS:
            saved = refs.pop(pin+attr)
            assert not accepted(obj.fleet)
            refs[pin+attr] = Scope()
            assert not accepted(obj.fleet)
            refs[pin+attr] = saved
        obj.size = "starbase_citadel"
        assert not accepted(obj.fleet)
        obj.size = LEVELS[kind]+"3"
    for kind, stem in LEVELS.items():
        assert blocked(station(stem+"3"), kind) == [KEY+"_busy"]
    print("Six levels, three button states, three return routes, missing and wrong references OK")


if __name__ == "__main__":
    verify()
    model()
