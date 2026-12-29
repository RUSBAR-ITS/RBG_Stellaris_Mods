"""Round-trip and compare the REF alloy experiment. Never starts Stellaris."""
from collections import Counter
from functools import cache
from itertools import product
import json
import random
from statistics import median

import check
import check_price
from platform_alloys import EFFECT, OUT, VARIABLE, bits, generate, script_path, subsets, write_json
from sources import MOD_4K, parse_text, project, syntax

P = "rbg_ssm_4k_"
CALC = P+"unit_calc_alloys"
ROUND = P+"unit_round_alloys"
PRIMITIVES = ("has_technology", "check_variable", "check_variable_arithmetic", "is_variable_set")
START = {f"tech_{stem}_1" for stem in ("flak_batteries", "lasers", "mass_drivers", "missiles",
         "pd_tracking", "reactor_boosters", "shields", "ship_armor")} | {"tech_fission_power"}


def definitions(path):
    source = path.read_text(encoding="utf-8-sig")
    doc = parse_text(source, syntax, path.name, role="template")
    blocks = {}
    for node in doc.items:
        name = node.key.raw
        assert name not in blocks
        rows = project(node, path.name)[3][1]
        if rows[0] == "optimize_memory":
            rows = rows[1:]
        blocks[name] = rows, source[node.span.start:node.span.end]
    return blocks


def baseline():
    """Isolate the shipped alloy calculation, retaining the standard reactor setup."""
    def load(kind):
        return definitions(MOD_4K / "common" / kind / "rbg_ssm_4k_platform.txt")

    effects, values = load("scripted_effects"), load("script_values")
    check.effects = {k: v[0] for k, v in effects.items()}
    check.metrics = {k: v[0] for k, v in values.items()}
    check.FOUR_K = check.STATIONS = True

    # Include the shared blocks and rounding in the static footprint. Keep
    # common initialization separate from these published definitions.
    shared = {row[1] for row in check.effects[CALC] if row[1] in effects}
    assert all(not any(row[1] in effects for row in check.effects[k]) for k in shared)
    code = [effects[k][1] for k in [CALC, *sorted(shared)]] + [values[ROUND][1]]
    stats = {"definitions": [CALC, *sorted(shared), ROUND],
             "bytes": sum(len(s.encode("utf-8")) for s in code),
             "has_technology": sum(s.count("has_technology = ") for s in code)}

    # For runtime checks start at platform initialization, omit unrelated
    # resources and the cannon, and replace the mode switch by the alloy call.
    rows = check.effects[P+"unit_recalculate"]
    gate = next(i for i, row in enumerate(rows) if row[1] == "if" and
                row[3][1][0][3][1][0][1] == "check_variable")
    setup = [row for row in rows[:gate] if row[1] != P+"reserve_init" and
             (row[1] != "set_variable" or check.fields(row)["which"] in
              {P+"unit_ready", P+"unit_alloys", P+"pcbase_supply", P+"pcbase_failed"})]
    limit, *body = rows[gate][3][1]
    boosts = [row for row in body if row[1] in ("set_variable", "multiply_variable")
              and check.fields(row)["which"] in {P+"pcbase_boost"+str(b) for b in (200, 330, 500)}]
    standard = check.one(body, "else")[3][1]
    assert len(boosts) == 6 and P+"unit_ready" in str(body[-1])
    body = [limit, *boosts, check.one(standard, CALC), body[-1]]
    setup.append(["=", "if", "=", ["{}", body]])
    assert rows[gate+1][1] == "clear_variables"
    setup.append(rows[gate+1])
    return setup, stats


