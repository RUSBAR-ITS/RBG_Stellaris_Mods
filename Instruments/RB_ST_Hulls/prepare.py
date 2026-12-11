"""Prepare ordered game objects for cloning, keeping their runtime script references."""

import csv
import json
import sys
from pathlib import Path

TOOL = Path(__file__).resolve().parent
REPO = TOOL.parents[1]
WORK = REPO / "TMP/RB_ST/hulls"
PROFILE = TOOL / "profile.json"
sys.path[:0] = [str(TOOL.parent / name) for name in ("Stellaris_Parser", "Document_Package")]

from stellaris_parser.script.nodes import Source
from stellaris_parser.script.ordered_json import project
from stellaris_parser.script.parser import parse_source
from stellaris_parser.script_settings import ScriptSettings
from stellaris_parser.localization.reader import read_entries
from stellaris_parser.localization.snapshot import Snapshot


def prepare():
    settings = ScriptSettings(PROFILE)
    game, pif = settings.sources.roots
    scripts = {}
    selected = settings.config["selected_objects"]
    for pattern in (*settings.config["sources"], *selected):
        root = pif if pattern.startswith("common/buildings/") else game
        paths = sorted(root.glob(pattern))
        if not paths:
            raise FileNotFoundError(root / pattern)
        for path in paths:
            if path.name == "000_documentation.txt":
                continue
            rel = path.relative_to(root).as_posix()
            source = Source(path.read_text("utf-8-sig"), rel)
            # Copy the calls themselves so the game resolves them in the design's scope.
            doc = parse_source(source, settings.syntax, specials=False)
            items = doc.items
            if rel in selected:
                names = set(selected[rel])
                items = [item for item in items if item.key.raw in names or item.key.raw.startswith("@")]
                if names - {item.key.raw for item in items}:
                    raise ValueError(f"Missing required definitions in {rel}")
            scripts[rel] = [project(item, rel) for item in items]
    with (game / "common/component_templates/weapon_components.csv").open(encoding="utf-8-sig") as file:
        rows = csv.DictReader((line for line in file if line.strip() and not line.startswith("#")), delimiter=";")
        weapons = {row["key"]: row for row in rows if row["key"]}
    roots = {
        "english": [game / "localisation/english"],
        "russian": [REPO / "Localisation_Base" / name for name in (
            "1-Prio_Russian_Localization_Fix_RE/replace",
            "1-Prio_Russian_Localization_Fix_RE/russian",
            "2-Prio_Vanilla/russian")] + [game / "localisation/russian"]
    }
    localization = {}
    snapshot = Snapshot({"inputs": []})
    for language, directories in roots.items():
        entries = {}
        for directory in directories:
            for path in sorted(directory.rglob("*.yml")):
                for key, value, _ in read_entries(path, "l_" + language, "utf-8", snapshot):
                    entries.setdefault(key, value)
        localization[language] = entries
    WORK.mkdir(parents=True, exist_ok=True)
    output = WORK / "sources.json"
    output.write_text(json.dumps(dict(scripts=scripts, weapons=weapons, localization=localization),
                                 ensure_ascii=False), encoding="utf-8")
    return output


if __name__ == "__main__":
    print(prepare())
