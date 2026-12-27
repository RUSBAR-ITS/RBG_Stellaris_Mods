"""Verify the expanded event graph, eligibility, page boundaries and sprite bindings."""
import argparse
import json
import operator
import re
from collections import Counter
from itertools import product
from math import ceil

from PIL import Image

from build import MOD, SELECTED, localization_keys
from basic_order import display_groups
from catalog import DOCS, Catalog, tokens
from destiny import Destiny
from negative import CURSE, Negative, SECTIONS
from veterans import SUBCLASSES, Veterans
from vanilla import Assignment, CONFIG, Path, basic_traits, leader_trait_fields, nodes
from stellaris_parser.script.inline import Expansion, MemoryTemplates
from stellaris_parser.script.nodes import LogicalOperation, Scalar
from stellaris_parser.script.parser import parse_text
from stellaris_parser.script.syntax import load_syntax
from stellaris_parser.script.traversal import walk

syntax = load_syntax(*(CONFIG / (k + ".json") for k in ("lexical", "constructs", "logical_operators")))
options = json.loads((CONFIG / "inline_scripts.json").read_bytes())
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, default=Path("E:/SteamLibrary/steamapps/common/Stellaris"))
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--mod", type=Path, default=MOD)
    parser.add_argument("--trait-icon-size", type=int, choices=(24, 43), default=24)
    args = parser.parse_args()
    from inputs import GameData
    game = GameData(args.inputs, args.game)
    MOD = args.mod

library = MOD / "common/inline_scripts"
templates = MemoryTemplates({p.relative_to(library).as_posix(): p.read_text("utf-8")
                             for p in (library / "rb_le").glob("*.txt")}, options)
expander = Expansion(templates, options)


def expanded(path):
    doc = parse_text((MOD / path).read_text("utf-8-sig"), syntax, str(path), role="template")
    return expander.expand(doc, syntax).items


def get(items, key):
    return [n.value for n in items if isinstance(n, Assignment) and n.key.text == key]


def one(items, key):
    value, = get(items, key)
    return value


def scalar(items, key):
    return one(items, key).text


def rule_body(node):
    items = node.value.items
    if items and isinstance(items[0], Scalar) and items[0].text == "optimize_memory":
        return items[1:]
    return items


def rules(path):
    return {n.key.text: rule_body(n) for n in expanded(path) if isinstance(n, Assignment)}


def page_effects(filename):
    # Exercise the shipped scans directly. The engine left conditional inline parameters
    # in these effects unresolved even though the template expander accepted them.
    return {n.key.text: rule_body(n) for n in nodes(MOD / "common/scripted_effects" / filename)}


def labels(language):
    path = MOD / f"localisation/{language}/rb_le_traits_l_{language}.yml"
    assert path.read_bytes().startswith(b"\xef\xbb\xbf")
    entries = re.findall(r'^ (\w+):0 "(.*)"$', path.read_text(encoding="utf-8-sig"), re.M)
    assert len(entries) == len(dict(entries))
    return dict(entries)


def check_rules(catalog, definitions, game):
    checks = rules("common/scripted_triggers/rb_le_basic_traits.txt")
    for name, folder in catalog.folders.items():
        branch, = checks["rb_le_has_" + name]
        assert isinstance(branch, LogicalOperation) and branch.name.text == "OR"
        prefixes, entries = ("rb_le_has_", folder.children) if folder.children else ("rb_le_can_", folder.entries)
        assert [item.key.text for item in branch.body.items] == [prefixes + k for k in entries]
        assert all(item.value.text == "yes" for item in branch.body.items)
    for key, row in catalog.rows.items():
        body = checks["rb_le_can_" + key]
        held = get(body, "has_trait")
        assert [v.text for v in held] == ([catalog.parents[key]] if key in catalog.parents else [])
        rejected = {v.text for v in get(next(n for n in body if isinstance(n, LogicalOperation) and n.name.text == "NOR").body.items, "has_trait")}
        expected = set(catalog.opposites[key]) | {key}
        for higher in catalog.parents:
            preceding = higher
            while preceding in catalog.parents:
                preceding = catalog.parents[preceding]
                if preceding == key:
                    expected.add(higher)
        assert rejected == expected, key
        if catalog.paths[key] == "unique_traits":
            assert get(walk(body), "is_same_species") and not get(walk(body), "species_portrait"), key
        tech = [v.text for v in get(walk(body), "has_technology")]
        assert set(tokens(definitions[key], "prerequisites", game)) <= set(tech), key
        if key.startswith("leader_trait_planar_theorist"):
            assert not get(walk(body), "is_ruler") and not get(walk(body), "is_heir")
            assert scalar(body, "leader_class") == "scientist"
            assert tech == (["tech_rift_sphere"] if key not in catalog.parents else [])
            assert bool(get(walk(body), "has_astral_planes_dlc")) == (key not in catalog.parents)


OPS = {"=": operator.eq, ">": operator.gt, ">=": operator.ge, "<=": operator.le, "<": operator.lt}


def simulate_page(scan, pagination, slots, visible_index, eligible, current):
    state = {"rb_le_trait_page": current}

    def number(raw):
        return state[raw] if raw.startswith("rb_le_") else int(raw)

    def test(condition):
        if isinstance(condition, LogicalOperation):
            assert condition.name.text == "OR"
            return any(test(item) for item in condition.body.items)
        name = condition.key.text
        if name == "rb_le_trait_index_visible":
            state["$INDEX$"] = int(scalar(condition.value.items, "INDEX"))
            return test(visible_index)
        if name == SELECTED:
            return all(test(item) for item in condition.value.items)
        if name.startswith("rb_le_can_"):
            return name.removeprefix("rb_le_can_") in eligible
        if name == "has_trait":
            return condition.value.text in eligible
        if name == "rb_le_has_selected":
            return True
        assert name == "check_variable", name
        which, compare = condition.value.items
        wanted = compare.value.text
        return OPS[compare.operator](number(which.value.text), state[wanted] if wanted == "$INDEX$" else number(wanted))

    def run(items):
        matched = False
        for n in items:
            name, val = n.key.text, n.value
            if name in ("if", "else_if"):
                if name == "if":
                    matched = False
                if not matched and all(test(cond) for cond in one(val.items, "limit").items):
                    matched = True
                    run([item for item in val.items if item.key.text != "limit"])
            elif name == "rb_le_store_trait_index":
                state["$INDEX$"] = int(scalar(val.items, "INDEX"))
                run(slots[name])
            elif name in ("rb_le_reset_trait_slots", "rb_le_fit_trait_group"):
                run(slots[name])
            elif name.startswith("rb_le_prepare_tip_"):
                continue  # Display values do not participate in pagination.
            elif name == "rb_le_scan_trait_page":
                run(pagination[name])
            elif name == "$SCAN$":
                run(scan)
            elif name == "clear_variable":
                state.pop(val.text, None)
            elif name == "ceiling_variable":
                state[val.text] = ceil(state[val.text])
            else:
                target, raw = (i.value.text for i in val.items)
                value = state[raw] if raw == "$INDEX$" else number(raw)
                if name == "set_variable":
                    state[target] = value
                else:
                    op = {"change_variable": operator.add, "divide_variable": operator.truediv,
                          "multiply_variable": operator.mul}[name]
                    state[target] = op(state[target], value)
    run(pagination["rb_le_collect_trait_page"])
    return state, test


