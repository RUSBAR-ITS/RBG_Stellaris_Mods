"""Resolve vanilla equipment definitions and select station-specific catalogs."""
from dataclasses import dataclass
import json

from sources import GAME, WORK_4K, PROFILE, PARSER, fields, one, parse_text, project, source, syntax
from stellaris_parser.script.inline import Expansion, MemoryTemplates
from stellaris_parser.localization.reader import read_entries
from stellaris_parser.localization.snapshot import Snapshot

CONFIG = PROFILE["equipment"]
RESOURCES = CONFIG["resources"]


def gear_resources(items):
    """Add ring-only resources only when the catalog can incur those costs."""
    costs = {resource for item in items for resource, _, _ in item.costs}
    return [*RESOURCES, *(r for r in CONFIG["ring_resources"] if r in costs)]


def children(node, key=None):
    return [t for t in node[3][1] if isinstance(t, list) and (key is None or t[1] == key)]


def render(node):
    val = node[3]
    if isinstance(val, list):
        val = "{ " + " ".join(map(render, children(node))) + " }"
    return f"{node[1]} {node[2]} {val}"


def body(node, key):
    return " ".join(render(t) for c in children(node, key) for t in children(c))


def cached(name, data):
    dest = WORK_4K / "inputs" / "equipment" / (name + ".json")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return json.loads(dest.read_text(encoding="utf-8"))


class GameTemplates(MemoryTemplates):
    def read(self, name):
        _, path, _ = self.identity(name)
        if path not in self.templates:
            self.templates[path] = (GAME / CONFIG["inline"] / path).read_text("utf-8-sig")
        return super().read(name)


def read_inputs():
    options = json.loads((PARSER / "stellaris_parser/config/inline_scripts.json").read_text("utf-8"))
    templates = GameTemplates({}, options)
    for folder in CONFIG["folders"]:
        for path in sorted((GAME / "common" / folder).glob("*.txt")):
            name = path.relative_to(GAME).as_posix()
            doc = parse_text(path.read_text("utf-8-sig"), syntax, name,
                             expansion=Expansion(templates, options) if folder.startswith("starbase") else None,
                             role="source" if folder.startswith("starbase") else "template")
            for row in cached(folder + "/" + path.stem, [project(x, name) for x in doc.items]):
                yield folder, path.stem, row


@dataclass
class Design:
    code: int
    name: str
    kind: str
    node: list
    category: str
    costs: list
    days: int
    variants: list

    @property
    def empire_unique(self):
        limits = children(self.node, "empire_limit")
        if limits and (self.kind != "building" or len(limits) != 1 or limits[0][3] != "1"):
            raise ValueError(f"Unsupported empire limit for {self.name}")
        return bool(limits)

    @property
    def repeat(self):
        return self.kind == "module"

    @property
    def pending(self):
        return bool(children(self.node, "on_finished")) and self.name not in CONFIG["allowed_finish"] + CONFIG["station_finish"]


def vanilla_names(keys):
    snap = Snapshot({"inputs": []})
    for language in ("english", "russian"):
        labels = {}
        for path in sorted((GAME / "localisation" / language).rglob("*.yml")):
            for key, value, _ in read_entries(path, "l_"+language, "utf-8", snap):
                if key in keys:
                    labels[key] = value
        missing = keys - cached(language, labels).keys()
        if missing:
            raise ValueError(f"Missing vanilla labels ({language}): {missing}")


def catalog_4k():
    return equipment_index(False)


def station_catalogs():
    """Retain the full conditions. These lists only select potential candidates."""
    designs = equipment_index(True)
    catalogs = {"starbase": [], "ring": [], "deep": []}
    keys = {"is_normal_starbase": "starbase", "is_orbital_ring": "ring", "is_space_citadel": "deep"}
    for item in designs:
        potential = one(children(item.node), "potential")
        station_tests = [potential, *children(potential, "OR")]
        families = {kind for test in station_tests for trigger, kind in keys.items()
                    if fields(test).get(trigger) == "yes"}
        if item.name in CONFIG["shared_without_type"]:
            if families:
                raise ValueError("Review shared definition "+item.name)
            families = set(catalogs)
        if not families:
            raise ValueError("Review station eligibility for "+item.name)
        for family in families:
            catalogs[family].append(item)
    return catalogs


def equipment_index(extended):
    definitions, variables, parents, inventory = {}, {}, {}, {}
    for folder, stem, obj in read_inputs():
        name = obj[1]
        if folder == "scripted_variables":
            variables[name] = obj[3]
        elif folder == "economic_categories":
            parents[name] = fields(obj).get("parent")
        else:
            group = next(g for g in CONFIG["groups"] if g in stem)
            if name in inventory:
                raise ValueError("Duplicate design " + name)
            category = fields(one(children(obj), "resources"))["category"]
            inventory[name] = [group, folder, category, body(obj, "potential")]
            if group == "starbase" or (extended and group == "orbital_ring"):
                definitions[name] = (folder.removeprefix("starbase_")[:-1], obj)
    cached("inventory", inventory)
    if len(inventory) != 251 or len(definitions) != (113 if extended else 77):
        raise ValueError("Review station definitions for this game version")
    _, sprites = source(PROFILE["sprites"], work=WORK_4K)
    textures = {fields(t).get("name"): fields(t).get("texturefile") for t in children(one(sprites, "spriteTypes"))}
    def number(value):
        return int(variables.get(value, value))
    # All original codes remain stable. Dedicated ring components follow the first 77 IDs.
    initial = sum(PROFILE["catalog"].values(), [])
    order = sorted(definitions.keys()-set(initial), key=lambda k: (inventory[k][0] != "starbase", k))
    designs = []
    for i, name in enumerate(initial + order, 1):
        kind, obj = definitions[name]
        cost = []
        for c in children(one(children(obj), "resources"), "cost"):
            for t in children(c):
                if t[1] == "trigger":
                    continue
                if t[1] not in RESOURCES and not (extended and inventory[name][0] == "orbital_ring"
                                                  and t[1] in CONFIG["ring_resources"]):
                    raise ValueError((name, t[1]))
                cost.append((t[1], number(t[3]), body(c, "trigger")))
        category = inventory[name][2]
        if category not in ("starbase_modules", "starbase_buildings"):
            category = parents[category]
        if category not in ("starbase_modules", "starbase_buildings"):
            raise ValueError(name)
        variants = []
        names = children(obj, "name")
        for j, icon in enumerate(children(obj, "icon")):
            if isinstance(icon[3], list):
                gfx = fields(icon)["text"]
                label = fields(names[j])["text"]
                known = body(icon, "trigger")
                assert known == body(names[j], "trigger")
            else:
                gfx = icon[3].strip('"')
                label = fields(obj).get("name", "sm_"+name)
                known = ""
            if gfx not in textures or not (GAME/textures[gfx]).is_file():
                raise ValueError((name, gfx))
            variants.append((label, gfx, textures[gfx], known))
        designs.append(Design(i, name, kind, obj, category, cost, number(fields(obj)["construction_days"]), variants))
    vanilla_names({v[0] for d in designs for v in d.variants})
    return designs
