"""Build the FEL technology override while retaining vanilla formatting and inline calls."""

import json
import sys
from pathlib import Path
from types import SimpleNamespace

TOOL = Path(__file__).resolve().parent
REPO = TOOL.parents[1]
MOD = REPO / "FEL/mod"
WORK = REPO / "TMP/FEL"
PROFILE = json.loads((TOOL / "profile.json").read_text("utf-8"))
GAME = Path(PROFILE["game"])
TECH_FILE = PROFILE["technology_file"]
PERK = "fel_ap_heirs_of_the_ancients"
PERK_FILE = "common/ascension_perks/fel_ascension_perks.txt"

sys.path[:0] = [str(TOOL.parent / name) for name in ("Stellaris_Parser", "Document_Package")]
from stellaris_parser.script.nodes import Source
from stellaris_parser.script.ordered_json import project
from stellaris_parser.script.parser import parse_source

# Keep inline_script calls in game scope. Raw parsing only needs these two syntax tables.
CONFIG = TOOL.parent / "Stellaris_Parser/stellaris_parser/config"
SYNTAX = SimpleNamespace(**{
    name: json.loads((CONFIG / f"{name}.json").read_text("utf-8-sig"))
    for name in ("lexical", "constructs")
})


def parse(text, source):
    doc = parse_source(Source(text, source), SYNTAX, specials=False)
    return [project(node, source) for node in doc.items]


def prepare():
    text = (GAME / TECH_FILE).read_bytes().decode("utf-8")
    WORK.mkdir(parents=True, exist_ok=True)
    data = {"items": parse(text, TECH_FILE), "lines": text.splitlines(keepends=True)}
    path = WORK / "technology.json"
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return json.loads(path.read_text("utf-8"))


def fields(node, key):
    return [child for child in node[3][1] if child[1] == key]


def one(node, key):
    matches = fields(node, key)
    if len(matches) != 1:
        raise ValueError(f"{node[1]} at line {node[5]}: expected one {key}, got {len(matches)}")
    return matches[0]


def build():
    data = prepare()
    lines = data["lines"]
    techs = [node for node in data["items"] if node[1].startswith("tech_fe_")]
    first = {node[1] for node in techs if node[1].endswith("_1")}
    expected = first | {key[:-1] + "2" for key in first}
    if len(first) != 16 or len(techs) != 32 or {node[1] for node in techs} != expected:
        raise ValueError("Review changed Fallen Empire technology pairs before rebuilding")

    enabled = f"has_ascension_perk = {PERK}"
    disabled = "NOT = { " + enabled + " }"
    cosmo = "has_ascension_perk = ap_cosmogenesis"

    # Only insert lines at parser-provided coordinates. Keep all other bytes intact.
    def after(node, *extra):
        lines[node[5] - 1] += "".join("\t\t\t" + line + "\n" for line in extra)

    def add_path(node, condition):
        index = node[5] - 1
        lines[index] = (
            "\t\tmodifier = {\n"
            "\t\t\tfactor = @fel_building_draw\n"
            f"\t\t\t{enabled}\n"
            f"\t\t\tNOT = {{ {condition} }}\n"
            "\t\t}\n"
        ) + lines[index]

    for tech in techs:
        mods = fields(one(tech, "weight_modifier"), "modifier")

        def choose(factor, key):
            matches = [m for m in mods if one(m, "factor")[3] == factor and fields(m, key)]
            if len(matches) != 1:
                raise ValueError(f"{tech[1]}: unexpected vanilla modifiers for {factor}, {key}")
            return matches[0]

        gate = choose("0", "NOT")
        if one(one(gate, "NOT"), "has_ascension_perk")[3] != "ap_cosmogenesis":
            raise ValueError(f"{tech[1]}: unexpected Cosmogenesis requirement")
        after(one(gate, "factor"), disabled)
        if tech[1].endswith("_2"):
            add_path(gate, cosmo)
            continue

        # The original cap is still enforced for empires without the new perk.
        cap = one(gate, "calc_true_if")
        if {item[3] for item in fields(cap, "has_technology")} != first:
            raise ValueError(f"{tech[1]}: unexpected cap list")

        access = one(choose("0", "NOR"), "NOR")
        after(access, "\t" + enabled)
        level = one(access, "has_crisis_level")[3]
        crisis = f"has_crisis_level = {level}"
        draw = choose("@EnigmaticEngineeringDraw", "NOT")
        if one(one(draw, "NOT"), "has_crisis_level")[3] != level:
            raise ValueError(f"{tech[1]}: inconsistent crisis thresholds")

        # Below the threshold, FEL replaces both EE factors. Above it, keep the vanilla bonus.
        add_path(draw, crisis)
        after(one(draw, "factor"), disabled)
        bonus = choose("1.5", "has_ascension_perk")
        after(one(bonus, "factor"), "OR = {", "\t" + disabled, "\t" + crisis, "}")

    constant, = [n for n in data["items"] if n[1] == "@EnigmaticEngineeringDraw"]
    lines[constant[5] - 1] += "@fel_building_draw = 0.50\n"
    result = "".join(lines)
    parse(result, TECH_FILE)
    target = MOD / TECH_FILE
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(result.encode("utf-8"))
    print(f"Built {target} ({len(techs)} building technologies)")


if __name__ == "__main__":
    build()
