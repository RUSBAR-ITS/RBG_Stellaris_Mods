"""Check the shipped definitions against the ordered source snapshot for Stellaris 4.6.2."""

import argparse
import codecs
import json
import re
from fnmatch import fnmatchcase
from pathlib import Path

from build import CITADELS, FLAG, PREFIX, SLOTS, assign, block, copy_node, fields, render, scalar, source_objects
from hull_localization import RULES, SETUP_SUFFIXES
from prepare import PROFILE, REPO, WORK, ScriptSettings, Source, parse_source, project
from verify_citadels import stock_rules_view, verify_citadels


def ensure(condition, message):
    if not condition:
        raise ValueError(message)


def resolved_name(key, strings, parents=()):
    ensure(key not in parents and key in strings, f"Invalid localization reference: {(*parents, key)}")
    return re.sub(r"\$([\w.]+)\$", lambda m: resolved_name(m[1], strings, (*parents, key)), strings[key])


def verify_display_names(parts, hulls, sections, language, vanilla, loc):
    strings = vanilla | loc
    for key in parts:
        stock = resolved_name(key.removeprefix("RB_ST_"), vanilla)
        prefix, _, title = resolved_name(key, strings).partition(" ")
        if language == "english":
            ensure(prefix == "Soviet" and title == stock, key)
            continue
        forms = {loc["rb_st_soviet_" + form] for form, patterns in RULES["russian_component_agreement"].items()
                 for pattern in patterns if fnmatchcase(key.removeprefix("RB_ST_"), pattern)}
        ensure(forms == {prefix}, f"Incorrect agreement: {key}, {prefix}")
        expected = stock if stock.split()[0].isupper() else stock[:1].lower() + stock[1:]
        ensure(title == expected, f"{key}: {title}")
    for key in sections:
        ensure(loc[key] == "$" + key.removeprefix("RB_ST_") + "$", key)
    for hull in hulls:
        for suffix in set(RULES["shipsize_modifier_suffixes"]) | set(SETUP_SUFFIXES):
            full_key = f"mod_shipsize_{hull}_{suffix}"
            ensure(full_key in loc, full_key)
            caption = resolved_name(full_key, strings)
            ensure(caption.startswith(resolved_name(hull, strings) + " — ") and "$" not in caption, full_key)
            if suffix in SETUP_SUFFIXES:
                key = f"{hull}_{suffix}"
                ensure(key in loc and resolved_name(key, strings) == caption, key)


def indexed(objects, by_key=False):
    result = {}
    for _, name, body in objects:
        key = scalar(body, "key") if by_key else name
        ensure(key not in result, f"Duplicate definition: {key}")
        result[key] = body
    return result


def except_fields(body, names):
    return [item for item in body[1] if item[1] not in names]


def stock_size_gate(body, hull, ship_class, triggers, operator="AND"):
    """Evaluate size predicates only. Preserve country, technology and DLC predicates symbolically."""
    tests = []
    for item in body[1]:
        _, key, _, value = item
        if key == "is_ship_size":
            test = value.strip('"') == hull
        elif key == "is_ship_class":
            test = value == ship_class
        elif key == "is_arkship_ship":
            test = value == "no"
        elif (key.startswith("ship_uses_") or key == "rb_st_is_soviet_citadel_size") and key in triggers:
            test = stock_size_gate(triggers[key], hull, ship_class, triggers)
            ensure(value in {"yes", "no"}, f"Review scripted size predicate {key}")
            if value == "no":
                test = not test if isinstance(test, bool) else ("NOT", test)
        elif key in {"OR", "AND", "NOT", "NOR", "NAND"}:
            test = stock_size_gate(value, hull, ship_class, triggers, key)
        else:
            test = render(item)
        tests.append(test)
    is_all = operator in {"AND", "NOT", "NAND"}
    negative = operator in {"NOT", "NOR", "NAND"}
    short_circuit = False if is_all else True
    if short_circuit in tests:
        result = short_circuit
    else:
        pending = sorted({test for test in tests if not isinstance(test, bool)}, key=str)
        if not pending:
            result = is_all
        elif len(pending) == 1:
            result = pending[0]
        else:
            result = ("AND" if is_all else "OR", tuple(pending))
    if negative:
        return not result if isinstance(result, bool) else ("NOT", result)
    return result


