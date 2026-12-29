"""Exercise the emitted station scripts against the existing editor model."""
from copy import deepcopy
from collections import Counter
import re

import families as f
from equipment import station_catalogs
from sources import fields, one, ESS_4K, STATIONS_VERSION, window
from orders import PREFIX as Q

P = "rbg_ssm_"
HULL = P+"template_"
RING = "orbital_ring_tier_"
DEEP = "starbase_deep_space_citadel_"
LAUNCH = ("launch", "launch_ring", "launch_deep")


class Lookups(dict):
    """Parse each requested generated localization through the project parser on demand."""

    def __init__(self, c):
        super().__init__()
        self.c = c
        path = c.MOD/"common/scripted_loc/rbg_ssm_editor.txt"
        self.filename = path.name
        self.raw = path.read_text("utf-8-sig")
        pattern = r"(?m)^defined_text = \{\s+name = (\w+)"
        self.spans = {}
        start, key = 0, None
        for match in re.finditer(pattern,self.raw):
            if key:
                self.spans[key] = start, match.start()
            start, key = match.start(), match[1]
            assert key.startswith(P) and key not in self.spans
        self.spans[key] = start, len(self.raw)
        assert len(self.spans) == self.raw.count("defined_text = {")
        assert self.raw.count("{") == self.raw.count("}")

    def __contains__(self,key):
        return key in self.spans

    def __missing__(self,key):
        a,b = self.spans[key]
        doc = self.c.parse_text(self.raw[a:b], self.c.syntax, self.filename, role="template")
        entry, = doc.items
        rows = self.c.project(entry,self.filename)[3][1]
        assert one(rows,"name")[3] == key
        self[key] = rows
        return rows


def inspect(c):
    descriptor = (c.MOD/"descriptor.mod").read_text("utf8")
    assert f'version="{STATIONS_VERSION}"' in descriptor and 'supported_version="v4.6.*"' in descriptor
    files = [x for x in c.MOD.rglob("*") if x.is_file()]
    assert len(files) == 41 + (5 + 11*30)*c.RESERVE
    assert all(x.suffix in (".mod",".gfx",".gui",".yml",".txt",".dds") for x in files)
    c.lookups = Lookups(c)
    catalogs = station_catalogs()
    c.catalog_items = {d.code:d for group in catalogs.values() for d in group}
    assert len(c.catalog_items) == 113 and not any(d.pending for d in c.catalog_items.values())
    def entries(folder):
        return c.parse(c.MOD/"common"/folder/"rbg_ssm_4k_orders.txt")
    c.hulls = {h[1]:h for h in entries("ship_sizes")}
    c.designs = {fields(h)["name"]:fields(h)["ship_size"] for h in entries("global_ship_designs")}
    c.built = one(c.parse(c.MOD/"events/rbg_ssm_4k_orders.txt"), "ship_event")
    assert len(c.hulls) == len(c.designs) == len(entries("section_templates")) == 30
    assert set(c.hulls) == set(c.designs.values())
    for n in f.IDS:
        hull = c.hulls[HULL+f"{n:02}"]
        assert c.designs[Q+f"design_{n:02}"] == hull[1]
        resources = one(hull[3][1],"resources")
        charge = {"alloys":"0"}
        if c.RESERVE:
            charge[Q+"reserve_"+str(n)] = "1"
        assert fields(one(resources[3][1],"cost")) == charge
        assert fields(resources)["category"] == Q+f"order_{n:02}"
        purchase, = one(hull[3][1],"possible_construction")[3][1]
        assert purchase[1] == Q+"purchase" and purchase[1] in c.triggers
        assert fields(purchase) == {"slot":str(n), "id":f"{n:02}"}
    locales = {}
    for language in ("english","russian"):
        loc = {}
        for path in (c.MOD/"localisation"/language).glob("*.yml"):
            raw = path.read_text("utf8")
            assert raw.startswith("\ufeffl_"+language+":")
            for line in raw.splitlines()[1:]:
                match = re.fullmatch(r' (\w+):\d* "((?:[^"\\]|\\.)*)"',line)
                assert match, (path,line[:100])
                key, value = match.groups()
                assert key not in loc, key
                loc[key] = value
        assert Q+"deep_summary" in loc and "$dsc_name$" in loc[Q+"df_tip_skip"]
        assert "[event_target:rbg_ssm_4k_planet.GetName]" in loc[Q+"station_ring_caption"]
        locales[language] = loc
        for n in f.IDS:
            assert Q+"completed_"+str(n) in loc
            assert HULL+f"{n:02}" in loc
        assert not {ref for value in loc.values() for ref in re.findall(r"\$(rbg_ssm_\w+)\$",value)} - loc.keys() - {Q+'system', Q+'completed_base'}
    c.loc = {**locales["english"], "BLANK_STRING":"", "BUILDING":"$BUILDING$"}
    assert locales["english"].keys() == locales["russian"].keys()
    c.verify_reserve_art(locales.values())
    gui = one(c.parse(c.MOD/"interface/rbg_ssm_4k_editor.gui"), "guiTypes")
    c.visit(gui[3][1])
    c.visit(one(c.parse(c.MOD/ESS_4K["output"]),"guiTypes")[3][1])
    assert c.buttons.keys() == c.controls.keys()
    panel = window(gui, "rbg_ssm_panel")
    # Hidden children do not disable the scroll window that receives mouse input.
    scrollers = [fields(n)["name"] for n in panel[3][1]
                 if n[1] == "containerWindowType" and "verticalscrollbar" in fields(n)]
    assert sorted(scrollers) == [P+k for k in ("catalog_rows_0", "catalog_rows_1", "groups", "preview_rows")]
    c.verify_scroll_lists(panel)
    print("30 orders, 113 codes, RU/EN keys and shared catalogue columns OK",flush=True)
    return catalogs


