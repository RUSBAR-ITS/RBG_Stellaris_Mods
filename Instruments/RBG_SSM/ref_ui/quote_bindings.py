"""Station-side saved quote bindings. Keep row, registry and resource loops independent."""

from dictionary import NS, RULES
from editor_bindings import ACCOUNTS, accounts, shared_template
from registry_bindings import RESOURCES, SLOTS


def assign(key, source):
    return f"\tset_variable = {{ which = {NS}{key} value = {source} }}"


def same(key, source):
    field = NS+"q$N$_"+key
    return (f"\tis_variable_set = {field}\n"
            f"\tcheck_variable_arithmetic = {{ which = {source} value = {field} }}")


def quote_bindings(items):
    effects, triggers = [], []

    def group(lines, name, body):
        lines.extend([shared_template(name), *body, "}"])

    def batch(name, param):
        return [f"\t{NS}{name} = {{ N = $N$ {param} = {i} }}" for i in SLOTS]

    group(triggers, "saved_prices", (
        f"\t{NS}whole = {{ FIELD = {NS}r$R$_price_{u} MIN = 0 }}" for u in RESOURCES))
    group(triggers, "saved_priced", [
        "\tOR = {", *(f"\t\tcheck_variable = {{ which = {NS}r$R$_price_{u} value > 0 }}"
                      for u in RESOURCES), "\t}"])
    # A paid quote carries a historical limit. Use today's station, holdings
    # and country bonuses for the queue signal, once per station refresh.
    queue = [assign("scan_bonus", 0)]
    for row in items.values():
        if int(row["capacity"]):
            count = f"value:{NS}have|KIND|{row['kind']}|KEY|{row['key']}|"
            queue.extend([f"\tif = {{ limit = {{ {row['capacity_rule']} = yes }}",
                          assign("scan_term", count),
                          f"\tmultiply_variable = {{ which = {NS}scan_term value = {row['capacity']} }}",
                          f"\tchange_variable = {{ which = {NS}scan_bonus value = {NS}scan_term }}", "\t}"])
    queue.extend([assign("scan_limit", f"value:{NS}defense_limit|HULL|{NS}scan_hull|BONUS|{NS}scan_bonus|"),
                  assign("scan_queued", 0),
                  f"\tif = {{ limit = {{ is_variable_set = {NS}scan_limit check_variable = {{ which = {NS}scan_limit value > 0 }} }}",
                  assign("scan_queued", f"value:{NS}defense_fraction"),
                  f"\tmultiply_variable = {{ which = {NS}scan_queued value = {NS}scan_limit }}",
                  f"\tsubtract_variable = {{ which = {NS}scan_queued value = {NS}scan_used }}", "\t}"])
    group(effects, "scan_saved", [
        f"\tclear_variables = {NS}scan_", f"\tclear_variables = {NS}ui_",
        assign("work_hull", 0), f"\t{NS}defense_levels = yes",
        assign("scan_hull", NS+"work_hull"), f"\tclear_variable = {NS}work_hull",
        assign("scan_used", f"fleet.value:{NS}defense_used"), *queue,
        assign("scan_rate1", f"value:{NS}defense_speed|SIZE|military_station_small|"),
        assign("scan_rate8", f"value:{NS}defense_speed|SIZE|ion_cannon|"),
        f"\tif = {{ limit = {{ {NS}cannon_level = yes }}",
        assign("ui_supports_gun", 1), "\t}",
        *(f"\t{NS}scan_design = {{ R = {r} }}" for r in SLOTS)])

    # Pass gear subtotals to the same bill as the draft. Influence is gear-only
    # and stays in qN. The other ten columns are written back after finish_bill.
    gear = {x for _, x in accounts()}
    inputs = ["ok", "reason", "base_days", "work"]
    read = [assign("v_gear_"+k, NS+"q$N$_"+k) for k in inputs]
    totals = [*inputs, "days", "priced", "extra", "used", "limit", "fraction",
              "n1", "n8", "rate1", "rate8"]
    for a in ("unit", "cannon"):
        totals.extend((a+"_days", a+"_work"))
        totals.extend(f"{a}_{k}_{u}" for k in ("base", "factor", "net") for u in RESOURCES)
    for u in RESOURCES:
        for stage in ("base", "net"):
            key = stage+"_"+u
            read.append(assign("v_gear_"+key, NS+"q$N$_"+key if u in gear else 0))
            totals.append(key)
    group(effects, "read_saved", [*read, *batch("saved_row", "J")])
    publish = [assign("q$N$_"+k, NS+"v_"+k) for k in totals]
    checks, capacity = [], []
    group(triggers, "same_saved_rows", [*batch("same_saved_row", "J"), *batch("same_saved_design", "R")])

    def capture(key, source, dest):
        publish.append(assign("q$N$_"+key, source))
        dest.append(same(key, source))

    # Recheck installed bonuses outside the template as well. A changed ring
    # holding can change their contribution without changing installed counts.
    for code, row in items.items():
        if int(row["capacity"]):
            capture(f"installed{code}", f"value:{NS}have|KIND|{row['kind']}|KEY|{row['key']}|", capacity)
    for flag, dest in (("ring_bonus", capacity), ("crystal_cost", checks)):
        publish.extend([assign("q$N$_"+flag, 0), f"\tif = {{ limit = {{ {NS}{flag} = yes }}",
                        assign("q$N$_"+flag, 1), "\t}"])
        dest.extend([f"\tis_variable_set = {NS}q$N$_{flag}", f"\tif = {{ limit = {{ {NS}{flag} = yes }}",
                     f"\t\tcheck_variable = {{ which = {NS}q$N$_{flag} value = 1 }} }}",
                     f"\telse = {{ check_variable = {{ which = {NS}q$N$_{flag} value = 0 }} }}"])
    group(triggers, "same_capacity_inputs", capacity)

    for a, x in accounts():
        checks.append(same(f"{a}_factor_{x}", f"value:{NS}factor|A|{a}|X|{x}|"))
    for kind in ACCOUNTS:
        for k in ("time", "speed"):
            capture(kind+"_"+k, f"value:{NS}{k}|KIND|{kind}|", checks)
    for b, a, size in ((1, "unit", "military_station_small"), (8, "cannon", "ion_cannon")):
        checks.append(f"\tif = {{ limit = {{ check_variable = {{ which = {NS}q$N$_n{b} value > 0 }} }}")
        checks.append(same(f"rate{b}", f"value:{NS}defense_speed|SIZE|{size}|"))
        checks.extend(same(f"{a}_factor_{u}", f"value:{NS}{a}_factor|U|{u}|") for u in RESOURCES)
        checks.append("\t}")
    group(effects, "publish_saved", [f"\t{NS}saved_result = {{ N = $N$ }}", *publish, *batch("publish_row", "J")])
    group(triggers, "same_economy", checks)

    # Slot numbers are literal so a guard cannot accidentally read a different
    # family, a different editor selection, or an unbound template parameter.
    hulls = [h for family in RULES["levels"].values() for h in family]
    group(triggers, "same_hull", [
        "\tOR = {",
        *(f"\t\tAND = {{ has_starbase_size = {h} check_variable = {{ which = {NS}q$N$_hull value = {cap} }} }}"
          for h, cap in zip(hulls, RULES["capacity"], strict=True)), "\t}"])
    for n in SLOTS:
        family = (n-1)//10
        station = ("is_orbital_ring = no is_space_citadel = no is_normal_starbase = yes",
                   "is_orbital_ring = yes", "is_orbital_ring = no is_space_citadel = yes")[family]
        group(triggers, f"same_quote_s{n}", [
            "\texists = owner", "\texists = ship", "\texists = fleet", "\t"+station,
            f"\towner = {{ {NS}saved_header = {{ N = {n} MAX = {(77,63,18)[family]} }} }}",
            f"\tis_variable_set = {NS}q{n}_rev",
            f"\tcheck_variable = {{ which = {NS}q{n}_rev value = owner.{NS}s{n}_rev }}",
            f"\t{NS}same_hull = {{ N = {n} }}",
            f"\t{NS}same_equipment_s{n} = yes",
            f"\t{NS}same_saved_defense = {{ N = {n} }}",
            f"\t{NS}same_economy = {{ N = {n} }}"])
    for folder, lines in (("scripted_effects", effects), ("scripted_triggers", triggers)):
        yield f"common/{folder}/{NS}quote_bindings.txt", "\n".join(lines)
