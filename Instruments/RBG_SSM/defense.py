"""Defense design references, combined quotes and paid delivery for the 4K editor."""
from sources import GAME, PROFILE, WORK_4K, fields, one, parse_text, project, source, syntax
from equipment import body, cached, children, gear_resources
from economy import order_resources
from records import assign, branch, check
from orders import need, HEADER, PREFIX, block, compare, define, val
from panel import SMALL, TILE, ROW, GROUP_HEIGHT, ref
from platform_parts import RATES

EDIT = "rbg_ssm_editable = yes"

P = "rbg_ssm_"
D = "4k_df_"
A = PREFIX+"df_"
TAB = "has_country_flag = "+A+"tab"
ACTIVE = EDIT+" "+TAB
LIMIT = 73
ROWS = range(1, LIMIT+1)
KINDS = (("military_station_small", 1, "ship_size_military_station"), ("ion_cannon", 8, "ship_stats_damage"))


def target(key):
    return "event_target:"+A+key


def clear(key):
    return branch("exists = "+target(key), "clear_global_event_target = "+A+key)


def clear_pair(key):
    return clear(key)+" "+clear("unit_"+key)


def save(key):
    return "save_global_event_target_as = "+A+key


def transfer(src, dst):
    return block(target(src)+"?", [save(dst)])


def present(rec):
    return "is_variable_set = "+P+rec+"_arms "+check(rec+"_arms", ">", 0)


def copy_rows():
    # Only the exact design reference identifies a target. The ordinal is a display hint.
    lines = [assign("$DST$_arms", P+"$SRC$_arms")]
    for j in ROWS:
        lines.append(branch(check("$SRC$_arms", ">=", j), " ".join([
            transfer(f"$SRC$_{j}", f"$DST$_{j}"),
            branch(f"is_variable_set = {P}$SRC$_ordinal{j}", assign(f"$DST$_ordinal{j}", P+f"$SRC$_ordinal{j}"))+
            " else = { "+assign(f"$DST$_ordinal{j}", j)+" }",
            assign(f"$DST$_goal{j}", P+f"$SRC$_goal{j}")])))
    return [*(clear_pair(f"$DST$_{j}") for j in ROWS), assign("$DST$_arms", 0),
            block("if", [block("limit", [present("$SRC$")]), *lines])]


def valid(link):
    return "exists = "+target(link)+" "+block("count_owned_design", ["count = 1", block("limit", [
        "has_ship_owner_type = country", "is_same_value = "+target(link),
        "OR = { is_ship_size = military_station_small is_ship_size = ion_cannon }"])])


def matches(link):
    return "exists = design design = { is_same_value = "+target(link)+" }"


def has_unit(link):
    ship = target("unit_"+link)
    return "exists = "+target(link)+" exists = "+ship+" "+block(ship+"?", [matches(link)])


def find_unit(link):
    # Search the empire for a name source. Local counts always come from the starbase fleet.
    unit = "unit_"+link
    # A missing or mismatched sample requires a new search even when the design exists.
    return block("if", [block("limit", ["exists = "+target(link), block("NAND", [has_unit(link)])]),
                        clear(unit), block("random_owned_ship", [block("limit", [matches(link)]), save(unit)])])


def clear_catalog():
    return ["clear_variables = "+A+"cat_", clear("pick"),
            *(clear_pair(f"cat{weight}_{j}") for _, weight, _ in KINDS for j in ROWS)]


def catalog():
    lines = clear_catalog()
    for kind, weight, _ in KINDS:
        count = D+f"cat_n{weight}"
        lines.append(assign(count, 0))
        place = [branch("exists = prev "+block("prev?", [check(count, "=", j)]),
                        save(f"cat{weight}_{j}"), j > 1) for j in ROWS]
        lines.append(block("every_owned_design", [
            block("limit", ["has_ship_owner_type = country", "is_ship_size = "+kind]),
            block("prev", [assign(count, 1, "change")]), *place]))
        lines.extend(find_unit(f"cat{weight}_{j}") for j in ROWS)
    return lines


def editing():
    yield define("df_catalog", catalog())
    yield define("df_samples", [branch(check("$REC$_arms", ">=", j), find_unit(f"$REC$_{j}")) for j in ROWS])
    yield define("df_close", ["remove_country_flag = "+A+"tab", "clear_variables = "+A+"view_", *clear_catalog(),
                             *(clear_pair(f"d_{j}") for j in ROWS)])
    match = []
    append = []
    shift = []
    for j in ROWS:
        link = f"d_{j}"
        test = f"exists = {target(link)} "+block(target("pick")+"?", ["is_same_value = "+target(link)])
        match.append(branch(test, assign(f"d_goal{j}", 1, "change"), j > 1))
        append.append(branch(check("d_arms", "=", j), " ".join([
            transfer("pick", link), assign(f"d_goal{j}", 1), assign(f"d_ordinal{j}", P+"d_arm_index")]), j > 1))
        actions = [clear_pair(link), f"clear_variable = {P}d_goal{j}", f"clear_variable = {P}d_ordinal{j}"]
        if j < LIMIT:
            actions.append(branch(check("d_arms", ">", j), " ".join([
                transfer(f"d_{j+1}", link), assign(f"d_goal{j}", P+f"d_goal{j+1}"),
                assign(f"d_ordinal{j}", P+f"d_ordinal{j+1}")])))
        shift.append(branch(check("d_arm_pick", "<=", j)+" "+check("d_arms", ">=", j), " ".join(actions)))
    dirty = "set_country_flag = rbg_ssm_dirty"
    yield define("df_add", [block("if", [block("limit", [valid("pick")]), *match,
        block("else_if", [block("limit", [check("d_arms", "<", LIMIT)]),
                          assign("d_arms", 1, "change"), *append]), dirty]), clear("pick")])
    yield define("df_remove", [*shift, assign("d_arms", 1, "subtract"), dirty])