def station(c, kind):
    m = c.Draft()
    from check_price import FIXTURE
    m.tech.update(FIXTURE["tech"])
    m.kind = kind
    m.slots.update(module=0 if kind.startswith(DEEP) else 120, building=14)
    m.tech.update(("tech_housing_2","tech_interstellar_fleet_traditions","tech_sensors_2",
                   "tech_growth_chamber_1","tech_titans","tech_alien_cloning"))
    return m


def finish(c, m, n):
    if c.RESERVE:
        m.stock[Q+"reserve_"+str(n)] -= 1
    c.complete(m,HULL+f"{n:02}")
    assert m.deleted == 1
    assert m.completions == [(m.station_name, Q+"completed_"+str(n))], (m.reports, m.messages[-4:])
    c.complete(m,HULL+f"{n:02}")
    assert m.deleted == len(m.completions) == 1
    if c.RESERVE:
        assert m.stock[Q+"reserve_"+str(n)] == 1000000


def deep_catalog(c):
    m = station(c,DEEP+"3")
    m.tech.update(("tech_archaeo_overcharger", "tech_living_state", "tech_synchronized_defences"))
    m.slots["building"] = 7
    m.occupied.update(building=7, crew_quarters=1, target_uplink_computer=1)
    m.hit("launch_deep")

    def visible(key):
        return m.test(one(c.buttons[P+key], "potential")[3][1])

    for i, title in enumerate(("STARBASE_MODULES", "STARBASE_BUILDINGS")):
        assert visible(f"catalog_{i}") and visible(f"heading_{i}")
        assert c.controls[P+f"heading_{i}"]["buttontext"] == title
    assert m.v[P+"d_module_count"] == 0 and not visible("catalog_module_1_title")
    assert m.v[P+"d_building_count"] > 4
    assert m.button_name("add_crew_quarters") == "catalog_building_1_add"
    assert int(m.button_name("add_target_uplink_computer").split("_")[2]) > 4
    for item in ("crew_quarters", "target_uplink_computer"):
        key = m.button_name("add_"+item)[:-3]
        assert visible(key+"title") and visible(key+"add") and not visible(key+"remove")
        m.hit("add_"+item)
        assert visible(key+"remove") and not visible(key+"add")
        m.hit("uncheck_"+item, "add_"+item)
    assert m.read()[1] == [5, 66] and m.v[P+"d_add_building"] == 0
    m.hit("4k_df_defense")
    assert not visible("heading_0") and not visible("catalog_building_1_remove")
    m.hit("4k_df_equipment", "save", "launch_deep")
    assert m.read()[1] == [5, 66] and visible("catalog_building_1_remove")
    m.hit("uncheck_crew_quarters", "uncheck_target_uplink_computer")
    assert not m.read()[1]
    m.hit("cancel")
    print("Deep space citadel: empty Modules, checked buildings above and below the fold, save and reopen OK",flush=True)


def ring_example(c):
    m = station(c,RING+"3")
    m.occupied.update(module=20, orbital_ring_habitation=10, orbital_ring_anchorage=10,
                      building=1, naval_logistics_office=1)
    m.hit("launch_ring","4k_show","add_orbital_ring_habitation",*(["v1_plus"]*10),
          "add_orbital_ring_anchorage",*(["v2_plus"]*12),"add_naval_logistics_office")
    assert m.v[P+"d_base_alloys"] == 350 and m.v[P+"d_base_influence"] == 25
    assert m.v[P+"d_base_days"] == 900
    m.hit("save")
    assert c.shop(m,11) == (True,True)
    assert m.v[Q+"q11_days"] == 900 and m.v[Q+"q11_influence"] == 25
    m.stock["influence"] = 24
    assert not c.shop(m,11)[1]
    m.stock["influence"] = 25
    m.slots["module"] = 23
    assert not c.shop(m,11)[1]
    m.slots["module"] = 24
    assert c.shop(m,11)[1]
    finish(c,m,11)
    assert m.writes == [("module",21,"orbital_ring_habitation")]+[
        ("module",n,"orbital_ring_anchorage") for n in (22,23,24)]
    print("Ring shortfalls, 350 alloys, 25 influence, 900 days, exact fit, delivery and notification OK",flush=True)



