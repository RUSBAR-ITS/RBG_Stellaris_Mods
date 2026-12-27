"""Parse and exercise only the diagnostic scripts. No engine or localization emulation."""
import re
from operator import eq, gt

from sources import one, parse_text, project, syntax

NS = "rbg_ssm_4k_md"
P = NS + "_"
TARGET = "event_target:" + P
PLATFORM = "military_station_small"
GUN = "ion_cannon"


def parse(path, text):
    doc = parse_text(text, syntax, path, role="template")
    return [project(item, path) for item in doc.items]


def body(rows, key):
    return one(rows, key)[3][1]


def tokens(rows):
    for row in rows:
        _, key, _, value, *_ = row
        yield key
        if key == "log":
            assert "$" not in value, ("Unbound log parameter", value)
        if isinstance(value, list):
            yield from tokens(value[1])


class Run:
    """Interpret the actual generated branches using opaque identifiers for designs."""
    def __init__(self, effects, events):
        self.effects, self.events = effects, events
        self.owner = "player"
        self.refs, self.v, self.marked = {}, {}, set()
        self.foreign = set()
        self.sizes = {}

    def scan(self, number, designs, sender=None, last=None):
        self.designs = designs
        self.local = {"from": sender, "last_created_design": last}
        self.messages = []
        self.walk(body(self.events[number], "immediate"), self.owner, {})
        return "\n".join(self.messages)

    def resolve(self, key):
        key = key.rstrip("?")
        return self.local.get(key, self.refs.get(key))

    def check(self, rows, scope, args):
        def matches(key, data):
            if isinstance(data, str):
                data = data.replace("$I$", args.get("I", ""))
            if key == "exists":
                return self.resolve(data) is not None
            if key == "is_same_value":
                return scope == self.resolve(data)
            if key == "is_scope_type":
                return data == ("country" if scope == self.owner else "design")
            if key in ("has_ship_owner_type", "is_ship_size", "has_design_flag"):
                assert scope in self.sizes
                if key == "has_ship_owner_type":
                    return data == "country" and scope not in self.foreign
                if key == "is_ship_size":
                    return self.sizes[scope] == data
                return scope in self.marked
            if key in ("AND", "NAND"):
                return self.check(data[1], scope, args) == (key == "AND")
            if key in ("NOT", "OR"):
                return any(self.check([r], scope, args) for r in data[1]) == (key == "OR")
            if key in ("from", "last_created_design") or key.startswith(TARGET):
                target = self.resolve(key.replace("$I$", args.get("I", "")))
                return target is not None and self.check(data[1], target, args)
            assert scope == self.owner
            if key in ("any_owned_design", "count_owned_design"):
                limit = data[1] if key == "any_owned_design" else body(data[1], "limit")
                n = sum(self.check(limit, d, args) for d in self.designs)
                return n > 0 if key == "any_owned_design" else n == int(one(data[1], "count")[3])
            if key == "is_variable_set":
                return data in self.v
            assert key == "check_variable", key
            var, rhs = data[1]
            return {"=": eq, ">": gt}[rhs[2]](self.v[var[3]], int(rhs[3].replace("$I$", args.get("I", ""))))
        return all(matches(r[1], r[3]) for r in rows)

    def walk(self, rows, scope, args):
        def expand(s):
            return re.sub(r"\$(\w+)\$", lambda m: args[m[1]], s)
        taken = False
        for _, key, _, data, *_ in rows:
            key = expand(key)
            if isinstance(data, str):
                data = expand(data)
            if key in self.effects:
                params = {} if data == "yes" else {q[1]: expand(q[3]) for q in data[1]}
                self.walk(self.effects[key], scope, params)
            elif key in ("if", "else_if", "else"):
                if key == "if":
                    taken = False
                if not taken and (key == "else" or self.check(body(data[1], "limit"), scope, args)):
                    taken = True
                    self.walk(data[1] if key == "else" else data[1][1:], scope, args)
            elif key == "every_owned_design":
                assert scope == self.owner
                for d in self.designs:
                    if self.check(body(data[1], "limit"), d, args):
                        self.walk(data[1][1:], d, args)
            elif key == "prev":
                assert scope in self.sizes
                self.walk(data[1], self.owner, args)
            elif key in ("from", "last_created_design") or key.startswith(TARGET):
                target = self.resolve(key)
                assert target is not None, key
                self.walk(data[1], target, args)
            elif key in ("save_global_event_target_as", "save_event_target_as", "clear_global_event_target"):
                assert data.startswith(P)
                name = "event_target:" + data
                if key == "clear_global_event_target":
                    del self.refs[name]
                elif key == "save_global_event_target_as":
                    self.refs[name] = scope
                else:
                    self.local[name] = scope
            elif key == "set_design_flag":
                assert scope in self.designs and data == P + "marked"
                self.marked.add(scope)
            elif key == "log":
                self.messages.append(data)
            else:
                assert scope == self.owner
                if key in ("clear_variable", "clear_variables"):
                    assert data.startswith(P)
                    if key == "clear_variable":
                        del self.v[data]
                    else:
                        self.v = {k: v for k, v in self.v.items() if data not in k}
                    continue
                assert key in ("set_variable", "change_variable"), key
                var, rhs = [expand(r[3]) for r in data[1]]
                assert var.startswith(P)
                value = int(rhs) if rhs.isdigit() else self.v[rhs]
                self.v[var] = value if key == "set_variable" else self.v[var] + value

    def samples(self):
        return {self.refs[TARGET+"ref_"+k.removeprefix(P+"sample_")]: v
                for k, v in self.v.items() if k.startswith(P+"sample_")}