def room():
    # At the row limit the catalog may still increase a target already in the draft.
    selected = [block("AND", ["exists = "+target(f"d_{j}"), "is_same_value = "+target(f"d_{j}")]) for j in ROWS]
    return define("df_room", [block("OR", [check("d_arms", "<", LIMIT),
        block(target("$LINK$")+"?", [block("OR", selected)])])])


def count_value(test):
    return block("complex_trigger_modifier", ["trigger = count_owned_ship", "mode = add",
                 block("parameters", [block("limit", [test])])])


def additional_levels():
    """Resolve the six playable station hulls and their native equipment slots."""
    result = {}
    for kind, spec in PROFILE["defense"]["additional"].items():
        _, entries = source(spec["levels"], work=WORK_4K)
        for n, entry in enumerate(entries, 1):
            size = fields(entry)["ship_size"]
            if size != spec["prefix"]+str(n) or n > 3:
                raise ValueError("Unexpected level "+size)
            slots = {k: sum(len(row[3][1]) for row in children(entry, k+"_slots"))
                     for k in ("module", "building")}
            result[size] = dict(kind=kind, cannon=n >= spec["cannon_from"], **slots)
    if len(result) != 6:
        raise ValueError("Expected three levels per additional station type")
    return result


def inputs(items, additional=None):
    # Read the same ordered JSON representation as the ordinary equipment catalog.
    profile = PROFILE["defense"]
    # Project only direct fields. Unrelated ship definitions contain inline scripts.
    needed = set(profile["levels"]) | {kind for kind, _, _ in KINDS}
    paths = list(profile["sizes"])
    if additional:
        needed.update(additional)
        paths.extend(s["sizes"] for s in profile["additional"].values())
    sizes = {}
    for path in paths:
        doc = parse_text((GAME / path).read_text("utf-8-sig"), syntax, path, role="template")
        for node in doc.items:
            if getattr(getattr(node, "key", None), "raw", None) in needed:
                sizes[node.key.raw] = [project(field, path) for field in node.value.items
                                       if getattr(getattr(field, "key", None), "raw", None) in
                                       ("modifier", "class", "size_multiplier", "base_buildtime")]
    sizes = cached("all_defense_sizes" if additional else "defense_sizes", sizes)
    constants = {row[1]: row[3] for row in source(profile["variables"], work=WORK_4K)[1]}
    capacity = "starbase_defense_platform_capacity_add"
    levels = {}
    for level in [*profile["levels"], *(additional or {})]:
        modifier = one(sizes[level], "modifier")
        levels[level] = int(fields(modifier)[capacity])
    extra = {}
    for d in items:
        for key in ("station_modifier", "triggered_station_modifier"):
            blocks = children(d.node, key)
            if not any(capacity in fields(b) for b in blocks):
                continue
            condition = ""
            if key == "triggered_station_modifier":
                blocks = [b for b in blocks if capacity in fields(b)]
                potentials = {body(b, "potential") for b in blocks}
                # Both mutually exclusive rampart variants grant the same number of slots.
                if d.name == "archaeo_rampart" and potentials == {
                        "owner? = { NOT = { has_ascension_perk = ap_archaeoengineers } }",
                        "owner? = { has_ascension_perk = ap_archaeoengineers }"}:
                    pass
                elif additional and d.kind == "module" and d.name.startswith("orbital_ring_") and len(blocks) == 1:
                    condition = body(blocks[0], "potential")
                    if not condition or "holding_orbital_assembly_complex" not in condition:
                        raise ValueError("Unexpected ring capacity condition for "+d.name)
                else:
                    raise ValueError("Review conditional capacity for "+d.name)
            amount, = {int(fields(b)[capacity]) for b in blocks}
            if d.code in extra:
                raise ValueError("Multiple capacity sources for "+d.name)
            extra[d.code] = (d.kind, amount, condition)
    days = {}
    for kind, weight, _ in KINDS:
        hull = {k: one(sizes[kind], k)[3] for k in ("class", "size_multiplier", "base_buildtime")}
        if hull["class"] != "shipclass_military_station" or int(hull["size_multiplier"]) != weight:
            raise ValueError("Review defense class and weight for "+kind)
        duration = hull["base_buildtime"]
        days[weight] = int(constants.get(duration, duration))
    return levels, extra, days


