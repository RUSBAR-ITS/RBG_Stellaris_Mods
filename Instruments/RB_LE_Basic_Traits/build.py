"""Build the leader trait catalogs, veteran classes and vanilla removal menu."""
import argparse
import re
from pathlib import Path

from basic_order import display_groups
from catalog import Catalog, tokens
from destiny import Destiny
from icons import TraitIcons
from negative import Negative, SECTIONS
from tooltips import TraitTooltips
from vanilla import REPO, basic_traits, block, defined, leader_trait_fields
from veterans import SUBCLASSES, Veterans, alternatives

MOD = REPO / "RB_LE/mod"
INLINE = "inline_script = "
SELECTED = "event_target:rb_le_selected_leader"


def inline(script, **params):
    return INLINE + "{ script = rb_le/" + script + " " + " ".join(f"{k} = {v}" for k, v in params.items()) + " }"


def trait_page_entry(index, leader_condition, prepare_tooltip):
    visible = [
        block("limit", [
            "check_variable = { which = rb_le_trait_count value >= rb_le_trait_start_at }",
            "check_variable = { which = rb_le_trait_count value <= rb_le_trait_end_at }",
        ]),
        "change_variable = { which = rb_le_trait_slot value = 1 }",
        f"rb_le_store_trait_index = {{ INDEX = {index} }}",
    ]
    if prepare_tooltip:
        visible.append(f"{prepare_tooltip} = yes")
    return block("if", [
        f"limit = {{ {SELECTED} = {{ {leader_condition} }} }}",
        "change_variable = { which = rb_le_trait_count value = 1 }",
        block("if", visible),
    ])


def localization_keys(game, language="english"):
    return game.localization(language)


def scoped_localization_keys(strings):
    # A rank can reuse another rank's text through one or more localization keys.
    scoped = {key for key, value in strings.items() if "[" in value}
    users = {}
    for key, value in strings.items():
        if "$" in value:
            for ref in re.findall(r"\$([\w.]+)(?:\|[^$]*)?\$", value):
                users.setdefault(ref, []).append(key)
    pending = list(scoped)
    while pending:
        for key in users.get(pending.pop(), ()):
            if key not in scoped:
                scoped.add(key)
                pending.append(key)
    return scoped


def label(key, tips, parents):
    if key in tips.loc:
        return tips.leader_text(key)
    root, rank = key, 1
    while root in parents:
        root = parents[root]
        rank += 1
    return tips.leader_text(root) + {2: " II", 3: " III"}[rank]


def page_slots(rules, effects):
    slots = range(1, 11)
    rules.append(block("rb_le_trait_index_visible", [block("OR", [
        f"check_variable = {{ which = rb_le_trait_slot_{slot} value = $INDEX$ }}" for slot in slots])]))
    effects.append(block("rb_le_store_trait_index", [
        block("if" if slot == 1 else "else_if", [
            f"limit = {{ check_variable = {{ which = rb_le_trait_slot value = {slot} }} }}",
            f"set_variable = {{ which = rb_le_trait_slot_{slot} value = $INDEX$ }}"]) for slot in slots]))
    effects.append(block("rb_le_reset_trait_slots", [
        f"set_variable = {{ which = rb_le_trait_slot_{slot} value = 0 }}" for slot in slots]))
    effects.append(block("rb_le_clear_trait_slots", [f"clear_variable = rb_le_trait_slot_{slot}" for slot in slots]))


def grant_page_rows(folder, groups, preparations):
    entries, options = [], []
    for keys, tight in groups:
        if tight:
            entries.append("set_variable = { which = rb_le_trait_group_size value = 0 }")
            for key in keys:
                entries.append(block("if", [
                    f"limit = {{ {SELECTED} = {{ rb_le_can_{key} = yes }} }}",
                    "change_variable = { which = rb_le_trait_group_size value = 1 }"]))
            entries.append("rb_le_fit_trait_group = yes")
        for key in keys:
            index = len(options) + 1
            entries.append(trait_page_entry(index, f"rb_le_can_{key} = yes", preparations[key]))
            options.append(inline("trait_option", TRAIT=key, FOLDER=folder, INDEX=index))
    if any(tight for _, tight in groups):
        entries.extend("clear_variable = rb_le_trait_group_" + key for key in ("size", "end", "page_end"))
    return entries, options


