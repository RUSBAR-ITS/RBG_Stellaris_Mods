"""Compile the platform price search into bounded country-scope effects."""
from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import combinations_with_replacement

from platform_parts import RATES, read
from records import assign, branch, check
from orders import block, define, HEADER, PREFIX, val

TMP = "4k_pc_"
ROOT = "rbg_ssm_"


def var(key):
    if key in ("supply", "reactor", "dark", "failed") or key.startswith("boost"):
        return PREFIX+"pcbase_"+key
    return ROOT + TMP + key


def put(key, value, op="set"):
    return assign(var(key).removeprefix(ROOT), value, op)


def test(key, op, value):
    return check(var(key).removeprefix(ROOT), op, value)


def enabled(key):
    return "is_variable_set = " + var(key)


def gate(op, terms):
    terms = list(dict.fromkeys(terms))
    if not terms:
        return "always = yes"
    if len(terms) == 1:
        return terms[0]
    return op+" = { "+" ".join(terms)+" }"


def unlock(expr, techs, op="AND"):
    rules = []
    for tech in expr.get("_", []):
        techs.add(tech)
        rules.append("has_technology = "+tech)
    for sub, children in expr.items():
        if sub != "_":
            if sub not in ("AND", "OR"):
                raise ValueError("Unknown section prerequisite "+sub)
            rules.extend(unlock(child, techs, sub) for child in children)
    return gate(op, rules)


def options(parts, sections, resource, techs):
    """Group equal stats. A weapon option is one entire homogeneous section."""
    groups = defaultdict(lambda: defaultdict(list))
    for part in parts:
        if part.slot == "R":
            continue
        cost = part.cost.get(resource, 0)
        if cost or part.slot in ("C", "T", "titanic") or part.boost:
            key = (cost, part.draw, part.boost)
            groups[part.slot][key].append(unlock({"_": part.tech}, techs))
    for slot in ("A", "U", *sections):
        if slot != "titanic":
            groups[slot][0, 0, 0].append("always = yes")

    lines = []
    pools = {}
    for slot in ("A", "U", "C", "T"):
        pools[slot] = {key: gate("OR", rules) for key, rules in groups[slot].items()}
    weapons = defaultdict(list)
    for slot, (count, _, req) in sections.items():
        section = unlock(req, techs)
        stats = sorted(groups[slot])
        flags = {}
        for index, stat in enumerate(stats):
            if stat == (0, 0, 0):
                continue
            flag = "slot_"+slot+str(index)
            cost, draw, boost = stat
            assert not boost and draw >= 0
            # An available replacement must fit the same slot, even at partial unlocks.
            better = [gate("OR", rules) for (c, d, _), rules in groups[slot].items()
                      if c >= cost and d <= draw and (c, d) != (cost, draw)]
            cond = [section, gate("OR", groups[slot][stat])]
            if better:
                cond.append("NOT = { "+gate("OR", better)+" }")
            lines.append(branch(" ".join(cond), put(flag, 1)))
            flags[stat] = enabled(flag)
        for combo in combinations_with_replacement(stats, count):
            if any(a != b and a[0] >= b[0] and a[1] <= b[1] for a in combo for b in combo):
                continue
            cost, draw, boost = map(sum, zip(*combo))
            required = gate("AND", (flags[item] for item in combo if item in flags))
            weapons[cost, draw, boost].append(required)
    pools["W"] = {stat: gate("OR", rules) for stat, rules in weapons.items()}
    return lines, pools


def frontier(slot, options, slopes):
    """Make a descending linked list of active prices with strictly decreasing draw."""
    lines = [put("min_draw", 10000000)]
    for i in range(len(slopes)):
        lines.append(put(slot+"credit"+str(i), -100000000))
    prices = sorted({c for c, _, _ in options})
    # Bound runtime while loops using the longest strictly increasing cost/draw chain.
    chain = []
    for cost, draw, boost in sorted(options, key=lambda t: (t[0], -t[1])):
        index = bisect_left(chain, draw)
        chain[index:index+1] = [draw]
    bound = len(prices) if any(b for _, _, b in options) else len(chain)
    if bound >= 100:
        raise ValueError("Frontier exceeds the Stellaris loop bound")
    for (cost, draw, boost), cond in sorted(options.items(), key=lambda x: (-x[0][0], x[0][1], -x[0][2])):
        if boost:
            # A booster is an auxiliary choice and consumes an auxiliary slot.
            draw = var("boost"+str(boost))
        take = [put(slot+"e"+str(cost), draw), put("min_draw", draw)]
        for i, slope in enumerate(slopes):
            credit = slot+"credit"+str(i)
            value = cost - round(draw*slope)
            assert abs(value - (cost - draw*slope)) < 0.00001
            take.append(branch(test(credit, "<", value), put(credit, value)))
        lines.append(branch(test("min_draw", ">", draw)+" "+cond, " ".join(take)))
    lines.extend([put(slot+"head", -1), put(slot+"max", 0)])
    for cost in prices:
        lines.append(branch(enabled(slot+"e"+str(cost)), " ".join((
            put(slot+"n"+str(cost), var(slot+"head")), put(slot+"head", cost), put(slot+"max", cost)))))
    return lines, prices, bound