def values(levels, extra, days):
    # The economic category belongs to the paying empire. Read the local class
    # adjustment on the station ship, never through modifier: on the starbase.
    for tag, categories in (("unit", ("starbase_defenses_build", "ship_military_station_small")),
                            ("cannon", ("starbase_defenses_build",))):
        yield define("df_"+tag+"_cost_factor", ["base = 1",
                     "add = owner.modifier:shipclass_military_station_build_cost_mult",
                     "add = ship.modifier:shipclass_military_station_build_cost_mult",
                     *("add = owner.modifier:"+name+"_cost_mult" for name in categories)])
        for r in RATES:
            yield define("df_"+tag+"_factor_"+r, ["base = 0", "add = "+val("df_"+tag+"_cost_factor"),
                         *(f"add = owner.modifier:{name}_{r}_cost_mult" for name in categories), "min = 0"])
    yield define("gear_duration", ["base = 0", "add = "+val("final_days", "$REC$"), "ceiling = yes"])
    yield define("df_tab_duration", ["base = 0", "add = "+A+"d_work", "ceiling = yes"])
    yield define("df_duration", ["base = 0", "add = "+A+"$REC$_work",
                                 "add = "+val("final_days", "$REC$"), "ceiling = yes"])
    yield define("df_have", ["base = 0", count_value("exists = design design = { is_same_value = event_target:$REF$ }")])
    yield define("df_used", ["base = 0", count_value("is_ship_size = ion_cannon"), "mult = 8",
                             count_value("is_ship_size = military_station_small")])
    # The ship is not the starbase scope. Record its readings separately, never stack
    # them on top of the same local sources obtained from the hull and installed items.
    yield define("df_level", ["base = 0", *(block("modifier", ["has_starbase_size = "+name,
                  f"add = {amount}"]) for name, amount in levels.items())])
    for kind in ("module", "building"):
        parts = ["base = 0"]
        for code, (category, amount, condition) in extra.items():
            if category == kind:
                base = (["base = 0", block("modifier", [condition, f"add = {amount}"])]
                        if condition else [f"base = {amount}"])
                yield define(f"df_slots_{code}", [*base, "mult = "+val(f"have_{code}")])
                parts.append("add = "+val(f"df_slots_{code}"))
        yield define("df_"+kind, parts)
    for scope in ("owner", "ship"):
        for suffix in ("add", "mult"):
            yield define(f"df_{scope}_{suffix}", ["base = 0",
                         f"add = {scope}.modifier:starbase_defense_platform_capacity_{suffix}"])
    yield define("df_factor", ["base = 1", "add = "+val("df_owner_mult")])
    yield define("df_limit", ["base = 0", *("add = "+val("df_"+part)
                 for part in ("level", "module", "building", "owner_add")),
                 "mult = "+val("df_factor"), "min = 0", "ceiling = yes"])
    yield define("df_fraction", ["base = 0", "add = trigger:used_defense_platform_capacity_percent"])
    for kind, weight, _ in KINDS:
        rate = f"df_rate{weight}"
        yield define(rate, ["base = 0", "add = "+val("class_rate"),
                            "add = ship.modifier:shipclass_military_station_build_speed_mult",
                            f"add = owner.modifier:shipsize_{kind}_build_speed_mult",
                            f"add = ship.modifier:shipsize_{kind}_build_speed_mult"])
        # The queue divides per order at engine precision, before multiplying by count.
        yield define(f"df_work{weight}", [f"base = {days[weight]}",
                     block("modifier", [compare(val(rate), ">", 0), "divide = "+val(rate)])])


def have(link):
    return "fleet.value:"+A+"have|REF|"+A+link+"|"


def result_name(rec, name):
    return D+rec+"_"+name