def trial(groups, table):
    """Recover every positive clause from the files, independently of factoring."""
    triggers = definitions(script_path(OUT, "scripted_triggers"))
    check.triggers = {k: v[0] for k, v in triggers.items()}
    effects = definitions(script_path(OUT, "scripted_effects"))
    assert list(effects) == [EFFECT]
    top = effects[EFFECT][0]
    assert [r[1] for r in top] == ["if", "else"]
    guard, *branches = top[0][3][1]
    tech = {name: bit for bit, names in groups.items() for name in names}
    reached = set()

    @cache
    def expand(name):
        reached.add(name)
        return clauses("AND", check.triggers[name])

    def clauses(op, rows):
        terms = []
        direct = set()
        for _, key, sign, value, *_ in rows:
            assert sign == "="
            if key in ("AND", "OR"):
                terms.append(clauses(key, value[1]))
            elif key == "has_technology":
                direct.add(value)
            else:
                assert value == "yes" and key in check.triggers
                terms.append(expand(key))
        # A grouped bit must stand for every interchangeable technology.
        for bit in {tech[t] for t in direct}:
            assert len(groups[bit]) == 1 or (op == "OR" and set(groups[bit]) <= direct)
            terms.append({bit})
        assert terms
        if op == "OR":
            return set().union(*terms)
        result = {0}
        for term in terms:
            result = {x | y for x in result for y in term}
        return result

    singles = {m for ms in table.values() for m in ms if m.bit_count() == 1}
    assert guard[1] == "limit" and clauses("AND", guard[3][1]) == singles
    assert all(m & sum(singles) for ms in table.values() for m in ms)
    assert len(branches) == len(table)
    for i, (price, masks) in enumerate(table.items()):
        branch = branches[i]
        assert branch[1] == ("if" if i == 0 else "else_if")
        limit, assign = branch[3][1]
        assert limit[1] == "limit" and assign[1] == "set_variable"
        assert check.fields(assign) == {"which": VARIABLE, "value": str(price)}
        assert clauses("AND", limit[3][1]) == set(masks), price
    assert reached == set(triggers)
    expand.cache_clear()
    cleanup, = top[-1][3][1]
    assert cleanup[1:4] == ["clear_variable", "=", VARIABLE]
    return top


class Measured(check.Draft):
    def __init__(self, known):
        super().__init__()
        self.tech = known
        self.counts = Counter()
        self.raw = None

    def num(self, value):
        if value == "value:"+ROUND:
            self.raw = self.v[P+"pc_best"] / 1000
        return super().num(value)

    def condition(self, key, data, params):
        if key in PRIMITIVES:
            self.counts[key] += 1
        elif key in ("AND", "OR", "NOT", "NOR", "NAND"):
            self.counts["logical"] += 1
        elif key in check.triggers:
            self.counts["trigger_calls"] += 1
        return super().condition(key, data, params)

    def report(self):
        return dict(self.counts, checks=sum(self.counts[k] for k in PRIMITIVES))


def samples(groups, table):
    base = {"tech_fission_power"}
    known = set(check_price.FIXTURE["tech"])
    yield "no_reactor", START-base, None
    yield "fixture", known, 2300
    yield "fixture_dark", known | {"tech_dark_matter_power_core"}, 2350
    full = set().union(*groups.values())
    yield "all", full, None
    yield "power_exact", base | {"tech_shields_1"}, 500
    yield "round_399", base | {"tech_sensors_4", "tech_combat_computers_1"}, 400
    yield "round_400", base | {"tech_sensors_2", "tech_combat_computers_2"}, 400
    yield "round_801", base | {"tech_ship_armor_5", "tech_combat_computers_1"}, 850
    for level in (1, 2, 3):
        yield f"booster_{level}", base | {f"tech_reactor_boosters_{level}", "tech_psionic_shield",
                                        "tech_psionic_bombers"}, None
    for i, extra in enumerate([set(), {"tech_torpedoes_1"}, {"tech_harbingers"},
                                {"tech_swarmer_missiles_1"}, {"tech_harbingers", "tech_energy_torpedoes_1"}]):
        yield f"torpedo_{i}", base | {"tech_energy_torpedoes_2", "tech_reactor_boosters_3"} | extra, None

    toggle = ("tech_lasers_2", "tech_ship_armor_2", "tech_mass_drivers_2", "tech_shields_2")
    for flags in product((0, 1), repeat=4):
        a, b, c, d = flags
        price = 600 if (a or c) and (b or d) else 550 if any(flags) else 500
        yield "four_"+"".join(map(str, flags)), START | {t for flag, t in zip(flags, toggle) if flag}, price

    # Exercise each price on its own smallest witness, including direct grants.
    for price, masks in table.items():
        mask = min(masks, key=int.bit_count)
        yield f"row_{price}", {groups[b][0] for b in bits(mask)}, price

    # Stress uneven progress and conventional unlock chains without assuming
    # that any technology was implicitly granted by the game.
    power = ("fusion_power", "cold_fusion_power", "antimatter_power", "zero_point_power")
    for level in range(2, 6):
        subset = START | {"tech_"+s for s in power[:level-1]}
        for stem in ("flak_batteries", "lasers", "mass_drivers", "missiles", "pd_tracking",
                     "reactor_boosters", "shields", "ship_armor", "combat_computers", "sensors",
                     "disruptors", "strike_craft", "plasma", "torpedoes", "autocannons"):
            subset |= {f"tech_{stem}_{z}" for z in range(1, level+1)} & full
        yield f"chain_{level}", subset, None
    for label, terms in (("weapons", ("lasers", "drivers", "disruptors", "missiles",
                                      "plasma", "psionic", "autocannon")),
                         ("systems", ("hardener", "repair", "shield", "sensor", "computer", "power", "booster")),
                         ("defense", ("armor", "shield", "deflector", "barrier")),
                         ("reactors", ("power", "core", "booster"))):
        yield label, START | {t for t in full if any(s in t for s in terms)}, None
    for label, grants in (("full", full), ("snapshot", known)):
        for i, omit in enumerate([{"tech_zro_launcher"},
                                  {"tech_zro_launcher", "tech_energy_torpedoes_2", "tech_energy_torpedoes_1"},
                                  {"tech_torpedoes_1", "tech_harbingers"},
                                  {t for t in full if any(s in t for s in ("armor", "shield", "deflector"))}]):
            yield f"{label}_minus_{i}", grants-omit, None
    techs = sorted(full)
    for t in techs:
        yield "single_"+t, START | {t}, None
    rng = random.Random(462)
    for size in (7, 19, 43, 64, 91):
        for i in range(20):
            yield f"mixed_{size}_{i}", base | set(rng.sample(techs, size)), None


