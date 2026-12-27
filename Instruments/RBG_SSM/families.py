"""Shared editor, separate country records and station-local order routing."""
from records import SLOTS, assign, branch, check
from sources import PROFILE
from orders import PREFIX, block, define

KINDS = ("starbase", "ring", "deep")
LABELS = ("shipclass_starbase", "orbital_ring", "dsc_name")
BANKS = range(len(KINDS))
IDS = range(1, len(KINDS) * SLOTS + 1)


def number(n):
    return (n-1) % SLOTS + 1


RESERVED = tuple(n for n in IDS if number(n) <= 2)


def bank(n):
    return (n-1) // SLOTS


def active(index):
    return check("4k_family", "=", index)


def station(index):
    return PREFIX + KINDS[index] + "_station = yes"


def slots(index):
    return range(index*SLOTS+1, (index+1)*SLOTS+1)


def triggers(editor):
    for i, kind in enumerate(KINDS):
        sizes = (PROFILE["defense"]["levels"][1:] if not i else
                 [size for size, entry in editor.levels.items() if entry["kind"] == kind])
        geometry = ["is_scope_type = starbase", "exists = ship", "exists = fleet", "exists = owner",
                    "owner = { is_ai = no is_multiplayer = no }"]
        if i == 1:
            geometry.append("exists = planet")
        yield define(kind+"_station", [*geometry, block("OR", ["has_starbase_size = "+s for s in sizes])])
        if i:
            test = [station(i), "is_owned_by = from"]
            yield define(kind+"_selected", [block("switch", ["trigger = is_scope_type",
                block("starbase", test),
                block("ship", ["exists = starbase.ship", "is_same_value = starbase.ship", block("starbase", test)]),
                block("fleet", ["exists = starbase.ship.fleet", "is_same_value = starbase.ship.fleet",
                                block("starbase", test)]), "default = { always = no }"])])
        # Verify saved codes even if a record was corrupted.
        legal = {d.code for d in editor.catalogs_by_type[kind]}
        yield define(f"catalog_{kind}", [check("s$SLOT$_n", "<=", len(legal)),
            *(check(f"s$SLOT$_qty{d.code}", "=", 0) for d in editor.items if d.code not in legal)])
        for n in slots(i):
            yield define(f"target_{n}", [station(i)])
            yield define(f"catalog_check_{n}", [PREFIX+f"catalog_{kind} = {{ SLOT = {n} }}"])
    # Outposts remain available for planning only.
    yield define("session_station", [block("OR", [
        block("AND", [block("owner", [active(i)]), station(i) if i else
            block("OR", [station(0), "has_starbase_size = starbase_outpost"])]) for i in BANKS])])


def account(load):
    lines = []
    for i, kind in enumerate(KINDS):
        count = "4k_"+kind+"_count"
        selected = "4k_"+kind+"_last_slot"
        if load:
            body = [assign("count", 0), assign("slot", 1),
                    branch("is_variable_set = rbg_ssm_"+selected,
                        assign("count", "rbg_ssm_"+count)+" "+assign("slot", "rbg_ssm_"+selected))]
        else:
            body = [assign(count, "rbg_ssm_count"), assign(selected, "rbg_ssm_slot")]
        lines.append(branch(active(i), " ".join(body), i > 0))
    return "\n\t".join(lines)


def authored(rel, contents):
    if rel == "descriptor.mod":
        return contents.replace('version="0.3.0"', 'version="0.3.6"')
    if rel == "common/scripted_triggers/rbg_ssm_4k_orders.txt":
        return contents[contents.index("# Starbase scope."):].replace(
            "rbg_ssm_4k_station = yes", "rbg_ssm_4k_target_$SLOT$ = yes")
    if rel == "common/scripted_effects/rbg_ssm_editor.txt":
        start = contents.index("\tif = {\n\t\tlimit = { NOT = { is_variable_set = rbg_ssm_selected")
        end = contents.index("\trbg_ssm_4k_check_designs", start)
        contents = contents[:start]+"\t"+account(True)+"\n"+contents[end:]
        contents = contents.replace(assign("selected", "rbg_ssm_slot"), account(False))
        clear_planet = branch("exists = event_target:rbg_ssm_4k_planet",
                              "clear_global_event_target = rbg_ssm_4k_planet")
        contents = contents.replace("clear_global_event_target = rbg_ssm_4k_focus",
                                    "clear_global_event_target = rbg_ssm_4k_focus\n\t"+clear_planet)
        contents = contents.replace("clear_variable = rbg_ssm_slot",
                                    "clear_variable = rbg_ssm_slot\n\tclear_variable = rbg_ssm_4k_family")
    if rel.endswith(".yml"):
        import re
        from sources import HERE
        language = rel.split("/")[1]
        extra = (HERE/"templates"/f"stations_l_{language}.yml").read_text(encoding="utf-8-sig")
        contents = re.sub(r"(?m)^ rbg_ssm_4k_df_(citadel|tip_skip|needs_citadel):.*\n", "", contents)
        contents = contents.rstrip()+"\n"+"\n".join(extra.splitlines()[1:])+"\n"
    return contents


def labels(editor):
    for n in IDS:
        if bank(n) == 0:
            continue
        key = f"template_{n:02}"
        suffix = " · $"+LABELS[bank(n)]+"$"
        editor.dynamic(key, f"$rbg_ssm_template_{number(n):02}$"+suffix)
        for alias in (key+"_plural", f"4k_design_{n:02}", f"4k_section_{n:02}"):
            editor.dynamic(alias, "$rbg_ssm_"+key+"$")
        if editor.reserve and n in RESERVED:
            editor.dynamic(f"4k_reserve_{n}", "$rbg_ssm_4k_reserve_"+str(number(n))+"$"+suffix)
            editor.dynamic(f"4k_reserve_{n}_desc", "$rbg_ssm_4k_reserve_1_desc$")


def header(editor):
    focus = "event_target:rbg_ssm_4k_focus"
    for i, kind in enumerate(KINDS):
        key = "4k_station_"+kind
        name = "§Y["+focus+".GetName]§!"
        if i == 1:
            name += " · [event_target:rbg_ssm_4k_planet.GetName]"
        caption = editor.dynamic(key+"_caption", "$"+LABELS[i]+"$ · "+name)
        editor.label(key, 196, 5, 363, 34, caption, "has_country_flag = rbg_ssm_open "+active(i),
                     font="font_text_14", multiline=True, tip=caption)