def projection(days, items, additional=None):
    # Compute in starbase scope. $REC$ is either d or the saved record s1 ... s10.
    rec = "$REC$"
    resources = gear_resources(items)
    cannon = "has_starbase_size = starbase_citadel"
    if additional:
        cannon = block("OR", [cannon, *("has_starbase_size = "+size for size, info in additional.items()
                                       if info["cannon"])])
    def key(field):
        return result_name(rec, field)
    def put(field, value, op="set"):
        return assign(key(field), value, op)
    def field(name):
        return P+key(name)
    readings = ("level", "module", "building", "owner_add", "owner_mult", "ship_add", "ship_mult")
    live = ("limit", "fraction", "rate1", "rate8")
    capacity = ["is_variable_set = "+field(k) for k in ("used", "limit")]
    inputs = [*capacity, "is_variable_set = "+field("fraction")]
    # A button preview can inspect limits after the temporary draft has been cleared.
    consistent = [*inputs, "is_variable_set = "+field("difference"),
                  check(key("difference"), ">", -0.5), check(key("difference"), "<", 0.5),
                  check(key("limit"), ">=", field("used"))]
    lines = [put("used", "fleet."+val("df_used")),
             *(put(k, val("df_"+k)) for k in readings + live),
             put("n1", 0), put("n8", 0), put("days", 0), put("work", 0), put("paused", 0),
             put("mismatch", 1),
             block("if", [block("limit", inputs), put("difference", field("fraction")),
                          put("difference", field("limit"), "multiply"), put("difference", field("used"), "subtract")]),
             block("if", [block("limit", consistent), put("mismatch", 0)]),
             put("extra", 0), put("invalid", 0), put("skip", 0), put("citadel", 0),
             branch(cannon, put("citadel", 1))]
    mirror = ["used", "extra", "after", "invalid", "skip", "short", "mismatch",
              "days", "work", "paused", *readings, *live]
    fresh = ["OR = { AND = { "+cannon+" "+check(key("citadel"), "=", 1)+
             " } AND = { NOT = { "+cannon+" } "+check(key("citadel"), "=", 0)+" } }",
             block("AND", [*capacity, compare("fleet."+val("df_used"), "=", field("used"))]),
             *(block("AND", ["is_variable_set = "+field(k), compare(val("df_"+k), "=", field(k))]) for k in live)]
    # The service hull changes the native occupancy fraction at completion.
    # Check the real fleet, saved revision and each design again there.
    plan = fresh[:2] + [compare(val("df_limit"), "=", field("limit"))]
    links = []
    for j in ROWS:
        link = rec+f"_{j}"
        qty = f"owner.rbg_ssm_{rec}_goal{j}"
        due, built, weight = f"due{j}", f"have{j}", f"weight{j}"
        active = "exists = owner "+block("owner?", [check(rec+"_arms", ">=", j)])
        correct = "exists = owner "+block("owner?", [valid(link)])
        gun = target(link)+"? = { is_ship_size = ion_cannon }"
        skip = gun+" NOT = { "+cannon+" }"
        missing = "is_variable_set = "+field(built)+" "+check(key(built), "<", qty)
        calc = [put(built, have(link)), put(weight, 1), branch(gun, put(weight, 8)),
                block("if", [block("limit", [missing]),
                    branch(skip, put("skip", 1)+" "+put(f"skip{j}", 1)),
                    block("else", [put(due, qty), put(due, field(built), "subtract"),
                                   branch(check(key(weight), "=", 8), put("n8", field(due), "change"))+
                                   " else = { "+put("n1", field(due), "change")+" }",
                                   put("units", field(due)), put("units", field(weight), "multiply"),
                                   put("extra", field("units"), "change")])])]
        lines.append(block("if", [block("limit", [active]), put(due, 0), put(weight, 0), put(built, 0), put(f"skip{j}", 0),
                                  block("if", [block("limit", [correct]), *calc]),
                                  block("else", [put("invalid", 1)])]))
        mirror.extend((due, built, weight, f"skip{j}"))
        links.append(block("if", [block("limit", [check(rec+"_arms", ">=", j)]), valid(link)]))
        plan.append(block("if", [block("limit", [active]), "is_variable_set = "+field(built),
                                  check(key(built), "=", have(link))]))
    if additional:
        missing_tech = check(key("n8"), ">", 0)+" owner = { NOT = { has_technology = tech_titans } }"
        lines.append(branch(missing_tech, put("invalid", 1)))
        plan.append(block("OR", [check(key("n8"), "=", 0), "owner = { has_technology = tech_titans }"]))
    for weight, duration in days.items():
        count = f"n{weight}"
        lines.append(block("if", [block("limit", [check(key(count), ">", 0)]),
            put("subtotal", field(count)), put("subtotal", duration, "multiply"),
            put("days", field("subtotal"), "change"),
            block("if", [block("limit", [check(key(f"rate{weight}"), ">", 0)]),
                         put("subtotal", val(f"df_work{weight}")), put("subtotal", field(count), "multiply"),
                         put("work", field("subtotal"), "change")]),
            block("else", [put("paused", 1)])]))
    lines.extend([put("short", 0),
                  block("if", [block("limit", capacity), put("after", field("used")),
                               put("after", field("extra"), "change")]),
                  block("if", [block("limit", [*capacity, "is_variable_set = "+field("after"),
                               check(key("limit"), ">", 0), check(key("after"), ">", field("limit"))]),
                               put("short", 1)])])
    mirror.extend(("n1", "n8", "priced", "adjusted", "base_days", "duration"))
    lines += [put("base_days", val("base_days", rec)), put("base_days", field("days"), "change"),
              put("duration", val("df_duration", rec)), put("priced", 1), put("adjusted", 1)]
    for weight, tag in ((1, "unit"), (8, "cannon")):
        count = "n"+str(weight)
        ready = "owner = { is_variable_set = "+PREFIX+tag+"_ready "+check("4k_"+tag+"_ready", "=", 1)+" }"
        charge = [check(key(count), ">", 0), ready]
        base, net, verify = [], [], []
        for r in RATES:
            raw, final = tag+"_base_"+r, tag+"_net_"+r
            rate, factor = tag+"_"+r, tag+"_factor_"+r
            mirror.extend((raw, final))
            lines += [put(raw, 0), put(final, 0)]
            base += [put(rate, "owner."+PREFIX+rate), put(raw, field(rate)), put(raw, field(count), "multiply")]
            net += [put(factor, val("df_"+factor)), put(final, field(rate)),
                    put(final, field(factor), "multiply"), put(final, field(count), "multiply")]
            verify += [check(key(rate), "=", "owner."+PREFIX+rate),
                       block("if", ["limit = { exists = ship }", compare(val("df_"+factor), "=", field(factor))])]
        lines += [block("if", [block("limit", charge), *base, block("if", ["limit = { exists = ship }", *net])]),
                  branch(check(key(count), ">", 0)+" NOT = { "+ready+" }", put("priced", 0))]
        fresh.append(block("if", [block("limit", [check(key(count), ">", 0)]),
                                  block("OR", [block("AND", [ready, *verify]),
                                               "NOT = { "+ready+" } NOT = { is_variable_set = "+field(tag+"_alloys")+" }"])]))
    lines.append(branch(check(key("priced"), "=", 0), put("adjusted", 0)))
    lines.append(branch("NOT = { exists = ship }", put("adjusted", 0)))
    for group, source in (("base", "base"), ("net", "final")):
        for r in order_resources(items):
            name = group+"_"+r
            gear = "gear_"+name
            mirror.extend((gear, name))
            lines += [put(gear, val(source+"_"+r, rec) if r in resources else 0), put(name, field(gear))]
            if r in RATES:
                lines += [put(name, field("unit_"+name), "change"), put(name, field("cannon_"+name), "change")]
            if r in resources:
                fresh.append(compare(val(source+"_"+r, rec), "=", field(gear)))
    lines += [put("gear_days", val("final_days", rec))]
    fresh.append(compare(val("final_days", rec), "=", field("gear_days")))
    yield define("df_compute", lines)
    # Use one common copy for the editor's country and for the ship used by construction localization.
    yield define("df_mirror", [branch("exists = prev prev? = { is_variable_set = "+field(name)+" }",
                                      assign(D+"$DST$_"+name, "prev."+field(name))) for name in mirror])
    # Derive the editor-only subtotal from the two freshly computed type totals.
    tab = [assign(D+"view_tab_duration", "prev."+val("df_tab_duration"))]
    for group in ("base", "net"):
        for r in RATES:
            subtotal = D+"view_tab_"+group+"_"+r
            tab += [assign(subtotal, P+D+"view_unit_"+group+"_"+r),
                    assign(subtotal, P+D+"view_cannon_"+group+"_"+r, "change")]
    yield define("df_draft", ["clear_variables = "+A+"d_", A+"compute = { REC = d }",
        block("owner", [A+"samples = { REC = d }", "clear_variables = "+A+"view_", A+"mirror = { REC = d DST = view }", *tab]), "clear_variables = "+A+"d_"])
    yield define("df_quote", ["clear_variables = "+A+rec+"_",
        block("ship?", ["clear_variables = "+A+rec+"_"]),
        block("if", [block("limit", ["exists = owner", block("owner?", [present(rec)])]),
                     block("owner", [A+"samples = { REC = "+rec+" }"]),
                     A+"compute = { REC = "+rec+" }", put("rev", "owner.rbg_ssm_"+rec+"_revision"),
                     block("ship?", [A+"mirror = { REC = "+rec+" DST = "+rec+" }"])])])
    yield define("df_links", links)
    yield define("df_plan", [*("is_variable_set = "+field(k) for k in ("rev", "difference", "mismatch")),
                             check(key("rev"), "=", "owner.rbg_ssm_"+rec+"_revision"),
                             block("owner", [A+"links = { REC = "+rec+" }"]), *plan])
    yield define("df_fresh", [A+"plan = { REC = "+rec+" }", *fresh[2:]])


