"""Build Soviet hulls, sections and hull-specific equipment from the parser snapshot."""

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

from hull_localization import component_title, hull_modifier_labels, russian_name_in_phrase
from prepare import PROFILE, REPO, WORK, prepare

PREFIX = "rb_st_"
FLAG = "rb_st_soviet_tech"
PROFILE_DATA = json.loads(PROFILE.read_text(encoding="utf-8"))
SLOTS = PROFILE_DATA["slots"]
CITADELS = tuple(f"starbase_deep_space_citadel_{stage}" for stage in (1, 2, 3))
CITADEL_SITE = "deep_space_citadel_0"


def block(*items):
    return ["{}", list(items)]


def assign(key, value):
    return ["=", key, "=", value]


def fields(body, key):
    return [item[3] for item in body[1] if isinstance(item, list) and item[:2] == ["=", key]]


def scalar(body, key):
    values = fields(body, key)
    return values[0].strip('"') if values else ""


def replace_fields(body, key, *values):
    entries = body[1]
    matching = [i for i, item in enumerate(entries) if isinstance(item, list) and item[:2] == ["=", key]]
    position = matching[0] if matching else len(entries)
    for i in reversed(matching):
        del entries[i]
    entries[position:position] = [assign(key, value) for value in values]


def copy_node(node, variables):
    """Resolve file-local constants before moving an object into a different script."""
    if isinstance(node, str):
        return variables.get(node, node)
    if node[0] == "{}":
        return block(*(copy_node(item, variables) for item in node[1]))
    if node[0] == "=":
        return [*node[:3], copy_node(node[3], variables)]
    raise ValueError(f"Unsupported node {node[0]}")


def render(node, depth=0):
    if isinstance(node, str):
        return node
    if node[0] == "=":
        return f"{node[1]} {node[2]} {render(node[3], depth)}"
    if not node[1]:
        return "{ }"
    if all(isinstance(item, str) for item in node[1]):
        return "{ " + " ".join(node[1]) + " }"
    indent = "\t" * depth
    return "{\n" + "".join(indent + "\t" + render(item, depth + 1) + "\n" for item in node[1]) + indent + "}"


def source_objects(scripts, directory):
    for path, nodes in scripts.items():
        if Path(path).parent.name != directory:
            continue
        variables = {n[1]: n[3] for n in nodes if n[1].startswith("@")}
        for node in nodes:
            if not node[1].startswith("@") and isinstance(node[3], list):
                yield Path(path).stem, node[1], copy_node(node[3], variables)


def component_id(key):
    return PREFIX.upper() + key


def hull_with_country_gate(original, condition):
    gates = fields(original, "potential_country")
    if len(gates) > 1:
        raise ValueError("Review hull with multiple potential_country blocks")
    conditions = gates[0][1] if gates else []
    hull = block(*original[1])
    replace_fields(hull, "potential_country", block(*conditions, condition))
    return hull


def citadel_rules(body):
    """Extend stock size checks and size-specific bonuses to the parallel station family."""
    result = []
    for entry in body[1]:
        if isinstance(entry, str):
            result.append(entry)
            continue
        _, key, op, value = entry
        if key in ("is_ship_size", "has_starbase_size", "is_megastructure_type") and value in (*CITADELS, CITADEL_SITE):
            result.append(assign("OR", block(entry, ["=", key, op, PREFIX + value])))
        elif key.startswith("shipsize_starbase_deep_space_citadel_"):
            result.extend((entry, assign(key.replace("shipsize_", "shipsize_" + PREFIX, 1), value)))
        else:
            result.append(["=", key, op, citadel_rules(value) if isinstance(value, list) else value])
    return block(*result)