def station_orders(c, catalogs):
    # Keep the country and its records, changing only the station under inspection.
    m = station(c,"starbase_citadel")
    for index, (kind, item) in enumerate((("starbase_citadel","shipyard"), (RING+"3","orbital_ring_habitation"),
                                          (DEEP+"3","listening_post"))):
        m.kind = kind
        m.slots.update(module=0 if index==2 else 120,building=14)
        assert [m.enabled(a) for a in LAUNCH] == [j == index for j in f.BANKS]
        start = LAUNCH[index]
        m.hit(start)
        assert m.planet_target == (index == 1)
        m.hit("cancel")
        assert not m.planet_target and not m.focus
        code, = [d.code for d in catalogs[f.KINDS[index]] if d.name == item]
        for n in f.slots(index):
            m.hit(start)
            assert m.planet_target == (index == 1)
            assert m.v[P+"count"] == f.number(n)-1
            if f.number(n)>1:
                m.hit("new")
            assert m.v[P+"slot"] == f.number(n)
            assert not m.read()[1]
            visible = {d.code for d in c.catalog_items.values() if m.v[P+f"d_open{d.code}"]}
            assert visible <= {d.code for d in catalogs[f.KINDS[index]]}
            m.hit("4k_show","add_"+item,"save")
            assert not m.planet_target
            assert m.read(f"s{n}")[1] == [code]
            assert c.shop(m,n) == (True,True), (n,m.modifiers)
            assert c.order_summary(m,n).count("×") == 1
            due = Q+f"q{n}_due"
            for store in (m.v,m.ship_quote):
                assert {k:v for k,v in store.items() if k.startswith(due)} == {due+str(code):1}
            if f.number(n) == 1:
                assert len(m.registrations) == 10*(index+1)
            copy = deepcopy(m)
            if c.RESERVE:
                from reserve import RESOURCE, LIMIT
                assert all(copy.stock[RESOURCE+str(s)] == LIMIT for s in f.IDS)
                copy.stock[RESOURCE+str(n)] -= 1
                copy.run(c.effects[Q+"reserve_init"])
                assert copy.stock[RESOURCE+str(n)] == LIMIT-1
                for s in f.IDS:
                    copy.v[Q+"family"],copy.v[P+"slot"] = f.bank(s), f.number(s)
                    assert copy.test(c.triggers[Q+"unlocked"]) == (s != n)
                copy.v[Q+"family"],copy.v[P+"slot"] = index, f.number(n)
                copy.stock[RESOURCE+str(n)] += 1
            finish(c,copy,n)
            assert copy.writes == [(c.catalog_items[code].kind,1,item)]
        assert not any(c.shop(m,n)[0] for n in f.IDS if f.bank(n)!=index)
        assert len(m.registrations)==10*(index+1)
    for i, kind in enumerate(("starbase_citadel",RING+"1",DEEP+"1")):
        m.kind = kind
        m.hit(LAUNCH[i])
        assert m.v[P+"count"] == m.v[P+"slot"] == 10 and not m.enabled("new")
        m.hit(*(["previous"]*9))
        assert m.read()[1] == [[1],[84],[37]][i]
        if c.RESERVE:
            for n in (1,11,21):
                m.stock[Q+f"reserve_{n}"] -= 1
                assert m.enabled("save") == (f.bank(n)!=i)
                m.stock[Q+f"reserve_{n}"] += 1
        m.hit("cancel")
    print("30 saved records, isolated last slots, visibility, reserves and deliveries OK",flush=True)


def conflicts(c):
    for i in (1,2):
        m = station(c,(RING if i==1 else DEEP)+"3")
        for scope in ("ship","fleet","starbase","galactic_object"):
            m.scope = scope
            assert m.enabled(LAUNCH[i]) == (scope != "galactic_object")
        m.scope = "starbase"
        m.owned = False
        assert not m.enabled(LAUNCH[i])
    m = station(c,RING+"3")
    m.hit("launch_ring")
    assert not m.enabled("add_ring_growth_chamber") and not m.enabled("add_naval_logistics_office")
    m.hit("add_orbital_ring_shipyard","add_ring_growth_chamber")
    assert not m.enabled("add_orbital_ring_beastport")
    m.hit("v2_up")
    assert not m.enabled("save")
    m.hit("new")
    assert not m.enabled("save_switch")
    m.hit("stay","v2_up","v1_delete")
    assert not m.enabled("save")
    m.hit("cancel")
    m.occupied["orbital_ring_beastport"] = 1
    m.hit("launch_ring")
    assert not m.enabled("add_orbital_ring_shipyard")
    m.hit("cancel")
    m = station(c,RING+"3")
    m.occupied["anchorage"] = 1
    m.hit("launch_ring")
    assert m.enabled("add_naval_logistics_office")
    m.hit("cancel")
    m = station(c,DEEP+"3")
    m.allow.add("is_fallen_empire")
    m.hit("launch_deep","add_listening_post")
    assert not m.enabled("add_dark_matter_listening_post")
    m.hit("uncheck_listening_post","add_dark_matter_listening_post")
    assert not m.enabled("add_listening_post")
    print("Exact selection, dependencies, both save paths, system, planet and detector conflicts OK",flush=True)


def ring_fixture(c):
    m = station(c,RING+"3")
    m.tech.update(("tech_xeno_relations", "tech_galactic_markets", "tech_planetary_shield_generator",
                   "tech_hyper_drive_2", "tech_command_matrix", "tech_neural_implants"))
    m.allow.update(("is_capital", "is_regular_empire", "any_system_planet_colony", "has_civic",
                    "has_valid_civic", "has_psi_corps_tradition", "has_policy_flag"))
    return m


