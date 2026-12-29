"""Generate base and adjusted prices and a station-local queue quote."""
from equipment import gear_resources
from platform_parts import RATES
from records import assign, branch, check


def readings():
    # Compare both scopes in the estimate tooltip without stacking their bonuses.
    for kind in ("module", "building"):
        for column, modifier in (("cost", f"starbase_{kind}s_cost_mult"),
                                 ("time", f"starbase_{kind}_build_time_mult"),
                                 ("speed", f"starbase_{kind}_build_speed_mult")):
            for scope in ("owner", "ship"):
                yield f"read_{kind}_{column}_{scope}", f"{scope}.modifier:{modifier}"


def order_resources(items):
    return [*RATES, *(r for r in gear_resources(items) if r not in RATES)]


def calculations(items):
    from orders import KINDS, block, call, compare, define, val, wanted
    rec = "$REC$"
    def total(key):
        return val(key, rec)

    for name, source in readings():
        yield define(name, ["base = 0", "add = "+source])
    # Keep invalid candidates for rejection details, but never bill them.
    for d in items:
        yield define(f"billable_{d.code}", ["base = 0", block("modifier", [
            call(f"allowed_{d.code}", rec), "add = "+total(f"need_{d.code}")])])
    for kind in KINDS:
        for param in ("speed", "time"):
            yield define(kind+"_"+param, ["base = 1", f"add = owner.modifier:starbase_{kind}_build_{param}_mult"])
        days = ["base = 0"]
        for d in items:
            if d.kind == kind:
                yield define(f"days_{d.code}", ["base = "+str(d.days), "mult = "+total(f"billable_{d.code}")])
                days.append(block("modifier", [wanted(d.code), "add = "+total(f"days_{d.code}")]))
        yield define(kind+"_days", days)
        # A weight modifier supports one arithmetic operation. Guard the division itself.
        active = compare(val(kind+"_speed"), ">", 0)
        yield define(kind+"_adjusted", ["base = 0",
            block("modifier", [active, "add = "+total(kind+"_days")]),
            "mult = "+val(kind+"_time"),
            block("modifier", [active, "divide = "+val(kind+"_speed")]), "min = 0"])
    for tag, suffix in (("base", "days"), ("final", "adjusted")):
        yield define(tag+"_days", ["base = 0", *["add = "+total(k+"_"+suffix) for k in KINDS]])
    for res in gear_resources(items):
        base, final = ["base = 0"], ["base = 0"]
        for kind in KINDS:
            category = "starbase_"+kind+"s"
            subtotal = ["base = 0"]
            for d in items:
                if d.category != category:
                    continue
                for j, (resource, amount, cond) in enumerate(d.costs):
                    if res != resource:
                        continue
                    key = f"price_{d.code}_{j}"
                    yield define(key, [f"base = {amount}", "mult = "+total(f"billable_{d.code}")])
                    subtotal.append(block("modifier", [wanted(d.code), *([cond] if cond else []),
                                                       "add = "+total(key)]))
            if len(subtotal) == 1:
                continue
            part = kind+"_"+res
            yield define(part, subtotal)
            yield define(part+"_factor", ["base = 1", f"add = owner.modifier:{category}_cost_mult",
                                            f"add = owner.modifier:{category}_{res}_cost_mult", "min = 0"])
            yield define(part+"_net", ["base = 0", "add = "+total(part), "mult = "+val(part+"_factor")])
            base.append("add = "+total(part))
            final.append("add = "+total(part+"_net"))
        yield define("base_"+res, base)
        yield define("final_"+res, final)
    yield define("class_rate", ["base = 1", "add = owner.modifier:shipclass_military_station_build_speed_mult"])


