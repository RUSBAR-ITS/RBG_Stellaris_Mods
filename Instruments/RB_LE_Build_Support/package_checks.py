"""Validate authored package references and the specific 4.6.2 regression examples."""
import re
from inputs import load, rule
from prepare import CONFIG
from stellaris_parser.script.inline import Expansion, MemoryTemplates
from stellaris_parser.script.nodes import Assignment, Block
from stellaris_parser.script.parser import parse_text
from stellaris_parser.script.syntax import load_syntax


def verify(game, target):
    authored = rule("package")["authored"]
    sprites, references, calls, events = set(), set(), set(), set()
    for rel in authored:
        path = target / rel
        if path.suffix not in (".txt", ".gfx"):
            continue
        text = path.read_text("utf-8-sig")
        if path.suffix == ".gfx":
            sprites.update(re.findall(r'\bname\s*=\s*"(GFX_rb_le_\w+)"', text))
            for graphic in re.findall(r'\btexturefile\s*=\s*"([^"]+)"', text, re.I):
                if not (target / graphic).is_file() and not (game.assets / graphic).is_file():
                    raise ValueError(f"{rel}: missing graphic {graphic}")
        else:
            references.update(re.findall(r"\bGFX_rb_le_\w+", text))
            calls.update(re.findall(r"\brb_le\.\d+\b", text))
        for template in re.findall(r'\b(?:script|inline_script)\s*=\s*"?(rb_le/[\w/]+)', text):
            if not (target / "common/inline_scripts" / (template + ".txt")).is_file():
                raise ValueError(f"{rel}: missing template {template}")
    options = load(CONFIG / "inline_scripts.json")
    syntax = load_syntax(*(CONFIG / (n + ".json") for n in ("lexical", "constructs", "logical_operators")))
    folder = target / "common/inline_scripts"
    templates = MemoryTemplates({p.relative_to(folder).as_posix(): p.read_text("utf-8-sig")
                                 for p in folder.rglob("*.txt")}, options)
    for path in (target / "events").glob("*.txt"):
        text = path.read_text("utf-8-sig")
        if re.search(r"(?m)^inline_script\s*=", text):
            doc = parse_text(text, syntax, path.name, expansion=Expansion(templates, options))
            for entry in doc.items:
                if isinstance(entry, Assignment) and isinstance(entry.value, Block):
                    events.update(n.value.text for n in entry.value.items if isinstance(n, Assignment) and n.key.text == "id")
        else:
            events.update(re.findall(r"(?m)^\s*id\s*=\s*(rb_le\.\d+)\s*$", text))
    if references - sprites or calls - events:
        raise ValueError(f"Unresolved sprites {references - sprites} or events {calls - events}")
    if game.manifest["version"] == "v4.6.2":
        sites = (target / "common/scripted_triggers/rb_le_occupation_sources.txt").read_text("utf-8")
        for key in ("zone_exotic_gases_volcanic", "d_volcanic_fumarole"):
            if key not in sites:
                raise ValueError(f"Missing volcanic job provider {key}")
        occupations = (target / "common/scripted_triggers/rb_le_occupations.txt").read_text("utf-8")
        miner = re.search(r"(?ms)^rb_le_job_miner = \{(.*?)^\}", occupations)
        if not miner or "rb_le_can_build_zone_exotic_gases_volcanic = yes" not in miner[1]:
            raise ValueError("The volcanic zone is missing from the miner's available providers")
        for lang in ("english", "russian"):
            path = target / f"localisation/{lang}/rb_le_traits_l_{lang}.yml"
            cards = dict(re.findall(r'^ (\w+):0 "(.*)"$', path.read_text("utf-8-sig"), re.M))
            scientist = cards["rb_le_tip_leader_trait_scholarium_investigator"]
            planet, sector = scientist.split("$SECTOR_EFFECTS_TXT$")
            if planet.count(": +10%") != 3 or sector.count(": +5%") != 3:
                raise ValueError(f"{lang}: incorrect Scholarium research bonuses")
            for suffix, value in zip(("", "_2", "_3"), (75, 150, 300)):
                key = "rb_le_tip_leader_trait_legendary_military_knowledge" + suffix
                if f"$MOD_SHIP_STARTING_EXPERIENCE_ADD$: +{value}" not in cards[key]:
                    raise ValueError(f"{lang}: incorrect ship experience in {key}")
        look = "rb_le_vis_humanoid_05_female_01_t1_s1_h1_o8"
        for rel in ("gfx/portraits/portraits/rb_le_appearances.txt",
                    "common/scripted_effects/rb_le_portrait_lookup.txt", "common/scripted_effects/rb_le_portrait_choices.txt"):
            if look not in (target / rel).read_text("utf-8"):
                raise ValueError(f"{rel}: missing eighth elf outfit")
    return "Authored interface and event references, package resources and applicable patch examples passed"
