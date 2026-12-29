"""Dedicated literal selectors for equipment and slot readers. No GUI or game-data generation."""

from argparse import ArgumentParser
from datetime import datetime, timezone
from hashlib import sha256

from catalog import MOD, ROOT, SYNTAX, dump, parse_text, require
from dictionary import NS, link

# Only existing modifier pairs. A change to resource coverage requires review.
ACCOUNTS = {
    "module": ("alloys", "minor_artifacts", "sr_zro", "influence"),
    "building": ("alloys", "minor_artifacts", "rare_crystals", "sr_zro",
                 "sr_dark_matter", "volatile_motes", "exotic_gases"),
}
CELLS = {"m": 48, "b": 117}


def shared_template(name):
    """Open a scripted effect or trigger with Stellaris template sharing enabled."""
    return f"{NS}{name} = {{\n\toptimize_memory"


def address(name, column):
    yield shared_template(name)
    for i in range(1, max(CELLS.values()) + 1):
        head = "if" if i == 1 else "else_if"
        yield (f"\t{head} = {{ limit = {{ check_variable = {{ which = $AT$ value = {i} }} }} "
               f"{NS}$OP$ = {{ {column}N = {i} }} }}")
    yield "}"


def addresses():
    yield from address("address", "COL = $COL$ ")
    yield ""
    yield from address("index_address", "")


def accounts():
    for kind, resources in ACCOUNTS.items():
        for resource in resources:
            yield kind, resource


def reader(record, result, action):
    for column in ("modules", "buildings"):
        yield "\t" + link("order/" + column, NS + action, record, result).rstrip()


def quote(record, result):
    yield shared_template(f"equipment_{record}")
    yield f"\t{NS}start_equipment = {{ Z = {result} }}"
    for a, x in accounts():
        yield f"\tset_variable = {{ which = {NS}{result}_{a}_base_{x} value = 0 }}"
    yield from reader(record, result, "quote")
    yield f"\t{NS}finish_rows = {{ REC = {record} Z = {result} }}"
    for a, x in accounts():
        yield f"\t{NS}accounts = {{ Z = {result} A = {a} X = {x} }}"
    for kind in ACCOUNTS:
        yield f"\t{NS}duration = {{ Z = {result} KIND = {kind} }}"
    if result == "v":
        yield "\towner = {"
        yield f"\t\tclear_variables = {NS}v_"
        for column in ("modules", "buildings"):
            yield "\t\t" + link("order/" + column, NS + "preview_row").rstrip()
        for key in preview_fields():
            field = NS + "v_" + key
            yield f"\t\tset_variable = {{ which = {field} value = prev.{field} }}"
        yield "\t}"
        yield f"\tclear_variables = {NS}v_"
    yield "}\n"


def preview_fields():
    yield from ("ok", "reason", "installed_bonus")
    for a, x in accounts():
        for name in ("base", "net", "factor"):
            yield f"{a}_{name}_{x}"
    for kind in ACCOUNTS:
        for name in ("days", "work", "units"):
            yield f"{kind}_{name}"


def quotes():
    yield from quote("pass", "v")
    for n in range(1, 31):
        yield from quote(f"s{n}", f"q{n}")


def purchase():
    for n in range(1, 31):
        yield shared_template(f"same_equipment_s{n}")
        yield f"\tis_variable_set = {NS}q{n}_ok"
        yield f"\tcheck_variable = {{ which = {NS}q{n}_ok value = 1 }}"
        for kind in ACCOUNTS:
            yield f"\t{NS}same_row = {{ Z = q{n} KIND = {kind} }}"
        yield from reader(f"s{n}", f"q{n}", "purchase")
        yield "}\n"


