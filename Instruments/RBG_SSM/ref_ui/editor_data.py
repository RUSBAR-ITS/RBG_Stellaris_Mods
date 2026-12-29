"""Build and verify the independent REF station and equipment dictionaries."""

from argparse import ArgumentParser
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import re

from catalog import (ROOT, MOD, PROFILE, OPTIONS, SYNTAX, one, parse_text, Expansion, MemoryTemplates, Snapshot,
                     dump, fields, parsed, read_entries, require)
from dictionary import BASE, NS, RULES, analyze, index_inputs, link, render_data
from editor_bindings import ACCOUNTS


def verify_language(model, work):
    lang = ROOT / "Localisation_Base"
    fix = lang / "1-Prio_Russian_Localization_Fix_RE"
    sources = [fix / "replace", fix, lang / "2-Prio_Vanilla"]
    entries = {}
    snapshot = Snapshot({"inputs": []})
    for folder in sources:
        for path in sorted(folder.rglob("*.yml")):
            if folder == fix and path.is_relative_to(sources[0]):
                continue
            for key, value, _ in read_entries(path, "l_russian", "utf-8", snapshot):
                entries.setdefault(key, (value, path.relative_to(ROOT).as_posix()))
    labels = json.loads((work / "inputs/russian.json").read_text("utf-8"))
    game = Path(model["game"])
    translations = {}
    for lang in PROFILE["languages"]:
        entries_game = {}
        for path in sorted((game / "localisation" / lang).rglob("*.yml")):
            for key, value, _ in read_entries(path, "l_" + lang, "utf-8", snapshot):
                entries_game[key] = value
        translations[lang] = dump(work / "inputs" / f"nested_{lang}.json", entries_game)
        if lang == "russian":
            labels.update(entries_game)
    used, missing = {}, set()
    def resolve(k, stack=()):
        require(k in labels and k not in stack, f"Unresolved name {stack} -> {k}")
        if k in entries:
            used[k] = entries[k]
        else:
            missing.add(k)
        return re.sub(r"\$([\w.]+)(?:\|[^$]*)?\$", lambda m: resolve(m[1], stack+(k,)), labels[k])
    def sortkey(k):
        raw = re.sub("§.", "", resolve(k))
        return " ".join(raw.casefold().split()).replace("ё", "е~")
    records = model["records"]
    for v in records.values():
        for entry in v["variants"]:
            resolve(entry["loc"])
    def english(k, stack=()):
        require(k in translations["english"] and k not in stack, f"Unresolved English name {stack} -> {k}")
        return re.sub(r"\$([\w.]+)(?:\|[^$]*)?\$", lambda m: english(m[1], stack+(k,)), translations["english"][k])
    for k in list(PROFILE["order"]) + [x["loc"] for v in records.values() for x in v["variants"]]:
        english(k)
    require(sorted(PROFILE["order"], key=lambda k: (sortkey(k), k)) == list(PROFILE["order"]),
            "Review category order")
    for group, cols in PROFILE["order"].items():
        for col in cols:
            actual = sorted(col, key=lambda c: (sortkey(records[c]["variants"][0]["loc"]), c))
            require(actual == col, f"Review order for {group}: {actual}")
    dump(work / "labels.json", dict(sources=used, missing_local_reference=sorted(missing),
                                    differences={k: (labels[k], v[0]) for k, v in used.items()
                                                              if labels[k] != v[0]}))


def expanded(files, name, reader):
    memory = MemoryTemplates({k.removeprefix("common/inline_scripts/"): v.decode("utf-8")
                              for k, v in files.items() if k.startswith(BASE)}, OPTIONS)
    rows = parsed(link(name, NS + reader), "REF", Expansion(memory, OPTIONS))
    require(all(r[1] == NS + reader for r in rows), f"Unresolved reader: {reader}")
    return [fields(r) for r in rows]


def arguments(files, path):
    """Read full cards before the in-game reader selects its own arguments."""
    name = BASE + path + ".txt"
    nodes = parse_text(files[name].decode(), SYNTAX, name, role="template").items
    return [fields(one(parsed("entry = " + node.raw, name))) for node in nodes]


def equipment_order(files, column):
    rows = []
    for link_args in arguments(files, "order/" + column):
        path = link_args.pop("script").removeprefix("rbg_ssm_4k_ref/")
        require(path.startswith("equipment/c") and link_args == dict(read="$READ$", rec="$REC$", z="$Z$"), path)
        row = one(arguments(files, path))
        require(row.pop("script") == NS + "readers/$READ$" and path == "equipment/c" + row["code"], path)
        rows.append(row)
    return rows