def header(e):
    e.button(D+"equipment", 352, 42, 117, 30, A+"equipment_text", "remove_country_flag = "+A+"tab",
             EDIT, TAB)
    e.button(D+"defense", 474, 42, 101, 30, "STARBASE_DEFENSES_TAB",
             "set_country_flag = "+A+"tab "+A+"catalog = yes", EDIT, "NOT = { "+TAB+" }")
    e.button(D+"recalculate", 580, 42, 207, 30, A+"recalculate_text",
             PREFIX+"unit_recalculate = yes", EDIT, tip=A+"recalculate_tip")


def design_name(e, row, link, fallback, *, draft=False):
    # A design can identify a ship, but it is not a localization scope for GetName.
    cases = []
    if draft:
        cases.append(("NAND = { "+valid(link)+" }", A+"reselect"))
    name = e.dynamic(row+"_name", "["+target("unit_"+link)+".GetDesignName]")
    cases.append((has_unit(link), name))
    e.define(row+"_design", cases, fallback)
    return e.dynamic(row+"_text", ref(row+"_design"))


def catalog_header(e, side):
    hull, weight, _ = KINDS[side]
    x = 12+392*side
    key = D+f"catalog{weight}"
    e.label(key+"_bg", x, 81, 384, 294, "", ACTIVE, gfx=TILE)
    heading = e.dynamic(key+"_caption", "$"+hull+"_plural$   §Y"+ref(D+f"cat_n{weight}")+"§!")
    e.label(key, x+9, 82, 366, 30, heading, ACTIVE, left=True)
    e.label(key+"_empty", x+8, 190, 365, 40, P+"minus",
            ACTIVE+" "+check(D+f"cat_n{weight}", "=", 0), transparent=True)


def catalog_rows(e, side):
    hull, weight, _ = KINDS[side]
    symbol = A+("platform" if side == 0 else "gun")
    for j in ROWS:
        link = f"cat{weight}_{j}"
        row = D+link
        y = (j-1)*ROW
        show = ACTIVE+" "+check(D+f"cat_n{weight}", ">=", j)+" exists = "+target(link)
        fallback = e.dynamic(row+"_fallback", f"${hull}$ $rbg_ssm_head_index${j} · $"+A+"unnamed$")
        name = design_name(e, row, link, fallback)
        e.label(row+"_icon", 2, y+1, 55, 62, symbol, show, transparent=True, font=SMALL)
        e.label(row+"_title", 60, y+1, 255, 62, name, show, left=True, font=SMALL, multiline=True, tip=name)
        action = " ".join([clear("pick"), transfer(link, "pick"), assign("d_arm_index", j), A+"add = yes"])
        allow = valid(link)+" "+A+"room = { LINK = "+link+" }"
        e.button(row+"_add", 325, y+16, 32, 32, P+"plus", action, show, allow, tip=name)


def selected(e):
    before_titles = len(e.gui)
    actions = []
    for j in ROWS:
        row, link = D+f"row{j}", f"d_{j}"
        y = (j-1)*ROW
        show = ACTIVE+" "+check("d_arms", ">=", j)
        weight = D+f"view_weight{j}"
        gun = check(weight, "=", 8)
        e.define(row+"_kind", [(gun, "ion_cannon")], "military_station_small")
        e.define(row+"_icon", [(gun, A+"gun"), (check(weight, "=", 1), A+"platform")])
        fallback = e.dynamic(row+"_fallback", ref(row+"_kind")+" $rbg_ssm_head_index$"+
                             ref(f"d_ordinal{j}")+" · $"+A+"unnamed$")
        title = design_name(e, row, link, fallback, draft=True)
        # The scroll owner measures the full row through the title, even on the last page.
        e.label(row+"_label", 83, y+1, 423, 62, title, show, left=True, font=SMALL, multiline=True, tip=title)
        start = len(e.gui)
        e.label(row+"_strip", 0, y, 752, ROW-1, "", show, gfx=TILE, transparent=True)
        e.label(row+"_type", 4, y+1, 74, 62, e.dynamic(row+"_symbol", ref(row+"_icon")), show, transparent=True)
        goal = "d_goal$ROW$"
        remove = assign("d_arm_pick", "$ROW$")+" "+A+"remove = yes"
        dirty = " set_country_flag = rbg_ssm_dirty"
        minus = branch(check(goal, ">", 1), assign(goal, 1, "subtract")+dirty)+" else = { "+remove+" }"
        e.button(row+"_minus", 518, y+15, 34, 34, P+"minus", minus, show, row=j)
        e.label(row+"_qty", 555, y+15, 75, 34, e.dynamic(row+"_amount", "§Y"+ref(f"d_goal{j}")+"§!"),
                show, transparent=True)
        e.button(row+"_plus", 633, y+15, 34, 34, P+"plus", assign(goal, 1, "change")+dirty,
                 show, check(weight, ">", 0)+" "+valid(link), row=j)
        e.button(row+"_delete", 711, y+15, 34, 34, P+"cross", remove, show, tip="REMOVE", row=j)
        actions.extend(e.gui[start:])
        del e.gui[start:]
    # Split the graphics at the same viewport origin. Only the outer list scrolls.
    body = "\n".join(actions).replace("\n", "\n\t")
    # Draw the dark row backgrounds before the direct title controls.
    e.gui.insert(before_titles, f'''containerWindowType = {{
    name = "{A}selection_layer"
    position = {{ x = 0 y = 0 }}
    size = {{ width = {e.px(752)} height = {e.px(GROUP_HEIGHT)} }}
    clipping = no
    {body}
}}''')