def add_citadel_branches(scripts, files):
    for path in PROFILE_DATA["selected_objects"]:
        directory = Path(path).parent.relative_to("common").as_posix()
        filename = "00_rb_st_citadels" if directory == "static_modifiers" else "rb_st_citadels"
        for _, name, body in source_objects({path: scripts[path]}, Path(path).parent.name):
            extended = citadel_rules(body)
            if extended == body:
                raise ValueError(f"No citadel rule found in {name}")
            files[directory + "/" + filename].append(assign(name, extended))

    levels = {name: body for _, name, body in source_objects(scripts, "starbase_levels")}
    sites = {name: body for _, name, body in source_objects(scripts, "megastructures")}
    stock_site = sites[CITADEL_SITE]
    limit_tooltip, = (t for t in fields(fields(stock_site, "possible")[0], "custom_tooltip")
                      if scalar(t, "fail_text") == "requires_less_than_x_deep_space_citadel")
    ship_count, = fields(limit_tooltip, "count_ship_in_system")
    limit, = (item for item in ship_count[1] if item[1] == "count")
    pending = block(assign("OR", block(*(assign("is_megastructure_type", family + CITADEL_SITE)
                                         for family in ("", PREFIX)))))
    remaining = block(assign("base", "0"), assign("add", limit[3]), assign("complex_trigger_modifier", block(
        assign("trigger", "count_system_megastructure"), assign("parameters", block(assign("limit", pending))),
        assign("mode", "subtract"))))
    files["script_values/rb_st_citadels"].append(assign("rb_st_citadel_capacity_after_sites", remaining))
    limit[3] = "value:rb_st_citadel_capacity_after_sites"
    for family in ("", PREFIX):
        site = family + CITADEL_SITE
        flag = assign("has_country_flag", FLAG)
        enabled = flag if family else assign("NOT", block(flag))
        foundation = copy_node(stock_site, {})
        fields(foundation, "potential")[0][1].append(enabled)
        replace_fields(foundation, "starbase", family + scalar(foundation, "starbase"))
        files["megastructures/rb_st_citadels"].append(assign(site, foundation))

    for hull in CITADELS:
        name = hull.replace("starbase_", "starbase_level_", 1)
        body = levels[name]
        replace_fields(body, "ship_size", PREFIX + hull)
        if next_level := scalar(body, "next_level"):
            replace_fields(body, "next_level", PREFIX + next_level)
        files["starbase_levels/rb_st_citadels"].append(assign(PREFIX + name, body))


def matching_gate(item, memberships, classes):
    """Find explicit hull alternatives. A class alternative already covers custom hulls."""
    alternatives = item[3][1] if item[1] == "OR" else [item]
    sizes = set()
    covered_classes = set()
    other = []
    for test in alternatives:
        name, value = test[1], test[3]
        if name == "is_ship_size":
            sizes.add(value.strip('"'))
        elif name in memberships and value == "yes":
            sizes.update(memberships[name])
        elif name == "is_ship_class":
            covered_classes.add(value)
        else:
            other.append(name)
    selected = [h for h in SLOTS if h in sizes and classes[h] not in covered_classes]
    if selected and other:
        raise ValueError(f"Review mixed hull gate {render(item)}")
    return selected


def equipment_gate(body, memberships, classes):
    for potential in fields(body, "potential"):
        matches = [(i, matching_gate(item, memberships, classes)) for i, item in enumerate(potential[1])]
        matches = [(i, sizes) for i, sizes in matches if sizes]
        if len(matches) > 1:
            raise ValueError(f"Review intersecting hull conditions for {scalar(body, 'key')}")
        if matches:
            index, sizes = matches[0]
            tests = [assign("is_ship_size", PREFIX + h) for h in sizes]
            potential[1][index] = tests[0] if len(tests) == 1 else assign("OR", block(*tests))
            return sizes
    return []


def weapon_stats(body, row):
    # The stock CSV indexes stats by component key. Emit the equivalent script fields.
    for key in ("power", "range", "accuracy", "tracking", "hull_damage", "armor_damage", "shield_damage",
                "shield_penetration", "armor_penetration", "size_damage_factor", "military_power_multiplier"):
        replace_fields(body, key, row[key])
    for key in ("damage", "windup"):
        replace_fields(body, key, block(assign("min", row["min_" + key]), assign("max", row["max_" + key])))
    replace_fields(body, "total_fire_time", row["cooldown"])
    if scalar(body, "type") == "missile":
        for key, value in row.items():
            if key.startswith("missile_"):
                replace_fields(body, key, value)