def expected_pages(groups, visible):
    pages = []
    for keys, tight in groups:
        rows = [key for key in keys if key in visible]
        if not rows:
            continue
        if tight and len(rows) <= 10 and pages and len(pages[-1]) + len(rows) > 10:
            pages.append([])
        for row in rows:
            if not pages or len(pages[-1]) == 10:
                pages.append([])
            pages[-1].append(row)
    return pages


def level_up_samples(groups, order, catalog, definitions, game):
    roots = [key for key in order if key not in catalog.parents]
    general = ["leader_trait_" + name for name in (
        "adaptable", "resilient", "roamer", "whispering_mind", "bureaucrat", "environmental_engineer")]
    occupations = ["leader_trait_" + name for name in (
        "capitalist", "private_mines", "homesteader", "entrepreneur", "scrapper", "venerated")]
    council = {key for key in roots if {"councilor_modifier", "triggered_councilor_modifier"}.intersection(definitions[key])}
    opposed = {key for key in roots if set(catalog.opposites[key]).intersection(order)} - council - set(occupations)
    assert len(set(order)) == len(order) == 93 and len(roots) == 64
    assert roots[:6] == general and roots[-6:] == occupations
    assert set(roots[16:26]) == opposed and set(roots[26:-6]) == council

    samples = []
    for role in ("commander", "official", "scientist"):
        visible = [key for key in roots if role in tokens(definitions[key], "leader_class", game)]
        assert ("leader_trait_roamer" in visible) == (role != "official")
        samples.append(visible)
        upgraded = [key + "_3" if key == "leader_trait_whispering_mind" else key for key in visible]
        assert [key for page in expected_pages(groups, set(upgraded)) for key in page] == upgraded
        samples.append(upgraded)

    hulls = ["trait_ruler_" + ship + "_focus" for ship in ("corvette", "destroyer", "cruiser", "battleship")]
    pair = ["leader_trait_carefree_2", "leader_trait_meticulous"]
    for alternatives, room in ((pair, 1), (hulls, 2), (occupations, 2)):
        first = roots[:10 - room]
        samples.append(first + alternatives)
        assert expected_pages(groups, set(first + alternatives)) == [first, alternatives]
        fitting = first + alternatives[:room]
        samples.append(fitting)
        assert expected_pages(groups, set(fitting)) == [fitting]
    return samples


def check_events(catalog, definitions, game):
    screens = {scalar(n.items, "id"): n for n in get(expanded("events/rb_le_basic_trait_events.txt"), "country_event")}
    existing = {scalar(n.items, "id"): n for n in get(expanded("events/rb_le_editor_events.txt"), "country_event")}
    assert not screens.keys() & existing.keys()
    # Keep the catalogs directly in the event. An extra scripted trigger here
    # pushes the vanilla Backup Clone condition to the engine's depth limit.
    reset, enable = one(existing["rb_le.30"].items, "immediate").items[:2]
    assert reset.key.text == "set_variable" and enable.key.text == "if"
    assert scalar(reset.value.items, "which") == "rb_le_trait_slot_1" and scalar(reset.value.items, "value") == "0"
    slot = one(enable.value.items, "set_variable").items
    assert scalar(slot, "which") == "rb_le_trait_slot_1" and scalar(slot, "value") == "1"
    limit = one(enable.value.items, "limit").items
    assert len(limit) == 2 and scalar(limit, "rb_le_has_selected") == "yes"
    either, = one(limit, SELECTED).items
    assert isinstance(either, LogicalOperation) and either.name.text == "OR"
    categories = ["rb_le_has_basic", "rb_le_has_veteran", "rb_le_has_destiny", "rb_le_has_negative"]
    assert [(n.key.text, n.value.text) for n in either.body.items] == [(c, "yes") for c in categories]
    for state in product((False, True), repeat=len(categories)):
        active = dict(zip(categories, state))
        assert any(active[n.key.text] for n in either.body.items) == any(state)
        immediate = one(existing["rb_le.31"].items, "immediate").items
        shown = [active[one(one(o.items, "limit").items, SELECTED).items[0].key.text] for o in get(immediate, "if")]
        assert shown == list(state)
    assert get(walk(one(existing["rb_le.31"].items, "immediate").items), "rb_le_has_basic")
    for event, label, slot, dest in (
        ("rb_le.30", "rb_le_add_traits", 1, "rb_le.31"),
        ("rb_le.31", "rb_le_folder_basic", 1, "rb_le.100"),
        ("rb_le.31", "rb_le_folder_veteran", 2, "rb_le.34"),
        ("rb_le.31", "rb_le_folder_destiny", 3, "rb_le.35"),
        ("rb_le.31", "rb_le_folder_negative", 4, "rb_le.200"),
    ):
        option, = [n for n in get(existing[event].items, "option") if scalar(n.items, "name") == label]
        assert scalar(one(one(option.items, "trigger").items, "check_variable").items, "which") == f"rb_le_trait_slot_{slot}"
        assert scalar(one(walk(option.items), "country_event").items, "id") == dest
    scans = page_effects("rb_le_basic_traits.txt")
    slots = scans | page_effects("rb_le_veteran_traits.txt")
    index, = rules("common/scripted_triggers/rb_le_basic_traits.txt")["rb_le_trait_index_visible"]
    assert {scalar(v.items, "which") for v in get(index.body.items, "check_variable")} == {
        f"rb_le_trait_slot_{i}" for i in range(1, 11)}
    for event in [existing["rb_le.30"], existing["rb_le.31"], *screens.values()]:
        for option in get(event.items, "option"):
            for trig in get(option.items, "trigger"):
                assert all(n.key.text in {"always", "rb_le_has_selected", "check_variable", "rb_le_trait_index_visible"}
                           for n in trig.items), scalar(option.items, "name")
    # Scripted-effect parameters are supplied by the engine, after inline expansion.
    pagination = page_effects("rb_le_trait_pagination.txt")
    assert len(screens) == len(catalog.folders)
    for name, f in catalog.folders.items():
        event = screens[f"rb_le.{f.number}"]
        btns = {scalar(n.items, "name"): n for n in get(event.items, "option")}
        nav = (["rb_le_next_page", "rb_le_previous_page"] if f.entries else []) + ["BACK", "rb_le_exit"]
        groups = display_groups(name, f.entries, catalog.parents) if f.entries else []
        order = [key for keys, _ in groups for key in keys]
        expected = ["rb_le_folder_" + k for k in f.children] + ["rb_le_row_" + k for k in order] + nav
        assert list(btns) == expected, name
        back, = get(walk(btns["BACK"].items), "country_event")
        assert scalar(back.items, "id") == ("rb_le." + str(catalog.folders[f.parent].number) if f.parent else "rb_le.31")
        if not f.entries:
            for slot, child in enumerate(f.children, 1):
                values = list(walk(btns["rb_le_folder_" + child].items))
                prepared = get(one(event.items, "immediate").items, "if")[slot-1]
                assert get(walk(prepared.items), "rb_le_has_" + child)
                assert scalar(one(prepared.items, "set_variable").items, "which") == f"rb_le_trait_slot_{slot}"
                assert scalar(one(values, "check_variable").items, "which") == f"rb_le_trait_slot_{slot}"
                assert scalar(one(values, "country_event").items, "id") == f"rb_le.{catalog.folders[child].number}"
            continue
        reopening = [scalar(e.items, "id") for e in get(walk(scans["rb_le_reopen_" + name]), "country_event")]
        chain = []
        branch = name
        while branch:
            chain.append(f"rb_le.{catalog.folders[branch].number}")
            branch = catalog.folders[branch].parent
        assert reopening == chain + ["rb_le.31", "rb_le.30"]
        tight_groups = {k: set(keys) for keys, tight in groups if tight for k in keys}
        for i, key in enumerate(order, 1):
            assert set(catalog.opposites[key]).intersection(f.entries) <= tight_groups.get(key, set()), key
            if key in catalog.parents:
                assert i >= 2 and order[i-2] == catalog.parents[key], key
            btn = btns["rb_le_row_" + key]
            assert scalar(one(one(btn.items, "trigger").items, "rb_le_trait_index_visible").items, "INDEX") == str(i)
            preview = one(one(btn.items, "tooltip").items, SELECTED)
            assert scalar(preview.items, "rb_le_preview_" + key) == "yes"
            body = one(btn.items, "hidden_effect").items
            guarded = one(body, "if").items
            limit = one(guarded, "limit").items
            assert get(limit, "rb_le_has_selected")
            assert scalar(one(limit, SELECTED).items, "rb_le_can_" + key) == "yes"
            target = one(guarded, SELECTED)
            assert scalar(one(walk(target.items), "add_trait").items, "trait") == key
            assert scalar(one(walk(target.items), "give_trait_no_notify_ignore_autocracy_restriction").items, "TRAIT") == key
            assert get(body, "rb_le_reopen_" + name)
        samples = [[], order, order[::2], order[::3], order[-10:], order[-11:]]
        if name == "level_up_traits":
            samples.extend(level_up_samples(groups, order, catalog, definitions, game))
        for visible in samples:
            packed = expected_pages(groups, set(visible))
            pages = len(packed)
            for requested in range(1, pages + 3):
                state, test = simulate_page(scans["rb_le_scan_" + name], pagination, slots, index, set(visible), requested)
                assert state["rb_le_trait_pages"] == pages
                page = min(requested, max(1, pages))
                expected = packed[page-1] if packed else []
                actual = [k for k in order if all(test(c) for c in one(btns["rb_le_row_"+k].items, "trigger").items)]
                assert actual == expected, (name, requested, actual)
                for direction, step in zip(nav[:2], (1, -1)):
                    option = btns[direction]
                    assert all(test(c) for c in one(option.items, "trigger").items) == (pages > 1)
                    if pages > 1:
                        effect = one(option.items, "hidden_effect").items
                        boundary = one(effect, "if").items
                        edge = all(test(c) for c in one(boundary, "limit").items)
                        next_page = (1 if step > 0 else pages) if edge else page + int(scalar(one(one(effect, "else").items, "change_variable").items, "value"))
                        assert next_page == (page-1+step) % pages + 1