def witnesses(parts, sections, groups, table):
    """Independently price one representative of every minimal grouped clause."""
    original = check_price.RATES
    seen = set()
    try:
        check_price.RATES = {"alloys": original["alloys"]}
        for row, (price, masks) in enumerate(table.items(), 1):
            for mask in masks:
                # Smaller integer masks precede proper supersets in the same row.
                assert mask not in seen and not any(s in seen for s in subsets(mask))
                seen.add(mask)
                known = {groups[b][0] for b in bits(mask)}
                expected = check_price.reference(parts, sections, known)["alloys"]
                if expected != price:
                    issue = dict(tech=sorted(known), row=row, trial=price, independent=expected)
                    write_json(OUT/"mismatch.json", issue)
                    raise AssertionError(issue)
    finally:
        check_price.RATES = original
    return len(seen)


def verify(parts, sections, groups, table):
    old, stats = baseline()
    new = trial(groups, table)
    print("All clauses recovered from the trial files. Comparing prices.", flush=True)
    cases = []
    for label, known, expected in samples(groups, table):
        current = Measured(known)
        current.run(old)
        ready = bool(current.v[P+"unit_ready"])
        original = current.v[P+"unit_alloys"] if ready else None
        ref = check_price.reference(parts, sections, known)["alloys"]
        test = Measured(known)
        test.v[VARIABLE] = -1  # An unavailable quote must also clear a previous result.
        test.run(new)
        got = test.v.get(VARIABLE)
        row = list(table).index(got)+1 if got in table else None
        case = dict(case=label, tech=sorted(known), row=row, trial=got, raw=current.raw, original=original,
                    independent=ref, expected=expected, baseline=current.report(), lookup=test.report())
        if (got != original or (got or 0) != ref or (expected is not None and expected != got)
                or (label.startswith("round_") and current.raw != int(label.split("_")[1]))
                or (label == "power_exact" and current.raw != 453)
                or (label == "no_reactor" and got is not None)):
            write_json(OUT/"mismatch.json", case)
            raise AssertionError(case)
        cases.append(case)
    assert {r["trial"] for r in cases} == set(table) | {None}
    print("Checking every minimal technology set against the independent slot model.", flush=True)
    checked = witnesses(parts, sections, groups, table)
    unique = list({tuple(r["tech"]): r for r in reversed(cases)}.values())
    summary = dict(baseline_script=stats, shared_triggers=len(check.triggers), cases=len(cases), distinct=len(unique),
                   rates=len(table), seed=462, witnesses=checked,
                   matched=sum(r["trial"] == r["original"] for r in cases))
    for key in ("baseline", "lookup"):
        counts = [r[key]["checks"] for r in unique]
        peak = max(unique, key=lambda r: r[key]["checks"])
        summary[key] = dict(total=sum(counts), median=median(counts), longest=peak["case"],
                            maximum=max(counts), minimum=min(counts))
    summary["cheaper"] = sum(r["lookup"]["checks"] < r["baseline"]["checks"] for r in unique)
    write_json(OUT/"cases.json", cases)
    write_json(OUT/"comparison.json", summary)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so all checks are enabled")
    verify(*generate())
