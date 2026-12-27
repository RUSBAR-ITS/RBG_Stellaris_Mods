"""Standard mechanical platform model from ordered Stellaris Parser projections."""
import csv
import json
from dataclasses import dataclass
from decimal import Decimal

from sources import GAME, PROFILE, parse_text, project, syntax
from equipment import cached, GameTemplates, Expansion, PARSER

CONFIG = PROFILE["platform"]
RATES = CONFIG["rounding"]
HULL = "military_station_small"


@dataclass(frozen=True)
class Part:
    name: str
    slot: str
    tech: tuple
    cost: dict
    draw: int
    boost: int


def fixed(x):
    scaled = Decimal(x) * 1000
    if not scaled.is_finite() or scaled != int(scaled):
        raise ValueError(f"Unexpected platform precision: {x}")
    return int(scaled)


def rows():
    options = json.loads((PARSER / "stellaris_parser/config/inline_scripts.json").read_text("utf-8"))
    templates = GameTemplates({}, options)
    for folder in CONFIG["folders"] + ["ship_sizes"]:
        paths = ([GAME / CONFIG["hulls"], GAME / CONFIG["cannon_hull"]] if folder == "ship_sizes" else
                 sorted((GAME / "common" / folder).glob("*.txt")))
        for path in paths:
            name = path.relative_to(GAME).as_posix()
            expand = folder in ("component_templates", "section_templates")
            doc = parse_text(path.read_text("utf-8-sig"), syntax, name,
                             expansion=Expansion(templates, options) if expand else None,
                             role="source" if expand else "template")
            records = []
            for item in doc.items:
                key = getattr(getattr(item, "key", None), "raw", "")
                if not key or (folder == "ship_sizes" and key not in (HULL, "ion_cannon")):
                    continue
                if folder == "technology":
                    records.append(key)
                else:
                    records.append(project(item, name))
            yield folder, path.name, cached("platform/"+folder+"/"+path.stem, records)


def unpack(x):
    if isinstance(x, str):
        return x.strip('"')
    obj = {}
    for entry in x[1]:
        if isinstance(entry, str):
            obj.setdefault("_", []).append(unpack(entry))
        else:
            obj.setdefault(entry[1], []).append(unpack(entry[3]))
    return obj


def first(obj, key, default=None):
    return obj.get(key, [default])[0]


def classify(key, kind, path, obj, cannon=False):
    # The reference platform is mechanical, even when a country uses special sections.
    if ("BIO" in key or "bio" in path or "behemoth" in key.lower() or "mutation" in path
            or first(obj, "hidden") == "yes"):
        return
    potential = str(obj.get("potential"))
    if any(term in potential for term in ("shipclass_military", "gravity_snare", "is_galvanic_empire")):
        return
    if cannon:
        if key.startswith("ION_CANNON_"):
            return "R"
        if key in ("ARCHAEO_ION", "PERDITION_BEAM_ION"):
            return "titanic"
        if key.startswith("PLATFORM_"):
            return
    if not first(obj, "prerequisites") and key not in CONFIG["defaults"]:
        return
    for prefix, code in (("PLATFORM_", "R"), ("COMBAT_COMPUTER_PLATFORM_", "C"), ("SENSOR_", "T")):
        if key.startswith(prefix):
            return code
    size = first(obj, "size", "").lower()
    if size == "aux":
        if first(obj, "component_set") != "cloaking_components" and "CLOAKING" not in key:
            return "A"
    elif kind == "utility_component_template":
        if size == ("large" if cannon else "medium") and key.startswith(size.upper()+"_"):
            return "U"
    elif not cannon and first(obj, "resources", {}).get("cost"):
        if kind == "strike_craft_component_template" and size == "large":
            return "hangar"
        if size in ("small", "medium", "large", "torpedo", "point_defence"):
            return size


