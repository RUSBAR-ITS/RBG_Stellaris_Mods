"""Build the isolated single-player manual-design probe from an untouched 4K release."""
import argparse
from pathlib import Path

from sources import MOD_4K, WORK_4K
from defense import LIMIT, KINDS
from orders import block

OUT = WORK_4K / "manual_design_017" / "mod"
EXTERNAL = Path.home() / "Documents/Paradox Interactive/Stellaris/mod/RBG_SSM_4K.mod"
NS = "rbg_ssm_4k_md"
P = NS + "_"
# One shared pool with room for both 4K catalogs. Only object equality identifies a design.
SLOTS = range(1, LIMIT * len(KINDS) + 1)
PLAYER = "is_ai = no is_multiplayer = no"
ELIGIBLE = "has_ship_owner_type = country OR = { is_ship_size = military_station_small is_ship_size = ion_cannon }"


def ref(name):
    return "event_target:" + P + name


def value(name, number, op="set"):
    return f"{op}_variable = {{ which = {P}{name} value = {number} }}"


def test(name, number, op="="):
    return f"check_variable = {{ which = {P}{name} value {op} {number} }}"


def log(text):
    # Scripted effects require double escaping. Raw events use normal loc expressions.
    return 'log = "' + NS + ' ' + text.replace("[", r"\\[") + '"'


def branch(condition, *effects, follow=False):
    return block("else_if" if follow else "if", ["limit = { " + condition + " }", *effects])


def bind_slot(lines, index):
    # In 4.6.2 a quoted "ref_$I$" in a log can turn into "ref14$".
    # Bind the same literal index in both the script and its localization expressions.
    return [line.replace("$I$", str(index)) for line in lines]


def direct(scope, key):
    """Run before scanning the catalog. Preserve the exact target even when ineligible."""
    link = ref(key)
    owned = "any_owned_design = { has_ship_owner_type = country is_same_value = " + link + " }"
    probe = [
        block(scope, ["save_event_target_as = " + P + key]),
        branch(owned, log(scope + "=owned_design"),
               branch(f"{link} = {{ {ELIGIBLE} }}", log(scope + "=defense")),
               block("else", [log(scope + "=other_hull")])),
        block("else", [log(scope + "=not_owned")]),
    ]
    checks = [branch(f"{scope} = {{ is_scope_type = design }}", *probe)]
    if scope == "from":
        checks.extend(branch(f"from = {{ is_scope_type = {t} }}", log(f"from={t}"), follow=True)
                      for t in ("country", "ship", "fleet", "planet", "starbase"))
    checks.append(block("else", [log(scope + "=other_scope")]))
    return [branch("exists = " + scope, *checks), block("else", [log(scope + "=absent")])]


def prune():
    # Never dereference a removed design. Drop the whole bank when the player changes.
    slot = ref("ref_$I$")
    valid = f"exists = {slot} any_owned_design = {{ {ELIGIBLE} is_same_value = {slot} }}"
    return [branch(f"is_variable_set = {P}serial_$I$",
                   branch("NAND = { " + valid + " }",
                          log(f"expired slot=$I$ seq=[This.{P}serial_$I$]"),
                          value("removed", 1, "change"),
                          f"clear_variable = {P}serial_$I$",
                          f"clear_variable = {P}hull_$I$",
                          branch(f"is_variable_set = {P}sample_$I$", f"clear_variable = {P}sample_$I$"))),
            branch(f"exists = {slot} NOT = {{ is_variable_set = {P}serial_$I$ }}",
                   f"clear_global_event_target = {P}ref_$I$")]


def remember():
    # Called only on a design that was absent from the previous inventory.
    return [f"save_global_event_target_as = {P}ref_$I$",
            f"save_event_target_as = {P}new",
            block("prev", [value("serial", 1, "change"), value("serial_$I$", P + "serial"),
                           value("added", 1, "change"), value("index", "$I$")]),
            branch("is_ship_size = military_station_small", block("prev", [value("hull_$I$", 1)])),
            block("else", [block("prev", [value("hull_$I$", 2)])]),
            block("prev", [log(f"inventory slot=$I$ seq=[This.{P}serial_$I$] hull=[This.{P}hull_$I$]")])]


