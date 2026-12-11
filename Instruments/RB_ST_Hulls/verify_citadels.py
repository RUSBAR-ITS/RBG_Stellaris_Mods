"""Check the stock and Soviet Deep Space Citadel construction and upgrade paths."""

from pathlib import Path

from build import CITADELS, CITADEL_SITE, FLAG, PREFIX, PROFILE_DATA, assign, block, copy_node, fields, scalar, source_objects


def require(condition, message):
    if not condition:
        raise ValueError(message)


def stock_rules_view(body):
    """Remove paired extensions, rejecting unpaired checks or bonuses before comparison with vanilla."""
    result = []
    for entry in body[1]:
        if isinstance(entry, str):
            result.append(entry)
            continue
        _, key, op, value = entry
        if key == "OR" and len(value[1]) == 2:
            stock, soviet = value[1]
            if (isinstance(stock, list) and stock[1] in ("has_starbase_size", "is_ship_size", "is_megastructure_type")
                    and stock[3] in (*CITADELS, CITADEL_SITE) and soviet == [*stock[:3], PREFIX + stock[3]]):
                result.append(stock)
                continue
        if key.startswith("shipsize_rb_st_starbase_deep_space_citadel_"):
            expected = ["=", key.replace("shipsize_rb_st_", "shipsize_", 1), op, value]
            require(result and result[-1] == expected, f"Unpaired citadel bonus {key}")
            continue
        if key.startswith("shipsize_starbase_deep_space_citadel_"):
            require(["=", key.replace("shipsize_", "shipsize_rb_st_", 1), op, value] in body[1], key)
        if key in ("has_starbase_size", "is_ship_size", "is_megastructure_type"):
            require(value not in (*CITADELS, CITADEL_SITE), f"Stock-only citadel check: {entry}")
        result.append(["=", key, op, stock_rules_view(value) if isinstance(value, list) else value])
    return block(*result)


def verify_citadels(shipped, source, all_parts, originals, mod, game, pif):
    def objects(dataset, directory):
        return {key: body for _, key, body in source_objects(dataset, directory)}

    for path, names in PROFILE_DATA["selected_objects"].items():
        directory = Path(path).parent.name
        stock = objects({path: source[path]}, directory)
        installed = objects(shipped, directory)
        for name in names:
            require(stock_rules_view(installed[name]) == stock[name], f"{name}: stock rule mismatch")
            if directory == "buildings":
                hooks = fields(installed[name], "inline_script")
                require(hooks and all((pif / "common/inline_scripts" / (hook.strip('"') + ".txt")).is_file()
                                      for hook in hooks), f"{name}: missing PIF inline script")
                require([i for i in installed[name][1] if i[1] != "triggered_desc"] ==
                        [i for i in stock[name][1] if i[1] != "triggered_desc"], f"{name}: PIF building settings changed")

    levels = objects(source, "starbase_levels")
    levels.update(objects(shipped, "starbase_levels"))
    sites = objects(shipped, "megastructures")
    triggers = objects(shipped, "scripted_triggers")
    hulls = objects(shipped, "ship_sizes")
    stock_site = objects(source, "megastructures")[CITADEL_SITE]
    cap_key = "rb_st_citadel_capacity_after_sites"
    remaining = objects(shipped, "script_values")[cap_key]
    both_sites = block(assign("OR", block(assign("is_megastructure_type", CITADEL_SITE),
                                           assign("is_megastructure_type", PREFIX + CITADEL_SITE))))
    require(remaining == block(assign("base", "0"), assign("add", "from.modifier:deep_space_citadel_limit_add"),
        assign("complex_trigger_modifier", block(assign("trigger", "count_system_megastructure"),
            assign("parameters", block(assign("limit", both_sites))), assign("mode", "subtract")))), "Pending site capacity")
    for switch_on in (False, True):
        family = PREFIX if switch_on else ""
        flag = assign("has_country_flag", FLAG)
        enabled = flag if switch_on else assign("NOT", block(flag))
        site = sites[family + CITADEL_SITE]
        require(fields(site, "potential") == [block(*fields(stock_site, "potential")[0][1], enabled)], "Site availability")
        shared = [i for i in site[1] if i[1] not in {"possible", "potential", "starbase"}]
        require(shared == [i for i in stock_site[1] if i[1] not in {"possible", "potential", "starbase"}], "Site definition")
        possible, = fields(site, "possible")
        expected = copy_node(fields(stock_site, "possible")[0], {"from.modifier:deep_space_citadel_limit_add": "value:" + cap_key})
        require(possible == expected, "Stock system limit or placement changed")
        level = scalar(site, "starbase")
        for stage, hull in enumerate(CITADELS, 1):
            vanilla_level = f"starbase_level_deep_space_citadel_{stage}"
            require(level == family + vanilla_level, "Upgrade crossed citadel families")
            base = levels[vanilla_level]
            current = levels[level]
            require(scalar(current, "ship_size") == family + hull, f"{level}: hull")
            require(fields(hulls[family + hull], "potential_country") == [block(enabled)],
                    f"{family + hull}: design availability must follow the edict even with an existing station or site")
            require([i for i in current[1] if i[1] not in {"ship_size", "next_level"}] ==
                    [i for i in base[1] if i[1] not in {"ship_size", "next_level"}], f"{level}: stock level mismatch")
            level = scalar(current, "next_level")
        require(not level, "Stage III must end the upgrade chain")

    soviet_sizes = block(*(assign("is_ship_size", PREFIX + hull) for hull in CITADELS))
    require(triggers["rb_st_is_soviet_citadel_size"] == block(assign("OR", soviet_sizes)), "Citadel weapon exclusion")
    exclusions = {key for key in all_parts if not key.startswith("RB_ST_")}
    expected = {key for key, body in originals.items() if scalar(body, "size") == "large" and
                any(scalar(gate, "ship_uses_starbase_components") == "no" for gate in fields(body, "potential"))}
    require(exclusions == expected and len(exclusions) == 8, "Stock turret weapon inventory")
    for key in exclusions:
        original, actual = originals[key], all_parts[key]
        expected_gate = block(*fields(original, "potential")[0][1], assign("rb_st_is_soviet_citadel_size", "no"))
        require(fields(actual, "potential") == [expected_gate] and
                [i for i in actual[1] if i[1] != "potential"] == [i for i in original[1] if i[1] != "potential"], key)

    sprite = (mod / "interface/rb_st_citadels.gfx").read_text("utf-8-sig")
    require('name = "GFX_rb_st_deep_space_citadel_0_build_icon"' in sprite and
            (game / sprite.split('textureFile = "')[1].split('"')[0]).is_file(), "Missing citadel construction icon")