def verify(mod, snapshot):
    settings = ScriptSettings(PROFILE)
    syntax = settings.syntax
    game, pif = settings.sources.roots
    source = snapshot["scripts"]
    shipped = {}
    constants = set()
    for path in (mod / "common").rglob("*.txt"):
        rel = path.relative_to(mod).as_posix()
        content = path.read_text("utf-8-sig")
        ensure(not (game / rel).exists(), f"Vanilla path override: {rel}")
        constants.update(re.findall(r"@[\w.]+", content))
        tree = parse_source(Source(content, rel), syntax, specials=False)
        shipped[rel] = [project(item, rel) for item in tree.items]
    globals_ = set()
    for root in (game, pif):
        for path in (root / "common/scripted_variables").glob("*.txt"):
            globals_.update(re.findall(r"^\s*(@[\w.]+)\s*=", path.read_text("utf-8-sig"), re.M))
    ensure(constants <= globals_, f"Unresolved constants: {constants - globals_}")

    def definitions(data, directory, by_key=False):
        return indexed(source_objects(data, directory), by_key)

    edicts = definitions(shipped, "edicts")
    edict = edicts["rb_st_planned_economy"]
    ensure(fields(edict, "potential") == [block(assign("is_ai", "no"))], "Edict visibility")
    ensure(scalar(edict, "length") == "-1" and not fields(edict, "allow"), "Edict toggle")
    for handler, effect in (("effect", "set_country_flag"), ("on_disabled", "remove_country_flag")):
        ensure(fields(edict, handler) == [block(assign(effect, FLAG))], handler)

    all_hulls = definitions(shipped, "ship_sizes")
    hulls = {key: body for key, body in all_hulls.items() if key.startswith(PREFIX)}
    originals = definitions(source, "ship_sizes")
    ensure(set(hulls) == {PREFIX + h for h in SLOTS}, "Hull inventory")
    ensure(all_hulls.keys() - hulls.keys() == SLOTS.keys(), "Standard hull override inventory")
    override_path = "common/ship_sizes/rb_st_vanilla_hulls.txt"
    ensure({n[1] for n in shipped[override_path]} == SLOTS.keys(), "Standard hull override file")
    for path, nodes in source.items():
        if Path(path).parent.name == "ship_sizes" and any(n[1] in SLOTS for n in nodes):
            ensure(path < override_path, f"Standard hull override must load after {path}")
    for key, body in hulls.items():
        base = key.removeprefix(PREFIX)
        original = originals[base]
        standard = all_hulls[base]
        if base in ("military_station_small", "ion_cannon"):
            standard = stock_rules_view(standard)
            body = stock_rules_view(body)
        omit = {"entity", "use_ai_design_role_from", "use_shipnames_from", "potential_country"}
        stock_body = copy_node(body, {key: base}) if base in CITADELS else body
        ensure(except_fields(stock_body, omit) == except_fields(original, omit), key)
        stock_gate = fields(original, "potential_country") or [block()]
        enabled = assign("has_country_flag", FLAG)
        reverse = assign("NOT", block(assign("has_country_flag", FLAG)))
        ensure(fields(body, "potential_country") == [block(*stock_gate[0][1], enabled)], key)
        ensure(fields(standard, "potential_country") == [block(*stock_gate[0][1], reverse)], base)
        ensure(except_fields(standard, {"potential_country"}) == except_fields(original, {"potential_country"}), base)
        for field in omit - {"potential_country"}:
            default = base + "_entity" if field == "entity" else base
            ensure(scalar(body, field) == (scalar(original, field) or default), f"{key}/{field}")

    sections = definitions(shipped, "section_templates", True)
    originals_for_sections = {scalar(b, "key"): b for _, _, b in source_objects(source, "section_templates")
                              if any(h.strip('"') in SLOTS for h in fields(b, "ship_size"))}
    ensure(len(sections) == 43 and set(sections) == {"RB_ST_" + k for k in originals_for_sections}, "Section inventory")
    slot_keys = {s + "_utility_slots" for s in ("small", "medium", "large", "aux")}
    for key, body in sections.items():
        original = originals_for_sections[key.removeprefix("RB_ST_")]
        size = scalar(body, "ship_size").removeprefix(PREFIX)
        ensure(fields(body, "ship_size") == [PREFIX + size] and scalar(original, "ship_size") == size, key)
        ensure(except_fields(original, slot_keys | {"key", "ship_size", "fits_on_slot"}) ==
               except_fields(body, slot_keys | {"key", "ship_size", "fits_on_slot"}), key)
        hull_slots, = fields(hulls[PREFIX + size], "section_slots")
        positions = {item[1].strip('"') for item in hull_slots[1]}
        ensure(fields(body, "fits_on_slot") == [p for p in fields(original, "fits_on_slot") if p.strip('"') in positions], key)
        for pos in fields(body, "fits_on_slot"):
            actual = {k.removesuffix("_utility_slots"): int(scalar(body, k)) for k in slot_keys if fields(body, k)}
            ensure(actual == SLOTS[size][pos.strip('"')], f"{key}: {actual}")

    all_parts = definitions(shipped, "component_templates", True)
    parts = {key: body for key, body in all_parts.items() if key.startswith("RB_ST_")}
    originals_for_parts = {scalar(b, "key"): b for _, _, b in source_objects(source, "component_templates") if scalar(b, "key")}
    triggers = definitions(source, "scripted_triggers")
    triggers.update(definitions(shipped, "scripted_triggers"))
    verify_citadels(shipped, source, all_parts, originals_for_parts, mod, game, pif)
    classes = {size: scalar(originals[size], "class") for size in SLOTS}
    sizes_with_reactors = set()
    for base, stock in originals_for_parts.items():
        key = "RB_ST_" + base
        copy = parts.get(key)
        gate = (fields(stock, "potential") or [block()])[0]
        for size, ship_class in classes.items():
            wanted = stock_size_gate(gate, size, ship_class, triggers)
            existing = stock_size_gate(gate, PREFIX + size, ship_class, triggers)
            if base in all_parts:
                runtime_gate, = fields(all_parts[base], "potential")
                existing = stock_size_gate(runtime_gate, PREFIX + size, ship_class, triggers)
            available = (stock_size_gate(fields(copy, "potential")[0], PREFIX + size, ship_class, triggers)
                         if copy else False)
            if copy:
                ensure(stock_size_gate(fields(copy, "potential")[0], size, ship_class, triggers) is False,
                       f"Ordinary {size} can use {key}")
            if wanted is not False:
                ensure(wanted in (existing, available), f"Missing {base} for {size}")
                if scalar(stock, "component_set") == "power_core" and available is not False:
                    sizes_with_reactors.add(size)
            if available is not False:
                ensure(available == wanted and existing is False, f"Incorrect copied gate: {key} on {size}")
            if size in CITADELS and scalar(stock, "size") in {"large", "point_defence", "extra_large", "strike_craft"}:
                if wanted is False:
                    ensure(existing is False and available is False, f"Unexpected citadel weapon: {key}")
    ensure(sizes_with_reactors == set(SLOTS), "Missing hull-specific power cores")
    ensure(len(parts) == 304, "Review the reference equipment inventory")
    reactor_count = 0
    for key, body in parts.items():
        base = key.removeprefix("RB_ST_")
        original = originals_for_parts[base]
        differences = {"key", "potential", "upgrades_to"}
        if scalar(original, "component_set") == "power_core":
            stock_power, = fields(original, "power")
            ensure(stock_power in globals_, f"{key}: undefined stock power {stock_power}")
            ensure(fields(body, "power") == [f"@[ {stock_power[1:]} * 2 ]"], f"{key}: expected double output")
            differences.add("power")
            reactor_count += 1
        if base in snapshot["weapons"]:
            row = snapshot["weapons"][base]
            for stat in ("power", "range", "accuracy", "tracking", "armor_damage", "shield_damage", "hull_damage",
                         "size_damage_factor", "armor_penetration", "shield_penetration", "military_power_multiplier"):
                ensure(scalar(body, stat) == row[stat], f"{key}/{stat}")
                differences.add(stat)
            ensure(scalar(body, "total_fire_time") == row["cooldown"], key)
            for stat in ("windup", "damage"):
                limits, = fields(body, stat)
                ensure(all(scalar(limits, end) == row[end + "_" + stat] for end in ("min", "max")), key)
            differences.update({"windup", "damage", "total_fire_time"})
            if scalar(body, "type") == "missile":
                for stat in (k for k in row if k.startswith("missile_")):
                    ensure(scalar(body, stat) == row[stat], f"{key}/{stat}")
                    differences.add(stat)
        ensure(except_fields(body, differences) == except_fields(original, differences), f"{key} source mismatch")
        target = scalar(original, "upgrades_to")
        if target:
            ensure(scalar(body, "upgrades_to") == "RB_ST_" + target and "RB_ST_" + target in parts, f"{key} upgrade")

    ensure(reactor_count == 104, "Review the reference reactor inventory")
    actions = definitions(shipped, "on_actions")
    source_actions = definitions(source, "on_actions")
    checks = definitions(shipped, "scripted_triggers")
    killers = [k for k, b in parts.items() if scalar(b, "type") == "planet_killer"]
    for key in killers:
        base = key.removeprefix("RB_ST_")
        rule = "can_destroy_planet_with_"
        ensure(checks[rule + key] == block(assign(rule + base, "yes")) and rule + base in triggers, key)
        for name, body in source_actions.items():
            if name == "on_destroy_planet_with_" + base or name.startswith("on_destroy_planet_with_" + base + "_"):
                ensure(actions[name.replace(base, key)] == body, name)
    level = definitions(shipped, "starbase_levels")["rb_st_starbase_level_juggernaut"]
    stock = definitions(source, "starbase_levels")["starbase_level_juggernaut"]
    ensure(except_fields(level, {"ship_size"}) == except_fields(stock, {"ship_size"}) and
           scalar(level, "ship_size") == "rb_st_juggernaut", "Mobile shipyard")

    largest_section = max(sum(layout.values()) for hull in SLOTS.values() for layout in hull.values())
    columns = (largest_section + 4) // 5
    ui = (mod / "interface/ship_designer.gui").read_text("utf-8-sig")
    section = ui.split('name = "section_instance_entry"', 1)[1]
    grid = section.split('name = "utility_slots"', 1)[1].split("containerWindowType", 1)[0]
    ensure(f"max_slots_horizontal = {columns}" in grid, "Designer horizontal bounds")
    sizes = [int(v) for v in re.findall(r"slotSize\s*=\s*\{\s*width\s*=\s*(\d+)", grid)]
    bounds = [int(v) for v in re.findall(r"position\s*=\s*\{\s*x\s*=\s*(-?\d+)", grid)]
    ensure(sizes == [44, 49, 56] and bounds == [-((columns - 5) * width // 2) for width in sizes],
           "Designer left bounds at the supported UI scales")
    required = set(hulls) | set(parts) | set(sections) | {k + "_plural" for k in hulls} | {k + "_DESC" for k in parts}
    required.update({"edict_rb_st_planned_economy", "edict_rb_st_planned_economy_desc"})
    required.update("rb_st_deep_space_citadel_0" + suffix for suffix in ("", "_DESC", "_MEGASTRUCTURE_DETAILS"))
    required.update(hull.replace("starbase_", "rb_st_starbase_level_", 1) for hull in CITADELS)
    for language, vanilla in snapshot["localization"].items():
        loc = {}
        for path in (mod / "localisation" / language).glob("*.yml"):
            ensure(path.read_bytes().startswith(codecs.BOM_UTF8), str(path))
            lines = path.read_text("utf-8-sig").splitlines()
            ensure(lines[0] == "l_" + language + ":", str(path))
            for line in lines[1:]:
                match = re.fullmatch(r'\s+([^:]+):\s*"(.+)"', line)
                ensure(match and match[1] not in loc, str(path) + " " + line)
                loc[match[1]] = match[2]
        ensure(required <= loc.keys(), f"{language} missing {required - loc.keys()}")
        verify_display_names(parts, hulls, sections, language, vanilla, loc)
        strings = vanilla | loc
        expected_title = ("Soviet " + vanilla["dsc_name"] if language == "english" else
                          loc["rb_st_soviet_feminine"] + " " + vanilla["dsc_name"].lower())
        site_title = resolved_name("rb_st_deep_space_citadel_0", strings)
        ensure(site_title == expected_title, f"{language}: citadel construction menu")
        for hull, stage in zip(CITADELS, ("I", "II", "III"), strict=True):
            ensure(resolved_name(PREFIX + hull, strings) == f"{site_title} {stage}", f"{language}: {hull}")
        for name, value in loc.items():
            for ref in re.findall(r"\$([^$]+)\$", value):
                ensure(ref in vanilla or ref in loc, f"{language} {name}: unknown {ref}")

    print(f"{len(hulls)} hull pairs including both three-stage citadel construction paths, {len(sections)} sections, {len(parts)} components "
          f"including {reactor_count} double-output reactors, {len(killers)} planet killers, "
          f"{len(actions)} destruction actions, both localizations and edict handlers verified.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--mod", type=Path, default=REPO / "RB_ST/mod")
    verify(cli.parse_args().mod, json.loads((WORK / "sources.json").read_text("utf-8")))