def check_removal(definitions):
    keys = list(definitions)
    counts = Counter(next((v.text for n, v, _ in fields if n == "leader_trait_type"), "basic")
                     for fields in definitions.values())
    assert set(counts) == {"basic", "veteran", "destiny", "negative", "subclass"}, counts
    triggers = rules("common/scripted_triggers/rb_le_basic_traits.txt")
    available, = triggers["rb_le_has_removable"]
    assert available.name.text == "OR"
    assert [v.text for v in get(available.body.items, "has_trait")] == keys
    assert len(available.body.items) == len(keys)
    owned = rules("common/scripted_triggers/rb_le_editor.txt")["rb_le_has_selected"]
    assert scalar(owned, "exists") == SELECTED and scalar(one(owned, SELECTED).items, "is_owned_by") == "root"
    root, = [e for e in get(expanded("events/rb_le_editor_events.txt"), "country_event")
             if scalar(e.items, "id") == "rb_le.30"]
    entry, = [o for o in get(root.items, "option") if scalar(o.items, "name") == "rb_le_remove_traits"]
    assert get(walk(one(root.items, "immediate").items), "rb_le_has_removable")
    assert scalar(one(one(entry.items, "trigger").items, "check_variable").items, "which") == "rb_le_trait_slot_2"
    assert scalar(one(walk(entry.items), "country_event").items, "id") == "rb_le.32"
    screen, = get(expanded("events/rb_le_remove_trait_events.txt"), "country_event")
    assert scalar(screen.items, "id") == "rb_le.32"
    buttons = get(screen.items, "option")
    assert [scalar(b.items, "name") for b in buttons] == ["rb_le_row_" + k for k in keys] + [
        "rb_le_next_page", "rb_le_previous_page", "BACK", "rb_le_exit"]
    for i, (key, button) in enumerate(zip(keys, buttons), 1):
        trig = one(button.items, "trigger").items
        assert scalar(one(trig, "rb_le_trait_index_visible").items, "INDEX") == str(i)
        tip = one(one(button.items, "tooltip").items, SELECTED).items
        assert scalar(tip, "custom_tooltip") == "rb_le_remove_tip_" + key and len(tip) == 1
        effect = one(button.items, "hidden_effect").items
        guarded = one(effect, "if").items
        limit = one(guarded, "limit").items
        assert scalar(limit, "rb_le_has_selected") == "yes"
        assert scalar(one(limit, SELECTED).items, "has_trait") == key
        mutation = one(guarded, SELECTED).items
        assert len(mutation) == 1 and scalar(mutation, "remove_trait") == key
        assert len(effect) == 2 and scalar(effect, "rb_le_reopen_removable") == "yes"
    effects = page_effects("rb_le_remove_traits.txt")
    reopen = effects["rb_le_reopen_removable"]
    assert [scalar(v.items, "id") for v in get(walk(reopen), "country_event")] == ["rb_le.32", "rb_le.30"]
    assert get(walk(reopen), "rb_le_has_selected") and get(walk(reopen), "rb_le_has_removable")
    scan = effects["rb_le_scan_removable"]
    assert len(scan) == len(keys)
    for i, (branch, key) in enumerate(zip(scan, keys), 1):
        conditions = one(one(branch.value.items, "limit").items, SELECTED).items
        assert len(conditions) == 1 and scalar(conditions, "has_trait") == key
        assert scalar(one(walk(branch.value.items), "rb_le_store_trait_index").items, "INDEX") == str(i)
    slots = page_effects("rb_le_basic_traits.txt")
    pagination = page_effects("rb_le_trait_pagination.txt")
    for held, request in [(keys[:0], 1), ([keys[-1]], 1), (keys[:11], 1), (keys[:11], 2), (keys[:10], 2),
                          (keys[::43], 2), (keys[1::43], 2), (keys, 80)]:
        pages = (len(held) + 9) // 10
        page = max(1, min(request, pages))
        state, test = simulate_page(scan, pagination, slots, triggers["rb_le_trait_index_visible"][0], set(held), request)
        assert state["rb_le_trait_pages"] == pages and state["rb_le_trait_page"] == page
        visible = [k for k, button in zip(keys, buttons) if all(test(c) for c in one(button.items, "trigger").items)]
        assert visible == held[(page - 1) * 10:page * 10]
        for button in buttons[-4:-2]:
            assert all(test(c) for c in one(button.items, "trigger").items) == (pages > 1)
    assert scalar(one(walk(buttons[-2].items), "country_event").items, "id") == "rb_le.30"
    held = {"trait_ruler_warlike", "leader_trait_void_hunter", "leader_trait_unyielding"}
    guarded_reopen = one(reopen, "if").items
    assert scalar(one(one(guarded_reopen, "limit").items, SELECTED).items, "rb_le_has_removable") == "yes"
    for count in (3, 2, 1):
        _, test = simulate_page(scan, pagination, slots, triggers["rb_le_trait_index_visible"][0], held, 1)
        choices = {key: button for key, button in zip(keys, buttons)
                   if all(test(c) for c in one(button.items, "trigger").items)}
        assert choices.keys() == held and len(choices) == count
        key, button = next(iter(choices.items()))
        click = one(one(button.items, "hidden_effect").items, "if").items
        assert all(test(c) for c in one(click, "limit").items)
        held.remove(scalar(one(click, SELECTED).items, "remove_trait"))
        assert key not in held
        destination = guarded_reopen if test(available) else one(reopen, "else").items
        assert scalar(one(destination, "country_event").items, "id") == ("rb_le.32" if held else "rb_le.30")


