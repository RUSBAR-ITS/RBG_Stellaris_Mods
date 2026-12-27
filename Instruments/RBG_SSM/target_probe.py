"""Stage a route-only trial on top of the released SSM 4K payload."""
from pathlib import Path
import shutil

from sources import MOD_4K, HERE, WORK_4K, PROFILE, fields, one, source, window
from orders import block

WORK = WORK_4K / "target_032"
GUI = "interface/zz_rbg_ssm_4k_starbase_view.gui"
KEY = "rbg_ssm_4k_probe"
HEADERS = {"ring": "modules_info_header", "deep": "buildings_info_header"}
LANES = {"ring": "ring", "a": "deep", "b": "deep"}
LEVELS = {k: data["prefix"] for k, data in PROFILE["defense"]["additional"].items()}
PINS = ("station", "ship", "fleet", "owner")
SOURCE = HERE / "templates" / "target_probe"


def host():
    raw, entries = source(GUI, root=MOD_4K, work=WORK)
    main = window(one(entries, "guiTypes"), "starbase_view")
    tab = window(main, "starbase_tab")
    lines = raw.splitlines(keepends=True)
    for kind, name in HEADERS.items():
        header = window(tab, name)
        siblings = tab[3][1]
        following = siblings[siblings.index(header) + 1]
        assert fields(following)["name"] == name.removesuffix("_header")
        end = following[5] - 2
        while not lines[end].strip():
            end -= 1
        assert lines[end].strip() == "}"
        # The ring control shares coordinates with the mutually exclusive regular launcher.
        ident = f"{KEY}_{kind}_launch"
        lines[end] = f'''				effectButtonType = {{
					name = "{ident}"
					position = {{ x = 936 y = 7 }}
					quadTextureSprite = "GFX_button_dark"
					size = {{ x = 234 y = 54 }}
					buttonText = "rbg_ssm_templates"
					buttonFont = "font_text_16"
					clicksound = "interface"
					effect = "{ident}"
				}}
''' + lines[end]
    return "".join(lines)


def gates():
    for kind, stem in LEVELS.items():
        yield block(f"{KEY}_{kind}", ["optimize_memory", "exists = owner", "exists = ship", "exists = fleet",
            "owner = { is_ai = no is_multiplayer = no }",
            block("OR", [f"has_starbase_size = {stem}{n}" for n in range(1, 4)])])
        test = f"{KEY}_{kind} = yes is_owned_by = from"
        yield block(f"{KEY}_{kind}_selected", ["optimize_memory", block("switch", [
            "trigger = is_scope_type", block("starbase", [test]),
            block("ship", ["exists = starbase.ship", "is_same_value = starbase.ship", block("starbase", [test])]),
            block("fleet", ["exists = starbase.ship.fleet", "is_same_value = starbase.ship.fleet",
                            block("starbase", [test])]), "default = { always = no }"])])
    for lane, kind in LANES.items():
        pin = f"{KEY}_{lane}"
        checks = [f"{KEY}_{kind} = yes"]
        for attr in PINS:
            target = f"event_target:{pin}_{attr}"
            checks.append(f"exists = {target}")
            eq = f"is_same_value = {target}"
            checks.append(eq if attr == "station" else block(attr, [eq]))
        yield block(pin+"_bound", ["optimize_memory", *checks])
        yield block(pin+"_visible", ["optimize_memory", pin+"_bound = yes",
             block("owner", ["count_owned_design = { count = 1 limit = { is_ship_size = "+pin+" } }",
                             "count_owned_design = { count = 1 limit = { is_ship_size = "+KEY+"_echo } }"])])


def buttons():
    for kind in LEVELS:
        name = f"{KEY}_{kind}"
        test = [name+"_selected = yes", "from = { NOT = { has_country_flag = rbg_ssm_open } }"]
        routes = [f"{KEY}_{lane}" for lane, target in LANES.items() if target == kind]
        ready = block("OR", [route+"_visible = yes" for route in routes])
        available = block("OR", [condition for route in routes for condition in (
            route+"_bound = yes", "NOT = { exists = event_target:"+route+"_station }")])
        allow = list(test)
        for message, check in (("ready", block("NOT", [ready])), ("busy", available)):
            allow.append(block("custom_tooltip", ["fail_text = "+KEY+"_"+message,
                block("switch", ["trigger = is_scope_type", block("starbase", [check]),
                                 block("default", [block("starbase", [check])])])]))
        choose = name+"_select = yes"
        yield block(name+"_launch", [block("potential", test), block("allow", allow),
            block("effect", ["custom_tooltip = "+KEY+"_help", block("hidden_effect", [
                block("if", [block("limit", test),
                    "if = { limit = { is_scope_type = starbase } "+choose+" }",
                    "else = { starbase = { "+choose+" } }"])])])])