def ring_local_rules(c):
    m = ring_fixture(c)
    other = station(c,"starbase_citadel")
    m.system_bases.append(other)
    planet = {100:["embassy","grand_embassy"],104:["galactic_stock_exchange"],
              108:["noble_estates"],109:["planetary_shield_generator"],
              110:["psi_corps"],111:["slave_processing"]}
    system = (16,17,27,68)
    m.hit("launch_ring")
    for i in (*planet, *system):
        assert m.enabled("add_"+c.catalog_items[i].name), i
        assert m.condition(Q+f"local_{i}", "yes", {}), i
    eligible = deepcopy(m)
    eligible.hit(*("add_"+c.catalog_items[i].name for i in (*planet, *system)))
    assert eligible.v[P+"d_add_building"] == 10
    assert all(eligible.v[P+f"d_state{j}"] == 0 for j in range(1,11))
    for i, names in planet.items():
        for name in names:
            for group in (m.planet_buildings, m.planet_queue):
                group.add("building_"+name)
                assert not m.condition(Q+f"local_{i}", "yes", {})
                assert m.enabled("add_"+c.catalog_items[i].name)
                group.clear()
    for i in system:
        name = c.catalog_items[i].name
        for group in (other.occupied, other.queued, m.queued):
            group[name] = 1
            assert not m.condition(Q+f"local_{i}", "yes", {})
            assert m.enabled("add_"+name)
            assert all(m.condition(Q+f"local_{k}", "yes", {}) for k in system if k != i)
            group.clear()
    # Other planets in the same system and stations outside it impose no limits.
    other.planet_buildings.add("building_embassy")
    remote = station(c,"starbase_citadel")
    remote.occupied["transit_hub"] = 1
    m.other_bases.append(remote)
    assert all(m.condition(Q+f"local_{i}", "yes", {}) for i in (*planet,*system))
    m.hit("cancel")
    m.kind = RING+"2"
    m.allow.difference_update(("is_capital", "any_system_planet_colony"))
    m.modifiers["resort_colony"] = 1
    m.hit("launch_ring", "add_ring_embassy_complex", "add_ring_galactic_stock_exchange",
          "add_command_center", "add_transit_hub", "add_ring_psi_corps", "add_ring_slave_processing_facility")
    for j, reason in enumerate(("capital","planet_type","ring_level","colony","planet_type","planet_type"),1):
        assert m.lookup_text(P+f"plan{j}_status") == Q+"skip_"+reason, (j,m.v[P+f"d_state{j}"])
    assert m.v[P+"d_add_building"] == 0 and m.enabled("save")
    m.allow.add("has_designation")
    assert m.condition(Q+"local_110", "yes", {})
    del m.modifiers["resort_colony"]
    m.modifiers["slave_colony"] = 1
    assert not m.condition(Q+"local_108", "yes", {})
    m.hit("cancel")
    m = ring_fixture(c)
    m.tech.remove("tech_xeno_relations")
    m.allow.discard("has_valid_civic")
    m.hit("launch_ring")
    assert not m.enabled("add_ring_embassy_complex") and not m.enabled("add_ring_noble_estates")
    m.hit("cancel")
    # A jammer never disqualifies the other two system buildings on a ring.
    m.occupied["communications_jammer"] = 1
    other.queued["communications_jammer"] = 1
    m.system_bases.append(other)
    m.hit("launch_ring","4k_show","add_command_center","add_transit_hub","add_communications_jammer")
    assert m.lookup_text(P+"plan3_status") == Q+"present"
    assert m.v[P+"d_add_building"] == 2 and m.v[P+"d_base_alloys"] == 350
    m.hit("save")
    assert c.shop(m,11)[1]
    print("Six planetary equivalents, four system limits, queues, capital, specialization and empire gates OK",flush=True)