def check_icons(keys, icon_size=24):
    ru, en = labels("russian"), labels("english")
    assert ru.keys() == en.keys()
    assert {k[10:] for k in ru if k.startswith("rb_le_row_")} == keys
    gfx, = get(nodes(MOD / "interface/rb_le_trait_texticons.gfx"), "spriteTypes")
    sprites = {}
    for sprite in get(gfx.items, "spriteType"):
        key = scalar(sprite.items, "name").removeprefix("GFX_text_")
        path = MOD / scalar(sprite.items, "texturefile")
        with Image.open(path) as img:
            assert img.format == "DDS" and img.size == (icon_size, icon_size) and img.convert("RGBA").getbbox(), path
        assert key not in sprites
        sprites[key] = path
    present = {s for text in ru.values() for s in re.findall(r"£(\w+)£", text)}
    assert sprites.keys() == present
    selectors = get(expanded("common/scripted_loc/rb_le_basic_traits.txt"), "defined_text")
    selected = {scalar(n.items, "name"): n for n in selectors}
    for key in keys:
        label = ru["rb_le_row_" + key]
        if label.startswith("["):
            method = label.split("]", 1)[0].split(".")[1]
            branches = selected[method]
            keys = [scalar(branches.items, "default"), *(v.text for v in get(walk(branches.items), "localization_key"))]
            assert all(ru[k] == en[k] == "£" + k + "£" for k in keys)
        else:
            assert label.startswith("£")
    return len(sprites)


def check_veterans(veterans):
    triggers = rules("common/scripted_triggers/rb_le_veteran_traits.txt")
    events = {scalar(e.items, "id"): e for e in get(expanded("events/rb_le_veteran_trait_events.txt"), "country_event")}
    dossier = {scalar(e.items, "id"): e for e in get(expanded("events/rb_le_editor_events.txt"), "country_event")}
    effects = page_effects("rb_le_veteran_traits.txt")
    keys = [k for group, _ in veterans.groups for k in group]
    assert len(veterans.families) == 134 and len(keys) == len(set(keys)) == 355
    assert set(k.removeprefix("rb_le_can_") for k in triggers if k.startswith("rb_le_can_")) == set(SUBCLASSES + keys)
    classes, count_check = triggers["rb_le_has_subclass"]
    assert classes.name.text == "OR" and count_check.key.text == "num_leader_traits"
    assert {v.text for v in get(classes.body.items, "leader_class")} == {"commander", "scientist", "official"}
    assert scalar(count_check.value.items, "is_subclass") == "yes" and scalar(count_check.value.items, "value") == "0"
    for k in SUBCLASSES:
        assert scalar(triggers["rb_le_can_" + k], "leader_class") == k.split("_")[1]
        assert scalar(triggers["rb_le_can_" + k], "rb_le_has_subclass") == "yes"
    for k in keys:
        root = veterans.root[k]
        family = veterans.families[root]
        pos = family.index(k)
        conditions = triggers["rb_le_can_" + k]
        required = [v.text for v in get(conditions, "has_trait") if v.text in family]
        assert required == family[max(0,pos-1):pos], k
        forbidden = {v.text for op in conditions if isinstance(op, LogicalOperation) and op.name.text == "NOR"
                     for v in get(op.body.items, "has_trait")}
        assert set(family[pos:]) <= forbidden, k
        assert set(tokens(veterans.defs[k], "opposites", veterans.game)) <= forbidden, k
        if root in veterans.lock:
            assert set(veterans.lock[root][1]) <= forbidden and not forbidden.intersection(family[:pos]), k
    # Entry buttons share their visibility check with the corresponding page.
    for caller, label, folder, slot, event, order, back in [
        ("rb_le.12", "rb_le_veteran_class", "subclass", 1, "rb_le.33", SUBCLASSES, "rb_le.12"),
        ("rb_le.31", "rb_le_folder_veteran", "veteran", 2, "rb_le.34", keys, "rb_le.31"),
    ]:
        parent = dossier[caller].items
        button, = [o for o in get(parent, "option") if scalar(o.items, "name") == label]
        assert get(walk(one(parent, "immediate").items), "rb_le_has_" + folder)
        assert scalar(one(one(button.items, "trigger").items, "check_variable").items, "which") == f"rb_le_trait_slot_{slot}"
        assert scalar(one(walk(button.items), "country_event").items, "id") == event
        options = get(events[event].items, "option")
        nav = (["rb_le_next_page", "rb_le_previous_page"] if folder == "veteran" else []) + ["BACK", "rb_le_exit"]
        assert [scalar(o.items,"name") for o in options] == ["rb_le_row_" + k for k in order] + nav
        assert scalar(one(walk(options[-2].items), "country_event").items, "id") == back
        for i, (key, option) in enumerate(zip(order, options), 1):
            assert scalar(one(one(option.items, "trigger").items, "rb_le_trait_index_visible").items, "INDEX") == str(i)
            assert scalar(one(one(option.items, "tooltip").items, SELECTED).items, "rb_le_preview_" + key) == "yes"
            guarded = one(one(option.items, "hidden_effect").items, "if").items
            assert scalar(one(one(guarded, "limit").items, SELECTED).items, "rb_le_can_" + key) == "yes"
            assert scalar(one(walk(one(guarded, SELECTED).items), "add_trait").items, "trait") == key
    pagination = page_effects("rb_le_trait_pagination.txt")
    slots = page_effects("rb_le_basic_traits.txt") | effects
    index, = rules("common/scripted_triggers/rb_le_basic_traits.txt")["rb_le_trait_index_visible"]
    roots = [k for k in keys if veterans.root[k] == k]
    assert roots[9:14] == ["leader_trait_" + s + "_specialization" for s in ("artillery","carrier","rocketry","gunship","archaeo")]
    for eligible, expected in [
        ([], [[]]), (roots[:9], [roots[:9]]), (roots[:10], [roots[:10]]),
        (roots[:11], [roots[:9], roots[9:11]]), (roots[:14], [roots[:9], roots[9:14]]),
        (roots[:6] + roots[9:14], [roots[:6] + roots[9:13], roots[13:14]]),
        ([roots[9] + "_2", roots[13]], [[roots[9] + "_2", roots[13]]]),
    ]:
        for p, want in enumerate(expected, 1):
            state, test = simulate_page(effects["rb_le_scan_veteran"], pagination, slots, index, set(eligible), p)
            assert state["rb_le_trait_pages"] == (len(expected) if eligible else 0)
            actual = [key for key, option in zip(keys, get(events["rb_le.34"].items, "option"))
                      if all(test(c) for c in one(option.items, "trigger").items)]
            assert actual == want, (p, actual, want)