def verify(additions, base):
    if not __debug__:
        raise ValueError("Assertions must be enabled")
    assert not set(additions).intersection(base)
    assert all(NS.encode() not in data for data in base.values())
    parsed = {k.split("/")[0 if k.startswith("events/") else 1]: parse(k, v) for k, v in additions.items()}
    actions = parsed["on_actions"]
    assert len(actions) == 2
    for num, key in enumerate(("on_single_player_save_game_load", "on_ship_designed"), 1):
        assert body(body(actions, key), "events") == [f"{NS}.{num}"]
    namespace, *definitions = parsed["events"]
    assert namespace[1:4] == ["namespace", "=", NS] and len(definitions) == 4
    events = {}
    for i, row in enumerate(definitions, 1):
        events[i] = rows = row[3][1]
        assert one(rows, "id")[3] == f"{NS}.{i}"
        assert all(one(rows, k)[3] == "yes" for k in ("hide_window", "is_triggered_only"))
        if i == 1:
            assert row[1] == "event"
            countries = body(body(rows, "immediate"), "every_country")
            assert one(body(countries, "country_event"), "id")[3] == NS + ".4"
            limit = body(countries, "limit")
        else:
            assert row[1] == "country_event"
            limit = body(rows, "trigger")
        assert {r[1]: r[3] for r in limit} == {"is_ai": "no", "is_multiplayer": "no"}
    effects = {}
    for _, name, _, data, *_ in parsed["scripted_effects"]:
        assert name.startswith(P) and name not in effects and data[1][0] == "optimize_memory"
        effects[name] = data[1][1:]
    allowed = set(("id trigger hide_window is_triggered_only immediate is_ai is_multiplayer every_country "
                   "country_event from last_created_design every_owned_design count_owned_design count "
                   "any_owned_design is_ship_size has_ship_owner_type is_scope_type prev exists is_same_value "
                   "is_variable_set check_variable which value set_variable change_variable clear_variable "
                   "clear_variables set_design_flag has_design_flag save_global_event_target_as "
                   "clear_global_event_target save_event_target_as log if else_if else limit OR NOT AND NAND I MODE").split())
    for rows in (*events.values(), *effects.values()):
        for key in tokens(rows):
            assert key in allowed or key in effects or key.startswith(TARGET), key
    run = Run(effects, events)
    run.sizes = dict.fromkeys(range(1, 151), PLATFORM)
    run.sizes.update({8: GUN, 9: "corvette"})
    run.foreign.add(10)
    assert "baseline" in run.scan(4, [1, 9, 10]) and not run.samples()
    first = run.scan(2, [2, 1], 2, 2)
    assert "sample=event_delta" in first and TARGET + "ref_2.GetName" in first
    assert run.samples() == {2: 1}
    assert "direct=from_design slot=2" in run.scan(2, [1, 2], 2)
    assert "skip=no_new_reference" in run.scan(2, [2, 1], run.owner)
    assert "sample=console_delta" in run.scan(3, [1, 3, 2])
    assert run.samples() == {2: 1, 3: 2}
    assert "skip=multiple_new" in run.scan(2, [4, 3, 1, 2, 5])
    assert "skip=conflict_last" in run.scan(2, [1, 2, 3, 4, 5, 6], 6, 3)
    assert run.marked == {2, 3}
    assert "expired" in run.scan(2, [1, 7, 3, 4, 5, 6], 7)
    assert run.samples() == {3: 2, 7: 1}
    assert "other_hull" in run.scan(2, [1, 7, 3, 4, 5, 6, 9], 9)
    assert "sample=event_delta" in run.scan(2, [1, 7, 3, 4, 5, 6, 8], None, 8)
    assert "expired" in run.scan(3, [1, 7, 4, 5, 6, 8])
    reread = run.scan(4, [1, 7, 4, 5, 6, 8])
    assert reread.count("read slot=") == reread.count("name GetName=") == 2
    assert run.samples() == {7: 1, 8: 1}
    run.owner = "other"
    assert "baseline" in run.scan(3, [1, 8]) and not run.samples()
    assert "skip=inventory_full" in run.scan(2, list(range(1, 151)))
    assert "baseline" in run.scan(3, [1, 7, 8]) and not run.samples()
    # Reproduce the 13 -> 14 platform test without assuming localization support.
    control = Run(effects, events)
    control.sizes = dict.fromkeys(range(1, 15), PLATFORM)
    control.sizes[13] = GUN
    control.scan(4, list(range(1, 14)))
    captured = control.scan(2, list(range(14, 0, -1)), last=14)
    assert "direct=last slot=14 " in captured and "sample=event_delta" in captured
    for report in (captured, control.scan(3, list(range(1, 15)))):
        assert "read slot=14 " in report and "flag=present" in report
        for field in ("serial", "hull", "sample"):
            assert f"[This.{P}{field}_14]" in report
        for getter in ("GetName", "GetNamePersistent", "GetDesignName", "GetDesignNamePersistent"):
            assert f"[{TARGET}ref_14.{getter}]" in report
        assert control.refs[TARGET + "ref_14"] == 14 and control.samples() == {14: 1}
    print("Parsed scripts, checked events and allowed operations, exercised reference tracking and rejection paths.")