def order_tooltip(editor, items, slot):
    """Use the saved order and the hovered station, independent of the editor session."""
    from orders import PREFIX, compare, need, val, ring_skips
    from panel import SKIPS

    rec, quote, tip = f"s{slot}", f"q{slot}_", f"tip_{slot:02}_"

    def ref(key):
        return f"[This.{PREFIX}{key}]"

    def text(key, value):
        return editor.dynamic("4k_"+tip+key, value)

    def lookup(key, choices, default="BLANK_STRING"):
        editor.define("4k_"+tip+key, choices, default)
        return ref(tip+key)

    prices = []
    resources = gear_resources(items)
    for resource in resources:
        amount = text("amount_"+resource, f" £{resource}£ §Y"+ref(quote+resource)+"§!")
        prices.append(lookup(resource, [(check("4k_"+quote+resource, ">", 0), amount)]))
    free = " ".join(check("4k_"+quote+r, "=", 0) for r in resources)
    prices.append(lookup("free", [(free, "rbg_ssm_digit_0")]))

    groups = {}
    for d in items:
        i = d.code
        name = "$"+d.variants[0][0]+"$"
        if len(d.variants) > 1:
            name = lookup(f"name{i}", [("starbase = { "+d.variants[0][3]+" }", d.variants[0][0])],
                          d.variants[1][0])
        # A fully installed unique building takes precedence over the empire limit.
        reason = "empire" if d.empire_unique else SKIPS.get(d.name,
            "habitat" if d.name.startswith("voidlure_") else "system")
        skipped = "starbase = { "+compare(val(f"have_{i}"), "<", f"owner.rbg_ssm_{rec}_qty{i}")
        ring_reasons = []
        if editor.stations:
            for reason_key, failed in ring_skips(d):
                ring_reasons.append((skipped+" is_orbital_ring = yes "+failed+" }",
                                     text(f"skip_{reason_key}", "0 §Y($"+PREFIX+"skip_"+reason_key+"$)§!")))
        skipped += f" {PREFIX}local_{i} = no }}"
        due = lookup(f"due{i}", [*ring_reasons,
            (skipped, text(f"skip_{reason}", "0 §Y($"+PREFIX+"skip_"+reason+"$)§!")),
            ("starbase = { "+need(i, rec, "=", 0)+" }", "rbg_ssm_digit_0"),
            *([("NOT = { is_variable_set = "+PREFIX+quote+f"due{i} }}", PREFIX+"quote_refresh")]
              if editor.stations else [])],
            text(f"count{i}", ref(quote+f"due{i}")))
        groups[i] = text(f"group{i}", r"\n"+name+f" ×[This.Owner.rbg_ssm_{rec}_qty{i}], $rbg_ssm_4k_tip_build$ "+due)

    rows = []
    if editor.stations:
        for i, group in groups.items():
            rows.append(lookup(f"row{i}", [("owner = { "+check(f"{rec}_qty{i}", ">", 0)+" }", group)]))
    else:
        for pos in range(1, len(items)+1):
            choices = [("owner = { "+check(rec+"_n", "<", pos)+" }", "BLANK_STRING")]
            choices.extend(("owner = { "+check(f"{rec}_r{pos}", "=", i)+" }", group)
                           for i, group in groups.items())
            rows.append(lookup(f"row{pos}", choices))
    rows_key = text("rows", r"§H$rbg_ssm_4k_tip_composition$§!"+"".join(rows))
    summary = text("values", "§H$COST$§! "+"".join(prices)+r"\n§H$rbg_ssm_4k_tip_time$§! §Y"+
                   ref(quote+"days")+r"§! $DAYS$\n$"+rows_key+"$")
    available = lookup("available", [("is_variable_set = "+PREFIX+quote+"days", summary)],
                       PREFIX+"quote_refresh")
    # A completed plan may still have a previous, positive quote until the next opening.
    remaining = "starbase = { OR = { "+need("module", rec)+" "+need("building", rec)+" } }"
    reason = lookup("reason", [
        ("owner = { NOT = { rbg_ssm_4k_record = { SLOT = "+str(slot)+" } } }", "BLANK_STRING"),
        ("owner = { "+check(rec+"_n", "=", 0)+" }", "BLANK_STRING"),
        (remaining, PREFIX+"quote_refresh")], rows_key)
    import defense
    return text("summary", available), text("unavailable", reason), defense.tooltip(editor, slot, rows_key)