def read(cannon=False):
    hull = "ion_cannon" if cannon else HULL
    hull_cost = None
    globals_, tech, slots, sections, parts = {}, set(), {}, {}, []
    with (GAME / CONFIG["weapons"]).open(encoding="utf-8-sig", newline="") as source:
        stats = csv.DictReader((line for line in source if not line.startswith("#")), delimiter=";")
        power = cached("platform/weapon_power", {row["key"]: row["power"] for row in stats})
    for folder, path, records in rows():
        if folder == "technology":
            tech.update(records)
            continue
        values = {key: unpack(value) for _, key, _, value, *_ in records if key.startswith("@")}
        if folder == "scripted_variables":
            globals_.update(values)
            continue

        def amount(x):
            return fixed(values.get(x, globals_.get(x, x)))

        for _, kind, _, value, *_ in records:
            if kind.startswith("@") or isinstance(value, str):
                continue
            obj = unpack(value)
            key = first(obj, "key", "")
            if folder == "ship_sizes" and kind != hull:
                continue
            if folder == "component_templates":
                slot = classify(key, kind, path, obj, cannon)
                if not slot:
                    continue
            if folder == "section_templates" and hull not in obj.get("ship_size", []):
                continue
            resources = first(obj, "resources", {})
            costs = resources.get("cost", [])
            cost = {r: amount(v[0]) for r, v in costs[0].items() if r != "trigger"} if costs else {}
            if folder == "ship_sizes":
                if len(first(obj, "section_slots")) != (1 if cannon else 2) or set(obj["required_component_set"]) != {
                        "power_core", "sensor_components", "combat_computers"}:
                    raise ValueError("Review mandatory platform components and hull cost")
                hull_cost = cost
                if cannon and first(obj, "prerequisites") != {"_": ["tech_titans"]}:
                    raise ValueError("Review ion cannon prerequisites")
            elif folder == "component_slot_templates":
                slots[kind] = "hangar" if first(obj, "component") == "strike_craft" else first(obj, "size")
            elif folder == "section_templates" and hull in obj.get("ship_size", []):
                weapons = [slots[first(s, "template")] for s in obj["component_slot"]]
                name, = set(weapons)
                if cannon:
                    if (key != "ION_CANNON_CORE" or weapons != ["titanic"] or
                            first(obj, "large_utility_slots") != "6" or first(obj, "aux_utility_slots") != "3"):
                        raise ValueError("Review cannon layout: "+key)
                elif name in sections or (first(obj, "medium_utility_slots"), first(obj, "aux_utility_slots")) != ("3", "1"):
                    raise ValueError("Review platform layout: "+key)
                sections[name] = (len(weapons), cost, first(obj, "prerequisites", {}))
            elif folder == "component_templates":
                if len(costs) > 1 and first(costs[0], "trigger") != {"is_design_space_fauna": ["no"]}:
                    raise ValueError("Review conditional costs for "+key)
                req = first(obj, "prerequisites", {})
                if set(req) - {"_"} or set(cost) - RATES.keys():
                    raise ValueError("Review platform cost or unlocks: "+key)
                boost = amount(first(first(obj, "modifier", {}), "ship_reactor_power_mult", "0"))
                draw = -amount(power.get(key, first(obj, "power", "0" if boost else None)))
                parts.append(Part(key, slot, tuple(req.get("_", [])), cost, draw, boost))
    if {x.slot for x in parts} != set(sections) | set("RCTAU") or not all(
            t in tech for x in parts for t in x.tech):
        raise ValueError("Incomplete component or technology catalog")
    if cannon:
        if not hull_cost or set(hull_cost) != {"alloys"}:
            raise ValueError("Review ion cannon hull cost")
        sections["titanic"][1]["alloys"] += hull_cost["alloys"]
    elif hull_cost != {}:
        raise ValueError("Review platform hull cost")
    if set(r for x in parts for r in x.cost) != (RATES.keys() - ({"volatile_motes"} if cannon else set())) or any(
            x.cost.get(r, 0) % 1000 for x in parts for r in ("minor_artifacts", "sr_living_metal")):
        raise ValueError("Review resource rounding")
    if any(c != {"alloys": next(iter(sections.values()))[1]["alloys"]} for _, c, _ in sections.values()):
        raise ValueError("Review platform section prices")
    return parts, sections