def generate(snapshot):
    scripts = snapshot["scripts"]
    files = defaultdict(list)
    labels = {}
    hulls = {h: b for _, h, b in source_objects(scripts, "ship_sizes") if h in SLOTS}
    if hulls.keys() != SLOTS.keys():
        raise ValueError("Missing source hull")
    classes = {h: scalar(b, "class") for h, b in hulls.items()}
    for h in SLOTS:
        flag = assign("has_country_flag", FLAG)
        baseline = hulls[h]
        if h in ("military_station_small", "ion_cannon"):
            baseline = citadel_rules(baseline)
        stock_gate = assign("NOT", block(flag))
        standard = hull_with_country_gate(baseline, stock_gate)
        files["ship_sizes/rb_st_vanilla_hulls"].append(assign(h, standard))
        body = copy_node(baseline, {h: PREFIX + h} if h in CITADELS else {})
        for key, default in (("entity", h + "_entity"), ("use_shipnames_from", h), ("use_ai_design_role_from", h)):
            if not fields(body, key):
                body[1].append(assign(key, default))
        files["ship_sizes/rb_st_hulls"].append(assign(PREFIX + h, hull_with_country_gate(body, flag)))

    counts = Counter()
    for _, kind, body in source_objects(scripts, "section_templates"):
        sizes = set(v.strip('"') for v in fields(body, "ship_size")) & SLOTS.keys()
        if not sizes:
            continue
        h, = sizes
        key = scalar(body, "key")
        positions = [v for v in fields(body, "fits_on_slot") if v.strip('"') in SLOTS[h]]
        counts[h] += 1
        layouts = [SLOTS[h][v.strip('"')] for v in positions]
        if not layouts or any(layout != layouts[0] for layout in layouts):
            raise ValueError(f"Ambiguous section {key}")
        new = component_id(key)
        labels[new] = key
        replace_fields(body, "key", f'"{new}"')
        replace_fields(body, "ship_size", PREFIX + h)
        replace_fields(body, "fits_on_slot", *positions)
        for size in ("small", "medium", "large", "aux"):
            count = layouts[0].get(size)
            replace_fields(body, size + "_utility_slots", *([str(count)] if count else []))
        files["section_templates/rb_st_" + h].append(assign(kind, body))
    if list(counts[h] for h in SLOTS) != [2, 1, 6, 9, 10, 3, 1, 6, 1, 1, 1, 1, 1]:
        raise ValueError(f"Review vanilla section inventory: {counts}")

    triggers = {k: b for _, k, b in source_objects(scripts, "scripted_triggers")}
    memberships = {}
    for name, body in triggers.items():
        if name.startswith("ship_uses_"):
            group = next(iter(fields(body, "OR")), body)
            memberships[name] = {value.strip('"') for value in fields(group, "is_ship_size")}

    equipment = {}
    for source, kind, body in source_objects(scripts, "component_templates"):
        key = scalar(body, "key")
        # Large turrets accept these stock weapons by size. Their stock gate excludes starbases.
        if (scalar(body, "size") == "large" and
                any(scalar(gate, "ship_uses_starbase_components") == "no" for gate in fields(body, "potential"))):
            fields(body, "potential")[0][1].append(assign("rb_st_is_soviet_citadel_size", "no"))
            files["component_templates/000_rb_st_citadel_weapon_gates"].append(assign(kind, body))
            continue
        if not key or not equipment_gate(body, memberships, classes):
            continue
        if key in equipment:
            raise ValueError(f"Duplicate source component {key}")
        new = component_id(key)
        labels[new] = key
        replace_fields(body, "key", f'"{new}"')
        if scalar(body, "component_set") == "power_core":
            power, = fields(body, "power")
            if not power.startswith("@") or not power[1:].isidentifier():
                raise ValueError(f"Expected a stock reactor power variable for {key}: {power}")
            replace_fields(body, "power", f"@[ {power[1:]} * 2 ]")
        if kind == "weapon_component_template" and key in snapshot["weapons"]:
            weapon_stats(body, snapshot["weapons"][key])
        equipment[key] = body
        files["component_templates/rb_st_" + source.removeprefix("00_")].append(assign(kind, body))

    actions = {name: b for _, name, b in source_objects(scripts, "on_actions")}
    for key, body in equipment.items():
        for upgrade in fields(body, "upgrades_to"):
            target = upgrade.strip('"')
            if target in equipment:
                replace_fields(body, "upgrades_to", f'"{component_id(target)}"')
        if scalar(body, "type") != "planet_killer":
            continue
        new = component_id(key)
        target_check = "can_destroy_planet_with_" + key
        if target_check not in triggers:
            raise ValueError(f"Missing targeting rule for {key}")
        files["scripted_triggers/rb_st_planet_killers"].append(
            assign("can_destroy_planet_with_" + new, block(assign(target_check, "yes"))))
        source_action = "on_destroy_planet_with_" + key
        if source_action not in actions:
            raise ValueError(f"Missing destruction action for {key}")
        for suffix in ("", "_queued", "_unqueued"):
            if source_action + suffix in actions:
                files["on_actions/rb_st_planet_killers"].append(
                    assign("on_destroy_planet_with_" + new + suffix, actions[source_action + suffix]))

    level, = (b for _, k, b in source_objects(scripts, "starbase_levels") if k == "starbase_level_juggernaut")
    replace_fields(level, "ship_size", PREFIX + "juggernaut")
    files["starbase_levels/rb_st_juggernaut"].append(assign("rb_st_starbase_level_juggernaut", level))
    add_citadel_branches(scripts, files)
    files["scripted_triggers/rb_st_citadels"].append(assign("rb_st_is_soviet_citadel_size",
        block(assign("OR", block(*(assign("is_ship_size", PREFIX + hull) for hull in CITADELS))))))

    output = {"common/" + path + ".txt": "\n\n".join(render(n) for n in objects) + "\n"
              for path, objects in files.items()}
    for language, original in snapshot["localization"].items():
        lines = {}
        for h in SLOTS:
            for suffix in ("", "_plural"):
                key = h + suffix
                if language == "english":
                    title = f"Soviet ${key}$"
                elif h in CITADELS:
                    form = "plural" if suffix else "feminine"
                    title = f"$rb_st_soviet_{form}$ " + russian_name_in_phrase(key, original, lines)
                else:
                    adj_key = "plural" if suffix else ("feminine" if h in ("ion_cannon", "military_station_small") else "masculine")
                    title = f"$rb_st_soviet_{adj_key}$ " + original[key].lower()
                lines[PREFIX + key] = title
            lines[PREFIX + h + "_cap"] = f"${PREFIX}{h}$"
            lines.update(hull_modifier_labels(PREFIX + h, original))
        lines["rb_st_starbase_level_juggernaut"] = "$rb_st_juggernaut$"
        for h in CITADELS:
            lines[PREFIX + h.replace("starbase_", "starbase_level_", 1)] = f"${PREFIX}{h}$"
            lines[f"SHIP_GRAPHICS_RB_ST_{h.upper()}_DESC"] = f"$SHIP_GRAPHICS_{h.upper()}_DESC$"
        site = PREFIX + CITADEL_SITE
        lines[site] = f"Soviet ${CITADEL_SITE}$" if language == "english" else "$rb_st_soviet_feminine$ $rb_st_term_dsc_name$"
        lines[site + "_DESC"] = f"${CITADEL_SITE}_DESC$"
        lines[site + "_MEGASTRUCTURE_DETAILS"] = original[CITADEL_SITE + "_MEGASTRUCTURE_DETAILS"].replace(
            f"${CITADEL_SITE}$", f"${site}$")
        for new, key in labels.items():
            for suffix in ("", "_DESC", "_ACTION"):
                if key + suffix in original:
                    lines[new + suffix] = f"${key}{suffix}$"
            if key in equipment:
                lines[new] = component_title(key, language, original, lines)
            if key in equipment and new + "_DESC" not in lines:
                description = scalar(equipment[key], "component_set") + "_DESC"
                if description in original:
                    lines[new + "_DESC"] = f"${description}$"
            if key.startswith("PLANET_KILLER_"):
                for prefix in ("FLEETORDER_DESTROY_PLANET_WITH_", "MESSAGE_DESC_FOR_"):
                    if prefix + key in original:
                        lines[prefix + new] = f"${prefix}{key}$"
        output[f"localisation/{language}/rb_st_hulls_l_{language}.yml"] = (
            f"\ufeffl_{language}:\n" + "".join(f' {key}: "{val}"\n' for key, val in sorted(lines.items())))
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=WORK / "mod")
    args = parser.parse_args()
    result = generate(json.loads(prepare().read_text(encoding="utf-8")))
    for name, content in result.items():
        path = args.output / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
    print(f"Wrote {len(result)} files to {args.output}")