def selected_counts(editor, rec, q):
    """Store an explicit zero for selected skips. Clear removed fields before this effect."""
    from families import KINDS, station
    from orders import block, val, wanted
    for index, kind in enumerate(KINDS):
        counts = []
        for d in editor.catalogs_by_type[kind]:
            field = q + f"due{d.code}"
            counts.append(block("if", [block("limit", [wanted(d.code, rec)]),
                assign(field, val(f"need_{d.code}", rec)),
                block("ship?", [assign(field, "prev.rbg_ssm_"+field)])]))
        yield block("if" if not index else "else_if", [block("limit", [station(index)]), *counts])


def write_quote(editor, items, write):
    from orders import KINDS, HEADER, PREFIX, block, compare, define, val, resource_shortage, wanted
    categories, modifiers, updates = [], [], []
    resources = gear_resources(items)
    combined = order_resources(items)
    running = ["NOT = { has_modifier = hide_presence_starbase_modifier }"]
    for k in KINDS:
        running.append(block("OR", [compare(val(k+"_days", "$REC$"), "=", 0),
                                     block("AND", [compare(val(k+"_speed"), ">", 0),
                                                   compare(val(k+"_time"), ">", 0)])]))
    running.append(compare(val("class_rate"), ">", 0))
    gates = [define("running", running)]
    snapshot = ["is_variable_set = rbg_ssm_4k_q$SLOT$_days"]
    for d in items:
        i = d.code
        same = compare(val(f"need_{i}", "s$SLOT$"), "=", f"{PREFIX}q$SLOT$_due{i}")
        if d.empire_unique:
            # Only the installer can drop a paid group when its empire limit is now taken.
            same = block("OR", [same, block("AND", [
                f"is_variable_set = {PREFIX}job_paid{i}", check(f"4k_job_paid{i}", "=", 1),
                block("owner", [check(f"s$SLOT$_qty{i}", "=", 1)]), f"{PREFIX}local_{i} = no"])])
        if editor.stations:
            # Never dereference an absent field, even when an order tooltip is evaluated.
            selected = wanted(i, "s$SLOT$")
            snapshot.append(block("if", [block("limit", [f"is_variable_set = {PREFIX}q$SLOT$_due{i}"]),
                                         selected, same]))
            snapshot.append(block("else", [block("NOT", [selected])]))
        else:
            snapshot.append(same)
    gates.append(define("same_plan", snapshot))
    import families
    from reserve import preserve
    groups = {index: [] for index in families.BANKS}
    effects = []
    def modifier_names(suffix):
        return {**{r: f"cost_{suffix}_{r}" for r in combined}, "speed": "speed_"+suffix}

    # Static definitions and localized keys are distinct for every hull.
    tips = {}
    for n in editor.ids:
        suffix = f"{n:02}"
        category = "order_"+suffix
        categories.append(define(category, ["generate_add_modifiers = { cost }", "modifier_category = starbase"]))
        selected = editor.catalogs_by_type[families.KINDS[families.bank(n)]] if editor.stations else items
        tips[n] = (*order_tooltip(editor, selected, n), [resource_shortage(editor, n, r) for r in combined])
        # Test absolute resource amounts separately so a zero resource stays at zero.
        for r, key in modifier_names(suffix).items():
            target = (f"shipsize_rbg_ssm_template_{suffix}_build_speed_mult" if r == "speed"
                      else PREFIX+category+"_"+r+"_cost_add")
            modifiers.append(define(key, [target+" = 1"]))
        if editor.stations:
            args = f" = {{ SLOT = {n} ID = {suffix} }}"
            # Keep the defense effect at its original depth in the call tree.
            steps = [PREFIX+"quote_clear"+args, PREFIX+f"df_quote = {{ REC = s{n} }}", PREFIX+"quote_save"+args]
            groups[families.bank(n)].extend([preserve(n, steps)] if n in editor.reserved else steps)

    # The release uses literal keys. Station builds share one parameterized body.
    for n in (["$SLOT$"] if editor.stations else editor.ids):
        suffix = "$ID$" if editor.stations else f"{n:02}"
        rec, q = f"s{n}", f"4k_q{n}_"
        names = modifier_names(suffix)
        if editor.stations:
            tip = PREFIX+"tip_"+suffix+"_"
            summary, unavailable, defense_tip = tip+"summary", tip+"unavailable", tip+"df_summary"
            shortages = [tip+"shortage_"+r for r in combined]
        else:
            summary, unavailable, defense_tip, shortages = tips[n]
        clear, save, verify, native = [], [], [], []
        for key in names.values():
            clear.append(branch("has_modifier = "+PREFIX+key, "remove_modifier = "+PREFIX+key))
        clear.append("clear_variables = rbg_ssm_"+q)
        # A blocked mixed order still needs the per-component shortfalls in its tooltip.
        if editor.stations:
            counts = list(selected_counts(editor, rec, q))
        else:
            counts = [assign(q+f"due{d.code}", val(f"need_{d.code}", rec)) for d in items]
            counts.append(block("ship?", [assign(q+f"due{d.code}", "prev.rbg_ssm_"+q+f"due{d.code}") for d in items]))
        df = f"4k_df_{rec}_"
        defended = "owner = { rbg_ssm_4k_df_present = { REC = "+rec+" } }"
        defense_values, gear_values, gear_verify = [], [], []
        for r in (*combined, "days"):
            gear = val("final_"+r, rec) if r == "days" or r in resources else 0
            raw = q+("raw_days" if r == "days" else r)
            gear_values.append(assign(raw, gear))
            if r == "days":
                gear_values.append(assign(q+r, val("gear_duration", rec)))
            gear_verify.append(compare(gear, "=", "rbg_ssm_"+raw) if gear else check(raw, "=", 0))
            source = "rbg_ssm_"+df+("duration" if r == "days" else "net_"+r)
            defense_values.append(assign(q+r, source))
        save += [block("if", [block("limit", [defended]), *defense_values]),
                 block("else", gear_values)]
        # Native construction localization can receive the station ship as This.
        # Mirror only the display fields. The purchase still uses the starbase.
        clear.append(block("ship?", ["clear_variables = rbg_ssm_"+q]))
        display = [*combined, "days"]
        save.append(block("ship?", [assign(q+k, "prev.rbg_ssm_"+q+k) for k in display]))
        # Estimate class-adjusted work, then remove the class contribution to daily speed.
        save += [assign(q+"class", val("class_rate")), assign(q+"speed", 21600),
                 assign(q+"speed", "rbg_ssm_"+q+"class", "divide"),
                 # The engine truncates division at five decimals. Losing the last
                 # fraction of a daily tick must not add a day to a whole-day order.
                 assign(q+"required", "rbg_ssm_"+q+"speed"),
                 assign(q+"speed", "rbg_ssm_"+q+"days", "divide"),
                 assign(q+"covered", "rbg_ssm_"+q+"speed"),
                 assign(q+"covered", "rbg_ssm_"+q+"days", "multiply"),
                 branch(check(q+"covered", "<", "rbg_ssm_"+q+"required"),
                        assign(q+"speed", "0.00001", "change")),
                 assign(q+"speed", "rbg_ssm_"+q+"class", "subtract")]
        verify.append(compare(val("class_rate"), "=", "rbg_ssm_"+q+"class"))
        for r, key in names.items():
            value = q+r
            zero = check(value, "=", 0)
            present = "has_modifier = "+PREFIX+key
            native.append(branch("NOT = { "+zero+" }", block("add_modifier", [
                "modifier = "+PREFIX+key, "multiplier = rbg_ssm_"+value, "days = -1", "clear_on_owner_change = yes"])))
            verify.append(block("OR", [block("AND", [zero, "NOT = { "+present+" }"]),
                                       block("AND", ["NOT = { "+zero+" }", present])]))
        record = f"{{ rbg_ssm_4k_record = {{ SLOT = {n} }} }}"
        work = ["rbg_ssm_4k_running = { REC = "+rec+" }", compare(val("final_days", rec), ">", 0)]
        capacity = [check(df+"limit", ">", 0), check(df+"short", "=", 0), check(df+"mismatch", "=", 0)]
        defense_work = [work[0], check(df+"invalid", "=", 0), check(df+"paused", "=", 0),
                        check(df+"adjusted", "=", 1), check(df+"duration", ">", 0), *capacity]
        quote_limit = [block("OR", [
            block("AND", [defended, *defense_work]), block("AND", [block("NOT", [defended]), *work])])]
        valid = ["exists = owner", "owner? = "+record]
        if not editor.stations:
            valid.append(block("OR", [defended, block("AND", work)]))
        populate = block("if", [block("limit", valid), *counts,
                                 block("if", [block("limit", quote_limit), *save, *native])])
        if editor.stations:
            effects.extend([define("quote_clear", clear), define("quote_save", [populate])])
        else:
            steps = clear + ["rbg_ssm_4k_df_quote = { REC = "+rec+" }", populate]
            updates.extend([preserve(n, steps)] if n in editor.reserved else steps)
        # Check available stock only when buying. Payment itself belongs to the native queue.
        stock = []
        for r, shortage in zip(combined, shortages, strict=True):
            amount = "rbg_ssm_"+q+r
            stock.append(block("custom_tooltip", [
                "fail_text = "+shortage, "success_text = none",
                block("OR", ["NOT = { is_variable_set = "+amount+" }", check(q+r, "=", 0),
                    block("owner", [block("resource_stockpile_compare", [
                        "resource = "+r, "value >= prev."+amount])])])]))
        equipment_gate = [
            "rbg_ssm_4k_common_purchase = { SLOT = $SLOT$ }",
            block("custom_tooltip", ["fail_text = "+unavailable, "success_text = "+summary,
                  "rbg_ssm_4k_same_plan = { SLOT = $SLOT$ }", "owner = "+record, *work, *gear_verify, *verify])]
        defense_gate = [block("custom_tooltip", [
            "fail_text = "+defense_tip, "success_text = "+defense_tip,
            "rbg_ssm_4k_df_fresh = { REC = "+rec+" }", "rbg_ssm_4k_same_plan = { SLOT = $SLOT$ }",
            *defense_work, *verify]), equipment_gate[0]]
        if not editor.stations:
            equipment_gate.extend(stock)
            defense_gate.extend(stock)
        gates.append(define("purchase" if editor.stations else "purchase_"+suffix, [
            *([PREFIX+f"target_{n} = yes"] if editor.stations else []),
            block("if", [block("limit", [defended]), *defense_gate]),
            block("else", equipment_gate), *(stock if editor.stations else [])]))
    if editor.stations:
        updates = [block("if" if not i else "else_if", [block("limit", [families.station(i)]), *steps])
                   for i, steps in groups.items()]
    for folder, lines in (("economic_categories", categories), ("static_modifiers", modifiers),
                          ("scripted_triggers", gates), ("scripted_effects", [*effects, define("quote", updates)])):
        filename = "rbg_ssm_4k_orders.txt" if folder in ("economic_categories", "static_modifiers") else "rbg_ssm_4k_economy.txt"
        write("common/"+folder+"/"+filename, HEADER+"\n\n".join(lines)+"\n")