def energy_limits(slots, slopes):
    # For any p >= 0, sum(cost) <= p * power + sum(max(cost - p * draw)).
    # Precompute the loss relative to the unconstrained bound for every suffix.
    for i in range(len(slopes)):
        prev = 0
        for index in range(len(slots)-1, 0, -1):
            slot = slots[index]
            loss = f"loss{i}_{index}"
            yield put(loss, prev)
            yield put(loss, var(slot+"max"), "change")
            yield put(loss, var(slot+"credit"+str(i)), "subtract")
            prev = var(loss)


def solve(slots, lists, slopes, idx=0):
    """Prune by remaining energy and the maximum price of every unfilled slot."""
    slot = slots[idx]
    ix = str(idx+1)
    cursor, power, upper = "pick"+ix, "power"+ix, "bound"+ix
    previous = str(idx)
    start = "pick"+previous if idx and slots[idx-1] == slot else slot+"head"
    # Each repeated slot starts at the previous choice, avoiding all permutations.
    lines = [put(cursor, var(start))]
    body = [block("limit", [test(cursor, ">=", 0), test("bound"+previous, ">", var("best"))]),
            put(upper, var("bound"+previous)), put(upper, var(slot+"max"), "subtract"),
            put(upper, var(cursor), "change")]

    def select(prices):
        if len(prices) == 1:
            suffix = str(prices[0])
            return [put(power, var("power"+previous)), put(power, var(slot+"e"+suffix), "subtract"),
                    put("next"+ix, var(slot+"n"+suffix))]
        mid = len(prices)//2
        return [block("if", [block("limit", [test(cursor, "<", prices[mid])]), *select(prices[:mid])]),
                block("else", select(prices[mid:]))]

    next_step = solve(slots, lists, slopes, idx+1) if idx+1 < len(slots) else [put("best", var(upper))]
    # Defer the energy check until all potential boosters have been considered.
    if idx+1 == len(slots) or slots[idx+1] != "A":
        fit = [test(power, ">=", 0)]
        if idx+1 < len(slots):
            for i, slope in enumerate(slopes):
                fit.append(block("check_variable_arithmetic", [
                    "which = "+var(power), f"multiply = {slope}", "add = "+var(upper),
                    "subtract = "+var(f"loss{i}_{ix}"), "value > "+var("best")]))
        next_step = [block("if", [block("limit", fit), *next_step])]
    body.extend([block("if", [block("limit", [test(upper, ">", var("best"))]),
                              *select(lists[slot]), *next_step, put(cursor, var("next"+ix))]),
                 block("else", [put(cursor, -1)])])
    lines.append(block("while", body))
    return lines


SOVIET = "rb_st_soviet_technology"