def designs(folder):
    template = (HERE / "templates" / (folder+".txt")).read_text(encoding="utf8").strip()
    for lane in (*LANES, "echo"):
        name = KEY + "_" + lane
        part = template.replace("rbg_ssm_template_@ID@", name).replace(
            "rbg_ssm_4k_design_@ID@", name+"_design").replace("rbg_ssm_4k_section_@ID@", name+"_section")
        if folder == "ship_sizes":
            visible = "always = no" if lane == "echo" else name+"_visible = yes"
            possible = "always = no" if lane == "echo" else visible+" used_defense_platform_capacity_percent < 1"
            part = part.replace("@DAYS@", "1").replace("@CATEGORY@", "starbases")
            part = part[:part.index("\tpotential_construction")] + (
                "\tpotential_construction = { "+visible+" }\n\tpossible_construction = { "+possible+" }\n}")
        assert "@" not in part
        yield part


def effects():
    # Resolve names before Stellaris parses quoted strings or nested effect arguments.
    yield (SOURCE / "selection.txt").read_text(encoding="utf8").strip()
    route = (SOURCE / "effects.txt").read_text(encoding="utf8").strip()
    for lane in LANES:
        yield route.replace("@LANE@", lane)


def completion():
    yield "namespace = "+KEY
    branches = []
    for lane in LANES:
        size = f"is_ship_size = {KEY}_{lane}"
        branches.append(block("else_if" if branches else "if", ["limit = { "+size+" }",
                        f"{KEY}_{lane}_finish = yes"]))
    yield block("ship_event", ["id = "+KEY+".1", "hide_window = yes", "is_triggered_only = yes",
        block("trigger", [block("OR", ["is_ship_size = "+KEY+"_"+k for k in LANES]),
                          "NOT = { has_ship_flag = "+KEY+"_processed }"]),
        block("immediate", ["set_ship_flag = "+KEY+"_processed", *branches,
                            "delete_ship = { target = root kill_leader = no }"])])


def stage(dest):
    if dest not in (WORK / "mod", WORK / "verify"):
        raise ValueError(dest)
    base = {p.relative_to(MOD_4K) for p in MOD_4K.rglob("*") if p.is_file()}
    descriptor = (MOD_4K / "descriptor.mod").read_text(encoding="utf8")
    assert len(base) == 67 and 'version="0.3.0"' in descriptor and 'supported_version="v4.6.*"' in descriptor
    generated = {GUI: host(), "descriptor.mod": descriptor.replace('version="0.3.0"', 'version="0.3.2"')}
    for folder, sections in (("common/scripted_triggers", gates()), ("common/button_effects", buttons()),
                             ("common/scripted_effects", effects()), ("events", completion())):
        generated[f"{folder}/{KEY}.txt"] = "\n\n".join(sections)+"\n"
    for folder in ("ship_sizes", "section_templates", "global_ship_designs"):
        generated[f"common/{folder}/{KEY}.txt"] = "\n\n".join(designs(folder))+"\n"
    generated[f"common/on_actions/{KEY}.txt"] = "on_ship_built = { events = { "+KEY+".1 } }\n"
    for language in ("russian", "english"):
        name = f"{KEY}_l_{language}.yml"
        text = (SOURCE / name).read_text(encoding="utf-8-sig").rstrip()+"\n"
        for lane in (*LANES, "echo"):
            for suffix in ("_plural", "_section", "_design"):
                text += f' {KEY}_{lane}{suffix}: "${KEY}_{lane}$"\n'
        generated[f"localisation/{language}/{name}"] = "\ufeff"+text
    changed = {Path(name) for name in generated}
    assert base & changed == {Path(GUI), Path("descriptor.mod")}
    unexpected = {p.relative_to(dest) for p in dest.rglob("*") if p.is_file()} - base - changed
    if unexpected:
        raise ValueError(f"Unexpected files in trial: {unexpected}")
    for rel in base - changed:
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(MOD_4K / rel, target)
    for rel, text in generated.items():
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf8", newline="\n")
    print(dest, len(base | changed), "files")


if __name__ == "__main__":
    stage(WORK / "mod")