def ring_local_orders(c):
    m = ring_fixture(c)
    m.planet_buildings.update(("building_galactic_stock_exchange","building_grand_embassy",
                               "building_planetary_shield_generator"))
    deneb = station(c,"starbase_citadel")
    deneb.occupied["transit_hub"] = 1
    m.system_bases.append(deneb)
    m.slots["building"] = m.occupied["building"] = 14
    m.sizes = {"alpha":"military_station_small"}
    m.designs = list(m.sizes)
    ids = [104,100,109,68]
    m.hit("launch_ring","4k_show",*("add_"+c.catalog_items[i].name for i in ids))
    assert m.read()[1] == ids
    assert m.v[P+"d_add_building"] == m.v[P+"d_base_days"] == m.v[P+"d_final_days"] == 0
    for r in ("alloys","rare_crystals"):
        assert m.v[P+"d_base_"+r] == m.v[P+"d_final_"+r] == 0
    switch = deepcopy(m)
    switch.hit("new","save_switch")
    assert switch.read("s11")[1] == ids
    m.hit("save")
    assert m.read("s11")[1] == ids and c.shop(m,11) == (True,False)
    for i in ids:
        reason = "planet_limit" if i != 68 else "system_limit"
        assert m.lookup_text(Q+f"tip_11_due{i}") == Q+"tip_11_skip_"+reason
    only = deepcopy(m)
    only.queued["building"] = 1
    only.hit("launch_ring","4k_df_defense","4k_df_cat1_1_add")
    assert only.v[Q+"df_view_duration"] == only.v[Q+"df_view_tab_duration"]
    only.hit("save")
    assert c.shop(only,11)[1]
    assert all(only.v[Q+f"q11_due{i}"] == 0 for i in ids)
    assert only.v[Q+"q11_alloys"] == only.v[Q+"df_s11_unit_net_alloys"]
    finish(c,only,11)
    assert not only.writes and only.defenses["alpha"] == 1
    # Reopen the same country record at a free ring, then change host conditions.
    m.planet_buildings.clear()
    m.system_bases.clear()
    m.occupied.clear()
    m.slots["building"] = 4
    m.hit("launch_ring")
    assert m.read()[1] == ids and m.v[P+"d_add_building"] == 4
    assert (m.v[P+"d_base_alloys"],m.v[P+"d_base_rare_crystals"],m.v[P+"d_base_days"]) == (700,900,1260)
    m.allow.remove("is_capital")
    m.planet_queue.add("building_galactic_stock_exchange")
    m.bonuses.update(starbase_buildings_cost_mult=-0.2,starbase_building_build_speed_mult=1)
    m.hit("4k_df_recalculate")
    assert m.v[P+"d_add_building"] == 2 and m.v[P+"d_base_days"] == 540
    assert (m.v[P+"d_final_alloys"],m.v[P+"d_final_rare_crystals"],m.v[P+"d_final_days"]) == (240,240,270)
    m.hit("save")
    assert c.shop(m,11)[1] and m.v[Q+"q11_days"] == 270
    m.queued["building"] = 1
    assert not c.shop(m,11)[1]
    m.queued.clear()
    for change in ("released","blocked"):
        stale = deepcopy(m)
        if change == "released":
            stale.planet_queue.clear()
        else:
            stale.planet_buildings.add("building_planetary_shield_generator")
        assert not c.shop(stale,11)[1]
        c.complete(stale,HULL+"11")
        assert stale.reports and not stale.writes and not stale.completions
    finish(c,m,11)
    assert m.delivered == ["ring_orbital_shield_generator","transit_hub"]
    m.hit("launch_ring")
    assert m.v[P+"d_add_building"] == 0 and m.read()[1] == ids
    m.hit("cancel")
    assert not c.shop(m,11)[1]
    print("Avangard zero work, defense alone, free ring 700/900/1260, partial quote, stale and repeat delivery OK",flush=True)


def defense(c):
    for kind, slots, cannon in ((RING+"1",2,False),(RING+"2",4,False),(RING+"3",6,True),
                                (DEEP+"1",9,True),(DEEP+"2",12,True),(DEEP+"3",15,True)):
        m = station(c,kind)
        ring = kind.startswith(RING)
        start = LAUNCH[1 if ring else 2]
        n = 11 if ring else 21
        m.sizes = {"alpha":"military_station_small", "beta":"ion_cannon"}
        m.designs = list(m.sizes)
        m.hit(start,"4k_show","4k_df_defense","4k_df_cat1_1_add","4k_df_cat8_1_add")
        view = Q+"df_view_"
        assert m.v[view+"limit"]==slots and m.v[view+"skip"]==int(not cannon)
        assert m.v[view+"extra"] == (9 if cannon else 1)
        if kind == RING+"3":
            m.hit("save")
            assert not c.shop(m,n)[1]
            m.occupied["defense_grid"]=1
            m.occupied["building"]=1
            m.hit(start,"4k_df_defense")
            assert m.v[view+"limit"] == 14
        if kind == DEEP+"1":
            short = deepcopy(m)
            short.hit("4k_df_row1_plus","save")
            assert not c.shop(short,n)[1]
        m.hit("4k_df_equipment")
        if ring:
            m.hit("add_orbital_ring_habitation")
            assert m.v[view+"net_influence"] == 25
            for group in ("net","base"):
                assert m.v[view+group+"_alloys"] == m.v[view+"tab_"+group+"_alloys"] + m.v[P+"d_base_alloys"]
            assert m.v[view+"base_days"] == m.v[view+"days"] + m.v[P+"d_base_days"]
        m.hit("save")
        assert c.shop(m,n) == (True,True), (kind,m.messages[-4:])
        if cannon:
            m.tech.remove("tech_titans")
            assert not c.shop(m,n)[1]
            m.tech.add("tech_titans")
        wrong = deepcopy(m)
        wrong.kind = DEEP+"3" if ring else RING+"3"
        assert not c.shop(wrong,n)[0]
        c.complete(wrong,HULL+f"{n:02}")
        assert not wrong.writes and not wrong.defenses and not wrong.completions
        finish(c,m,n)
        assert m.defenses == Counter(alpha=1,beta=int(cannon))
    print("Six levels, skipped cannons, capacity, mixed prices, exact project and wrong target OK",flush=True)