def equipment_index():
    yield shared_template("draft_index")
    yield f"\t{NS}begin_index = yes"
    for i in range(1, 78):
        yield f"\t{NS}index_row = {{ I = {i} }}"
    yield f"\tif = {{ limit = {{ check_variable = {{ which = {NS}pass_total value > 300 }} }}"
    yield f"\t\tset_variable = {{ which = {NS}pass_error value = 3 }} }}"
    yield from reader("pass", "v", "validate_index")
    yield "}\n"
    for n in range(1, 31):
        yield shared_template(f"load_gear_s{n}")
        yield f"\t{NS}begin_load = {{ REC = s{n} }}"
        yield from reader(f"s{n}", f"q{n}", "load_pair")
        yield f"\tif = {{ limit = {{ NOT = {{ check_variable = {{ which = {NS}pass_total value = {NS}d_n }} }} }}"
        yield f"\t\tset_variable = {{ which = {NS}pass_error value = 3 }} }}"
        yield "}\n"


def design_selectors():
    indices = range(1, 31)
    yield shared_template("release_designs")
    for k in indices:
        yield f"\t{NS}forget_design = {{ K = {k} }}"
    for field in ("cat_1_", "cat_8_", "cat_total", "cat_shown"):
        yield f"\tclear_variables = {NS}{field}"
    yield "}\n"
    yield shared_template("start_matching")
    for r in indices:
        yield f"\t{NS}registry_state = {{ R = {r} }}"
        yield f"\tclear_variable = {NS}cat{r}_current"
    yield "}\n"
    for name, call, param in (("match_all", "match_registry", "R"), ("check_bound", "match_bound", "K")):
        yield shared_template(name)
        for n in indices:
            yield f"\t{NS}{call} = {{ {param} = {n} }}"
        yield "}\n"
    for name, field, op in (("bind_by_k", NS + "cat_total", "bind_revision"),
                            ("place_by_k", NS + "work_k", "place_revision"),
                            ("design_address", "$AT$", None)):
        yield shared_template(name)
        for i in indices:
            head = "if" if i == 1 else "else_if"
            check = f"check_variable = {{ which = {field} value = {i} }}"
            if name == "bind_by_k":
                check = "prev = { " + check + " }"
            if op:
                action = f"{NS}{op} = {{ K = {i} }}"
            else:
                action = f"set_variable = {{ which = {NS}cat_$COL$_{i} value = {NS}work_k }}"
            yield f"\t{head} = {{ limit = {{ {check} }} {action} }}"
        yield "}\n"


def render_bindings():
    files = {}
    for folder, key, rows in (("scripted_effects", "address", addresses()),
                              ("scripted_effects", "design_selectors", design_selectors()),
                              ("scripted_effects", "equipment_index", equipment_index()),
                              ("scripted_effects", "slots", quotes()),
                              ("scripted_triggers", "slots", purchase())):
        name = f"common/{folder}/{NS}{key}.txt"
        text = "# Generated by Instruments/RBG_SSM/ref_ui/editor_bindings.py.\n" + "\n".join(rows).strip() + "\n"
        parse_text(text, SYNTAX, name, role="template")
        files[name] = text.encode("utf-8")
    return files


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["trial", "check", "update"])
    args = parser.parse_args()
    work = ROOT / "TMP/RBG_SSM_4K_REF/editor_bindings" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
    files = render_bindings()
    changed = [k for k,v in files.items() if not (MOD / k).is_file() or (MOD / k).read_bytes() != v]
    if args.mode != "check":
        root = work / "trial" if args.mode == "trial" else MOD
        require(not any(p.is_file() for p in root.rglob("*probe*")), "Cannot update bindings inside the test bench")
        for name in (files if args.mode == "trial" else changed):
            path = root / name
            require(path.resolve().is_relative_to(root.resolve()), name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(files[name])
    dump(work / "report.json", dict(mode=args.mode, changed=changed,
                                    outputs={k:sha256(v).hexdigest() for k,v in files.items()}))
    print(work, len(files), "files,", len(changed), "differences")
    require(args.mode != "check" or not changed, str(changed))


if __name__ == "__main__":
    main()