def passes(items, leader, owner=frozenset(), *, species=frozenset(), creator=frozenset()):
    """Evaluate recipient rules against synthetic leader and country scopes."""
    def evaluate(node):
        if isinstance(node, LogicalOperation):
            results = [evaluate(child) for child in node.body.items]
            return {"OR": any(results), "AND": all(results), "NOR": not any(results), "NOT": not all(results)}[node.name.text]
        name = node.key.text
        if name == "owner":
            return passes(node.value.items, owner)
        if name == "species":
            return passes(node.value.items, species)
        if name == "creator":
            return passes(node.value.items, creator)
        value = node.value.text
        if name == "always":
            return value == "yes"
        if value == "no":
            return (name, "yes") not in leader
        return (name, value) in leader
    return all(evaluate(node) for node in items)


def check_branch(catalog, branch, root_id):
    triggers = rules(f"common/scripted_triggers/rb_le_{branch}_traits.txt")
    screens = {scalar(e.items, "id"): e.items for e in get(expanded(f"events/rb_le_{branch}_trait_events.txt"), "country_event")}
    navigation = ["rb_le_next_page", "rb_le_previous_page", "BACK", "rb_le_exit"]
    effects = page_effects(f"rb_le_{branch}_traits.txt")
    pagination = page_effects("rb_le_trait_pagination.txt")
    slots = page_effects("rb_le_basic_traits.txt") | page_effects("rb_le_veteran_traits.txt")
    index, = rules("common/scripted_triggers/rb_le_basic_traits.txt")["rb_le_trait_index_visible"]
    root_event = f"rb_le.{root_id}"
    root = get(screens[root_event], "option")
    available, = triggers["rb_le_has_" + branch]
    assert [n.key.text for n in available.body.items] == ["rb_le_has_" + f for f in catalog.folders]
    assert [scalar(o.items, "name") for o in root] == ["rb_le_folder_" + f for f in catalog.folders] + navigation[-2:]
    for number, (folder, keys) in enumerate(catalog.folders.items(), 1):
        event = f"rb_le.{root_id + number}"
        assert scalar(one(walk(root[number-1].items), "country_event").items, "id") == event
        available, = triggers["rb_le_has_" + folder]
        assert [c.key.text for c in available.body.items] == ["rb_le_can_" + k for k in keys]
        options = get(screens[event], "option")
        assert [scalar(o.items, "name") for o in options] == ["rb_le_row_" + k for k in keys] + navigation
        assert [scalar(o.items, "id") for o in get(walk(effects["rb_le_reopen_" + folder]), "country_event")] == [
            event, root_event, "rb_le.31", "rb_le.30"]
        for key, opt in zip(keys, options):
            assert scalar(one(one(opt.items, "tooltip").items, SELECTED).items, "rb_le_preview_" + key) == "yes"
            guard = one(one(one(opt.items, "hidden_effect").items, "if").items, "limit").items
            assert scalar(guard, "rb_le_has_selected") == scalar(one(guard, SELECTED).items, "rb_le_can_" + key) == "yes"
            assert scalar(one(walk(opt.items), "add_trait").items, "trait") == key
            assert scalar(one(walk(opt.items), "add_trait").items, "consume_selection") == "no"
            assert scalar(one(walk(opt.items), "give_trait_no_notify_ignore_autocracy_restriction").items, "TRAIT") == key
            assert get(walk(opt.items), "rb_le_reopen_" + folder)
        for eligible in ([], keys[-1:], keys[:10], keys[:11]):
            for page in (1, 2, 3):
                state, test = simulate_page(effects["rb_le_scan_" + folder], pagination, slots, index, set(eligible), page)
                actual = [key for key, opt in zip(keys, options) if all(test(c) for c in one(opt.items, "trigger").items)]
                start = 10 * (min(page, max(1, ceil(len(eligible) / 10))) - 1)
                assert actual == eligible[start:start+10] and state["rb_le_trait_pages"] == ceil(len(eligible) / 10)
                for opt in options[-4:-2]:
                    assert all(test(c) for c in one(opt.items, "trigger").items) == (len(eligible) > 10)
    return triggers