def boundaries(c):
    m = station(c,RING+"3")
    m.slots["module"] = 300
    m.hit("launch_ring","4k_show","add_orbital_ring_anchorage")
    code, = m.read()[1]
    m.v[P+f"d_qty{code}"] = 299
    m.run(c.effects[P+"refresh"])
    m.hit("v1_plus")
    assert m.read()[1] == [code]*300
    assert not m.enabled("v1_plus") and not m.enabled("add_orbital_ring_habitation")
    m.hit("save")
    assert c.shop(m,11)[1]
    m.queued["module"] = 1
    assert not c.shop(m,11)[1]
    m.queued.clear()
    m.slots["module"] = 299
    assert not c.shop(m,11)[1]
    m.slots["module"] = 300
    broken = deepcopy(m)
    broken.v[P+"s11_used"] = broken.v[P+f"s11_qty{code}"] = 301
    assert not c.shop(broken,11)[1]
    finish(c,m,11)
    assert m.writes == [("module",j,"orbital_ring_anchorage") for j in range(1,301)]
    m = station(c,RING+"3")
    m.hit("launch_ring","add_orbital_ring_anchorage","add_naval_logistics_office")
    assert not m.enabled("add_naval_logistics_office")
    m.owned = False
    assert not m.enabled("save") and not m.enabled("4k_df_recalculate")
    m.owned = True
    m.hit("cancel")
    neighbor = station(c,RING+"3")
    m.system_bases.append(neighbor)
    neighbor.occupied["shipyard"] = 1
    m.hit("launch_ring")
    assert m.enabled("add_orbital_ring_shipyard")
    neighbor.queued["orbital_ring_beastport"] = 1
    assert not m.enabled("add_orbital_ring_shipyard")
    m.hit("cancel")
    m = station(c,RING+"3")
    m.occupied[c.catalog_items[78].name] = 2
    m.hit("launch_ring")
    assert m.v[Q+"df_view_limit"] == 6
    m.allow.update(("overlord", "holding_orbital_assembly_complex"))
    m.hit("4k_df_defense")
    assert m.v[Q+"df_view_limit"] == 8
    print("299/300/301, installation, queue, ownership, neighbouring ring and conditional holding OK",flush=True)


def mixed(c):
    m = station(c,RING+"3")
    m.bonuses.update(starbase_modules_cost_mult=-0.2, ship_military_station_small_cost_mult=-0.1,
                     starbase_module_build_speed_mult=6, shipclass_military_station_build_speed_mult=6)
    m.sizes = {"alpha":"military_station_small"}
    m.designs = list(m.sizes)
    m.hit("launch_ring","4k_show","4k_df_defense","4k_df_cat1_1_add","4k_df_equipment",
          "add_orbital_ring_habitation")
    view = Q+"df_view_"
    assert m.v[view+"tab_duration"] == 9 and m.v[P+"d_calendar"] == 52
    assert m.v[view+"duration"] == 60
    expected = m.v[view+"tab_base_alloys"]*0.9+160
    assert m.v[view+"net_alloys"] == expected and m.v[view+"net_influence"] == 20
    m.hit("save")
    assert c.shop(m,11)[1] and m.v[Q+"q11_days"] == 60 and m.v[Q+"q11_alloys"] == expected
    m.designs.remove("alpha")
    assert not c.shop(m,11)[1]
    m.designs.append("alpha")
    m.kind = RING+"2"
    assert not c.shop(m,11)[1]
    m.kind = RING+"3"
    m.occupied["defense_grid"] = 1
    assert not c.shop(m,11)[1]
    print("Separate discounts, combined 60 instead of 61 days, stale design, level and limit OK",flush=True)


def stock_checks(c):
    from economy import order_resources
    resources = order_resources(c.catalog_items.values())
    stock = c.triggers[Q+"purchase"][3:]
    assert len(stock) == len(resources) == 11
    for n in f.IDS:
        m = c.Draft()
        args = {"ID":f"{n:02}", "SLOT":str(n)}
        for test,r in zip(stock,resources,strict=True):
            key = c.expand(fields(test)["fail_text"],args)
            assert key == Q+f"tip_{n:02}_shortage_{r}"
            amount = Q+f"q{n}_{r}"
            m.stock[r] = 0
            assert m.test([test],args)
            m.v[amount] = 0
            assert m.test([test],args)
            m.v[amount] = 18.75
            m.stock[r] = 14
            assert not m.test([test],args) and m.resolve(key) == f"£{r}£ §R4.75§!"
            m.stock[r] = 18.75
            assert m.test([test],args)
    print("30 shared purchase calls: absent/zero amounts, shortage text and exact stock for 11 resources OK",flush=True)