def veteran_outputs(veterans, preparations):
    rules = [
        block("rb_le_has_subclass", [
            alternatives("leader_class", ["scientist", "official", "commander"]),
            "num_leader_traits = { is_subclass = yes value = 0 }"]),
        block("rb_le_has_veteran", [block("OR", ["rb_le_can_" + k + " = yes" for k in veterans.defs])]),
    ]
    effects = []
    screens = ["namespace = rb_le"]
    for folder, event, title, back, groups in [
        ("subclass", "rb_le.33", "rb_le_veteran_class", "rb_le.12", [(SUBCLASSES, False)]),
        ("veteran", "rb_le.34", "rb_le_folder_veteran", "rb_le.31", veterans.groups),
    ]:
        scan = "rb_le_scan_" + folder
        screen = [f"id = {event}", inline("editor_screen", TITLE=title, DESC="rb_le_trait_page_desc",
                                          PICTURE="GFX_rb_le_evt_veteran_traits"),
                  "immediate = { rb_le_collect_trait_page = { SCAN = " + scan + " } }"]
        entries, options = grant_page_rows(folder, groups, preparations)
        screen.extend(options)
        for keys, _ in groups:
            for key in keys:
                condition = (["rb_le_has_subclass = yes", "leader_class = " + key.split("_")[1]]
                             if folder == "subclass" else veterans.eligibility(key))
                rules.append(block("rb_le_can_" + key, condition))
        if folder == "veteran":
            screen.append(inline("page_navigation", PAGE="rb_le_trait_page", PAGES="rb_le_trait_pages", EVENT=event))
        effects.append(block(scan, entries))
        screen.append(inline("menu_navigation", BACK=back))
        screens.append(block("country_event", screen))
    effects.extend([
        block("rb_le_fit_trait_group", [
            "set_variable = { which = rb_le_trait_group_page_end value = rb_le_trait_count }",
            "divide_variable = { which = rb_le_trait_group_page_end value = 10 }",
            "ceiling_variable = rb_le_trait_group_page_end",
            "multiply_variable = { which = rb_le_trait_group_page_end value = 10 }",
            "set_variable = { which = rb_le_trait_group_end value = rb_le_trait_count }",
            "change_variable = { which = rb_le_trait_group_end value = rb_le_trait_group_size }",
            block("if", [block("limit", [
                "check_variable = { which = rb_le_trait_group_size value <= 10 }",
                "check_variable = { which = rb_le_trait_count value < rb_le_trait_group_page_end }",
                "check_variable = { which = rb_le_trait_group_end value > rb_le_trait_group_page_end }"]),
                "set_variable = { which = rb_le_trait_count value = rb_le_trait_group_page_end }"])]),
        block("rb_le_reopen_subclass", ["country_event = { id = rb_le.12 }"]),
        block("rb_le_reopen_veteran", [
            block("if", [f"limit = {{ rb_le_has_selected = yes {SELECTED} = {{ rb_le_has_veteran = yes }} }}",
                         "country_event = { id = rb_le.34 }"]),
            block("else_if", [f"limit = {{ rb_le_has_selected = yes {SELECTED} = {{ OR = {{ rb_le_has_basic = yes rb_le_has_destiny = yes rb_le_has_negative = yes }} }} }}",
                              "country_event = { id = rb_le.31 }"]),
            "else = { country_event = { id = rb_le.30 } }"]),
    ])
    return {"events/rb_le_veteran_trait_events.txt": screens,
            "common/scripted_triggers/rb_le_veteran_traits.txt": rules,
            "common/scripted_effects/rb_le_veteran_traits.txt": effects}