def soviet_pools(parts, pools, resource, techs, cannon):
    """Keep weapons and mandatory systems. Model independent RB_ST slot families."""
    del pools["U"]
    groups = defaultdict(list)
    for p in parts:
        if p.slot == "U":
            key = "H" if "CRYSTAL_ARMOR" in p.name else "B" if "ARMOR" in p.name else "S"
        elif p.slot == "A":
            key = next((k for k, prefix in zip("ADFGIJ", (
                "REACTOR_BOOSTER_", "SHIELD_BOOSTER", "SHIELD_HARDENER_",
                "ARMOR_HARDENER_", "AUTO_REPAIR", "FIRE_CONTROL_1"))
                if p.name.startswith(prefix)), None)
            if not key:
                continue
        else:
            continue
        cost = p.cost.get(resource, 0)
        if cost or p.boost:
            groups[key].append(((cost, p.draw, p.boost), unlock({"_": p.tech}, techs)))

    # Booster tiers are monotonic in both power and price. Zero-draw plating
    # can also fill its whole group with the best unlocked variant.
    for slot, count in (("A", 20), ("H", 7 if cannon else 12), ("S", 1), ("B", 1),
                        ("D", 20), ("F", 5), ("G", 5), ("I", 20), ("J", 5)):
        options = defaultdict(list)
        options[0, 0, 0].append("always = yes")
        for stat, rule in groups[slot]:
            options[stat].append(rule)
        candidates = defaultdict(list)
        if slot in "AH":
            for (cost, draw, boost), rules in options.items():
                assert draw == 0
                candidates[count*cost, 0, count*boost].extend(rules)
        else:
            # Collapse identical slots but retain partial fills and mixed tiers.
            for combo in combinations_with_replacement(options, count):
                stats = set(combo)
                if any(a != b and a[0] >= b[0] and a[1] <= b[1] for a in stats for b in stats):
                    continue
                candidates[tuple(map(sum, zip(*combo)))].append(
                    gate("AND", (gate("OR", options[s]) for s in sorted(stats) if s != (0, 0, 0))))
        pools[slot] = {key: gate("OR", rules) for key, rules in candidates.items()}
    return "A" + ("W" if cannon else "WW") + "IFGJCTSSSSBBBBDH"


def price_effect(parts, sections, resource, techs, tag, soviet=False):
    setup, pools = options(parts, sections, resource, techs)
    blocks = ["\n".join(setup)] if setup else []
    slots = ("AAAWUUUUUUCT" if tag == "cannon" else "AAWWUUUUUUCT")
    if soviet:
        slots = soviet_pools(parts, pools, resource, techs, tag == "cannon")
    slopes = (1, 0.5, 1.2, 2) if soviet and resource == "alloys" else ()
    lists, bounds = {}, {}
    for slot, candidates in pools.items():
        steps, prices, bound = frontier(slot, candidates, slopes if slot != "A" else ())
        blocks.append("\n".join(steps))
        lists[slot], bounds[slot] = prices, bound
    fixed_cost = slots.count("W") * next(iter(sections.values()))[1].get(resource, 0)
    lines = [put("bound0", fixed_cost), put("power0", var("supply")), put("best", -1)]
    if resource == "alloys":
        lines.append(put("bound0", var("reactor"), "change"))
    if resource == "sr_dark_matter":
        lines.append(put("bound0", var("dark"), "change"))
    active = []
    for slot in slots:
        lines.append(put("bound0", var(slot+"max"), "change"))
        if lists[slot] == [0] and slot != "A":
            lines.append(put("power0", var(slot+"e0"), "subtract"))
        else:
            active.append(slot)
    lines.extend(energy_limits(active, slopes))
    lines.extend(solve(active, lists, slopes))
    lines += [branch(test("best", ">=", 0), assign("4k_"+tag+"_"+resource, val("unit_round_"+resource)))+
              " else = { "+put("failed", 1)+" }"]
    lines.append("clear_variables = "+var(""))
    name = tag+("_soviet" if soviet else "")+"_calc_"+resource
    return (name, blocks, lines), bounds


def shared_prices(calculations):
    # Only complete, identical setup or frontier blocks can share a country effect.
    counts = Counter(body for _, blocks, _ in calculations for body in blocks)
    calls = {}
    for body, count in counts.items():
        if count > 1 and body:
            name = "price_part_"+str(len(calls)+1)
            calls[body] = PREFIX+name+" = yes"
            yield define(name, [body])
    for name, blocks, tail in calculations:
        yield define(name, [*(calls.get(body, body) for body in blocks), *tail])