def sparse_orders(c):
    # Installed or skipped groups must remain distinguishable from deleted groups.
    m = station(c,"starbase_citadel")
    m.occupied.update(building=1,crew_quarters=1)
    m.hit("launch","4k_show","add_crew_quarters","add_shipyard","v2_plus","save")
    q = Q+"q1_due"
    for data in (m.v,m.ship_quote):
        assert {k:v for k,v in data.items() if k.startswith(q)} == {q+"1":2, q+"5":0}
    summary = c.order_summary(m)
    assert summary.count("×") == 2 and summary.index("$sm_shipyard$") < summary.index("$sm_crew_quarters$")
    assert c.shop(m,1)[1]
    for key in ("1","5","2"):
        broken = deepcopy(m)
        if key == "2":
            broken.v[q+key] = 0
        else:
            del broken.v[q+key]
        assert not c.shop(broken,1)[1]
        c.complete(broken,HULL+"01")
        assert not broken.writes and broken.reports == [Q+"report_stale_plan"]
    m.hit("launch","v1_down","save")
    assert c.order_summary(m) == summary
    m.hit("launch","v2_delete","save")
    assert all(q+"5" not in data for data in (m.v,m.ship_quote))
    assert c.shop(m,1)[1]
    m.occupied.update(module=1,shipyard=1)
    assert not c.shop(m,1)[1]
    m.hit("launch","4k_df_recalculate","cancel")
    assert c.shop(m,1)[1] and m.v[q+"1"] == m.ship_quote[q+"1"] == 1

    # A unique building may become unavailable after payment, or only become available then.
    m = station(c,"starbase_citadel")
    m.tech.add("tech_xeno_linguistics")
    other = c.Draft()
    m.other_bases = [other]
    m.hit("launch","4k_show","add_recruitment_office","add_crew_quarters","save")
    assert c.shop(m,1)[1] and m.v[Q+"q1_days"] == 900
    other.occupied["recruitment_office"] = 1
    assert not c.shop(m,1)[1]
    paid = deepcopy(m)
    finish(c,paid,1)
    assert paid.delivered == ["crew_quarters"]
    m.hit("launch","cancel")
    assert c.shop(m,1)[1] and m.v[Q+"q1_days"] == 180
    other.occupied.clear()
    assert not c.shop(m,1)[1]
    finish(c,m,1)
    assert m.delivered == ["crew_quarters"]
    print("Sparse quote membership, selected zero, catalogue order, cleanup and unique limits OK",flush=True)


def locks(c):
    from reserve import RESOURCE, LIMIT, ACCOUNT
    reserves = c.scripts("strategic_resources")
    assert set(reserves) == ({RESOURCE+str(j) for j in f.IDS} if c.RESERVE else set())
    if not c.RESERVE:
        assert Q+"unlocked" not in c.triggers and Q+"reserve_init" not in c.effects
        return
    allocated = station(c,DEEP+"3")
    allocated.flags.update((ACCOUNT,ACCOUNT+"_ring",ACCOUNT+"_deep"))
    for n in f.IDS:
        if f.number(n) <= 2:
            allocated.stock[RESOURCE+str(n)] = LIMIT-1
    allocated.run(c.effects[Q+"reserve_init"])
    assert all(allocated.stock[RESOURCE+str(n)] == LIMIT-int(f.number(n)<=2) for n in f.IDS)
    m = station(c, DEEP+"3")
    m.hit("launch_deep", "4k_show", "add_listening_post", "save")
    key = RESOURCE+"21"
    a,b = deepcopy(m),deepcopy(m)
    a.stock = b.stock = m.stock
    assert c.shop(a,21)[1]
    a.stock[key] -= 1
    a.platform_use = 1/15
    b.hit("launch_deep")
    assert not b.enabled("save") and not b.enabled("4k_hide")
    b.hit("cancel")
    assert c.shop(b,21)[1]
    b.stock[key] -= 1
    b.platform_use = 1/15
    # One manual cancellation restores one unit in the native queue.
    a.stock[key] += 1
    a.platform_use = 0
    a.hit("launch_deep")
    assert not a.enabled("save") and not a.enabled("uncheck_listening_post")
    a.hit("cancel")
    a.kind = RING+"3"
    a.hit("launch_ring")
    assert a.enabled("save") and a.stock[key] == LIMIT-1
    a.hit("cancel")
    b = deepcopy(b)
    c.complete(b,HULL+"21")
    c.complete(b,HULL+"21")
    assert b.stock[key] == LIMIT and len(b.completions) == 1 and b.deleted == 1
    b.hit("launch_deep")
    assert b.enabled("save")
    print("Shared 01 across two citadels, native refund model, isolated ring and final unlock OK",flush=True)

    # Exercise slot 10 through actual editor navigation and simulate two native charges.
    m.hit("launch_deep")
    for _ in range(9):
        m.hit("new","add_listening_post","4k_show","save")
        m.hit("launch_deep")
    assert m.v[P+"slot"] == 10
    m.hit("cancel")
    key = RESOURCE+"30"
    for cancel_first in (True,False):
        a,b = deepcopy(m),deepcopy(m)
        b.stock = a.stock
        a.hit("launch_deep","v1_delete")
        assert c.shop(b,30)[1]
        a.stock[key] -= 1
        a.platform_use = 1/15
        assert not a.enabled("save") and not a.enabled("4k_hide")
        a.run(c.effects[P+"commit"])
        assert a.read("s30")[1] == [37]
        a.hit("cancel")
        paid = a.v[Q+"q30_alloys"]
        a.bonuses["starbase_buildings_cost_mult"] = -0.5
        a.hit("launch_deep","4k_df_recalculate","cancel")
        assert a.v[Q+"q30_alloys"] == paid
        b.hit("launch_deep","4k_df_recalculate","cancel")
        assert c.shop(b,30)[1]
        b.stock[key] -= 1
        b.platform_use = 1/15
        assert a.stock[key] == LIMIT-2
        if cancel_first:
            a.stock[key] += 1
            a.platform_use = 0
        else:
            c.complete(b,HULL+"30")
            c.complete(b,HULL+"30")
        assert a.stock[key] == LIMIT-1
        a,b = deepcopy((a,b))
        a.hit("launch_deep")
        assert not a.enabled("save") and not a.enabled("v1_delete")
        a.hit("previous")
        assert a.enabled("save")
        a.hit("next","cancel")
        if cancel_first:
            c.complete(b,HULL+"30")
        else:
            a.stock[key] += 1
            a.platform_use = 0
        assert len(b.completions) == b.deleted == 1 and a.stock[key] == LIMIT
        a.hit("launch_deep")
        assert a.enabled("save")
    lost,payer = deepcopy(m),deepcopy(m)
    lost.payers["event_target:"+Q+"payer_30@this"] = payer
    lost.owned = False
    lost.stock[key] -= 2
    payer.stock[key] -= 1
    c.complete(lost,HULL+"30")
    c.complete(lost,HULL+"30")
    assert not lost.completions and not lost.writes and lost.deleted == 1
    assert payer.stock[key] == LIMIT and lost.stock[key] == LIMIT-2
    print("Slot 10: existing balances, paid snapshot, stale draft, both refund orders and payer change OK",flush=True)