def preview_rows(e):
    for j in ROWS:
        row = D+f"plan{j}"
        show = ACTIVE+" "+check("d_arms", ">=", j)
        y = (j-1)*34
        title = P+D+f"row{j}_text"
        e.label(row+"_title", 6, y, 388, 33, title, show, left=True, multiline=True, font=SMALL, tip=title)
        counts = "   /   ".join("§"+color+ref(key)+"§!" for color, key in (
            ("Y", f"d_goal{j}"), ("W", D+f"view_have{j}"), ("G", D+f"view_due{j}")))
        e.label(row+"_counts", 398, y, 160, 33, e.dynamic(row+"_values", counts), show, transparent=True, font=SMALL)
        e.define(row+"_reason", [(check(D+f"view_weight{j}", "=", 0), A+"lost"),
                                (check(D+f"view_skip{j}", "=", 1), A+"needs_citadel"),
                                (check(D+f"view_due{j}", "=", 0), PREFIX+"present")])
        e.label(row+"_status", 564, y, 189, 33, e.dynamic(row+"_note", ref(row+"_reason")), show, font=SMALL)


def time_text(number, adjusted):
    return ("$"+A+"base_time$ §Y"+number("base_days")+"§! $DAYS$   ·   $"+A+"effort$ "+adjusted)


def diagnostics(e):
    def read(key):
        return "§Y"+ref(D+"view_"+key)+"§!"
    parts = ["§H$MOD_STARBASE_DEFENSE_PLATFORM_CAPACITY_ADD$§!  ≈"+read("limit"),
             "$"+A+"tier$ "+read("level")+"   $STARBASE_MODULES$ "+read("module")+
             "   $STARBASE_BUILDINGS$ "+read("building"),
             "§H$"+A+"bonuses$§!", "$OWNER$   "+read("owner_add")+" / "+read("owner_mult"),
             "$"+A+"ship_reading$   "+read("ship_add")+" / "+read("ship_mult"),
             "$"+A+"native$ "+read("fraction"), ref(D+"discrepancy"),
             "$"+A+"precision$"]
    return e.dynamic(D+"readings", r"\n".join(parts))


def price_text(e, prefix, name, number, choose, subtotal=False):
    result = []
    combined = RATES if subtotal else order_resources(e.items)
    for group, flag, label in (("base", "priced", "TECH_BASE_COST"), ("net", "adjusted", PREFIX+"final")):
        amounts = []
        zero = []
        for r in combined:
            key = ("tab_" if subtotal else "")+group+"_"+r
            text = e.dynamic(name+key+"_sum", " £"+r+"£ §Y"+number(key)+"§!")
            amounts.append(choose(key, [(check(prefix+key, ">", 0), text)]))
            zero.append(check(prefix+key, "=", 0))
        amounts.append(choose(group+"_zero", [(" ".join(zero), "rbg_ssm_digit_0")]))
        line = e.dynamic(name+group+"_price", "".join(amounts))
        result.append("$"+label+"$  "+choose(group+"_show", [(check(prefix+flag, "=", 1), line)], A+"unpriced"))
    if subtotal:
        return result
    partial = choose("partial", [(check(prefix+"priced", "=", 0), A+"partial")])
    details = []
    for tag, label in (("gear", A+"equipment_text"), ("unit", "military_station_small_plural"),
                       ("cannon", "ion_cannon_plural")):
        row = []
        resources = combined if tag == "gear" else RATES
        for r in resources:
            key = tag+"_net_"+r
            text = e.dynamic(name+key+"_sum", " £"+r+"£ §Y"+number(key)+"§!")
            row.append(choose(key, [(check(prefix+key, ">", 0), text)]))
        line = e.dynamic(name+tag+"_price", r"\n$"+label+"$  "+"".join(row))
        condition = block("OR", [check(prefix+tag+"_net_"+r, ">", 0) for r in resources])
        details.append(choose(tag+"_show", [(condition, line)]))
    return *result, partial, "".join(details)


