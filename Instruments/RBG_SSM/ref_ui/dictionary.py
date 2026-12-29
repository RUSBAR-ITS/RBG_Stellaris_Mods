"""REF editor inputs. All game syntax is read by Stellaris_Parser."""

from collections import defaultdict
from hashlib import sha256
import json

from catalog import (HERE, OPTIONS, PROFILE, SYNTAX, Expansion, Templates, children,
                     dump, fields, one, parse_text, parsed, project, require, snapshot)

RULES = json.loads((HERE / "editor_rules.json").read_text("utf-8"))
CAP = "starbase_defense_platform_capacity_add"
BASE = "common/inline_scripts/rbg_ssm_4k_ref/"
NS = "rbg_ssm_4k_ref_"


def walk(rows):
    for row in rows:
        yield row
        if isinstance(row[3], list):
            yield from walk(children(row))


def tree(node):
    """Keep optional scopes, operators and order, but omit file/line from rule identity."""
    if isinstance(node, str):
        return node
    value = node[3]
    if isinstance(value, list):
        value = [tree(k) for k in value[1]]
    return [node[1], node[2], value]


def where(row):
    return f"{row[4]}:{row[5]} ({row[1]})"


def index_inputs(game, out):
    display = snapshot(game, out)
    hashes = json.loads((out / "sources.json").read_text("utf-8"))["files"]

    def read(name):
        raw = (game / name).read_bytes()
        hashes[name] = sha256(raw).hexdigest()
        return raw.decode("utf-8-sig")

    templates = Templates(read)
    inventory, equipment = {}, {}
    for folder in ("starbase_modules", "starbase_buildings"):
        for path in sorted((game / "common" / folder).glob("*.txt")):
            name = path.relative_to(game).as_posix()
            cache = out / (name + ".json")
            if not cache.is_file():
                dump(cache, parsed(read(name), name, Expansion(templates, OPTIONS)))
            for row in json.loads(cache.read_text("utf-8")):
                family = [k for k in RULES["inventory"] if k in path.stem]
                require(len(family) == 1, f"Unknown group at {where(row)}")
                key = row[1]
                require(key not in inventory, f"Duplicate key at {where(row)}")
                inventory[key] = [family[0], name, row[5]]
                if family[0] in ("starbase", "orbital_ring"):
                    equipment[PROFILE["codes"][key]] = row
    dump(out / "inventory.json", inventory)
    require(len(inventory) == 251 and equipment.keys() == display.keys(), "Review source inventory")

    variables, parents = {}, {}
    for pattern in RULES["constants"]:
        for path in sorted(game.glob(pattern)):
            name = path.relative_to(game).as_posix()
            for row in dump(out / (name + ".json"), parsed(read(name), name)):
                if "scripted_variables" in name:
                    variables[row[1]] = row[3]
                else:
                    parents[row[1]] = fields(row).get("parent")

    refs = {}
    for pattern in RULES["references"]:
        names = {}
        for path in sorted(game.glob(pattern)):
            name = path.relative_to(game).as_posix()
            doc = parse_text(read(name), SYNTAX, name, role="template")
            for key in dump(out / (name + ".json"), [project(x.key, name) for x in doc.items
                                                       if getattr(x, "key", None) is not None]):
                names[key] = name
        refs[pattern.split("/")[1]] = names

    levels, sizes = {}, {}
    wanted = set(sum(RULES["levels"].values(), [])) | RULES["defense"].keys()
    for stem in RULES["level_files"]:
        name = f"common/starbase_levels/{stem}.txt"
        for row in dump(out / (name + ".json"), parsed(read(name), name)):
            size = fields(row)["ship_size"]
            if size in wanted:
                require(size not in levels, where(row))
                levels[size] = row
    for stem in RULES["hull_files"]:
        name = f"common/ship_sizes/{stem}.txt"
        doc = parse_text(read(name), SYNTAX, name, role="template")
        inputs = [(item.key.raw, [project(k, name) for k in item.value.items
                                  if getattr(getattr(k, "key", None), "raw", None) in
                                  ("modifier", "class", "size_multiplier", "base_buildtime")])
                  for item in doc.items if getattr(getattr(item, "key", None), "raw", None) in wanted]
        for key, parts in dump(out / (name + ".json"), inputs):
            require(key not in sizes, f"Duplicate hull {key} in {name}")
            sizes[key] = parts
    require(wanted == sizes.keys(), f"Missing hulls {wanted - sizes.keys()}")
    dump(out / "sources.json", dict(snapshot=PROFILE["snapshot"], files=hashes))
    return display, equipment, variables, parents, refs, levels, sizes


def number(raw, variables, location):
    seen = set()
    while raw in variables and raw not in seen:
        seen.add(raw)
        raw = variables[raw]
    require(raw.isdigit(), f"Unresolved value {raw} in {location}")
    return int(raw)