def verify_data(model, files):
    seen = {}
    for n, (name, count) in enumerate((("modules", 40), ("buildings", 73))):
        order = equipment_order(files, name)
        codes = [int(v["code"]) for v in order]
        require(len(codes) == count and codes == [c for pair in PROFILE["order"].values() for c in pair[n]], name)
        for row in order:
            c = int(row["code"])
            item = model["records"][c]
            require(c not in seen and row["key"] == item["key"], str(c))
            seen[c] = row
            require(row["kind"] == name[:-1] and row["category"] == item["category"], f"C={c}")
            for j, (res, cost, condition) in enumerate(item["costs"], 1):
                require(res in ACCOUNTS[row["account"]], f"Review {row['category']} cost {res} at C={c}")
                require(row[f"resource{j}"] == res and int(row[f"amount{j}"]) == cost, f"C={c}")
                require((row[f"cost_rule{j}"] == NS + "crystal_cost") == bool(condition), str(c))
    require(len(seen) == 113, "Missing or duplicate equipment")
    tech = expanded(files, "order/technologies", "cache")
    for item in tech:
        t = int(item["t"])
        codes = sorted(c for c, row in seen.items() if any(k.startswith("tech") and int(x) == t
                                                         for k, x in row.items()))
        require(model["technologies"][item["key"]] == dict(t=t, codes=codes), f"T={t}")
    require(len(tech) == 60 and len({r["t"] for r in tech}) == 60, "Technology index")
    for row in model["levels"]:
        level = one(arguments(files, "levels/" + row["hull"]))
        require(level.pop("script") == NS + "readers/$READ$" and
                level == {k: str(v) for k,v in row.items()}, row["hull"])
    for row in model["defense"]:
        require(expanded(files, "defense/" + row["hull"], "read") == [{k: str(v) for k,v in row.items()}], "defense")
    require(seen[4]["tech1"] == seen[40]["tech1"] == "29" and seen[4]["prior"] == "1", "Academy")
    require(seen[97]["category"] == "starbase_modules" and seen[97]["kind"] == "building", "Aura")
    require(seen[64]["cost_rule2"] == NS + "crystal_cost", "Conditional crystals")
    require(all(seen[24]["family_"+f] == "1" for f in "srd"), "Defense grid")
    require([c for c in sorted(seen) if seen[c]["finish"] == "1"] == RULES["finish"], "Finish")
    require([c for c in sorted(seen) if seen[c]["variants"] == "2"] == list(range(70,75)), "Variants")


def build(game, work):
    inputs = index_inputs(game, work / "inputs")
    model = analyze(game, inputs)
    model["game"] = game.as_posix()
    verify_language(model, work)
    dump(work / "catalog.json", model)
    files = render_data(model)
    verify_data(model, files)
    return model, files


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["trial", "update", "check"])
    parser.add_argument("--game", type=Path, default=Path(PROFILE["game"]))
    args = parser.parse_args()
    if args.mode == "update":
        require(not any(p.is_file() for p in MOD.rglob("*probe*")), "Cannot update dictionaries inside the test bench")
    work = ROOT / "TMP/RBG_SSM_4K_REF/editor" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
    work.mkdir(parents=True)
    model, files = build(args.game, work)
    if args.mode != "trial":
        extras = [p.relative_to(MOD).as_posix() for p in (MOD / BASE).rglob("*.txt")
                  if p.relative_to(MOD).as_posix() not in files]
        require(not extras, f"Unexpected dictionary files: {extras}")
    changed = []
    for name, data in files.items():
        target = MOD / name
        if not target.is_file() or target.read_bytes() != data:
            changed.append(name)
    if args.mode != "check":
        root = work / "trial" if args.mode == "trial" else MOD
        for name in (files if args.mode == "trial" else changed):
            target = root / name
            require(target.resolve().is_relative_to(root.resolve()), name)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(files[name])
    report = dict(mode=args.mode, snapshot=PROFILE["snapshot"], columns=model["counts"],
                  sources="inputs/sources.json", inventory="inputs/inventory.json", labels="labels.json",
                  records=len(model["records"]), technologies=len(model["technologies"]),
                  links=sum(len(t["codes"]) for t in model["technologies"].values()),
                  variants=sum(len(c["variants"]) for c in model["records"].values()),
                  levels=len(model["levels"]), defense=len(model["defense"]),
                  excluded=["arkship", "waystation"], changed=changed,
                  outputs={k: sha256(v).hexdigest() for k,v in files.items()})
    dump(work / "report.json", report)
    print(work, len(files), "files,", len(changed), "differences")
    require(args.mode != "check" or not changed, f"Different: {changed[:5]}")


if __name__ == "__main__":
    main()