def summary(e):
    caption = e.dynamic(D+"target_count", "§H$STARBASE_DEFENSES_TAB$§!   §Y"+ref("d_arms")+f" / {LIMIT}§!")
    overflow = "OR = { "+check(D+"cat_n1", ">", LIMIT)+" "+check(D+"cat_n8", ">", LIMIT)+" }"
    e.define(D+"caption", [(overflow, A+"overflow")], caption)
    e.label(D+"heading_bg", 12, 382, 776, 32, "", ACTIVE, gfx=TILE)
    e.label(D+"heading", 13, 382, 219, 32, e.dynamic(D+"caption_text", ref(D+"caption")), ACTIVE,
            font=SMALL, tip=A+"overflow_tip")
    for key, x, width, name in (("units", 13, 78, A+"points"), ("project", 95, 423, "SHIP_DESIGN"),
                                ("goal", 530, 183, P+"head_quantity")):
        e.label(D+key, x, 416, width, 26, name, ACTIVE, font=SMALL, left=key == "project")
    e.label(D+"empty", 12, 573, 776, 65, A+"select", ACTIVE+" "+check("d_arms", "=", 0), transparent=True)
    e.label(D+"preview_bg", 12, 774, 776, 167, "", ACTIVE, gfx=TILE)
    e.label(D+"columns", 410, 775, 160, 24, P+"4k_columns", ACTIVE, font=SMALL)
    e.define(D+"warning", [(check(D+"view_invalid", "=", 1), A+"reselect"),
                           (check(D+"view_skip", "=", 1), A+"citadel"),
                           (check(D+"view_short", "=", 1), A+"short")])
    e.define(D+"max", [(check(D+"view_limit", ">", 0), e.dynamic(D+"limit", " / ≈"+ref(D+"view_limit")))],
             A+"unknown_limit")
    seats = "$"+A+"capacity$  §Y"+ref(D+"view_used")+" → "+ref(D+"view_after")+"  (+"+ref(D+"view_extra")+")§!"+ref(D+"max")
    mismatch = check(D+"view_mismatch", "=", 1)
    e.define(D+"discrepancy", [(mismatch, A+"conflict")], A+"reservation")
    e.define(D+"flag", [(mismatch, A+"check_limit")])
    e.dynamic(D+"calendar", "§G"+ref(D+"view_duration")+"§! $DAYS$")
    e.define(D+"tab_adjusted", [(check(D+"view_paused", "=", 1), PREFIX+"paused")],
             e.dynamic(D+"tab_calendar", "§G"+ref(D+"view_tab_duration")+"§! $DAYS$"))
    time = time_text(lambda k: ref(D+"view_days"), ref(D+"tab_adjusted"))
    e.define(D+"total_adjusted", [(block("OR", [check(D+"view_paused", "=", 1), check("d_paused", "=", 1)]),
                                   PREFIX+"paused")], A+"calendar")
    total_time = time_text(lambda k: ref(D+"view_"+k), ref(D+"total_adjusted"))
    tip = diagnostics(e)
    line = seats+ref(D+"flag")
    e.label(D+"usage", 233, 382, 554, 32, e.dynamic(D+"seats", line), ACTIVE, font=SMALL, tip=tip)
    e.label(D+"notice", 13, 775, 396, 24, e.dynamic(D+"notice_text", ref(D+"warning")), ACTIVE, font=SMALL)
    e.label(D+"estimate", 12, 941, 776, 21, e.dynamic(D+"duration", time),
            ACTIVE, font=SMALL, tip=A+"defense_tip")
    def choose(key, cases, default="BLANK_STRING"):
        e.define(D+"price_"+key, cases, default)
        return ref(D+"price_"+key)
    base, net, partial, breakdown = price_text(e, D+"view_", D+"price_", lambda k: ref(D+"view_"+k), choose)
    e.label(D+"partial", 571, 775, 216, 24, e.dynamic(D+"partial_text", partial), ACTIVE,
            font=SMALL, tip=A+"partial_tip")
    e.dynamic(D+"price_detail", "$"+A+"technology$"+r"\n"+total_time+r"\n"+base+r"\n"+net+breakdown+r"\n"+partial)
    price_tip = e.dynamic(D+"defense_tip", "$"+A+"price_detail$"+r"\n$"+tip+"$")
    def tab_choose(key, cases, default="BLANK_STRING"):
        return choose("defense_"+key, cases, default)
    base, net = price_text(e, D+"view_", D+"tab_price_", lambda k: ref(D+"view_"+k), tab_choose, True)
    for key, y, line in (("base", 963, base), ("net", 985, net)):
        e.label(D+"cost_"+key, 12, y, 776, 21, e.dynamic(D+"cost_"+key+"_text", line),
                ACTIVE, font=SMALL, tip=price_tip)