def hull_records(variables, levels, sizes):
    stations, defense = [], []
    for family, hulls in RULES["levels"].items():
        for size in hulls:
            level = levels[size]
            modifier = one([k for k in sizes[size] if k[1] == "modifier"])
            capacity = number(fields(modifier)[CAP], variables, size)
            slots = {kind: sum(len(e[3][1]) for e in children(level, kind + "_slots"))
                     for kind in ("module", "building")}
            stations.append(dict(key=level[1], family=family, hull=size, capacity=capacity, **slots))
    require([s["capacity"] for s in stations] == RULES["capacity"], "Review station capacity")
    for size, expected in RULES["defense"].items():
        obj = {x[1]: x[3] for x in sizes[size]}
        weight = number(obj["size_multiplier"], variables, size)
        days = number(obj["base_buildtime"], variables, size)
        require(obj["class"] == "shipclass_military_station" and [weight, days] == expected, size)
        defense.append(dict(hull=size, weight=weight, days=days, shipclass=obj["class"]))
    return stations, defense


def analyze(game, inputs):
    display, equipment, variables, parents, refs, levels, sizes = inputs
    stations, defense = hull_records(variables, levels, sizes)
    reverse = defaultdict(set)
    records, triggers, gates = {}, set(), {}
    names = set()
    for code, row in sorted(equipment.items()):
        loc = where(row)
        require(row[1] not in names, f"Duplicate key at {loc}")
        names.add(row[1])
        item = display[code]
        require(item["key"] == row[1], loc)
        resources = one(children(row, "resources"))
        category = fields(resources)["category"]
        if category not in ("starbase_modules", "starbase_buildings"):
            category = parents.get(category)
        require(category in ("starbase_modules", "starbase_buildings"), loc)
        costs = []
        for cost in children(resources, "cost"):
            test = [tree(n) for n in children(cost, "trigger")]
            for field in children(cost):
                if field[1] != "trigger":
                    require(field[1] in RULES["resources"], f"Unknown cost at {where(field)}")
                    costs.append([field[1], number(field[3], variables, loc), test])
        capacity = []
        for key in ("station_modifier", "triggered_station_modifier"):
            for block in children(row, key):
                if CAP in fields(block):
                    capacity.append([number(fields(block)[CAP], variables, loc),
                                     [tree(k) for k in children(block, "potential")]])
        roots = [k for k in children(row) if k[1] in RULES["gates"]]
        prior, tech = [], set()
        for k in walk(roots):
            if k[1] == "has_technology":
                name = k[3].strip('"')
                require(name in refs["technology"], f"Unknown technology {name} at {where(k)}")
                reverse[name].add(code)
                tech.add(name)
            if k[1] in refs["scripted_triggers"]:
                triggers.add(k[1])
            if k[1] == "starbase_buildable_is_in_queue_before":
                dep = fields(k)
                require(dep["second"] == row[1] and dep["first"] in PROFILE["codes"], where(k))
                prior.append(PROFILE["codes"][dep["first"]])
        variants = []
        for v, icon in zip(item["variants"], children(row, "icon"), strict=True):
            require((game / v["texture"]).is_file(), f"Missing texture {v['texture']} at {loc}")
            variants.append(dict(**v, test=[tree(k) for k in children(icon, "trigger")]
                                 if isinstance(icon[3], list) else []))
        limit = number(fields(row).get("empire_limit", "0"), variables, loc)
        require(limit == int(code == 45), f"Unknown empire limit in {loc}")
        finish = [tree(k) for k in children(row, "on_finished")]
        require(bool(finish) == (code in RULES["finish"]), f"Review completion at {loc}")
        gates[code] = dict(conditions=[tree(k) for k in roots], finish=finish,
                           variants=[v["test"] for v in variants],
                           cost_conditions=[test for _, _, test in costs if test],
                           capacity_conditions=[test for _, test in capacity])
        records[code] = dict(item, variants=variants, days=number(fields(row)["construction_days"], variables, loc),
                             category=category, costs=costs, capacity=capacity, limit=limit,
                             prior=prior, tech=sorted(tech), finish=bool(finish), line=row[5])
    technologies = {key: dict(t=i, codes=sorted(reverse[key])) for i, key in enumerate(sorted(reverse), 1)}
    require(len(technologies) == 60 and sum(map(len, reverse.values())) == 81, "Review technology index")
    require(technologies["tech_interstellar_fleet_traditions"] == dict(t=29, codes=[4, 40]), "Review T29")
    counts = {f: [sum(1 for v in records.values() if f in v["families"] and v["column"] == col)
                  for col in "mb"] for f in "srd"}
    require(counts == RULES["bounds"], "Review column capacities")
    return dict(records=records, technologies=technologies, levels=stations, defense=defense,
                rules=gates, triggers=sorted(triggers), counts=counts)