def unit_effects(tag, parts, sections, techs, effects, values, soviet):
    techs.update(tech for p in parts for tech in p.tech)
    unit = "4k_"+tag+"_"
    reactors = sorted((p for p in parts if p.slot == "R"), key=lambda p: p.draw)
    # Higher-output reactors in this model are never cheaper in any resource.
    if any(a.cost.get(r, 0) < b.cost.get(r, 0) for a, b in zip(reactors, reactors[1:]) for r in RATES):
        raise ValueError("Review reactor price order")
    setup = [assign(unit+"ready", 0), *(assign(unit+r, 0) for r in RATES),
             "clear_variables = "+var(""), put("supply", 0), put("failed", 0)]
    for i, reactor in enumerate(reactors):
        setup.append(branch(unlock({"_": reactor.tech}, techs),
                            put("supply", -reactor.draw)+" "+put("reactor", reactor.cost["alloys"])+" "+
                            put("dark", reactor.cost.get("sr_dark_matter", 0)), i > 0))
    compute = []
    for b in sorted({p.boost for p in parts if p.boost}):
        key = "boost"+str(b)
        compute += [put(key, var("supply")), put(key, -b/1000, "multiply")]
        if soviet:
            key = "boost"+str(20*b)
            compute += [put(key, var("supply")), put(key, -20*b/1000, "multiply")]
    normal, special = [], []
    for resource, step in RATES.items():
        if resource == "sr_dark_matter" and tag == "unit":
            for tech, amount in (("tech_dark_matter_power_core", 4), ("tech_dark_matter_deflector", 3)):
                compute.append(branch("has_technology = "+tech, assign(unit+resource, amount, "change")))
            continue
        effect, bounds = price_effect(parts, sections, resource, techs, tag)
        effects.append(effect)
        print(f"{resource}: frontier limits {bounds}")
        if tag == "unit" or resource == "sr_dark_matter":
            values.append(define("unit_round_"+resource, ["base = 0", "add = "+var("best"),
                        f"divide = {step*1000}", "ceiling = yes", f"mult = {step}"] +
                        (["max = 100"] if resource == "minerals" else [])))
        normal.append(PREFIX+tag+"_calc_"+resource+" = yes")
        if soviet:
            special_effect, _ = price_effect(parts, sections, resource, techs, tag, True)
            effects.append(special_effect)
            special.append(PREFIX+tag+"_soviet_calc_"+resource+" = yes")
    if soviet:
        techs.add(SOVIET)
        compute += [block("if", [block("limit", ["has_technology = "+SOVIET]), *special]),
                    block("else", normal)]
    else:
        compute += normal
    compute.append(branch(test("failed", "=", 0), assign(unit+"ready", 1)))
    usable = [test("supply", ">", 0)]
    if tag == "cannon":
        usable.append("has_technology = tech_titans")
    setup += [block("if", [block("limit", usable), *compute]),
              "clear_variables = "+PREFIX+"pcbase_"]
    return setup


def generate(write, soviet, reserve):
    effects, values, techs = [], [], set()
    parts, sections = read()
    setup = unit_effects("unit", parts, sections, techs, effects, values, soviet)
    cannon, core = read(cannon=True)
    setup += unit_effects("cannon", cannon, core, techs, effects, values, soviet)
    effects = list(shared_prices(effects))
    if reserve:
        setup.insert(0, PREFIX+"reserve_init = yes")
    effects.append(define("unit_recalculate", setup))
    refresh = [PREFIX+"unit_recalculate = yes", block("if", [
        block("limit", [PREFIX+"session = yes"]), block("event_target:rbg_ssm_4k_focus?", [
            PREFIX+"quote = yes",
            PREFIX+"df_draft = yes"])])]
    effects.append(define("unit_update", refresh))
    for folder, entries in (("scripted_effects", effects), ("script_values", values)):
        write("common/"+folder+"/rbg_ssm_4k_platform.txt", HEADER+"\n\n".join(entries)+"\n")
    write("common/on_actions/rbg_ssm_4k_platform.txt", HEADER+
          "on_single_player_save_game_load = { events = { rbg_ssm_4k.8 } }\n"
          "on_tech_increased = { events = { rbg_ssm_4k.9 } }\n")
    common = ["hide_window = yes", "is_triggered_only = yes"]
    player = ["is_ai = no", "is_multiplayer = no"]
    update = PREFIX+"unit_update = yes"
    load = block("event", ["id = rbg_ssm_4k.8", *common, block("immediate",
                 [block("every_country", [block("limit", player), update])])])
    relevant = block("OR", ["last_increased_tech = "+tech for tech in sorted(techs)])
    research = block("country_event", ["id = rbg_ssm_4k.9", *common,
                     block("trigger", [*player, relevant]), block("immediate", [update])])
    write("events/rbg_ssm_4k_platform.txt", HEADER+"namespace = rbg_ssm_4k\n\n"+load+"\n\n"+research+"\n")
    print(f"Defense prices: {len(parts)} platform parts, {len(cannon)} cannon parts, {len(techs)} research triggers")
