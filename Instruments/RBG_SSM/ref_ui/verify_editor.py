"""Expand the actual REF equipment readers and validate the editor's script contracts."""

from collections import defaultdict
import re

from catalog import MOD, OPTIONS, PROFILE, Expansion, MemoryTemplates, children, fields, parsed, require
from dictionary import BASE, NS, RULES, walk
from editor_data import equipment_order
from editor_bindings import ACCOUNTS, CELLS, render_bindings


def load():
    for path, data in render_bindings().items():
        require((MOD / path).read_bytes() == data, path)
    scripts = {}
    for path in MOD.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(MOD).as_posix()
        require("probe" not in rel, rel)
        if path.suffix == ".dds":
            require(path.read_bytes().startswith(b"DDS "), rel)
            continue
        require("probe12" not in path.read_text("utf-8-sig"), rel)
        if rel.startswith(BASE):
            scripts[rel.removeprefix("common/inline_scripts/")] = path.read_text("utf-8-sig")
    require(len(scripts) == 189, "Unexpected dictionary files")
    root = MOD / "common/inline_scripts"
    for path in (root / (NS + "readers")).glob("*.txt"):
        scripts[path.relative_to(root).as_posix()] = path.read_text("utf-8-sig")
    templates = MemoryTemplates(scripts, OPTIONS)
    definitions = {}
    for folder in ("scripted_effects", "scripted_triggers", "script_values"):
        entries = {}
        for path in sorted((MOD / "common" / folder).glob("*.txt")):
            require(path.name.startswith(NS), str(path))
            for row in parsed(path.read_text("utf-8-sig"), path.name, Expansion(templates, OPTIONS)):
                key = row[1]
                require(key.startswith(NS) and key not in entries, key)
                if folder in ("scripted_effects", "scripted_triggers"):
                    body = row[3][1]
                    require(body[:1] == ["optimize_memory"] and body.count("optimize_memory") == 1,
                            f"{key} must start with exactly one optimize_memory directive")
                entries[key] = row
        definitions[folder] = entries
    return definitions["scripted_effects"], definitions["scripted_triggers"], definitions["script_values"]


def cards(block, action):
    return [fields(node) for node in walk(children(block)) if node[1] == NS + action]


def check_dictionary(effects, triggers):
    # A scripted effect rejects unused arguments even when the simulation ignores them.
    levels = cards(effects[NS + "defense_levels"], "defense_level")
    hulls = [h for family in RULES["levels"].values() for h in family]
    require(levels == [dict(hull=h, capacity=str(n)) for h,n in zip(hulls, RULES["capacity"], strict=True)],
            "Each defense level must pass only HULL and CAPACITY")
    catalog = effects[NS + "catalog"]
    files = {p.relative_to(MOD).as_posix(): p.read_bytes() for p in (MOD / BASE).rglob("*.txt")}
    rows = [item for col in ("modules", "buildings") for item in equipment_order(files, col)]
    order = [str(c) for col in (0, 1) for pair in PROFILE["order"].values() for c in pair[col]]
    require([x["code"] for x in rows] == order and len(set(order)) == 113, "Catalog order")
    tech = {int(x["t"]): x["key"] for x in cards(effects[NS + "begin_technologies"], "cache")}
    require(len(tech) == 60, "Incomplete technology cache")
    links = 0
    conflicts = defaultdict(set)
    for c1, c2 in RULES["incompatible"]:
        conflicts[c1].add(c2)
        conflicts[c2].add(c1)
    reference = {int(item["code"]): item for item in rows}
    for c, item in reference.items():
        for k in ("allowed", "gear", "open", "local", "capacity_rule", "cost_rule1", "cost_rule2", "cost_rule3"):
            require(item[k] in triggers, f"C={c} {k}")
        active = cards(triggers[item["open"]], "technology")
        ids = {int(x["t"]) for x in active}
        require(ids == {int(v) for k,v in item.items() if k.startswith("tech")}, f"Technology C={c}")
        require(all(tech[int(x["t"])] == x["key"] for x in active), f"Technology key C={c}")
        links += len(ids)
        gear = triggers[item["gear"]]
        require({int(x["other"]) for x in cards(gear, "excludes")} == conflicts[c], f"Conflicts C={c}")
        expected = {int(item[k]) for k in ("prior", "prior2")} - {0}
        if c == 28:
            expected.add(13)
        tests = cards(gear, "before")
        require({int(x["first"]) for x in tests} == expected, f"Predecessors C={c}")
        for t in tests:
            require(t["module"] == reference[int(t["first"])]["key"] and int(t["last"]) == c, f"Predecessor key C={c}")
        for j in range(1,4):
            require(item[f"resource{j}"] in ACCOUNTS[item["account"]], f"Missing cost accumulator C={c}")
        if expected or conflicts[c]:
            require(cards(triggers[item["allowed"]], "gear_" + str(c)), f"Missing gear gate C={c}")
    require(links == 81, "Technology references")
    require([x["code"] for x in cards(catalog, "lure")] == [str(c) for c in range(70,75)], "Species")
    for col, limit in CELLS.items():
        for family in "srd":
            visible = [x for x in rows if x["col"] == col and x["family_" + family] == "1"]
            height = len(visible)*2 + len({x["g"] for x in visible})
            require(height <= limit, f"{col} {family}: {height} > {limit}")
    return rows


