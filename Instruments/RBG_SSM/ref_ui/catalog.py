"""Read and validate the versioned REF display dictionary using Stellaris_Parser."""

import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PARSER = ROOT / "Instruments/Stellaris_Parser"
CFG = PARSER / "stellaris_parser/config"
sys.path[:0] = [str(PARSER), str(PARSER.parent / "Document_Package")]
from stellaris_parser.script.inline import Expansion, MemoryTemplates
from stellaris_parser.script.parser import parse_text
from stellaris_parser.script.ordered_json import project
from stellaris_parser.script.syntax import load_syntax
from stellaris_parser.localization.reader import read_entries
from stellaris_parser.localization.snapshot import Snapshot

PROFILE = json.loads((HERE / "profile.json").read_text("utf-8"))
SYNTAX = load_syntax(*(CFG / (s + ".json") for s in ("lexical", "constructs", "logical_operators")))
OPTIONS = json.loads((CFG / "inline_scripts.json").read_text("utf-8"))
PREFIX = "rbg_ssm_4k_ref_probe12_"
MOD = ROOT / "RBG_SSM_4K_REF/mod"
BENCH = ROOT / "docs/RBG_SSM_4K_REF/archive/0.0.21/mod"


def require(test, message):
    if not test:
        raise ValueError(message)


def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return json.loads(path.read_text("utf-8"))


def children(node, name=None):
    return [r for r in node[3][1] if isinstance(r, list) and (name is None or r[1] == name)]


def fields(node):
    return {r[1].lower(): r[3].strip('"') for r in children(node)
            if r[0] == "=" and isinstance(r[3], str)}


def one(rows):
    item, = rows
    return item


def condition(node):
    """Compare script content independently of source path and line number."""
    return node[:3] + [[condition(child) for child in children(node)] if isinstance(node[3], list) else node[3]]


def parsed(raw, name, expansion=None):
    doc = parse_text(raw, SYNTAX, name, role="source" if expansion else "template", expansion=expansion)
    return [project(obj, name) for obj in doc.items]


class Templates(MemoryTemplates):
    def __init__(self, read):
        super().__init__({}, OPTIONS)
        self.source = read

    def read(self, name):
        _, path, _ = self.identity(name)
        if path not in self.templates:
            self.templates[path] = self.source(PROFILE["inline"] + "/" + path)
        return super().read(name)


def snapshot(game, work):
    hashes = {}

    def read(name):
        raw = (game / name).read_bytes()
        hashes[name] = hashlib.sha256(raw).hexdigest()
        return raw.decode("utf-8-sig")

    templates = Templates(read)
    sprites = PROFILE["sprites"]
    data = dump(work / "icons.json", parsed(read(sprites), sprites))
    textures = {fields(e).get("name"): fields(e).get("texturefile")
                for e in children(one([r for r in data if r[1] == "spriteTypes"]))}
    definitions = {}
    for pattern in PROFILE["sources"]:
        for path in sorted(game.glob(pattern)):
            name = path.relative_to(game).as_posix()
            records = dump(work / (name + ".json"), parsed(read(name), name, Expansion(templates, OPTIONS)))
            for row in records:
                key = row[1]
                require(key not in definitions and key in PROFILE["codes"], f"Review {name}:{row[5]}: {key}")
                obj = fields(row)
                pot = one(children(row, "potential"))
                families = {kind for p in [pot, *children(pot, "OR")]
                            for test, kind in PROFILE["families"].items() if fields(p).get(test) == "yes"}
                if key in PROFILE["shared"]:
                    require(not families, "Review shared " + key)
                    families = set("srd")
                require(families, "Review station eligibility: " + key)
                variants = []
                for j, icon in enumerate(children(row, "icon")):
                    if isinstance(icon[3], list):
                        label = children(row, "name")[j]
                        require(condition(one(children(icon, "trigger"))) == condition(one(children(label, "trigger"))),
                                "Variant mismatch: " + key)
                        sprite, loc = fields(icon)["text"], fields(label)["text"]
                    else:
                        sprite, loc = icon[3].strip('"'), obj.get("name", "sm_" + key)
                    texture = textures[sprite]
                    require((game / texture).is_file(), texture)
                    variants.append(dict(loc=loc, sprite=sprite, texture=texture))
                code = PROFILE["codes"][key]
                require(len(variants) == (2 if 70 <= code <= 74 else 1), key)
                definitions[key] = dict(code=code, key=key, group=obj["category"], variants=variants,
                                        column="m" if path.parent.name == "starbase_modules" else "b",
                                        families=sorted(families), source=name)
    require(definitions.keys() == PROFILE["codes"].keys(), "Catalog changed")
    by_code = {item["code"]: item for item in definitions.values()}
    seen = []
    for group, columns in PROFILE["order"].items():
        for column, codes in zip("mb", columns, strict=True):
            for code in codes:
                item = by_code[code]
                require((item["group"], item["column"]) == (group, column), item["key"])
                seen.append(code)
    require(sorted(seen) == sorted(by_code) == list(range(1, 114)), "Invalid order or duplicate C")
    locs = {v["loc"] for item in by_code.values() for v in item["variants"]}
    locs.update(PROFILE["order"])
    locs.update("STARBASE_MODULES STARBASE_BUILDINGS shipclass_starbase orbital_ring dsc_name FILTER sm_voidlure CLOSE".split())
    for lang in PROFILE["languages"]:
        labels = {}
        snap = Snapshot({"inputs": []})
        for path in sorted((game / "localisation" / lang).rglob("*.yml")):
            hashes[path.relative_to(game).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
            for key, value, _ in read_entries(path, "l_" + lang, "utf-8", snap):
                if key in locs:
                    labels[key] = value
        saved = dump(work / (lang + ".json"), labels)
        require(locs <= saved.keys(), f"{lang}: {locs - saved.keys()}")
    dump(work / "sources.json", dict(snapshot=PROFILE["snapshot"], files=hashes))
    return {int(i): row for i, row in dump(work / "display.json", by_code).items()}


def columns(items, col, family):
    return [(g, [c for c in pair["mb".index(col)] if family in items[c]["families"]])
            for g, pair in enumerate(PROFILE["order"].values(), 1)]


def inputs(items, family, col, cut):
    entries = [(c, -g) for g, codes in columns(items, col, family) for c in codes]
    return entries[1:-1] if cut else entries


def dictionaries(items):
    """Constant data only. Each fixture is an ordered country column before folding."""
    for family in "srd":
        for cut in (0, 1):
            lines = []
            for col in "mb":
                entries = inputs(items, family, col, cut)
                stem = PREFIX + "cat_" + col
                lines.append(f"set_variable = {{ which = {stem}_n value = {len(entries)} }}")
                for p, (code, group) in enumerate(entries, 1):
                    lines.append(f"set_variable = {{ which = {stem}{p} value = {code} }}")
                    lines.append(f"set_variable = {{ which = {stem}_g{p} value = {group} }}")
            yield "common/inline_scripts/rbg_ssm_4k_ref/probe12/" + family + str(cut) + ".txt", "\n".join(lines)