def branch_outputs(catalog, preparations, branch, number):
    root_event = f"rb_le.{number}"
    picture = f"GFX_rb_le_evt_{branch}_traits"
    root = ["id = " + root_event, inline("editor_screen", TITLE="rb_le_folder_" + branch,
                                         DESC="rb_le_selected_name", PICTURE=picture)]
    root.append(block("immediate", [inline("trait_folder_entry", FOLDER=folder, SLOT=i)
                                    for i, folder in enumerate(catalog.folders, 1)]))
    rules = [block("rb_le_has_" + branch, [block("OR", [f"rb_le_has_{folder} = yes" for folder in catalog.folders])])]
    siblings = " ".join(f"rb_le_has_{other} = yes" for other in ("basic", "veteran", "destiny", "negative") if other != branch)
    effects, leaves = [], []
    for i, (folder, keys) in enumerate(catalog.folders.items(), 1):
        event = f"rb_le.{number + i}"
        title = "rb_le_folder_" + folder
        root.append(inline("trait_folder", LABEL=title, SLOT=i, EVENT=event))
        rules.append(block("rb_le_has_" + folder, [block("OR", [f"rb_le_can_{k} = yes" for k in keys])]))
        rules.extend(block("rb_le_can_" + key, catalog.eligibility(key)) for key in keys)
        groups = [(keys, False)]
        if folder == "negative_colony":
            pair = catalog.families["leader_trait_lawless"] + catalog.families["leader_trait_corrupt"]
            assert keys[:len(pair)] == pair
            groups = [(pair, True), (keys[len(pair):], False)]
        entries, options = grant_page_rows(folder, groups, preparations)
        scan = "rb_le_scan_" + folder
        effects.append(block(scan, entries))
        chain = []
        for condition, target in [(f"rb_le_has_{folder} = yes", event), (f"rb_le_has_{branch} = yes", root_event),
                                  ("OR = { " + siblings + " }", "rb_le.31")]:
            chain.append(block("else_if" if chain else "if", [
                f"limit = {{ rb_le_has_selected = yes {SELECTED} = {{ {condition} }} }}",
                f"country_event = {{ id = {target} }}"]))
        effects.append(block("rb_le_reopen_" + folder, [*chain, "else = { country_event = { id = rb_le.30 } }"]))
        leaves.append(block("country_event", [
            "id = " + event, inline("editor_screen", TITLE=title, DESC="rb_le_trait_page_desc", PICTURE=picture),
            "immediate = { rb_le_collect_trait_page = { SCAN = " + scan + " } }", *options,
            inline("page_navigation", PAGE="rb_le_trait_page", PAGES="rb_le_trait_pages", EVENT=event),
            inline("menu_navigation", BACK=root_event)]))
    root.append(inline("menu_navigation", BACK="rb_le.31"))
    return {f"events/rb_le_{branch}_trait_events.txt": ["namespace = rb_le", block("country_event", root), *leaves],
            f"common/scripted_effects/rb_le_{branch}_traits.txt": effects,
            f"common/scripted_triggers/rb_le_{branch}_traits.txt": rules}


def share_trait_script(section, single_use):
    # A preview belongs to one option. Index helpers receive per-option parameters.
    name, body = section.split(" = {\n", 1)
    if name in single_use or name.startswith("rb_le_preview_") or "$" in body:
        return section
    return name + " = {\n\toptimize_memory\n" + body