def check_rules(model):
    reviewed = json.loads((HERE / "rule_index_462.json").read_text("utf-8"))
    for c, rule in model["rules"].items():
        digest = sha256(json.dumps(rule, sort_keys=True).encode()).hexdigest()
        item = model["records"][c]
        require(digest == reviewed[str(c)], f"Review rule C={c} at {item['source']}:{item['line']}")
    require(model["triggers"] == reviewed["scripted_triggers"], "Missing or new scripted trigger")
    require(sum(len(x["variants"]) for x in model["records"].values()) == 118, "Review variants")


def card(params, handler="$READ$ = {"):
    return handler + "\n" + "".join(f"\t{k.upper()} = {v}\n" for k, v in params.items()) + "}\n"


def link(name, reader="$READ$", rec="pass", z="v"):
    params = f" REC = {rec} Z = {z}" if name.startswith(("equipment/", "order/modules", "order/buildings")) else ""
    return f"inline_script = {{ script = rbg_ssm_4k_ref/{name} READ = {reader}{params} }}\n"


def equipment_card(row, technologies):
    c = row["code"]
    slots = list(PROFILE["order"])
    params = dict(code=c, key=row["key"], kind="module" if row["column"] == "m" else "building",
                  col=row["column"], group=row["group"], g=slots.index(row["group"]) + 1,
                  category=row["category"], days=row["days"], repeat=int(row["column"] == "m"),
                  empire_limit=row["limit"], finish=int(row["finish"]))
    for f in "srd":
        params["family_" + f] = int(f in row["families"])
    for key in ("open", "allowed", "local"):
        params[key] = NS + key + "_" + str(c)
    special = row["prior"] or any(c in pair for pair in RULES["incompatible"])
    params["gear"] = NS + ("gear_" + str(c) if special else "has_count")
    params["account"] = {"starbase_modules": "module", "starbase_buildings": "building"}[row["category"]]
    params["rec"] = "$REC$"
    params["z"] = "$Z$"
    for j, v in enumerate(row["variants"], 1):
        params[f"name{j}"] = v["loc"]
        params[f"icon{j}"] = v["sprite"]
        params[f"texture{j}"] = '"' + v["texture"] + '"'
    params["variants"] = len(row["variants"])
    params["variant_rule"] = row["key"].removeprefix("voidlure_") if len(row["variants"]) == 2 else "none"
    params["prior"] = row["prior"][0] if row["prior"] else 0
    params["prior2"] = row["prior"][1] if len(row["prior"]) > 1 else 0
    for j, tech in enumerate(row["tech"], 1):
        params[f"tech{j}"] = technologies[tech]["t"]
    require(len(row["costs"]) <= 3 and len(row["prior"]) <= 2, f"Review C={c}")
    params["costs"] = len(row["costs"])
    for j in range(3):
        resource, amount, test = row["costs"][j] if j < len(row["costs"]) else ("alloys", 0, [])
        params[f"resource{j+1}"] = resource
        params[f"amount{j+1}"] = amount
        params[f"cost_rule{j+1}"] = NS + ("crystal_cost" if test else "unconditional")
    bonuses = {n for n, _ in row["capacity"]}
    require(len(bonuses) <= 1, f"Review cumulative capacity C={c}")
    params["capacity"] = next(iter(bonuses), 0)
    params["capacity_rule"] = NS + ("ring_bonus" if row["column"] == "m" and row["capacity"]
                                    and "r" in row["families"] else "unconditional")
    return card(params, f"inline_script = {{\n\tscript = {NS}readers/$READ$")


def render_data(model):
    check_rules(model)
    texts = {}
    for c, row in model["records"].items():
        texts[f"equipment/c{c}"] = equipment_card(row, model["technologies"])
    for j, col in enumerate(("modules", "buildings")):
        order = [c for group in PROFILE["order"].values() for c in group[j]]
        texts["order/" + col] = "".join(link(f"equipment/c{c}", "$READ$", "$REC$", "$Z$") for c in order)
    for name, tech in model["technologies"].items():
        t = tech["t"]
        texts[f"technology/t{t}"] = card(dict(t=t, key=name))
    texts["order/technologies"] = "".join(link(f"technology/t{r['t']}") for r in model["technologies"].values())
    for row in model["levels"]:
        texts["levels/" + row["hull"]] = card(row, f"inline_script = {{\n\tscript = {NS}readers/$READ$")
    for row in model["defense"]:
        texts["defense/" + row["hull"]] = card(row)
    return {BASE + name + ".txt": text.encode() for name, text in texts.items()}
