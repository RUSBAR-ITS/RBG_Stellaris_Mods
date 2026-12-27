"""Independent slot-by-slot reference and tests of the emitted country effects."""
import json
import random
from collections import Counter

from platform_parts import read, RATES
from sources import HERE, fields, one

P = "rbg_ssm_4k_"
FIXTURE = json.loads((HERE / "tests/fixtures/platform_4_6_2.json").read_text(encoding="utf-8"))


def unlocked(tree, known, op="AND"):
    terms = [t in known for t in tree.get("_", [])]
    for key in ("AND", "OR"):
        terms += [unlocked(x, known, key) for x in tree.get(key, [])]
    return (all if op == "AND" else any)(terms)


def reference(parts, sections, known, cannon=False):
    # Maximize by explicit slot convolution, retaining the largest value per
    # energy budget. This never reads the compiler's grouped alternatives.
    def combine(a, b):
        by_power = {}
        for x, p in a:
            for y, q in b:
                by_power[p+q] = max(by_power.get(p+q, -1), x+y)
        best = -1
        result = []
        for power, cost in sorted(by_power.items(), reverse=True):
            if cost > best:
                result.append((cost, power))
                best = cost
        return result

    available = [p for p in parts if set(p.tech) <= known]
    result = {}
    for res, quantum in RATES.items():
        def choices(slot):
            items = [(p.cost.get(res, 0), -p.draw+supply*p.boost//1000) for p in available if p.slot == slot]
            return items if slot in ("C", "T", "titanic") else items+[(0, 0)]

        best = 0
        for reactor in (p for p in available if p.slot == "R"):
            supply = -reactor.draw
            base = [(reactor.cost.get(res, 0), supply)]
            if "rb_st_soviet_technology" in known:
                for slot in "CT":
                    base = combine(base, choices(slot))
                groups = [(4, [p for p in available if p.slot == "U" and "ARMOR" not in p.name]),
                          (4, [p for p in available if p.slot == "U" and "ARMOR" in p.name and
                               "CRYSTAL_ARMOR" not in p.name]),
                          (7 if cannon else 12, [p for p in available if "CRYSTAL_ARMOR" in p.name])]
                for n, kind in zip((20,20,5,5,20,5), ("REACTOR_BOOSTER", "SHIELD_BOOSTER", "SHIELD_HARDENER",
                                                      "ARMOR_HARDENER", "AUTO_REPAIR", "FIRE_CONTROL")):
                    groups.append((n, [p for p in available if p.slot == "A" and p.name.startswith(kind)]))
                for count, group in groups:
                    variants = [(p.cost.get(res, 0), -p.draw+supply*p.boost//1000) for p in group]
                    for _ in range(count):
                        base = combine(base, variants+[(0, 0)])
            else:
                for slot in ("CTUUUUUUAAA" if cannon else "CTUUUUUUAA"):
                    base = combine(base, choices(slot))
            weapons = []
            for slot, (n, cost, condition) in sections.items():
                if unlocked(condition, known):
                    row = [(cost.get(res, 0), 0)]
                    for _ in range(n):
                        row = combine(row, choices(slot))
                    weapons.extend(row)
            complete = combine(base, weapons)
            if not cannon:
                complete = combine(complete, weapons)
            best = max(best, max(cost for cost, power in complete if power >= 0))
        result[res] = ((best+quantum*1000-1)//(quantum*1000))*quantum
    if cannon:
        result["minerals"] = min(100, result["minerals"])
        return result
    result["sr_dark_matter"] = (4*("tech_dark_matter_power_core" in known) +
                                3*("tech_dark_matter_deflector" in known))
    return result


def test(Draft, effects, parse, summary, loc, shop, mod, soviet):
    parts, sections = read()
    techs = {t for part in parts for t in part.tech}
    assert (len(parts), len(techs)) == (162, 112)
    snapshot = set(FIXTURE["tech"])
    assert len(snapshot) == 81 and snapshot <= techs
    assert sum(set(x.tech) <= snapshot for x in parts) == 123
    gun_parts, gun_sections = read(cannon=True)
    gun_techs = {t for p in gun_parts for t in p.tech}
    actions = parse(mod / "common/on_actions/rbg_ssm_4k_platform.txt")
    events = parse(mod / "events/rbg_ssm_4k_platform.txt")
    load, research = one(events, "event"), one(events, "country_event")
    for hook, event in (("on_single_player_save_game_load", load), ("on_tech_increased", research)):
        assert one(one(actions, hook)[3][1], "events")[3][1] == [fields(event)["id"]]
        assert fields(event)["is_triggered_only"] == fields(event)["hide_window"] == "yes"
    def body(entry, key):
        return one(entry[3][1], key)[3][1]
    countries = one(body(load, "immediate"), "every_country")
    trigger = body(research, "trigger")
    assert {x[3] for x in one(trigger, "OR")[3][1]} == techs | gun_techs | {"tech_harbingers"} | ({"rb_st_soviet_technology"} if soviet else set())
    assert all(x[1] == "last_increased_tech" for x in one(trigger, "OR")[3][1])

    class Instrumented(Draft):
        latest = None
        branches = 0
        calls = 0

        def condition(self, key, data, params):
            if key == "last_increased_tech":
                return data == self.latest
            if key == "check_variable":
                self.branches += 1
            return super().condition(key, data, params)

        def run(self, items, params=None):
            if items is effects[P+"unit_recalculate"]:
                self.calls += 1
            super().run(items, params)

        def research(self, name):
            self.tech.add(name)
            self.latest = name
            if self.test(trigger):
                self.run(body(research, "immediate"))

        def rates(self):
            assert not any(k.startswith(P+"pc") for k in self.v)
            assert self.v[P+"unit_ready"] == 1
            return {r:self.v[P+"unit_"+r] for r in RATES}

    start = {f"tech_{stem}_1" for stem in ("flak_batteries", "lasers", "mass_drivers", "missiles",
             "pd_tracking", "reactor_boosters", "shields", "ship_armor")} | {"tech_fission_power"}
    rare = {t for x in parts if set(x.cost).intersection(("sr_zro", "nanites", "minor_artifacts",
            "sr_living_metal", "sr_dark_matter")) for t in x.tech}
    dark = {"tech_dark_matter_power_core", "tech_dark_matter_deflector"}
    partial = (snapshot-rare) | {"tech_archaeoarmor", "tech_nanite_autocannon"}
    cases = [start, snapshot, techs, partial, snapshot-rare, snapshot | dark,
             snapshot | {"tech_dark_matter_power_core"}, snapshot | {"tech_dark_matter_deflector"},
             start | {"tech_energy_torpedoes_2", "tech_harbingers", "tech_swarmer_missiles_1"},
             start | {"tech_energy_torpedoes_2"}, start | {"tech_shields_5", "tech_torpedoes_1"}]
    rng = random.Random(4618)
    cases += [start | set(rng.sample(sorted(techs), n)) for n in (7, 19, 43, 64, 91)]
    checks = []
    m = Instrumented()
    for index, known in enumerate(cases):
        m.tech = set(known)
        before = m.branches
        m.run(effects[P+"unit_recalculate"])
        checks.append(m.branches-before)
        got = m.rates()
        expected = reference(parts, sections, known)
        assert got == expected, (index, got, expected)
        if known == snapshot:
            assert got == FIXTURE["rates"]
        if known == start:
            assert +Counter(got) == {"alloys": 500}
        if known == partial:
            assert got["minor_artifacts"] == 120 and got["nanites"] == 8
        if known == snapshot | {"tech_dark_matter_power_core"}:
            assert got["alloys"] == 2350 and got["sr_dark_matter"] == 4
    guns = snapshot | {"tech_titans", "tech_archaeo_titan_beam"}
    for known in (guns, guns - {"tech_archaeo_titan_beam"}, gun_techs, guns | dark,
                  guns | {"tech_dark_matter_power_core"}, guns | {"tech_dark_matter_deflector"},
                  {"tech_titans"}, partial | {"tech_titans"}):
        m.tech = known
        m.run(effects[P+"unit_recalculate"])
        assert m.v[P+"cannon_ready"] == 1
        actual = {r:m.v[P+"cannon_"+r] for r in RATES}
        assert actual == reference(gun_parts, gun_sections, known, True), (known, actual)
        if known == guns:
            assert +Counter(actual) == dict(alloys=5250, exotic_gases=10, rare_crystals=35,
                                            minor_artifacts=425, sr_zro=3, sr_living_metal=3)
    if soviet:
        marker = "rb_st_soviet_technology"
        m.tech = guns.copy()
        m.research(marker)
        assert +Counter(m.rates()) == dict(alloys=3500, exotic_gases=45, volatile_motes=10, rare_crystals=20,
                                            minor_artifacts=560, sr_zro=5, sr_living_metal=5), m.rates()
        cannon = {r:m.v[P+"cannon_"+r] for r in RATES}
        assert +Counter(cannon) == dict(alloys=6400, exotic_gases=35, rare_crystals=35,
                                        minor_artifacts=525, sr_zro=5, sr_living_metal=5), cannon
        for known in (guns, techs | gun_techs, partial, start,
                      {tech for tech in guns if "reactor_boosters" not in tech},
                      start - {"tech_reactor_boosters_1"} | {"tech_shields_5", "tech_archaeoarmor"},
                      guns | dark, guns | {"tech_nanite_repair_system", "tech_nanite_repair_system_synth_queen"}):
            m.tech = known | {marker}
            m.run(effects[P+"unit_recalculate"])
            want = reference(parts, sections, m.tech)
            assert m.rates() == want, (want, m.rates())
            if "tech_titans" in known:
                want = reference(gun_parts, gun_sections, m.tech, True)
                got = {r:m.v[P+"cannon_"+r] for r in RATES}
                assert got == want, (want, got)
        print("RB_ST research event, per-project family limits, energy, regeneration and pricing OK")
    m.tech = snapshot
    m.run(effects[P+"unit_recalculate"])
    assert not m.v[P+"cannon_ready"] and not any(m.v[P+"cannon_"+r] for r in RATES)
    print("Cannon cost reference matches 8 pools including locked weapon, boosters and dark matter")
    print("Platform cost reference matches", len(cases), "pools. Runtime variable comparisons:", checks)

    m = Instrumented()
    m.tech = snapshot.copy()
    assert m.test(body(countries, "limit"))
    m.run(countries[3][1][1:])
    assert m.calls == 1 and m.rates() == FIXTURE["rates"]
    m.ai = True
    assert not m.test(body(countries, "limit"))
    m.ai = False
    m.multiplayer = True
    m.latest = "tech_lasers_1"
    assert not m.test(trigger)
    m.multiplayer = False

    # Exercise first-open initialization, both tabs, same-name designs and stale quotes.
    m = Instrumented()
    m.kind = "starbase_citadel"
    m.tech = snapshot.copy()
    m.sizes = {"A":"military_station_small", "B":"military_station_small", "Ion":"ion_cannon"}
    m.designs = list(m.sizes)
    m.defenses.update(A=10, B=15)
    discount = "ship_military_station_small_cost_mult"
    m.bonuses[discount] = -0.1
    m.hit("launch", "4k_show")
    button = "4k_df_recalculate"
    assert m.calls == 1 and m.rates() == FIXTURE["rates"] and m.enabled(button)
    m.hit(button, "4k_df_defense", *(["4k_df_cat1_1_add"]*13), "4k_df_cat1_2_add")
    assert m.calls == 2
    view = P+"df_view_"
    assert m.v[view+"n1"] == 3
    assert m.v[view+"base_alloys"] == 6900 and m.v[view+"net_alloys"] == 6210
    assert "6900" in m.resolve(P+"df_cost_base_text") and "6210" in m.resolve(P+"df_cost_net_text")
    def draft():
        return m.flags.copy(), m.refs.copy(), {k:v for k,v in m.v.items()
                if k.startswith("rbg_ssm_d_") or k == "rbg_ssm_slot"}
    unchanged = draft()
    m.hit(button, button)
    assert m.calls == 4 and draft() == unchanged and m.v[view+"net_alloys"] == 6210
    m.research("tech_space_mining_1")
    assert m.calls == 4
    m.research("tech_dark_matter_power_core")
    assert m.calls == 5 and draft() == unchanged
    assert m.v[view+"base_alloys"] == 7050 and m.v[view+"base_sr_dark_matter"] == 12
    m.hit("4k_df_cat8_1_add", "save")
    assert shop(m, 1) == (True, False) and not m.modifiers
    tip = summary(m)
    assert "6345" in tip and loc[P+"df_partial"] in tip, tip
    m.research("tech_dark_matter_deflector")
    assert summary(m) == loc[P+"quote_refresh"]
    m.hit("launch", "4k_df_defense")
    assert m.v[view+"base_sr_dark_matter"] == 21
    m.ship_bonuses["shipclass_military_station_build_cost_mult"] = -0.1
    m.bonuses["starbase_defenses_build_alloys_cost_mult"] = -0.1
    m.hit(button)
    assert round(m.v[view+"net_alloys"], 5) == 4935
    assert round(m.v[view+"net_sr_dark_matter"], 5) == 16.8
    m.bonuses.clear()
    m.ship_bonuses.clear()
    m.defenses.update(Ion=1)
    m.hit(button)
    assert m.v[view+"net_alloys"] == 7050 and m.resolve(P+"df_partial_text") == ""
    m.tech.clear()
    m.hit(button)
    assert not m.v[P+"unit_ready"] and m.resolve(P+"df_cost_base_text").endswith(loc[P+"df_unpriced"])
    m.tech.update(start)
    m.hit(button)
    assert m.v[view+"net_alloys"] == 1500 and m.v[view+"net_sr_dark_matter"] == 0
    m.defenses["A"] = 13
    m.hit(button)
    assert not any(m.v[view+"base_"+k] or m.v[view+"net_"+k] for k in RATES)
    m.owned = False
    assert not m.enabled(button)
    m.owned = True
    m.hit("cancel")
    assert not m.writes and m.defenses == {"A":13, "B":15, "Ion":1}
    m.defenses.clear()
    m.platform_use = 0
    calls = m.calls
    for n in range(2, 11):
        m.hit("launch", "new", "4k_show", "4k_df_defense", "4k_df_cat1_1_add", "save")
        assert m.calls == calls and shop(m, n) == (True, True)
        assert "500" in summary(m, n)
    m.hit("launch", button, "cancel")
    for n in range(2, 11):
        assert m.ship_quote[P+f"df_s{n}_base_alloys"] == 500
        assert m.ship_quote[P+f"df_s{n}_net_alloys"] == 500
    print("Load, pause, research filter, editor, reprice, discounts, mixed orders and invalidation OK")
