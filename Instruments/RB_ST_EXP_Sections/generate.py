"""Generate Soviet section variants for the original Stellaris ship sizes."""

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

TOOL = Path(__file__).resolve().parent
REPO = TOOL.parents[1]
WORK = REPO / "TMP/RB_ST_EXP/sections"
sys.path[:0] = [str(TOOL.parent / name) for name in
                ("Stellaris_Parser", "Document_Package", "RB_ST_Hulls")]

from build import PROFILE_DATA, SLOTS, assign, block, fields, render, replace_fields, scalar, source_objects
from stellaris_parser.localization.reader import read_entries
from stellaris_parser.localization.snapshot import Snapshot
from stellaris_parser.script.nodes import Source
from stellaris_parser.script.ordered_json import project
from stellaris_parser.script.parser import parse_source
from stellaris_parser.script_settings import ScriptSettings

PREFIX = "RB_ST_EXP_"
SECTION_DIR = "common/section_templates"


def read_scripts(path, root, syntax):
    rel = path.relative_to(root).as_posix()
    source = Source(path.read_text("utf-8-sig"), rel)
    return [project(item, rel) for item in parse_source(source, syntax, specials=False).items]


def collect_names(roots, language, keys):
    snapshot = Snapshot({"inputs": []})
    result = {}
    for root in roots:
        for path in sorted(root.rglob("*.yml")):
            for key, value, line in read_entries(path, "l_" + language, "utf-8", snapshot):
                if key in keys and key not in result:
                    result[key] = [value, str(path), line]
    if keys - result.keys():
        raise ValueError(f"Missing {language} names: {keys - result.keys()}")
    return result


def prepare(settings):
    game, rb = settings.sources.roots
    stock = {}
    hulls = {}
    for rel in PROFILE_DATA["sources"]:
        if rel.startswith(SECTION_DIR + "/"):
            stock[rel] = read_scripts(game / rel, game, settings.syntax)
        elif rel.startswith("common/ship_sizes/"):
            for _, key, _, body, *_ in read_scripts(game / rel, game, settings.syntax):
                if key in SLOTS:
                    slots, = fields(body, "section_slots")
                    hulls[key] = [item[1].strip('"') for item in slots[1]]
    soviet = {p.relative_to(rb).as_posix(): read_scripts(p, rb, settings.syntax)
              for p in sorted((rb / SECTION_DIR).glob("rb_st_*.txt"))}
    keys = {scalar(body, "key").removeprefix("RB_ST_")
            for _, _, body in source_objects(soviet, "section_templates")}
    base = REPO / "Localisation_Base"
    fix = base / "1-Prio_Russian_Localization_Fix_RE"
    names = {
        "english": collect_names([game / "localisation/english"], "english", keys),
        "russian": collect_names([fix / "replace", fix / "russian", base / "2-Prio_Vanilla/russian"],
                                 "russian", keys),
    }
    WORK.mkdir(parents=True, exist_ok=True)
    path = WORK / "sources.json"
    path.write_text(json.dumps(dict(stock=stock, soviet=soviet, hulls=hulls, names=names),
                               ensure_ascii=False), encoding="utf-8")
    return path


def verify_source(hull, key, section, vanilla, hull_slots):
    positions = [slot.strip('"') for slot in fields(section, "fits_on_slot")]
    if hull not in [s.strip('"') for s in fields(vanilla, "ship_size")]:
        raise ValueError(f"Unexpected ship size for {key}")
    expected = [s.strip('"') for s in fields(vanilla, "fits_on_slot") if s.strip('"') in hull_slots]
    if not positions or positions != expected:
        raise ValueError(f"Unexpected positions for {key}: {positions} vs {expected}")
    for position in positions:
        for size in ("small", "medium", "large", "aux"):
            count = int(scalar(section, size + "_utility_slots") or 0)
            if count != SLOTS[hull][position].get(size, 0):
                raise ValueError(f"Review {size} slots on {key}")
    for field in ("component_slot", "entity", "icon", "icon_frame", "ai_tags",
                  "should_draw_components", "resources", "prerequisites"):
        if fields(section, field) != fields(vanilla, field):
            raise ValueError(f"Review {field} on {key}")