def build(game, icon_size=24):
    defs = basic_traits(game)
    catalog = Catalog(defs, game)
    files = {}
    icons = TraitIcons(game, files, icon_size)
    loc = localization_keys(game)
    shared = {}
    events = ["namespace = rb_le"]
    rules = []
    effects = []
    page_slots(rules, effects)
    scripted_loc = [defined("rb_le_trait_page_footer", "BLANK_STRING", [
        ("{ check_variable = { which = rb_le_trait_pages value > 1 } }", "rb_le_trait_page_line")])]
    all_defs = {key: {f: (v, p) for f, v, p in ordered}
                for key, ordered in leader_trait_fields(game).items()}
    parents = {key: parent for key, d in all_defs.items()
               for parent in tokens(d, "replace_traits", game)}
    veterans = Veterans(all_defs, game)
    destiny = Destiny(all_defs, game)
    negative = Negative(all_defs, game)
    scoped = scoped_localization_keys(loc) | scoped_localization_keys(localization_keys(game, "russian"))
    tips = TraitTooltips(game, loc, parents, shared, scoped)
    preparations = {}

    def register_row(key, grant):
        branches = []
        for sprite, tests in icons.variants(key, all_defs[key]):
            symbol = "£" + sprite + "£"
            shared[sprite] = symbol
            if tests:
                checks = [condition[1:-1].strip() for condition in tests]
                branches.append(("{ " + " ".join(checks) + " }", sprite))
            else:
                default = sprite
        if branches:
            scripted_loc.append(defined("rb_le_image_" + key, default, branches))
            symbol = "[rb_le_selected_leader.rb_le_image_" + key + "]"
        title = label(key, tips, parents)
        shared["rb_le_row_" + key] = symbol + " " + title
        preparations[key] = tips.add(key, all_defs[key], title, grant)
    for name, f in catalog.folders.items():
        members = (["rb_le_has_" + child for child in f.children] or
                   ["rb_le_can_" + key for key in f.entries])
        rules.append(block("rb_le_has_" + name, [block("OR", [m + " = yes" for m in members])]))
        paged = bool(f.entries)
        assert len(f.children) <= 10
        event = f"rb_le.{f.number}"
        back = "rb_le." + str(catalog.folders[f.parent].number) if f.parent else "rb_le.31"
        screen = [f"id = {event}", inline("editor_screen", TITLE="rb_le_folder_" + name,
                  DESC="rb_le_trait_page_desc" if paged else "rb_le_selected_name", PICTURE="GFX_rb_le_evt_basic_traits")]
        if paged:
            scan = "rb_le_scan_" + name
            screen.append(block("immediate", ["rb_le_collect_trait_page = { SCAN = " + scan + " }"]))
        else:
            screen.append(block("immediate", [inline("trait_folder_entry", FOLDER=child, SLOT=i)
                                              for i, child in enumerate(f.children, 1)]))
        for i, child in enumerate(f.children, 1):
            screen.append(inline("trait_folder", LABEL="rb_le_folder_" + child, SLOT=i,
                                 EVENT=f"rb_le.{catalog.folders[child].number}"))
        for key in f.entries:
            rules.append(block("rb_le_can_" + key, catalog.eligibility(key)))
            register_row(key, grant=True)
        if paged:
            groups = display_groups(name, f.entries, catalog.parents)
            entries, options = grant_page_rows(name, groups, preparations)
            effects.append(block(scan, entries))
            screen.extend(options)
            screen.append(inline("page_navigation", PAGE="rb_le_trait_page", PAGES="rb_le_trait_pages", EVENT=event))
        screen.append(inline("menu_navigation", BACK=back))
        events.append(block("country_event", screen))
        if f.entries:
            # A grant can empty the current leaf and any number of its ancestors.
            chain = []
            ancestor = name
            while ancestor:
                current = catalog.folders[ancestor]
                test = f"rb_le_has_selected = yes {SELECTED} = {{ rb_le_has_{ancestor} = yes }}"
                chain.append(block("else_if" if chain else "if", ["limit = { " + test + " }",
                                  f"country_event = {{ id = rb_le.{current.number} }}"]))
                ancestor = current.parent
            chain.append(block("else_if", [f"limit = {{ rb_le_has_selected = yes {SELECTED} = {{ OR = {{ rb_le_has_veteran = yes rb_le_has_destiny = yes rb_le_has_negative = yes }} }} }}",
                                           "country_event = { id = rb_le.31 }"]))
            chain.append("else = { country_event = { id = rb_le.30 } }")
            effects.append(block("rb_le_reopen_" + name, chain))
    removal = ["id = rb_le.32", inline("editor_screen", TITLE="rb_le_remove_traits", DESC="rb_le_trait_page_desc",
                                       PICTURE="GFX_rb_le_evt_traits"),
               "immediate = { rb_le_collect_trait_page = { SCAN = rb_le_scan_removable } }"]
    entries = []
    for i, key in enumerate(all_defs, 1):
        if key not in preparations:
            register_row(key, grant=key in veterans.defs or key in SUBCLASSES or key in destiny.defs or key in negative.defs)
        entries.append(trait_page_entry(i, f"has_trait = {key}", preparations[key]))
        removal.append(inline("remove_trait_option", TRAIT=key, INDEX=i))
    removal.extend([inline("page_navigation", PAGE="rb_le_trait_page", PAGES="rb_le_trait_pages", EVENT="rb_le.32"),
                    inline("menu_navigation", BACK="rb_le.30")])
    rules.append(block("rb_le_has_removable", [block("OR", ["has_trait = " + key for key in all_defs])]))
    tips.finish()
    outputs = {
        **veteran_outputs(veterans, preparations),
        **branch_outputs(destiny, preparations, "destiny", 35),
        **branch_outputs(negative, preparations, "negative", 200),
        "events/rb_le_remove_trait_events.txt": ["namespace = rb_le", block("country_event", removal)],
        "common/scripted_effects/rb_le_remove_traits.txt": [
            block("rb_le_scan_removable", entries),
            block("rb_le_reopen_removable", [
                block("if", ["limit = { rb_le_has_selected = yes " + SELECTED + " = { rb_le_has_removable = yes } }",
                             "country_event = { id = rb_le.32 }"]),
                "else = { country_event = { id = rb_le.30 } }"])],
        "events/rb_le_basic_trait_events.txt": events,
        "common/scripted_triggers/rb_le_basic_traits.txt": rules,
        "common/scripted_effects/rb_le_basic_traits.txt": effects,
        "common/scripted_loc/rb_le_basic_traits.txt": scripted_loc,
        "common/scripted_loc/rb_le_trait_tooltips.txt": tips.selectors,
        "common/scripted_effects/rb_le_trait_tooltips.txt": tips.effects,
    }
    single_use = {"rb_le_reopen_" + name for name, folder in catalog.folders.items()
                  if len(folder.entries) == 1}
    for path, sections in outputs.items():
        if path.startswith(("common/scripted_effects/", "common/scripted_triggers/")):
            sections = [share_trait_script(section, single_use) for section in sections]
        files[path] = ("\n\n".join(sections) + "\n").encode("utf8")
    files["interface/rb_le_trait_texticons.gfx"] = ("spriteTypes = {\n" + "\n".join(icons.registry) + "\n}\n").encode()
    for lang in ("english", "russian"):
        names = {"rb_le_folder_" + k: f.label if lang == "english" else catalog.translations[k]
                 for k, f in catalog.folders.items()}
        names["rb_le_veteran_class"] = "$veteran_class$" if lang == "english" else "Ветеранский класс"
        names["rb_le_folder_veteran"] = "Veteran Traits" if lang == "english" else "Ветеранские черты"
        for folder, en, ru in (
            ("destiny", "Destiny Traits", "Судьбоносные черты"),
            ("destiny_origin", "Origin and Civic Traits", "Черты происхождений и гражданских моделей"),
            ("destiny_unique", "Unique Leader Traits", "Черты уникальных лидеров"),
            ("negative", "Negative Traits", "Отрицательные черты"),
            *((folder, en, ru) for en, (folder, ru) in SECTIONS.items()),
        ):
            names["rb_le_folder_" + folder] = en if lang == "english" else ru
        names["rb_le_folder_destiny_level"] = "$rb_le_folder_level_up_traits$"
        names["rb_le_folder_destiny_event"] = "$rb_le_folder_event_traits$"
        page = "Page" if lang == "english" else "Страница"
        names["rb_le_trait_page_line"] = r"\n\n" + page + " [Root.rb_le_trait_page]/[Root.rb_le_trait_pages]"
        names["rb_le_trait_page_desc"] = "$rb_le_selected_name$[Root.rb_le_trait_page_footer]"
        lines = [f"l_{lang}:"] + [f' {k}:0 "{v}"' for k, v in (names | shared | tips.notes[lang]).items()]
        files[f"localisation/{lang}/rb_le_traits_l_{lang}.yml"] = ("\n".join(lines) + "\n").encode("utf-8-sig")
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, default=Path("E:/SteamLibrary/steamapps/common/Stellaris"))
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--mod", type=Path, default=MOD)
    parser.add_argument("--trait-icon-size", type=int, choices=(24, 43), default=24)
    args = parser.parse_args()
    if args.trait_icon_size == 43 and args.mod.resolve() == MOD.resolve():
        parser.error("Use --mod with a separate 4K candidate directory")
    from inputs import GameData
    files = build(GameData(args.inputs, args.game), args.trait_icon_size)
    for relative, data in files.items():
        path = args.mod / relative
        if args.check:
            if not path.is_file() or path.read_bytes() != data:
                raise SystemExit(f"Out of date: {relative}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    stale = {p.relative_to(args.mod).as_posix() for p in (args.mod / "gfx/interface/icons/rb_le_traits").glob("*.dds")} - files.keys()
    if stale:
        raise SystemExit(f"Obsolete generated icons: {sorted(stale)}")
    print(f"{len(files)} generated files, including {sum(p.endswith('.dds') for p in files)} unique composite icons")


if __name__ == "__main__":
    main()