def check_destiny(destiny):
    triggers = check_branch(destiny, "destiny", 35)

    def can(key, leader, owner=frozenset()):
        return passes(triggers["rb_le_can_" + key], leader, owner)

    def recipient(subclass):
        result = {("leader_class", subclass.split("_")[1]), ("has_trait", subclass), ("exists", "owner")}
        for role in ("council", "governor"):
            if subclass.endswith({"council": "_councilor", "governor": "_governor"}[role]):
                result.add(("has_" + role + "_subclass", "yes"))
        return result

    level = destiny.folders["destiny_level"]
    council = [key for key in level if tokens(destiny.defs[key], "custom_subtitle", destiny.game) == ["paragon_councilor_trait"]]
    assert council == level[24:]
    owner = {("has_technology", "tech_robotic_workers")}
    # Count possible candidates before personal ethics narrow the simulated pool.
    for subclass, expected in zip(SUBCLASSES, (2, 2, 5, 5, 2, 7, 5, 4, 4, 3, 8, 7), strict=True):
        leader = recipient(subclass) | {("has_paragon_dlc", "yes"), ("has_ancrel", "yes")}
        leader.update(("has_ethic", "ethic_" + e) for e in ("egalitarian", "xenophile", "materialist", "authoritarian"))
        assert sum(can(k, leader, owner) for k in level) == expected, subclass
        assert not any(can(k, leader, owner | {("is_gestalt", "yes")}) for k in level)
        assert not any(can(k, leader, owner | {("is_crisis_faction", "yes")}) for k in level)
    scholar = {("leader_class", "scientist")}
    assert [k for k in level if can(k, scholar)] == ["leader_trait_collective_wisdom"]
    assert not can("leader_trait_collective_wisdom", scholar | {("has_paragon_dlc", "yes")})
    for rank in ("", "_2"):
        diplomat = recipient("subclass_official_diplomacy_councilor") | {("has_paragon_dlc", "yes")}
        assert not can("leader_trait_master_diplomat", diplomat | {("has_trait", "leader_trait_reclusive" + rank)})
    governor = recipient("subclass_scientist_governor") | {("has_paragon_dlc", "yes")}
    assert not can("leader_trait_robotist", governor) and can("leader_trait_robotist", governor, owner)
    ruler = {("leader_class", "commander"), ("is_ruler", "yes"), ("has_biogenesis_dlc", "yes")}
    empire = {("has_origin", "origin_evolutionary_predators"), ("is_dictatorial_authority", "yes")}
    for route in (("is_mutation_authority", "yes"), ("has_tradition", "tr_mutation_finish")):
        assert can("trait_ruler_apex_predator", ruler, empire | {route})
    assert not can("trait_ruler_apex_predator", ruler, empire)
    tactics = "leader_trait_tactical_algorithms"
    machine = {("is_machine_empire", "yes"), ("has_civic", "civic_machine_tactical_algorithms")}
    commander = {("leader_class", "commander"), ("has_machine_age_dlc", "yes")}
    assert can(tactics, commander, machine) and not can(tactics, commander | {("is_gestalt_node", "yes")}, machine)
    assert not can(tactics, commander, {("is_machine_empire", "yes")})
    foreign = "leader_trait_foreign_consciousness"
    scientist = scholar | {("has_astral_planes_dlc", "yes")}
    rift = {("has_technology", "tech_rift_sphere")}
    assert can(foreign, scientist, rift) and not can(foreign, scientist)
    egalitarian = rift | {("is_egalitarian", "yes")}
    assert not can(foreign, scientist, egalitarian)
    assert can(foreign, scientist | {("has_psionic_leader_trait", "yes")}, egalitarian)
    assert not can(foreign, scientist, rift | {("is_gestalt", "yes")})
    gestalt = {("is_gestalt", "yes")}
    for short, role, cls, dlc in (
        ("admiral_warform_node", "legion", "commander", "has_distar"),
        ("govenor_caretaker_node", "growth", "official", "has_distar"),
        ("unholy_node", "legion", "commander", "has_machine_age_dlc"),
    ):
        key = "leader_trait_" + short
        node = {("leader_class", cls), (dlc, "yes")}
        assert not can(key, node, gestalt)
        node.add(("is_councilor_type", "councilor_gestalt_" + role))
        assert can(key, node, gestalt) and not can(key, node)
        for civic in ("civic_fanatic_purifiers", "civic_hive_devouring_swarm"):
            assert not can(key, node, gestalt | {("has_civic", civic)})
        if role == "growth":
            assert not can(key, node, gestalt | {("is_wilderness_empire", "yes")})
            assert not can(key, node, gestalt | {("has_policy_flag", "ai_outlawed")})
    unique = destiny.folders["destiny_unique"]
    spec = (DOCS / "DESTINY_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md").read_text(encoding="utf-8-sig")
    unique_table = spec.split("## Unique leader traits\n", 1)[1].split("\n## ", 1)[0]
    recipients = dict(re.findall(r"^\| [^|]*`(leader_trait_\w+)` \| ([^|]+?) \|", unique_table, re.M))
    specializations = {"Admiral": "subclass_commander_admiral", "General": "subclass_commander_general",
                       "Industrialist": "subclass_official_governor", "Delegate": "subclass_official_delegate",
                       "Statistician": "subclass_scientist_councilor", "Scientist (Explorer)": "subclass_scientist_explorer"}
    assert recipients.keys() == set(unique)
    eligible_regular = set()
    for key in unique:
        dlc = (destiny.dlc[key], "yes")
        for subclass in SUBCLASSES:
            leader = recipient(subclass)
            assert not can(key, leader), key
            expected = recipients[key]
            assert can(key, leader | {dlc}) == (expected.lower() == subclass.split("_")[1] or
                                                specializations.get(expected) == subclass), (key, subclass)
            base_leader = {("leader_class", subclass.split("_")[1]), dlc}
            assert can(key, base_leader) == (expected.lower() == subclass.split("_")[1]), key
            if can(key, leader | {dlc}):
                eligible_regular.add(key)
                assert not can(key, (leader - {("leader_class", subclass.split("_")[1])}) | {dlc}), key
                assert not can(key, leader | {dlc, ("has_trait", key)}), key
    assert len(eligible_regular) == 31
    composer = "leader_trait_disciple_of_the_composer"
    identities = {
        "admiral_warform": {("exists", "event_target:warform_leader"), ("is_same_value", "event_target:warform_leader")},
        "disciple_of_the_composer": {("has_leader_flag", "kronen")},
        "disciple_of_the_composer_2": {("has_leader_flag", "kronen"), ("has_trait", composer)},
        "disciple_of_the_end": {("has_leader_flag", "ouwron")},
        "nomadic_caregiver": {("has_leader_flag", "nomadic_caregiver")},
        "great_khan": {("has_leader_flag", "great_khan")},
    }
    for short, identity in identities.items():
        key = "leader_trait_" + short
        assert key not in eligible_regular
        dlc = (destiny.dlc[key], "yes")
        assert any(can(key, recipient(s) | identity | {dlc}) for s in SUBCLASSES)
        assert not any(can(key, recipient(s) | identity) for s in SUBCLASSES)
    for short in ("govenor_caretaker", "admiral_hells_heart"):
        assert scalar(triggers["rb_le_can_leader_trait_" + short], "always") == "no"
    kronen = scholar | {("has_shroud_dlc", "yes"), ("has_leader_flag", "kronen")}
    assert can(composer, kronen) and not can(composer + "_2", kronen)
    assert not can(composer, kronen | {("has_trait", composer + "_2")})
    sage = recipient("subclass_official_economy_councilor") | {("has_nomads_dlc", "yes")}
    assert not can("leader_trait_nomadic_sage", sage) and can("leader_trait_nomadic_sage", sage | {("has_leader_flag", "nomadic_sage")})
    delegate = recipient("subclass_official_delegate") | {("has_nomads_dlc", "yes")}
    memory, first, second = ("leader_trait_" + s for s in ("amnesiac", "nomadic_princess_1", "nomadic_princess_2"))
    for held in (set(), {memory}, {first}, {second}, {first, second}):
        state = delegate | {("has_trait", k) for k in held}
        assert [can(k, state) for k in (memory, first, second)] == [
            not held, memory not in held and first not in held, memory not in held and second not in held]


