"""Describe REF catalog operations and explain actual station quote results."""

from dictionary import NS, RULES
from editor_bindings import shared_template


# Country fields contain a short-lived reason ID. Station tests run during the
# preview, never in a tooltip. A local failure cannot disable a template item.
LOCAL = {
    9: "artists", 16: "ring_level", 17: "system_limit", 18: "fauna", 19: "curators",
    23: "colony", 26: "rift", 27: "system_limit", 30: "stars", 33: "ice",
    35: "neighbor", 39: "minerals", 41: "nebula", 45: "empire_limit",
    48: "salvagers", 49: "wormhole", 50: "dyson", 67: "traders", 68: "colony",
    **{code: f"habitat_{code}" for code in range(70, 75)},
    100: "special_colony", 104: "special_colony", 108: "slave_colony",
    109: "planet_limit_109", 110: "psi_colony", 111: "resort",
}

REQUIREMENTS = {
    9: "artist_rights", 15: "citadel", 16: "fortress", 17: "system_limit",
    19: "curator_rights", 27: "system_limit", 28: "citadel", 34: "ideology",
    35: "sovereignty", 38: "system_limit", 48: "salvage_rights", 49: "beacon",
    68: "system_limit", 100: "government", 104: "government", 108: "aristocracy",
    109: "planet_limit", 110: "psi", 111: "processing",
}


def station(condition):
    return f"event_target:{NS}focus = {{ {condition} }}"


def is_set(field):
    return f"is_variable_set = {NS}{field}"


def check(field, number, op="="):
    return f"check_variable = {{ which = {NS}{field} value {op} {number} }}"


def local_reasons(code):
    if code in (16, 68):
        yield station(f"is_orbital_ring = yes {NS}ring_system_limit_{code} = no"), "system_limit"
    if code in (100, 104, 108, 110, 111):
        yield station(f"{NS}ring_planet_limit_{code} = no"), f"planet_limit_{code}"
    if code == 100:
        yield station(f"{NS}ring_capital_100 = no"), "capital"
    if code == 49:
        yield station("solar_system = { OR = { has_star_flag = shroudwalker_enclave_system "
                      "any_fleet_in_system = { exists = owner owner = { "
                      "has_country_flag = shroudwalker_enclave_country } } } }"), "shroud"
    if code == 50:
        yield station("solar_system = { is_star_class = sc_black_hole }"), "black_hole"
    if code == 67:
        yield station("solar_system = { NOT = { any_fleet_in_system = { "
                      "has_fleet_flag = trader_enclave_station } } }"), "trader_station"
    yield "", LOCAL[code]


def requirements(code):
    # The general requirements have already failed. Isolate the limiting clause.
    if code in (9, 16, 17, 19, 27, 34, 38, 48, 49, 68):
        yield station("has_starbase_size = starbase_outpost"), "starport"
    if code in (16, 68):
        yield station(f"is_orbital_ring = no {NS}ring_system_limit_{code} = no"), "system_limit"
        yield station("is_orbital_ring = no solar_system = { count_starbase_buildings = { "
                      "type = communications_jammer count > 1 include_being_constructed = yes } }"), "jammers"
    if code == 38:
        yield station("owner = { NOT = { has_country_flag = mercenary_enclave_bought_mercenary_garrison } }"), "mercenaries"
    if code == 49:
        yield station("NOT = { OR = { AND = { exists = event_target:shroudwalker_enclave_country "
                      "event_target:shroudwalker_enclave_country = { has_country_flag = shroud_beacon@prev.owner } } "
                      "owner = { has_country_flag = shroud_beacon } } }"), "beacon_rights"
    yield "", REQUIREMENTS.get(code, "starport")


