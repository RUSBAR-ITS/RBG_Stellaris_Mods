"""Validate the additional station inputs without enabling paid construction."""
from collections import Counter
from build import Editor
from equipment import CONFIG, children, gear_resources, station_catalogs
from defense import additional_levels, inputs, projection, values
from economy import calculations, write_quote
from orders import editor_rules, eligibility


def by_name(items):
    return {d.name: d for d in items}


def check_catalogs(catalogs):
    base, ring, deep = (by_name(catalogs[k]) for k in ("starbase", "ring", "deep"))
    assert [d.code for d in base.values()] == list(range(1, 78))
    assert len(ring.keys() & deep.keys()) == 7
    assert len(ring.keys() | deep.keys()) == 74
    for family, modules, buildings in (("starbase",22,55), ("ring",18,45), ("deep",0,18)):
        items = catalogs[family]
        assert Counter(d.kind for d in items) == Counter(module=modules, building=buildings)
        assert all(d.variants and all(v[0] and v[2] for v in d.variants) for d in items)
        for d in items:
            if d.name in base:
                assert d is base[d.name]
    combined = {**base, **ring, **deep}
    assert {d.code for d in combined.values()} == set(range(1, 114))
    assert len([d for d in {**ring, **deep}.values() if children(d.node, "on_finished")]) == 12
    assert not any(d.pending for d in combined.values())
    assert {d.name for d in ring.values() if d.code > 77 and children(d.node,"on_finished")} == set(CONFIG["station_finish"])
    assert ring["ring_aura_emitter"].kind == "building"
    assert ring["ring_aura_emitter"].category == "starbase_modules"
    assert ring["dimensional_shrine"].category == "starbase_buildings"
    assert "origin_storm_chasers" in deep["storm_attraction_computer"].costs[1][2]
    assert {name for name in CONFIG["ring_level_review"] if name in ring} == {
        "dragon_hatchery", "mercenary_garrison", "offspring_outlook", "ice_mining_station"}
    costs, days = Counter(), 0
    for name, target in (("orbital_ring_habitation",11), ("orbital_ring_anchorage",13)):
        item = ring[name]
        due = target - 10
        for resource, amount, condition in item.costs:
            assert not condition
            costs[resource] += due * amount
        days += due * item.days
    assert costs == Counter(alloys=350, influence=25) and days == 900
    print("113 definitions, three catalogs, stable codes, conditional costs and ring example OK")
    return list(combined.values())


def check_capacity(items):
    tiers = additional_levels()
    levels, extra, days = inputs(items, tiers)
    expected = {
        "ring": [(2,0,2,False), (3,1,4,False), (4,2,6,True)],
        "deep": [(0,1,9,True), (0,2,12,True), (0,4,15,True)]}
    for kind in expected:
        assert [(row["module"], row["building"], levels[hull], row["cannon"])
                for hull,row in tiers.items() if row["kind"] == kind] == expected[kind]
    assert len([t for t in extra.values() if t[2]]) == 13
    assert all(kind == "module" and amount == 1 and "owner = owner.overlord" in test
               for kind,amount,test in extra.values() if test)
    output = "\n".join(values(levels,extra,days))
    assert output.count("holding_orbital_assembly_complex") == 13
    assert extra[by_name(items)["defense_grid"].code] == ("building",8,"")
    assert extra[by_name(items)["reloading_bay"].code] == ("building",2,"")
    print("Six levels, cannon eligibility, 13 conditional and two shared building bonuses OK")
    return tiers, days


def check_scripts(family, items, tiers, days):
    editor = Editor(True)
    editor.items = items
    rules = "\n".join(editor_rules(editor, items))
    gates = list(eligibility(items))
    allowed = "\n".join(gates)
    prices = "\n".join(calculations(items))
    assert "starbase_buildable_is_in_queue_before" not in allowed
    output = {}
    write_quote(editor, items, output.__setitem__)
    quote = "\n".join(output.values())
    generated = list(projection(days, items, tiers))
    compute, plan = generated[0], generated[-2]
    for hull,info in tiers.items():
        for script in (compute, plan):
            assert ("has_starbase_size = "+hull in script) == info["cannon"]
    if family == "ring":
        idx = by_name(items)
        assert "has_building_construction" not in rules
        assert sum(t.startswith("rbg_ssm_4k_ring_planet_limit_") for t in gates) == 6
        assert sum(t.startswith("rbg_ssm_4k_ring_system_limit_") for t in gates) == 4
        for mod in ("orbital_ring_shipyard","orbital_ring_beastport"):
            assert "type = "+mod+" count < 1 include_being_constructed = yes" in rules
        for name in ("orbital_ring_shipyard","orbital_ring_anchorage"):
            assert "rbg_ssm_d_last"+str(idx[name].code)+" value > 0" in rules
        excluded = {t.split()[0] for t in gates if t.startswith("rbg_ssm_4k_open_") and "is_orbital_ring = no" in t}
        assert excluded == {f"rbg_ssm_4k_open_{idx[n].code}" for n in CONFIG["ring_level_review"]}
        for resource in ("volatile_motes","influence"):
            assert resource in gear_resources(items)
            assert "final_"+resource in prices and "net_"+resource in compute
            for n in range(1,11):
                assert f"order_{n:02}_{resource}_cost_add" in quote
                assert f"q{n}_{resource}" in quote
            assert "resource = "+resource in quote
        assert "cannon_net_influence" not in compute and "unit_net_influence" not in compute
    if family == "deep":
        assert "system_has_storm_repelling_tech" in rules and "system_has_storm_attraction_tech" in rules
        assert "has_starbase_building = listening_post" in rules
        assert "has_starbase_module = detection_array" in allowed
        assert "has_starbase_building = dark_matter_detector" in allowed
        assert "influence" not in prices and "net_influence" not in compute
    print(f"{family}: generated dependencies, exclusions, stock and mixed totals OK")


if __name__ == "__main__":
    catalogs = station_catalogs()
    tiers, days = check_capacity(check_catalogs(catalogs))
    for kind in ("ring","deep"):
        check_scripts(kind, catalogs[kind], tiers, days)