def inventory():
    known = block("OR", [f"AND = {{ exists = {ref(f'ref_{i}')} is_same_value = {ref(f'ref_{i}')} }}"
                         for i in SLOTS])
    insert = remember()
    allocate = [branch(f"NOT = {{ exists = {ref(f'ref_{i}')} }}",
                       *bind_slot(insert, i), follow=i > 1) for i in SLOTS]
    allocate.append(block("else", [block("prev", [value("overflow", 1)])]))
    return [block("every_owned_design", [f"limit = {{ {ELIGIBLE} }}",
            block("prev", [value("total", 1, "change")]),
            branch("NOT = { " + known + " }", *allocate)])]


def names():
    # Probe both the current object and the persisted reference. Compare with the owner.
    slot = ref("ref_$I$")
    return [block(slot, [log("name current=<[This.GetName]>")]),
            *(log(f"name {getter}=<[{slot}.{getter}]>") for getter in
              ("GetName", "GetNamePersistent", "GetDesignName", "GetDesignNamePersistent"))]


def inspect_slot():
    slot = ref("ref_$I$")
    match = f"exists = {slot} any_owned_design = {{ {ELIGIBLE} is_same_value = {slot} }}"
    # Run from country scope. Never trust the flag alone, since copying a design may copy it.
    trace = [branch(f"exists = {ref(key)} {slot}? = {{ is_same_value = {ref(key)} }}",
                    log(f"direct={key} slot=$I$ seq=[This.{P}serial_$I$]"))
             for key in ("from_design", "last")]
    return [branch(f"is_variable_set = {P}serial_$I$ {test('mode', 1)} exists = {slot}", *trace),
            branch(f"is_variable_set = {P}sample_$I$ {match}",
                   log(f"read slot=$I$ seq=[This.{P}serial_$I$] hull=[This.{P}hull_$I$] source=[This.{P}sample_$I$]"),
                   block(slot, [branch(f"has_design_flag = {P}marked", log("flag=present")),
                                block("else", [log("flag=absent")]),
                                branch("is_ship_size = military_station_small", log("current=military_station_small")),
                                block("else", [log("current=ion_cannon")])]),
                   branch("OR = { NOT = { " + test("mode", 1) + " } " + test("index", "$I$") + " }",
                          *names()))]


def decide():
    candidate = ref("new")
    valid = f"exists = {candidate} count_owned_design = {{ count = 1 limit = {{ {ELIGIBLE} is_same_value = {candidate} }} }}"
    choices = [
        (test("overflow", 1), "skip=inventory_full"),
        (test("initial", 1), "baseline"),
        (test("mode", 0), "reload"),
        (test("added", 0), "skip=no_new_reference"),
        (test("added", 1, ">"), "skip=multiple_new"),
        (test("removed", 1, ">"), "skip=multiple_removed"),
        ("NAND = { " + valid + " }", "skip=invalid_candidate"),
    ]
    for key in ("from_design", "last"):
        link = ref(key)
        choices.append((f"exists = {link} NOT = {{ {candidate}? = {{ is_same_value = {link} }} }}",
                        "skip=conflict_" + key))
    results = [branch(guard, log(reason), follow=n > 0) for n, (guard, reason) in enumerate(choices)]
    results.append(block("else", [
        branch(test("mode", 1), log("sample=event_delta")),
        block("else", [log("sample=console_delta")]),
        block(candidate, [branch(f"has_design_flag = {P}marked", log("prior_flag=present")),
                          block("else", [log("prior_flag=absent")]), f"set_design_flag = {P}marked"]),
        *(branch(test("index", i), value(f"sample_{i}", P + "mode"), follow=i > 1) for i in SLOTS),
    ]))
    return results