def check_negative(negative):
    triggers = check_branch(negative, "negative", 200)
    classes = {"scientist", "official", "commander"}
    dlcs = {("has_" + name, "yes") for name in ("astral_planes_dlc", "grand_archive_dlc", "infernals",
                                                   "force_of_will_dlc", "shroud_dlc", "machine_age_dlc")}
    owner = {("exists", "ideology"), ("has_origin", "origin_endbringers")}
    person = {("exists", "owner"), ("is_same_species", "owner.species"),
              ("has_leader_flag", "willpower_paragon_leader"), ("has_leader_flag", "renowned_absolute_militarist")}

    def can(key, leader, country=owner, **scopes):
        return passes(triggers["rb_le_can_" + key], leader, country, **scopes)

    assert set(negative.defs) == {r.removeprefix("rb_le_can_") for r in triggers if r.startswith("rb_le_can_")}
    for root, family in negative.families.items():
        requirements = person | dlcs
        if root == "leader_trait_hacked":
            requirements.add(("has_trait", "leader_trait_cyborg"))
        if root == "leader_trait_backup_clone":
            requirements.add(("has_trait", "leader_trait_has_backup_clone"))
        for cls in classes:
            base = requirements | {("leader_class", cls)}
            permitted = cls in tokens(negative.defs[root], "leader_class", negative.game)
            for position, previous in enumerate([None, *family]):
                leader = base | ({("has_trait", previous)} if previous else set())
                expected = family[position:position+1] if permitted else []
                assert [k for k in family if can(k, leader)] == expected, (cls, root, previous)
                for k in expected:
                    for opposite in tokens(negative.defs[k], "opposites", negative.game):
                        assert not can(k, leader | {("has_trait", opposite)}), (k, opposite)
                if previous:
                    assert can(root, leader - {("has_trait", previous)}) == permitted
    for lang, index in (("english", 0), ("russian", 1)):
        strings = labels(lang)
        for english, (folder, russian) in SECTIONS.items():
            assert strings["rb_le_folder_" + folder] == (english, russian)[index]
    for left, right in (("lawless", "corrupt"), ("corrupt", "lawless")):
        for k in negative.families["leader_trait_" + left]:
            for incompatible in negative.families["leader_trait_" + right]:
                leader = {("leader_class", "official"), ("has_trait", incompatible)}
                if k.endswith("_2"):
                    leader.add(("has_trait", "leader_trait_" + left))
                assert not can(k, leader)
    scientist = {("leader_class", "scientist"), ("exists", "owner")}
    procrastinator = "leader_trait_procrastinator"
    trader = scientist | {("has_trait", "leader_trait_trade_focus_2")}
    assert not can(procrastinator, trader) and can(procrastinator + "_2", trader | {("has_trait", procrastinator)})
    clone = "leader_trait_backup_clone"
    for source in (("rb_le_backup_clone_route", "yes"), ("has_trait", "leader_trait_has_backup_clone")):
        assert not can(clone, scientist) and can(clone, scientist | {source})
        assert not can(clone, scientist | {source}, species={("is_robotic", "yes")})
    for flag, key in (("has_astral_planes_dlc", "partially_digested"), ("has_astral_planes_dlc", "black_light_blinded"),
                      ("has_infernals", "hibernating"), ("has_grand_archive_dlc", "cutholoid_victim"),
                      ("has_force_of_will_dlc", "dissident")):
        assert not can("leader_trait_" + key, scientist) and can("leader_trait_" + key, scientist | {(flag, "yes")})
    assert not can("leader_trait_hibernating", scientist | dlcs, {("is_homicidal", "yes")})
    assert not can("leader_trait_hibernating", scientist | dlcs, species={("is_robotic", "yes")})
    assert not can("leader_trait_blinded", scientist | dlcs)
    assert not can("leader_trait_blinded", scientist | dlcs | person, set())
    assert not can("leader_trait_hacked", scientist | dlcs)
    assert not can("leader_trait_hacked", scientist | {("has_trait", "leader_trait_cyborg")})
    assert not can("leader_trait_dissident", scientist | dlcs, set())
    assert not can("leader_trait_dissident", scientist | dlcs, owner | {("is_gestalt", "yes")})
    assert can("leader_trait_traumatized", scientist) and can("leader_trait_maimed", scientist)
    assert not can("leader_trait_substance_abuser", scientist, {("is_gestalt", "yes")})
    assert can("leader_trait_substance_abuser", scientist | {("exists", "creator")}, {("is_gestalt", "yes")},
               creator={("is_toxic_baths_empire", "yes")})
    for disqualifier in ("is_crisis_faction", "is_wilderness_empire", "is_machine_empire"):
        assert not can("leader_trait_polluter", scientist, {(disqualifier, "yes")})
    assert not can("leader_trait_sadistic", scientist | {("has_ethic", "ethic_pacifist")})
    key = "leader_trait_disillusioned"
    paragon = scientist | dlcs | {("has_leader_flag", "willpower_paragon_leader")}
    assert not can(key, paragon)
    for a, b in (("militarist", "pacifist"), ("spiritualist", "materialist"),
                 ("xenophobe", "xenophile"), ("authoritarian", "egalitarian")):
        for ethic, other in ((a, b), (b, a)):
            candidate = paragon | {("has_leader_flag", "renowned_absolute_" + ethic)}
            assert can(key, candidate)
            assert not can(key, candidate - {("has_leader_flag", "willpower_paragon_leader")})
            assert not can(key, candidate - {("has_force_of_will_dlc", "yes")})
            assert not can(key, candidate, {("has_ethic", "ethic_absolute_" + ethic)})
            assert not can(key, candidate, {("is_" + other, "yes")})


