"""Bind the native defense list to the thirty saved station records."""

from bindings import selector
from dictionary import NS
from editor_bindings import shared_template
from registry_bindings import RESOURCES, SLOTS

COSTS = (*RESOURCES, "influence")
FAMILIES = ("base", "ring", "deep")


def orders(n):
    ident = f"{n:02}"
    family = FAMILIES[(n - 1) // 10]
    hull = NS + "template_" + ident
    design = NS + "design_" + ident
    section = NS + "section_" + ident
    category = NS + "order_" + ident
    yield "ship_sizes", f"""{hull} = {{
    class = shipclass_military_station
    construction_type = starbase_defenses
    entity = "ion_cannon_entity"
    icon = ship_size_military_station
    map_counter_icon = ship_counter_4
    ship_class_icon_frame = 71
    section_slots = {{ "ship" = {{ locator = "part1" }} }}
    required_component_set = "power_core"
    required_component_set = "sensor_components"
    required_component_set = "combat_computers"
    is_space_station = yes
    is_designable = no
    enable_default_design = no
    available_to_everyone = yes
    auto_upgrade = no
    takes_name_from_ship_design = yes
    uses_name_prefix = no
    components_add_to_cost = no
    size_multiplier = 1
    fleet_slot_size = 1
    combat_size_multiplier = 1
    max_hitpoints = 1
    num_target_locators = 0
    base_buildtime = 21600
    resources = {{
        category = {category}
        cost = {{ alloys = 0 {NS}reserve_{n} = 1 }}
    }}
    potential_construction = {{
        {NS}menu_visible = {{ N = {n} ID = {ident} FAMILY = {NS}menu_{family} }}
    }}
    possible_construction = {{
        {NS}menu_preview = {{ N = {n} ID = {ident} CURRENT = {NS}same_quote_s{n} }}
    }}
}}"""
    yield "section_templates", f"""ship_section_template = {{
    key = "{section}"
    ship_size = {hull}
    fits_on_slot = "ship"
    entity = "ion_cannon_section_entity"
    icon = "GFX_ship_part_core_mid"
    resources = {{ category = ship_sections }}
}}"""
    yield "global_ship_designs", f"""ship_design = {{
    name = "{design}"
    ship_size = {hull}
    section = {{ template = "{section}" slot = "ship" }}
    required_component = "ION_CANNON_ZERO_POINT_REACTOR"
    required_component = "SENSOR_1"
    required_component = "COMBAT_COMPUTER_PLATFORM_ADVANCED"
}}"""
    yield "economic_categories", f"""{category} = {{
    generate_add_modifiers = {{ cost }}
    modifier_category = starbase
}}"""
    for key, target, _ in modifiers(ident):
        yield "static_modifiers", f"{key} = {{ {target} = 1 }}"


def modifiers(ident):
    for x in COSTS:
        yield NS+f"cost_{ident}_{x}", NS+f"order_{ident}_{x}_cost_add", x
    yield NS+"speed_"+ident, f"shipsize_{NS}template_{ident}_build_speed_mult", "DAYS"


def publication():
    yield shared_template("prepare_menu")
    yield f"\tif = {{ limit = {{ {NS}station = yes }}"
    for f, family in enumerate(FAMILIES):
        head = "if" if f == 0 else "else_if"
        yield f"\t\t{head} = {{ limit = {{ {NS}menu_{family} = yes }}"
        yield "\t\t\towner = {"
        for n in range(10*f+1, 10*f+11):
            yield (f'\t\t\t\t{NS}grant_order = {{ HULL = {NS}template_{n:02} '
                   f'DESIGN = "{NS}design_{n:02}" }}')
        yield "\t\t\t}\n\t\t}"
    yield "\t}\n}"
    q = NS+"q$N$_"
    payer = NS+"payer_$N$"
    yield shared_template("menu_clear")
    yield f"\tif = {{ limit = {{ exists = event_target:{payer}@this }} clear_global_event_target = {payer}@this }}"
    yield f"\tship = {{ clear_variables = {q} }}"
    for key, _, _ in modifiers("$ID$"):
        yield f"\t{NS}menu_remove = {{ MOD = {key} }}"
    yield "}"
    yield shared_template("menu_publish")
    yield f"""    if = {{
        limit = {{
            check_variable = {{ which = {q}ok value = 1 }}
            check_variable = {{ which = {q}days value > 0 }}
        }}
        set_variable = {{ which = {q}class value = value:{NS}menu_class }}
        if = {{
            limit = {{ check_variable = {{ which = {q}class value > 0 }} }}
            owner = {{ save_global_event_target_as = {payer}@prev }}
            {NS}menu_speed = {{ N = $N$ }}"""
    for key, _, x in modifiers("$ID$"):
        field = q + ("speed" if x == "DAYS" else "net_"+x)
        yield f"            {NS}menu_amount = {{ MOD = {key} FIELD = {field} }}"
    yield "            ship = {"
    for field in ("module_units", "building_units", "n1", "n8", "days", *("net_"+x for x in COSTS)):
        yield f"                set_variable = {{ which = {q}{field} value = prev.{q}{field} }}"
    yield f"""            }}
        }}
        else = {{
            set_variable = {{ which = {q}ok value = 0 }}
            set_variable = {{ which = {q}reason value = 14 }}
        }}
    }}
}}"""


def menu_bindings():
    groups, labels, selectors = {}, [], []
    for n in SLOTS:
        for folder, text in orders(n):
            groups.setdefault(folder, []).append(text)
        ident = f"{n:02}"
        hull = NS+"template_"+ident
        labels.append(f' {hull}: "$' + NS + f'template$ {(n-1)%10+1:02}"')
        for key in (hull+"_plural", NS+"design_"+ident, NS+"section_"+ident, NS+"order_"+ident):
            labels.append(f' {key}: "$' + hull + '$"')
        for key, target, unit in modifiers(ident):
            labels.append(f' {key}: "$' + hull + '$ \u2014 $' + unit + '$"')
            labels.append(f' mod_{target}: "$' + key + '$"')

        labels.append(f' {NS}completed_{n}: "$' + hull + '$   $' + NS + 'completed_base$"')
        q = NS+f"q{n}_"
        counts = [f"{title} \u00a7Y[This.{q}{field}]\u00a7!" for title, field in (
            ("$STARBASE_MODULES$", "module_units"), ("$STARBASE_BUILDINGS$", "building_units"),
            ("$military_station_small_plural$", "n1"), ("$ion_cannon_plural$", "n8"))]
        costs = []
        for x in COSTS:
            key = NS+f"menu_amount_{n}_{x}"
            rule = NS+f"get_menu_{n}_{x}"
            amount = q+"net_"+x
            guard = f"is_variable_set = {amount} check_variable = {{ which = {amount} value > 0 }}"
            selectors.append(selector(rule, [(guard, key)]))
            labels.append(f' {key}: "  \u00a3{x}\u00a3 \u00a7Y[This.{amount}]\u00a7!"')
            costs.append(f"[This.{rule}]")
        duration = f"\u00a3resource_time\u00a3 \u00a7Y[This.{q}days]\u00a7! $DAYS$"
        lines = ["    ".join(counts[:2]), "    ".join(counts[2:]),
                 "$COST$"+"".join(costs)+"    "+duration, "$"+NS+"order_terms$"]
        labels.append(f' {NS}menu_summary_{n}: "' + "\\n".join(lines) + '"')
    for folder, lines in groups.items():
        yield f"common/{folder}/{NS}orders.txt", "\n\n".join(lines)
    yield f"common/scripted_effects/{NS}menu_bindings.txt", "\n".join(publication())
    yield f"common/scripted_loc/{NS}menu.txt", "\n".join(selectors)
    for lang in ("english", "russian"):
        yield f"localisation/{lang}/{NS}menu_l_{lang}.yml", "l_"+lang+":\n"+"\n".join(labels)