def sync():
    own = ref("owner")
    discard, read = prune(), inspect_slot()
    reset = [f"clear_variables = {P}", f"save_global_event_target_as = {P}owner",
             value("initial", 1), value("serial", 0)]
    return [
        branch(f"NAND = {{ exists = {own} is_same_value = {own} is_variable_set = {P}serial }}", *reset),
        branch(f"is_variable_set = {P}overflow " + test("overflow", 1), value("initial", 1), follow=True),
        block("else", [value("initial", 0)]), value("mode", "$MODE$"),
        *(value(name, 0) for name in ("total", "added", "removed", "overflow", "index")),
        *(part for i in SLOTS for part in bind_slot(discard, i)),
        P + "inventory = yes",
        log(f"delta total=[This.{P}total] added=[This.{P}added] removed=[This.{P}removed]"),
        P + "decide = yes",
        *(part for i in SLOTS for part in bind_slot(read, i)),
        log("end"),
    ]


def scripts():
    actions = (f"on_single_player_save_game_load = {{ events = {{ {NS}.1 }} }}\n"
               f"on_ship_designed = {{ events = {{ {NS}.2 }} }}\n")
    hidden = ["hide_window = yes", "is_triggered_only = yes"]
    events = ["namespace = " + NS, block("event", [f"id = {NS}.1", *hidden,
              block("immediate", [block("every_country", [f"limit = {{ {PLAYER} }}",
                                                           f"country_event = {{ id = {NS}.4 }}"])])])]
    for number, source, mode in ((2, "on_ship_designed", 1), (3, "console", 2), (4, "load", 0)):
        actions_here = [f'log = "{NS} begin {source} date=[GetDate] owner=<[This.GetName]>"']
        if number == 2:
            actions_here.extend(direct("from", "from_design"))
            actions_here.extend(direct("last_created_design", "last"))
        actions_here.append(f"{P}sync = {{ MODE = {mode} }}")
        events.append(block("country_event", [f"id = {NS}.{number}", *hidden,
                                               f"trigger = {{ {PLAYER} }}", block("immediate", actions_here)]))
    effects = [block(P + key, ["optimize_memory", *gen()]) for key, gen in (
        ("inventory", inventory), ("decide", decide), ("sync", sync))]
    return {f"common/on_actions/{NS}.txt": actions,
            f"events/{NS}.txt": "\n\n".join(events) + "\n",
            f"common/scripted_effects/{NS}.txt": "\n\n".join(effects) + "\n"}


def files(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def launcher(root, descriptor):
    return descriptor.strip() + b'\npath="' + root.as_posix().encode() + b'"'


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    choice = cli.add_mutually_exclusive_group()
    choice.add_argument("--connect", action="store_true")
    choice.add_argument("--restore", action="store_true")
    args = cli.parse_args()
    base = files(MOD_4K)
    original = base["descriptor.mod"]
    if original.count(b'version="0.1.5"') != 1 or b'supported_version="v4.6.*"' not in original:
        raise ValueError("Expected the working 4K 0.1.5 release")
    updated = original.replace(b'version="0.1.5"', b'version="0.1.7"')
    release = launcher(MOD_4K, original)
    trial = launcher(OUT, updated)
    if args.restore or args.connect:
        if EXTERNAL.read_bytes() not in (release, trial):
            raise ValueError("Unexpected external descriptor. Left unchanged.")
    if not args.restore:
        from check_manual_design import verify
        additions = scripts()
        verify(additions, base)
        payload = {**base, "descriptor.mod": updated, **{p: s.encode() for p, s in additions.items()}}
        if files(OUT).keys() - payload.keys():
            raise ValueError("Unexpected files in the test build. Left unchanged.")
        for name, data in payload.items():
            dest = OUT / name
            if not dest.resolve().is_relative_to(OUT.resolve()):
                raise ValueError(dest)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
        if files(OUT) != payload or files(MOD_4K) != base:
            raise ValueError("Build verification failed")
        print(f"Verified {len(payload)} files at {OUT}")
    if args.restore or args.connect:
        expected = release if args.restore else trial
        EXTERNAL.write_bytes(expected)
        if EXTERNAL.read_bytes() != expected:
            raise ValueError("External descriptor verification failed")
        print("Connected:", MOD_4K if args.restore else OUT)


if __name__ == "__main__":
    main()