def check_tooltips(grants, game):
    previews = rules("common/scripted_effects/rb_le_trait_tooltips.txt")
    lookup = get(expanded("common/scripted_loc/rb_le_trait_tooltips.txt"), "defined_text")
    selectors = {scalar(entry.items, "name"): entry for entry in lookup}
    assert len(lookup) == len(selectors)
    assert {k.removeprefix("rb_le_preview_") for k in previews if k.startswith("rb_le_preview_")} == grants
    for trait in grants:
        preview = previews["rb_le_preview_" + trait]
        assert scalar(preview, "custom_tooltip") == "rb_le_tip_" + trait
        assert not any(get(walk(preview), effect) for effect in ("add_trait", "remove_trait"))
    amounts = {v.text for v in get(previews["rb_le_clear_trait_tip_values"], "clear_variable")}
    organ = previews["rb_le_prepare_tip_leader_trait_harkaloid_organ"]
    guarded = one(organ, "if").items
    leader = one(one(guarded, "limit").items, SELECTED)
    assert scalar(leader.items, "is_variable_set") == "harkaloid_lifespan_bonus"
    lifespan = one(guarded, "set_variable").items
    assert scalar(lifespan, "value") == SELECTED + ".value:harkaloid_organ_lifespan_bonus"
    years = scalar(lifespan, "which")
    reset, wars = (v.items for v in get(organ, "set_variable"))
    assert (scalar(reset, "which"), scalar(reset, "value")) == (years, "0")
    assert scalar(wars, "value") == SELECTED + ".owner.value:num_active_wars"
    reach = scalar(wars, "which")
    assert [(scalar(v.items, "which"), scalar(v.items, "value")) for v in get(organ, "multiply_variable")] == [
        (reach, "100"), (reach, "@harkaloid_ideological_reach_per_war")]
    for language in ("english", "russian"):
        strings = labels(language)
        native = localization_keys(game, language)
        referenced_amounts = set()
        for key, value in strings.items():
            if not key.startswith(("rb_le_tip_", "rb_le_row_", "rb_le_remove_tip_")):
                continue
            for ref in re.findall(r"\$(\w+)(?:\|[^$]*)?\$", value):
                assert ref in strings or ref in native, (language, key, ref)
            conditional = key.startswith("rb_le_tip_part_")
            leader_scope = "This" if conditional else "rb_le_selected_leader"
            for scope, ref in re.findall(r"\[(\w+)\.(rb_le_(?:tip_part_|text_)\w+)\]", value):
                assert scope == leader_scope, (language, key, scope)
                assert ref in selectors, (key, ref)
            for scope, ref in re.findall(r"\[([\w.]+)\.(rb_le_trait_amount_\d+|rb_le_crime_label)\]", value):
                assert scope == leader_scope + ".Owner", (language, key, scope)
                if ref != "rb_le_crime_label":
                    referenced_amounts.add(ref)
        assert referenced_amounts == amounts
        organ_card = strings["rb_le_tip_leader_trait_harkaloid_organ"]
        assert "$leader_trait_harkaloid_organ_effect$" in organ_card
        organ_parts = {}
        for name in re.findall(r"\[rb_le_selected_leader\.(rb_le_tip_part_\d+)\]", organ_card):
            branch = one(selectors[name].items, "text").items
            organ_parts[strings[scalar(branch, "localization_key")]] = one(branch, "trigger").items
        life_text = rf"\n\n$LEADER$\n$MOD_LEADER_LIFESPAN_ADD$: +[This.Owner.{years}]"
        war_text = rf"\n\n$PLANET_EFFECTS_TXT$\n$mod_colony_ideological_reach_mult$: +[This.Owner.{reach}]%"
        assert scalar(organ_parts[life_text], "is_variable_set") == "harkaloid_lifespan_bonus"
        assert scalar(organ_parts[war_text], "exists") == "owner"
        assert scalar(selectors["rb_le_crime_label"].items, "default") == "MOD_PLANET_CRIME_ADD"
        assert all("$MOD_PLANET_CRIME_ADD$" not in value for value in strings.values())
        for trait, rank_values in (("righteous", [("-25", "-10"), ("-50", "-25")]),
                                   ("lawless", [("+10", "+5"), ("+30", "+15")]),
                                   ("corrupt", [("+10", "+5"), ("+30", "+15")])):
            for suffix, values in zip(("", "_2"), rank_values):
                card = strings["rb_le_tip_leader_trait_" + trait + suffix]
                parts = {strings[scalar(one(selectors[k].items, "text").items, "localization_key")]
                         for k in re.findall(r"\[rb_le_selected_leader\.(rb_le_tip_part_\d+)\]", card)}
                for heading, value in zip(("PLANET_EFFECTS_TXT", "SECTOR_EFFECTS_TXT"), values):
                    for label in ("[This.Owner.rb_le_crime_label]", "$MOD_PLANET_CRIME_NO_HAPPINESS_ADD$"):
                        assert rf"\n\n${heading}$\n{label}: {value}" in parts, (language, trait, suffix, parts)
        desc = "rb_le_tip_disorganized_desc"
        if language == "english":
            assert strings[desc] == "$leader_trait_disorganized_desc$"
        else:
            assert strings[desc] and not re.search(r"[\[$]", strings[desc])
        for suffix, upkeep in (("", "+40%"), ("_2", "+100%")):
            card = strings["rb_le_tip_leader_trait_disorganized" + suffix]
            assert card.split(r"\n")[1] == f"${desc}$", (language, suffix)
            assert "$mod_armies_upkeep_mult$: " + upkeep + "[" in card, (language, suffix)
            selector = re.search(r"\[rb_le_selected_leader\.(rb_le_tip_part_\d+)\]$", card)[1]
            warning = one(selectors[selector].items, "text").items
            assert scalar(one(warning, "trigger").items, "is_ruler") == "yes"
            assert "$rb_le_tip_army_ruler$" in strings[scalar(warning, "localization_key")]
        for name, entry in selectors.items():
            for ref in [scalar(entry.items, "default"), *(v.text for v in get(walk(entry.items), "localization_key"))]:
                assert ref in strings or ref in native, (language, name, ref)
        for trait, ordered in leader_trait_fields(game).items():
            card = strings["rb_le_tip_" + trait]
            title, body = card.split(r"§!\n", 1)
            assert title.startswith("§Y") and body and "£rb_le_" not in card, trait
            removal = strings["rb_le_remove_tip_" + trait]
            assert removal.startswith("$rb_le_tip_" + trait + r"$\n\n$rb_le_remove_result$")
            assert (r"$\n$rb_le_remove_" in removal) == any(f == "on_gained_effect" for f, _, _ in ordered)
        assert "$rb_le_remove_age_job$" in strings["rb_le_remove_tip_leader_trait_army_veteran"]
        unyielding = strings["rb_le_tip_leader_trait_unyielding"]
        assert unyielding.startswith(r"§Y$leader_trait_unyielding$ I§!\n$leader_trait_unyielding_desc$")
        assert r"$FLEET_EFFECTS_TXT$\n$MOD_SHIP_HULL_MULT$: +20%\n$MOD_SHIP_DISENGAGE_CHANCE_MULT$: -20%" in unyielding
        name, = re.findall(r"\[rb_le_selected_leader\.(rb_le_tip_part_\d+)\]", unyielding)
        branch = one(selectors[name].items, "text").items
        assert scalar(one(branch, "trigger").items, "is_ruler") == "yes"
        assert "$rb_le_tip_fleet_ruler$" in strings[scalar(branch, "localization_key")]
        warlike = strings["rb_le_tip_trait_ruler_warlike_2"]
        assert r"$EMPIRE_EFFECTS_TXT$\n$MOD_SHIP_WEAPON_DAMAGE$: +7.5%\n$MOD_ARMY_DAMAGE_MULT$: +15%" in warlike
        hunter = strings["rb_le_tip_leader_trait_void_hunter"]
        assert r"$MOD_SHIP_DAMAGE_AGAINST_SPACE_FAUNA_MULT$: +10%\n$MOD_SHIP_SPEED_MULT$: +5%\n$MOD_SHIP_WEAPON_RANGE_MULT$: +5%" in hunter
        assert scalar(selectors["rb_le_text_leader_trait_gifted_desc"].items, "default") == "leader_trait_gifted_desc"
        assert "$rb_le_tip_spare_organs$" in strings["rb_le_tip_trait_leader_second_chanced"]


if __name__ == "__main__":
    definitions = basic_traits(game)
    catalog = Catalog(definitions, game)
    check_rules(catalog, definitions, game)
    check_events(catalog, definitions, game)
    all_traits = leader_trait_fields(game)
    check_removal(all_traits)
    images = check_icons(all_traits.keys(), args.trait_icon_size)
    definitions = {k: {f: (v,p) for f,v,p in d} for k,d in all_traits.items()}
    veterans = Veterans(definitions, game)
    check_veterans(veterans)
    destiny = Destiny(definitions, game)
    check_destiny(destiny)
    grants = catalog.rows.keys() | veterans.defs.keys() | destiny.defs.keys() | set(SUBCLASSES)
    negative = Negative(definitions, game)
    check_negative(negative)
    assert grants.isdisjoint(negative.defs) and CURSE in all_traits
    grants.update(negative.defs)
    assert CURSE not in grants
    check_tooltips(grants, game)
    print(f"Verified {len(all_traits)} removals, {len(grants)} grants including {len(SUBCLASSES)} veteran classes, "
          f"{len(veterans.families)} veteran families, {len(destiny.defs)} destiny IDs, "
          f"{len(negative.defs)} negative IDs in {len(negative.families)} families, "
          f"{images} composite sprites and cards in both languages.")