def generate(data, config):
    stock = {scalar(body, "key"): body
             for _, _, body in source_objects(data["stock"], "section_templates")
             if any(size.strip('"') in SLOTS for size in fields(body, "ship_size"))}
    layout = defaultdict(list)
    keys = set()
    upper_total = 0
    auxiliary_sections = 0
    for _, kind, body in source_objects(data["soviet"], "section_templates"):
        hull = scalar(body, "ship_size").removeprefix("rb_st_")
        key = scalar(body, "key").removeprefix("RB_ST_")
        if kind != "ship_section_template" or key in keys:
            raise ValueError(f"Unexpected or duplicate section {key}")
        verify_source(hull, key, body, stock[key], data["hulls"][hull])
        keys.add(key)
        replace_fields(body, "key", f'"{PREFIX}{key}"')
        replace_fields(body, "ship_size", hull)
        aux = int(scalar(body, "aux_utility_slots") or 0)
        if aux:
            auxiliary_sections += 1
            replace_fields(body, "aux_utility_slots", str(aux + config["auxiliary_bonus"]))
        upper = len(fields(body, "component_slot"))
        lower = sum(int(scalar(body, size + "_utility_slots") or 0)
                    for size in ("small", "medium", "large", "aux"))
        if max(upper, lower) > config["grid_capacity"]:
            raise ValueError(f"Section {key} exceeds the grid capacity")
        upper_total += upper
        gate = config["technology"]
        prior = fields(body, "prerequisites")
        if prior:
            existing, = prior
            gate = assign("AND", block(gate, *existing[1]))
        replace_fields(body, "prerequisites", block(gate))
        replace_fields(body, "ai_weight", block(assign("weight", "0")))
        layout[hull].append(render(assign(kind, body)))
    if set(stock) != keys or {h: len(items) for h, items in layout.items()} != config["inventory"]:
        raise ValueError("Section inventory changed. Review the source hulls and profile.")
    if (upper_total != config["expected_upper_slots"] or
            auxiliary_sections != config["expected_auxiliary_sections"]):
        raise ValueError("Slot totals changed. Review the source sections and profile.")
    output = {f"{SECTION_DIR}/rb_st_exp_{hull}.txt": "\n\n".join(items) + "\n"
              for hull, items in layout.items()}
    names = json.loads((TOOL / "localization.json").read_text("utf-8"))
    forms = {k: form for form, group in names["forms"].items() for k in group}
    if set(forms) != keys or sum(map(len, names["forms"].values())) != len(keys):
        raise ValueError("Each section requires exactly one Russian adjective form")
    for lang, labels in data["names"].items():
        lines = [f"\ufeffl_{lang}:"]
        for key in sorted(keys):
            if not labels[key][0]:
                raise ValueError(f"Empty {lang} label for {key}")
            adjective = names[lang][forms[key] if lang == "russian" else "all"]
            reference = "$" + key + "$"
            lines.append(f' {PREFIX}{key}: "§R{adjective} {reference}§!"')
        output[f"localisation/{lang}/rb_st_exp_sections_l_{lang}.yml"] = "\n".join(lines) + "\n"
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true", help="Write to RB_ST_EXP/mod after validation")
    args = parser.parse_args()
    settings = ScriptSettings(TOOL / "profile.json")
    source = prepare(settings)
    output = generate(json.loads(source.read_text("utf-8")), settings.config)
    destination = REPO / "RB_ST_EXP/mod" if args.publish else WORK / "mod"
    for filename, content in output.items():
        path = destination / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
    print(f"Wrote {len(output)} files to {destination}")


if __name__ == "__main__":
    main()