def row_bounds(c, catalogs):
    # Compare the generated labels against the full lists, before technology filtering.
    m = c.Draft()
    for code, d in c.catalog_items.items():
        lists = [group for group in catalogs.values() if d in group]
        position = max(sum(x.kind == d.kind and x.code <= code for x in group) for group in lists)
        length = max(map(len, lists))
        for column, limit in ((d.kind, position), ("row", length)):
            for j in {1, limit, limit+1}:
                key = f"catalog_{column}_{j}" if column != "row" else f"row{j}"
                if P+key+"_name" not in c.lookups:
                    assert j > limit
                    continue
                field = f"{column}_id" if column != "row" else "r"
                m.v[P+f"d_{field}{j}"] = code
                for mode in ("name", "icon"):
                    label = m.lookup_text(P+key+"_"+mode)
                    if j > limit:
                        assert label == "BLANK_STRING"
                    elif len(d.variants) > 1:
                        assert label == P+f"{mode}_of_{code}"
                    else:
                        assert label == (d.variants[0][0] if mode == "name" else P+f"icon_{code}_0")
                if column == "row":
                    label = m.lookup_text(P+f"plan{j}_detail")
                    assert label == (P+f"4k_requires_{code}" if j <= limit else "BLANK_STRING")
    print("First, last and excluded catalogue and draft rows for all 113 components OK",flush=True)


def deep_shortfalls(c):
    # Seven targets from the 0.3.6 citadel example, including already installed groups.
    codes = [5, 7, 23, 24, 37, 44, 66]
    names = [c.catalog_items[i].name for i in codes]
    m = station(c, DEEP+"3")
    m.tech.update(("tech_archaeo_overcharger", "tech_living_state", "tech_synchronized_defences",
                   "tech_pyroclastic_resonation"))
    m.allow.update(("has_shroud_dlc", "any_system_planet_colony"))
    m.slots["building"] = 7
    m.hit("launch_deep", "4k_show", *("add_"+name for name in names), "save")
    assert m.read("s21")[1] == codes
    prefix = Q+"q21_due"
    fields = 0
    for installed in (0, 3, 7):
        base = deepcopy(m)
        base.occupied.update(names[:installed])
        base.occupied["building"] = installed
        for data in (base.v, base.ship_quote):
            data.update({prefix+str(i):0 for i in c.catalog_items})
        base.hit("launch_deep", "4k_df_recalculate", "cancel")
        for data in (base.v, base.ship_quote):
            due = {k:v for k,v in data.items() if k.startswith(prefix)}
            assert due == {prefix+str(i):int(j >= installed) for j,i in enumerate(codes)}, (installed,due)
            fields += len(due)
        assert c.shop(base,21) == (True, installed < 7)
        if installed < 7:
            finish(c,base,21)
            assert base.delivered == names[installed:]
    assert fields == 42
    print("Three citadels, seven groups, 678 fields reduced to 42, installation in template order OK",flush=True)


def ordinary(c):
    # Ordinary starbases must register only their own ten hulls.
    designs = c.designs
    c.designs = {k:v for k,v in designs.items() if v in {HULL+f"{n:02}" for n in f.slots(0)}}
    try:
        c.navigation_test()
        c.removal_test()
        c.equipment_rules_test()
        c.visibility_test()
        c.order_test()
        c.all_slots_test()
        c.combined_order_test()
    finally:
        c.designs = designs


def run(c):
    catalogs = inspect(c)
    c.verify_depth()
    c.verify_script_bases()
    stock_checks(c)
    sparse_orders(c)
    deep_shortfalls(c)
    row_bounds(c,catalogs)
    deep_catalog(c)
    ring_example(c)
    conflicts(c)
    ring_local_rules(c)
    ring_local_orders(c)
    boundaries(c)
    mixed(c)
    defense(c)
    station_orders(c,catalogs)
    locks(c)
    ordinary(c)