def parameters(definition):
    """Collect actual placeholders, including parameters embedded in names and script values."""
    return {key.lower() for node in walk(children(definition)) for field in (node[1], node[3])
            if isinstance(field, str) for key in re.findall(r"\$(\w+)\$", field)}


def check_slots(rows, effects, triggers):
    def check(caller, action, source=rows, **context):
        definition = (triggers if action == "purchase" else effects)[NS + action]
        keys = parameters(definition)
        expected = [{k: context[k] if k in context else row[k] for k in keys} for row in source]
        require(cards(caller, action) == expected, f"{caller[1]} -> {action}: fields, values or order")

    check(effects[NS + "catalog"], "fill")
    check(effects[NS + "catalog"], "lure", [r for r in sorted(rows, key=lambda r: int(r["code"]))
                                              if int(r["variants"]) == 2])
    check(effects[NS + "choose"], "choose_card")
    check(effects[NS + "preview_fields"], "present")
    check(effects[NS + "draft_index"], "validate_index")
    for row in rows:
        for field in ("gear", "allowed"):
            require(parameters(triggers[row[field]]) == {"rec"}, row[field])
    for n in range(31):
        rec, z = (f"s{n}", f"q{n}") if n else ("pass", "v")
        quote = effects[NS + "equipment_" + rec]
        check(quote, "quote", rec=rec, z=z)
        if n:
            check(effects[NS + "load_gear_" + rec], "load_pair", rec=rec)
            check(triggers[NS + "same_equipment_" + rec], "purchase", rec=rec, z=z)
        else:
            check(quote, "preview_row")
    for name in ("address", "index_address"):
        dispatcher = effects[NS + name]
        calls = cards(dispatcher, "$OP$")
        require([int(call["n"]) for call in calls] == list(range(1, max(CELLS.values()) + 1)), name)
        for caller in effects.values():
            for args in cards(caller, name):
                require(set(args) == parameters(dispatcher), caller[1])
                target = effects[NS + args["op"]]
                keys = parameters(target)
                require(all(set(call) == keys for call in calls), f"{name} -> {target[1]}")

    forbidden = {"log", "save_event_target_as", "save_global_event_target_as", "clear_global_event_target"}
    for key, trigger in triggers.items():
        for node in walk(children(trigger)):
            name = node[1]
            require(name not in forbidden and (not name.endswith(("_variable", "_variables"))
                    or name == "check_variable"), f"Write under {key}: {name}")
            if name.startswith(NS) and "$" not in name:
                require(name in triggers, f"Missing trigger {name}")


def depth(effects, triggers, values):
    edges = defaultdict(set)
    for key, effect in effects.items():
        for node in walk(children(effect)):
            name = node[1]
            if name in effects:
                edges[key].add(name)
                if name in (NS + "address", NS + "index_address"):
                    edges[name].add(NS + fields(node)["op"])
            elif name == NS + "$OP$":
                require(key in (NS + "address", NS + "index_address"), key)
            elif name == NS + "reserve_$N$":
                require(key == NS+"finish" and node[3] == "1", "Invalid reservation refund")
            elif name.startswith(NS):
                for kind in ACCOUNTS:
                    require(name.replace("$KIND$", kind) in triggers, f"Unknown call {key} -> {name}")
    def visit(name, stack):
        require(name in effects and name not in stack, f"Invalid call: {stack} -> {name}")
        return 1 + max((visit(k, stack + [name]) for k in edges[name]), default=0)
    maximum = max(visit(k, []) for k in effects)
    require(maximum <= 4, f"Effect depth {maximum}")
    for folder in (effects, triggers, values):
        for body in folder.values():
            for entry in walk(children(body)):
                if isinstance(entry[3], str):
                    for target in re.findall("value:(" + NS + r"\w+)", entry[3]):
                        require(target in values, f"Missing value {target}")
    return maximum


def verify():
    effects, triggers, values = load()
    rows = check_dictionary(effects, triggers)
    check_slots(rows, effects, triggers)
    maximum = depth(effects, triggers, values)
    print(f"{len(rows)} cards, preview + 30 quotes, 30 purchase checks, effect depth {maximum}")
    return effects, triggers, values


if __name__ == "__main__":
    verify()