def tooltip(e, n, equipment):
    rec, tip = f"s{n}", f"4k_tip_{n:02}_df_"
    prefix = D+rec+"_"
    def number(key):
        return "[This."+P+prefix+key+"]"

    def choose(key, cases, other="BLANK_STRING"):
        e.define(tip+key, cases, other)
        return "[This."+P+tip+key+"]"

    rows = []
    for j in ROWS:
        link = f"{rec}_{j}"
        quantity = f"[This.Owner.rbg_ssm_{rec}_goal{j}]"
        sample = e.dynamic(tip+f"sample{j}", "["+target("unit_"+link)+".GetDesignName]")
        fallback = e.dynamic(tip+f"unknown{j}", "$rbg_ssm_head_index$[This.Owner.rbg_ssm_"+
                             rec+f"_ordinal{j}] · $"+A+"unnamed$")
        name = choose(f"name{j}", [(has_unit(link), sample)], fallback)
        cases = [("NOT = { is_variable_set = "+P+prefix+f"due{j}"+" }", "BLANK_STRING")]
        for kind, weight, _ in KINDS:
            text = r"\n$"+kind+"$ «"+name+"» ×"+quantity+", $"+PREFIX+"tip_build$ "+number(f"due{j}")
            condition = check(prefix+f"due{j}", ">", 0)+" "+check(prefix+f"weight{j}", "=", weight)
            cases.append((condition, e.dynamic(tip+kind+str(j), text)))
        rows.append(choose("row"+str(j), cases))
    work = r"\n§H$STARBASE_DEFENSES_TAB$§!"+"".join(rows)
    work += r"\n$"+A+"capacity$ "+number("used")+" → "+number("after")+" (+"+number("extra")+")"
    work += choose("limit", [(check(prefix+"limit", ">", 0),
                             e.dynamic(tip+"bound", " / ≈"+number("limit")))], A+"unknown_limit")
    work += choose("fraction", [(check(prefix+"mismatch", "=", 1), A+"tip_conflict")])
    adjusted = choose("adjusted", [(check(prefix+"paused", "=", 1), PREFIX+"paused")],
                      e.dynamic(tip+"calendar", "§G"+number("duration")+"§! $DAYS$"))
    base, net, partial, breakdown = price_text(e, prefix, tip+"price_", number, choose)
    more = choose("work", [(check(prefix+"extra", ">", 0), e.dynamic(tip+"list", work))])
    more += choose("skip", [(check(prefix+"skip", "=", 1), A+"tip_skip")])
    more += choose("short", [(check(prefix+"short", "=", 1), A+"tip_short")])
    eq = choose("equipment", [("owner = { "+check(rec+"_n", ">", 0)+" }",
                             e.dynamic(tip+"gear", r"\n§H$"+A+"equipment_text$§!  $"+equipment+"$"))])
    totals = "$"+A+"technology$  "+partial+r"\n"+time_text(number, adjusted)+r"\n"+base+r"\n"+net+breakdown
    details = e.dynamic(tip+"details", totals+more+eq)
    remaining = "OR = { "+need("module", rec)+" "+need("building", rec)+" }"
    ready = "starbase = { "+A+"fresh = { REC = "+rec+" } }"
    met = (check(prefix+"extra", "=", 0)+" "+check(prefix+"skip", "=", 0)+
           " starbase = { NOT = { "+remaining+" } }")
    summary = choose("contents", [(met, PREFIX+"met")], details)
    return e.dynamic(tip+"summary", choose("status", [
        ("owner = { NOT = { "+A+"links = { REC = "+rec+" } } }", A+"reselect"),
        (check(prefix+"invalid", "=", 1), PREFIX+"quote_refresh"),
        (ready, e.dynamic(tip+"body", summary))], PREFIX+"quote_refresh"))


def delivery():
    # Only the completed service hull can reach this starbase effect.
    rec = "s$SLOT$"
    prefix = D+rec+"_"
    failed = "4k_job_failed"
    lines = [assign(failed, 0)]
    for j in ROWS:
        link = rec+"_"+str(j)
        due = prefix+"due"+str(j)
        expected = "owner.rbg_ssm_"+rec+"_goal"+str(j)
        actual = have(link)
        build = block("while", ["count = "+P+due, block("fleet", [
            block("create_ship", ["name = random", "design = "+target(link), "graphical_culture = owner"])])])
        verify = block("if", ["limit = { NOT = { "+compare(actual, "=", expected)+" } }",
                              assign(failed, 1), PREFIX+"report = { REASON = df_failed }"])
        lines.append(block("if", [block("limit", [check(failed, "=", 0),
            "is_variable_set = "+P+due, check(due, ">", 0)]), build,
            assign("4k_job_actual", actual),
            block("owner", [assign("4k_log_slot", "$SLOT$"), assign("4k_log_expected", expected.removeprefix("owner.")),
                            assign("4k_log_actual", "prev."+PREFIX+"job_actual"),
                            fr'log = "RBG_SSM_4K: order=\\[This.rbg_ssm_4k_log_slot] row {j} expected=\\[This.rbg_ssm_4k_log_expected] actual=\\[This.rbg_ssm_4k_log_actual]"',
                            "clear_variables = "+PREFIX+"log_"]),
            "clear_variable = "+PREFIX+"job_actual",
            verify]))
    return define("deliver", lines)


def retotal(items):
    # Only equipment changed. Combine the two tab subtotals before rounding once.
    view = D+"view_"
    lines = [assign(view+"base_days", "rbg_ssm_d_base_days"),
             assign(view+"base_days", P+view+"days", "change"),
             assign(view+"duration", val("df_edit_duration"))]
    for group, source in (("base", "base"), ("net", "final")):
        for resource in gear_resources(items):
            name = group+"_"+resource
            lines.extend([assign(view+"gear_"+name, P+"d_"+source+"_"+resource),
                          assign(view+name, P+view+"gear_"+name)])
            if resource in RATES:
                lines.append(assign(view+name, P+view+"tab_"+name, "change"))
    return define("df_retotal", lines)


def generate(write, items, additional=None):
    levels, extra, days = inputs(items, additional)
    *steps, links, plan, fresh = projection(days, items, additional)
    numbers = list(values(levels, extra, days))
    if additional:
        numbers.append(define("df_edit_duration", ["base = 0", "add = rbg_ssm_d_final_days",
                                                    "add = "+A+"view_work", "ceiling = yes"]))
        steps.append(retotal(items))
    for folder, contents in (("scripted_effects", [*editing(), *steps, delivery()]),
                             ("scripted_triggers", [room(), links, plan, fresh, define("df_present", [present("$REC$")])]), ("script_values", numbers)):
        write("common/"+folder+"/rbg_ssm_4k_defense.txt", HEADER+"\n\n".join(contents)+"\n")