def gear_reasons(code, items):
    for pair in RULES["incompatible"]:
        if code not in pair:
            continue
        other = pair[1] if pair[0] == code else pair[0]
        yield is_set(f"pass_pos{other}"), f"conflict_{other}"
        item = items[other]
        yield station(f"has_starbase_{item['kind']} = {item['key']}"), f"installed_{other}"
        if code in (64, 65):
            # The failed vanilla storm test covers stations AND planetary centers.
            key = item["key"]
            yield station("solar_system = { NOT = { any_starbase_in_system = { OR = { "
                          f"has_starbase_building = {key} is_starbase_building_building = {key}"
                          " } } } }"), f"planet_{other}"
    if code in (1, 13, 83, 92, 64, 65):
        other = next(a+b-code for a, b in RULES["incompatible"] if code in (a, b))
        yield "", f"system_{other}"
    elif code == 28:
        yield "", "yards"
    elif code == 40:
        yield "", "anchor"
    elif int(items[code]["prior"]):
        yield "", "needs_" + items[code]["prior"]
    else:
        yield "", "conflict"


def feedback(items):
    """Build one pass for visible or selected cards, independent of slot and row count."""
    reasons, gates, details = {}, {}, set()
    rows = [shared_template("feedback"), f"\tclear_variables = {NS}ui_stop",
            f"\tclear_variables = {NS}ui_diag"]
    for code, item in sorted(items.items()):
        pos, why = f"pass_pos{code}", f"v_why{code}"
        stop, diag = f"ui_stop{code}", f"ui_diag{code}"

        def assign(field, name):
            ident = reasons.setdefault(name, len(reasons) + 1)
            (gates.setdefault(code, set()) if field == stop else details).add(name)
            return f"set_variable = {{ which = {NS}{field} value = {ident} }}"

        def branch(field, cases):
            for i, (test, name) in enumerate(cases):
                action = assign(field, name)
                if test:
                    head = "else_if" if i else "if"
                    rows.append(f"\t\t\t{head} = {{ limit = {{ {test} }} {action} }}")
                else:
                    rows.append("\t\t\t" + ("else = { " + action + " }" if i else action))

        rows.append(f"\tif = {{ limit = {{ OR = {{ {is_set('ui_listed'+str(code))} {is_set(pos)} }} }}")
        # Diagnose an actual conflict before reporting the more general visibility test.
        gear = item["gear"]
        has_gear = gear != NS + "has_count"
        if has_gear:
            failed = station(f"NOT = {{ {gear} = {{ REC = pass }} }}")
            rows.append(f"\t\tif = {{ limit = {{ {failed} }}")
            branch(stop, gear_reasons(code, items))
            rows.append("\t\t}")
        head = "else_if" if has_gear else "if"
        closed = station(item["open"] + " = no")
        hidden_reason = "sovereignty" if code == 35 else "closed"
        rows.append(f"\t\t{head} = {{ limit = {{ {closed} }} {assign(stop, hidden_reason)} }}")
        rows.append(f"\t\tif = {{ limit = {{ {is_set(why)} }}")
        if code in LOCAL:
            rows.append(f"\t\t\tif = {{ limit = {{ {check(why, 10)} }}")
            branch(diag, ((test, "skip_" + key) for test, key in local_reasons(code)))
            rows.append("\t\t\t}")
        rows.append(f"\t\t\tif = {{ limit = {{ OR = {{ {check(why, 4)} {check(why, 21)} }} }}")
        rows.append(f"\t\t\t\tif = {{ limit = {{ {is_set(stop)} }} "
                    f"set_variable = {{ which = {NS}{diag} value = {NS}{stop} }} }}")
        rows.append("\t\t\t\telse = {")
        branch(diag, requirements(code))
        rows.extend(["\t\t\t\t}", "\t\t\t}", "\t\t}"])
        # A checked building always offers removal, even at the limits.
        if item["kind"] == "building":
            rows.append(f"\t\tif = {{ limit = {{ {is_set(pos)} }} clear_variable = {NS}{stop} }}")
        head = "else_if" if item["kind"] == "building" else "if"
        rows.append(f"\t\t{head} = {{ limit = {{ {check('pass_total', 300, '>=')} }} {assign(stop, 'total')} }}")
        rows.append(f"\t\telse_if = {{ limit = {{ NOT = {{ {is_set(pos)} }} {NS}full = yes }} {assign(stop, 'full')} }}")
        rows.append("\t}")
    rows.append("}")
    details.update(set().union(*gates.values()) - {"total", "full"})
    return "\n".join(rows), reasons, gates, details
