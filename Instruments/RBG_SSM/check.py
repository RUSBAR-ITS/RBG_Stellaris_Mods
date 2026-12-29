"""Exercise the emitted script subset. Does not run or emulate the game UI."""
import argparse
import json
import math
import operator
import re
from collections import Counter

from sources import (trial_path, MOD, MOD_4K, GAME, ROOT, WORK, WORK_4K, ESS_4K, parse_text,
                     project, syntax, fields, one, catalog, window)
from build import P, Editor
from equipment import RESOURCES
from platform_parts import RATES

ARITH = {"base": lambda _, n: n, "add": operator.add, "subtract": operator.sub,
         "subtract": operator.sub, "max": min, "min": max, "mult": operator.mul, "divide": operator.truediv}

OPS = {"=": operator.eq, "<=": operator.le, ">=": operator.ge, "<": operator.lt, ">": operator.gt}

FOUR_K = STATIONS = False
if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--4k", dest="four_k", action="store_true")
    cli.add_argument("--no-reserve", action="store_true")
    cli.add_argument("--vanilla", action="store_true")
    cli.add_argument("--stations", action="store_true")
    args = cli.parse_args()
    FOUR_K, RESERVE, SOVIET = args.four_k, not args.no_reserve, not args.vanilla
    STATIONS = args.stations
    if STATIONS and not FOUR_K:
        cli.error("--stations requires --4k")
    if FOUR_K:
        MOD, WORK = trial_path(RESERVE, SOVIET, STATIONS), WORK_4K


def parse(path):
    doc = parse_text(path.read_text(encoding="utf-8-sig"), syntax, path.name, role="template")
    return [project(entry, path.name) for entry in doc.items]


def scripts(kind):
    entries = {}
    for file in (MOD / "common" / kind).glob("*.txt"):
        for _, name, _, body, *_ in parse(file):
            rows = body[1]
            if FOUR_K and kind in ("scripted_triggers", "scripted_effects"):
                if kind == "scripted_effects" or name.startswith(P+"4k_button_") or name in (P+"target", P+"own_base", P+"editable"):
                    assert rows[0] == "optimize_memory", name
                if rows[0] == "optimize_memory":
                    rows = rows[1:]
            if kind == "scripted_loc":
                assert name == "defined_text"
                name = one(rows, "name")[3]
            assert name.startswith(P) and name not in entries
            entries[name] = rows
    return entries


buttons = scripts("button_effects")
triggers = scripts("scripted_triggers")
effects = scripts("scripted_effects")
lookups = {} if STATIONS else scripts("scripted_loc")
metrics = scripts("script_values")
NUMBERS = tuple(f"{i:02}" for i in range(1, 11))
controls = {}
ess_controls = {}
if FOUR_K:
    editor_event = one(parse(MOD / "events/rbg_ssm_4k_editor.txt"), "country_event")
    options = {fields(o)["name"]: o for o in editor_event[3][1] if o[1] == "option"}


def visit(rows):
    for entry in rows:
        if not isinstance(entry, list) or entry[0] != "=" or not isinstance(entry[3], list):
            continue
        if entry[1].lower() == "effectbuttontype":
            attrs = fields(entry)
            if FOUR_K and attrs["name"].startswith("rbg_ess_"):
                assert attrs["name"] not in ess_controls
                ess_controls[attrs["name"]] = attrs["effect"]
                continue
            assert attrs["name"] == attrs["effect"] and attrs["name"] not in controls
            controls[attrs["name"]] = attrs
        visit(entry[3][1])


def child(parent, kind, name):
    result, = [e for e in parent[3][1] if e[1] == kind and fields(e).get("name") == name]
    return result


def pair(parent, field, a="x", b="y"):
    values = fields(one(parent[3][1], field))
    return int(values[a]), int(values[b])


def semantic(row):
    # Ignore parser origin paths and line numbers, keeping duplicate keys and order.
    value = row[3]
    if isinstance(value, list):
        value = (value[0], [semantic(e) for e in value[1]])
    return row[:3], value


def scroll_load(box):
    # The 4.6.2 crash dump shows one extra graphic for every button with text.
    total = 0
    for node in box[3][1]:
        if node[1] == "effectButtonType":
            total += 1 + int("buttontext" in fields(node))
        elif node[1] == "containerWindowType":
            total += 1
    assert total < 1024, (fields(box)["name"], total)
    return total


def verify_scroll_lists(panel):
    lists = {}
    loads = {}
    positions = {"catalog_rows_0": (22, 203), "catalog_rows_1": (727, 203),
                 "groups": (22, 797), "preview_rows": (22, 1440)}
    for name, position in positions.items():
        box = lists[name] = window(panel, P+name)
        assert pair(box, "position") == position
        bg = one(box[3][1], "background")
        assert fields(bg) == {"name": P+name+"_back", "spritetype": "GFX_invisible"}
        loads[name] = scroll_load(box)
        opts = fields(box)
        assert opts["verticalscrollbar"] == "right_vertical_slider_thick"
        assert opts["clipping"] == opts["smooth_scrolling"] == opts["autohide_scrollbars"] == "yes"
        assert int(opts["scroll_wheel_factor"]) == 16
    groups = lists["groups"]
    labels = window(groups, P+"group_labels")
    loads["group_labels"] = scroll_load(labels)
    assert pair(labels, "position") == (0, 0)
    assert pair(labels, "size", "width", "height") == (893, 585)
    assert fields(labels)["clipping"] == "no" and "verticalscrollbar" not in fields(labels)
    assert fields(child(panel, "effectButtonType", P+"empty"))["alwaystransparent"] == "yes"

    df = P+"4k_df_"
    layer = window(groups, df+"selection_layer")
    loads["selection_layer"] = scroll_load(layer)
    assert groups[3][1].index(layer) < groups[3][1].index(child(groups, "effectButtonType", df+"row1_label"))
    assert pair(layer, "position") == (0, 0)
    assert fields(layer)["clipping"] == "no" and "verticalscrollbar" not in fields(layer)
    assert pair(layer, "size", "width", "height") == (1354, 585)
    for parent, stem, suffixes, fit in (
            ("catalog_rows_0", "cat1_", ("icon", "title", "add"), 4),
            ("catalog_rows_1", "cat8_", ("icon", "title", "add"), 4),
            ("groups", "row", ("type", "label", "minus", "qty", "plus", "delete"), 5),
            ("preview_rows", "plan", ("title", "counts", "status"), 4)):
        box = lists[parent]
        width, height = pair(box, "size", "width", "height")
        nodes = {fields(n)["name"]: n for area in ([box, layer] if box == groups else [box])
                 for n in area[3][1] if n[1] == "effectButtonType" and fields(n)["name"].startswith(df)}
        bottom = 0
        for j in range(1, 74):
            prefix = df+stem+str(j)+"_"
            right, end = 0, bottom
            if parent == "groups":
                strip = nodes.pop(prefix+"strip")
                assert fields(strip)["alwaystransparent"] == "yes"
                end = pair(strip, "position")[1]+pair(strip, "size")[1]
            for part in suffixes:
                node = nodes.pop(prefix+part)
                x, y = pair(node, "position")
                w, h = pair(node, "size")
                assert x >= right and x+w <= width-28 and y >= bottom, prefix+part
                if part in ("title", "label"):
                    assert fields(node)["multiline"] == "yes" and node in box[3][1]
                right, end = x+w, max(end, y+h)
            assert (end <= height) == (j <= fit)
            bottom = end
        assert not nodes, parent

    def cells(parent):
        return {fields(n)["name"]: n for n in parent[3][1] if n[1] == "effectButtonType"
                and not fields(n)["name"].startswith(P+"4k_df_")}

    columns = ("index", "sprite", "name", "slot")
    actions = ("minus", "count", "plus", "up", "down", "delete")
    label_cells = cells(labels)
    assert set(label_cells) == {f"{P}v{j}_{suffix}" for j in range(1, 78) for suffix in columns}
    assert all(pair(n, "position")[0]+pair(n, "size")[0] <= 893 for n in label_cells.values())
    assert pair(labels, "size", "width", "height")[1] == pair(groups, "size", "width", "height")[1]

    # Test the geometric range of visible prefixes only. Runtime visibility
    # changes and wheel routing still need an in-game check.
    for name, prefix, count, fit, size, parts, text_width in (
            ("catalog_rows_0", "catalog_module_", 22, 4, (684, 468), ("sprite", "title", "add"), 450),
            ("catalog_rows_1", "catalog_building_", 55, 4, (684, 468), ("sprite", "title", "add"), 450),
            ("groups", "v", 77, 5, (1397, 585), columns + actions, 450),
            ("preview_rows", "plan", 77, 4, (1397, 245), ("title", "counts", "reason"), 698)):
        box = lists[name]
        assert pair(box, "size", "width", "height") == size
        nodes = cells(box)
        if name == "groups":
            nodes.update(label_cells)
        bottom = 0
        for j in range(1, count+1):
            key = f"{P}{prefix}{j}_"
            right, next_bottom = 0, bottom
            if name == "groups":
                strip = nodes.pop(key+"strip")
                assert fields(strip)["alwaystransparent"] == "yes"
                x, y = pair(strip, "position")
                w, h = pair(strip, "size")
                assert x == 0 and y >= bottom and w <= size[0]-29
                next_bottom = y+h
            for part in parts:
                node = nodes.pop(key+part)
                attrs = fields(node)
                assert attrs["effect"] == key+part
                inert = part in ("index", "sprite", "slot", "count", "counts")
                assert (attrs.get("alwaystransparent") == "yes") == inert, key+part
                x, y = pair(node, "position")
                # Proper 4K arrow textures have three frames in 151 x 50 pixels.
                w, h = (51, 50) if part in ("up", "down") else pair(node, "size")
                assert right <= x and x+w <= size[0]-29 and y >= bottom, key+part
                if part == "sprite":
                    assert (w, h) == (112, 112)
                if part in ("name", "title"):
                    assert (w, h) == (text_width, 59 if name == "preview_rows" else 112), key+part
                    assert attrs["buttonfont"] == "font_text_14" and attrs["format"] == "left"
                    assert attrs.get("multiline") == "yes" and attrs.get("vertical_alignment") == "center", key+part
                else:
                    assert "multiline" not in attrs and "vertical_alignment" not in attrs, key+part
                if part == "add" and name == "catalog_rows_1":
                    alt = nodes.pop(key+"remove")
                    assert pair(alt, "position") == (x, y) and pair(alt, "size") == (w, h)
                if name == "groups":
                    assert y+h <= next_bottom and x+w <= pair(strip, "size")[0]
                else:
                    next_bottom = max(next_bottom, y+h)
                right = x+w
            assert next_bottom > bottom and (next_bottom <= size[1]) == (j <= fit), key
            bottom = next_bottom
        assert not nodes and bottom > size[1], name
    print("4K backgrounds, four native scrollbars, row geometry and wheel factor 16 OK:", loads)


def verify_ess(doc):
    assert len(doc) == 1 and len(doc[0][3][1]) == 1
    base = window(one(doc, "guiTypes"), "starbase_view")
    original = one(parse(ROOT / ESS_4K["source"]), "guiTypes")
    tab = window(base, "starbase_tab")
    assert fields(base)["clipping"] == "no" and "clipping" not in fields(tab)
    assert pair(base, "size", "width", "height") == (1782, 1584)
    assert ess_controls == {
        "rbg_ess_station_menu": "rbg_ess_open_station_menu",
        "rbg_ess_technical_upgrade_cover": "rbg_ess_technical_upgrade_cover",
    }
    ess = ROOT / "RBG_ESS_4K/mod"
    handlers = {row[1] for f in (ess / "common/button_effects").glob("*.txt") for row in parse(f)}
    assert set(ess_controls.values()) <= handlers
    for kind in ("modules", "buildings"):
        body = window(tab, kind + "_info")
        grid = child(body, "gridBoxType", kind + "_grid")
        assert fields(body)["verticalscrollbar"] and fields(body)["clipping"] == "yes"
        assert fields(grid)["max_slots_horizontal"] == "10"
        assert pair(grid, "slotSize", "width", "height") == (108, 108)
    header = window(tab, "modules_info_header")
    launch = child(header, "effectButtonType", P+"launch")
    x, y = pair(launch, "position")
    w, h = pair(launch, "size")
    gap = pair(window(tab, "modules_info"), "position")[1] - pair(header, "position")[1]
    assert 800 < x and x+w <= pair(header, "size", "width", "height")[0]
    assert 0 <= y and y+h <= gap
    assert set(controls) == {P+"launch"}
    verify_editor_window()
    # Remove only the SSM insertions. Everything left must equal the ESS window.
    header[3][1].remove(launch)
    assert semantic(base) == semantic(window(original, "starbase_view"))
    assert {p.relative_to(MOD).as_posix() for p in MOD.rglob("*.gui")} == {
        ESS_4K["output"], "interface/rbg_ssm_4k_editor.gui"}
    assert not (MOD / "interface/starbase_view.gui").exists()
    desc = parse(MOD / "descriptor.mod")
    dependency = one(parse(ess / "descriptor.mod"), "name")[3]
    assert one(desc, "dependencies")[3] == ["{}", [dependency]]
    print("ESS 4K host, Bureau, upgrade guard, scrolling grids, header and side panel OK")


def verify_diplomatic_widgets(panel, option):
    # The native view looks up typed sprites even inside zero-sized, clipped windows.
    native_gui = one(parse(GAME / "interface/diplomacy_event_view.gui"), "guiTypes")
    native = window(native_gui, "DiplomaticEventWindow")
    core = one(parse(GAME / "interface/core.gui"), "guiTypes")
    sliders = {fields(n)["name"] for n in core[3][1] if n[1] == "scrollbarType"}

    def compare_bindings(reference, actual):
        count = 0
        for node in reference[3][1]:
            if not isinstance(node[3], list):
                continue
            name = fields(node).get("name")
            if not name:
                continue
            matches = [n for n in actual[3][1] if n[1].lower() == node[1].lower() and fields(n).get("name") == name]
            assert len(matches) == 1, (fields(reference)["name"], name, node[1])
            widget = matches[0]
            slider = fields(node).get("scrollbartype")
            if slider:
                assert fields(widget).get("scrollbartype") == slider and slider in sliders, (name, slider)
            count += 1 + compare_bindings(node, widget)
        return count

    message = child(panel, "instantTextBoxType", "alien_message")
    props = fields(message)
    assert props.get("scrollbartype") == "standardtext_slider", "alien_message requires a text scrollbar"
    w, h = int(props["maxwidth"]), int(props["maxheight"])
    x, y = pair(message, "position")
    assert w > 0 and h > 0 and x+w < 0 and y+h < 0 and props["alwaystransparent"] == "yes"
    count = compare_bindings(native, panel) + compare_bindings(window(native_gui, "event_option_entry"), option)
    print(f"{count} native event bindings, hidden message and native scrollbars OK")
    sprite_types = {}
    for path in ("core.gfx", "game_setup/customization.gfx"):
        sprites = one(parse(GAME / "interface" / path), "spriteTypes")
        for node in sprites[3][1]:
            sprite_types[fields(node).get("name")] = node[1]

    for parent in ("portrait", "portrait_background"):
        box = window(panel, parent)
        assert fields(box)["clipping"] == "yes" and pair(box, "size", "width", "height") == (0, 0)
        expected = fields(child(window(native, parent), "iconType", "portrait"))["spritetype"]
        actual = fields(child(box, "iconType", "portrait"))["spritetype"]
        assert actual == expected and sprite_types[actual] == "portraitType", (parent, actual)
    expected = fields(child(native, "buttonType", "empire_flag"))["quadtexturesprite"]
    actual = fields(child(panel, "buttonType", "empire_flag")).get("quadtexturesprite")
    assert actual == expected and sprite_types[actual] == "flagSpriteType", ("empire_flag", actual)
    print("Native diplomatic portrait, background portrait and empire flag types OK")


def verify_editor_window():
    attrs = fields(editor_event)
    assert attrs["id"] == "rbg_ssm_4k.2" and attrs["title"] == P+"heading"
    assert all(attrs[key] == "yes" for key in ("is_triggered_only", "diplomatic", "force_open", "auto_opens"))
    assert list(options) == ["CANCEL", "SAVE"]
    assert fields(options["CANCEL"])["default_hide_option"] == "yes"
    assert "default_hide_option" not in fields(options["SAVE"])
    gui = one(parse(MOD / "interface/rbg_ssm_4k_editor.gui"), "guiTypes")
    visit(gui[3][1])
    panel = window(gui, attrs["custom_gui"])
    option = window(gui, attrs["custom_gui_option"])
    verify_diplomatic_widgets(panel, option)
    assert len(gui[3][1]) == 2
    assert fields(panel)["moveable"] == "yes"
    assert fields(panel)["orientation"] == fields(panel)["origo"] == "center"
    assert fields(one(panel[3][1], "background"))["quadtexturesprite"] == "GFX_plain_bg_tile"
    assert pair(child(panel, "instantTextBoxType", "heading"), "position")[0] < -390
    heading_node = child(panel, "instantTextBoxType", P+"4k_editor_title")
    assert fields(heading_node)["text"] == P+"heading"
    heading = fields(heading_node)
    assert heading["alwaystransparent"] == controls[P+"station"]["alwaystransparent"] == "yes"
    close = child(panel, "buttonType", "close")
    assert fields(close)["shortcut"] == "ESCAPE"
    pw, ph = pair(panel, "size", "width", "height")
    dx, dy = pair(panel, "position")
    assert (pw, ph) == (1440, 1944) and (dx, dy) == (0, 0)
    for height, expected_top in ((2160, 108), (2400, 228)):
        left, top = (3840-pw)//2+dx, (height-ph)//2+dy
        assert (left, top) == (1200, expected_top)
        assert left+pw <= 3840 and top+ph <= height

    def rect(name):
        node = child(panel, "effectButtonType", P+name)
        x, y = pair(node, "position")
        w, h = pair(node, "size")
        assert 0 <= x < x+w <= pw and 0 <= y < y+h <= ph, name
        return x, y, x+w, y+h

    # Leave a draggable title bar above a single non-overlapping toolbar.
    cx, cy = pair(close, "position")
    assert fields(close)["spritetype"] == "GFX_close_square" and fields(close)["scale"] == "0.79"
    assert 0 <= cx <= pw-54 and 0 <= cy <= 76-54
    assert pair(heading_node, "position")[0]+int(heading["maxwidth"]) <= rect("station")[0]
    assert rect("station")[2] < cx and rect("station")[3] <= 76
    tools = [rect(key) for key in ("previous", "number", "next", "4k_identity", "new", "4k_df_equipment", "4k_df_defense", "4k_df_recalculate")]
    assert rect("station")[2] < rect("4k_status")[0] < rect("4k_status")[2] < cx
    assert P+"4k_check" not in controls and tools[-1][2] <= pw
    assert all(r[1] == 76 and r[3] < rect("catalog_0")[1] for r in tools)
    assert all(a[2] <= b[0] for a, b in zip(tools, tools[1:]))
    question = rect("confirm")
    choices = [rect(name) for name in ("save_switch", "discard", "stay")]
    assert question[0]+question[2] == pw and question[1]+choices[0][3] == ph
    assert choices[0][0]+choices[-1][2] == pw and question[3] < choices[0][1]
    assert all(a[2] < b[0] and a[1::2] == b[1::2] for a, b in zip(choices, choices[1:]))
    footer = window(panel, "EVENT_DIPLO")
    actions = child(footer, "listboxType", "option_list")
    x, y = pair(footer, "position")
    w, h = pair(actions, "size")
    ow, oh = pair(option, "size", "width", "height")
    assert rect("4k_preview_bg")[3] <= rect("4k_base_label")[1]
    assert rect("4k_base_label")[3] <= rect("4k_final_label")[1]
    assert rect("4k_final_label")[3] < y <= rect("4k_visibility")[1] < rect("4k_visibility")[3] <= y+h
    footer_rows = [rect("4k_df_"+k) for k in ("preview_bg", "estimate", "cost_base", "cost_net")]
    assert all(a[3] <= b[1] for a, b in zip(footer_rows, footer_rows[1:]))
    assert footer_rows[-1][3] < y
    assert rect("4k_show") == rect("4k_hide") and rect("4k_show")[2] < rect("4k_visibility")[0]
    assert rect("4k_visibility")[2] < x
    assert x+w <= pw and y+h <= ph and ow+29 <= w and 2*(oh+int(fields(actions)["spacing"])) <= h
    assert pair(child(option, "buttonType", "option_button"), "size") == (ow, oh-2)
    verify_scroll_lists(panel)
    assert not any(P+token in controls for token in ("scroll_up", "page_down", "scroll_down", "page_up", "4k_update"))
    fonts = {v["buttonfont"] for v in controls.values() if "buttonfont" in v}
    assert fonts | {heading["font"]} == set(ESS_4K["fonts"].values())
    print("Independent event bindings, drag header, option geometry and both 4K layouts OK")


def verify_depth():
    def calls(rows):
        for e in rows:
            if e[1] in effects:
                yield e[1]
            elif isinstance(e[3], list):
                yield from calls(e[3][1])
    cache = {}
    def depth(rows, path=()):
        maximum = len(path)
        for key in set(calls(rows)):
            assert key not in path, (path, key)
            if key not in cache:
                cache[key] = depth(effects[key], path + (key,)) - len(path)
            maximum = max(maximum, len(path) + cache[key])
        return maximum
    assert depth(effects[P+"4k_finish_order"], (P+"4k_finish_order",)) == 4
    assert depth(effects[P+"4k_unit_update"], (P+"4k_unit_update",)) == 4
    levels = {key: depth(one(rows, "effect")[3][1]) for key, rows in buttons.items()}
    assert max(levels.values()) <= 4, levels
    assert P+"request" not in effects
    for key in ("previous", "next", "new"):
        assert levels[P+key] == 4
    # Count assignments structurally, without building the expanded trees in memory.
    # Ignore template sharing here to catch multiplicative growth inside individual effects.
    from functools import lru_cache
    @lru_cache(None)
    def expanded(name):
        return count(effects[name])
    def count(rows):
        return sum(1 + (expanded(entry[1]) if entry[1] in effects else 0)
                   + (count(entry[3][1]) if isinstance(entry[3], list) else 0) for entry in rows)
    for name, rows in metrics.items():
        for row in rows:
            if row[1] == "modifier":
                ops = [op[1] for op in row[3][1] if op[1] in ARITH or op[1] in ("floor", "ceiling")]
                assert len(ops) == 1, (name, ops)
    for name in ("4k_preview", "4k_capture", "refresh", "append", "decrement", "move", "remove"):
        assert "$" not in str(effects[P+name]), name
    total = sum(count(rows) for rows in buttons.values())
    print("Unshared button and effect assignments:", total)
    assert total < 25000000 and expanded(P+"4k_capture") < 15000, total
    print("Scripted effect call depths:", dict(sorted(Counter(levels.values()).items())))


def verify_script_bases():
    # Stellaris parses base as a number before it evaluates dynamic operations.
    invalid = [(name, value) for name, entries in metrics.items()
               for _, op, _, value, *_ in entries
               if op == "base" and not re.fullmatch(r"-?\d+(?:\.\d+)?", value)]
    assert not invalid, ("Non-numeric script value bases", invalid)


def verify_reserve_art(locales):
    from struct import unpack_from
    gfx = MOD / "interface/rbg_ssm_4k_reserve.gfx"
    icons = MOD / "gfx/interface/icons"
    if not RESERVE:
        assert not gfx.exists() and not list(icons.rglob("*reserve*.dds"))
        return
    entries = one(parse(gfx), "spriteTypes")[3][1]
    sprites = {fields(t)["name"]:fields(t)["texturefile"] for t in entries}
    slots = range(1, 31) if STATIONS else (1, 2)
    assert len(sprites) == len(entries) == 7 * len(slots)

    def pixels(path, size):
        data = path.read_bytes()
        assert data[:4] == b"DDS " and len(data) == 128 + 4*size**2, path
        assert unpack_from("<5I", data, 12) == (size, size, 4*size, 1, 1)
        assert unpack_from("<8I", data, 76) == (32, 65, 0, 32, 0xff0000, 0xff00, 0xff, 0xff000000)
        alpha = data[131::4]
        assert alpha[0] == 0 and sum(a > 200 for a in alpha) > size**2 // 4
        return data[128:]

    for slot in slots:
        name = P + f"4k_reserve_{slot}"
        for language in locales:
            if slot <= 10:
                assert language[name].endswith(f"$rbg_ssm_template_{slot:02}$")
            else:
                assert language[name].startswith(f"$rbg_ssm_4k_reserve_{(slot-1)%10+1}$")
            assert language[name+"_desc"] and language[P+"4k_reserve_1_desc"].strip("$")
        for suffix in ("", "_grey", "_large"):
            key = name + suffix
            path = icons / "resources" / (key + ".dds")
            for stem in (("resource_",) if suffix == "_large" else ("resource_", "text_", "text_resource_")):
                assert sprites["GFX_"+stem+key] == path.relative_to(MOD).as_posix()
            image = pixels(path, 58 if suffix == "_large" else 34)
            if not suffix:
                color = image
                assert color[0::4] != color[1::4]
            if suffix == "_grey":
                assert image[0::4] == image[1::4] == image[2::4]
                assert image[3::4] == color[3::4]
            assert image == (icons / "resources" / (P+"4k_reserve_1"+suffix+".dds")).read_bytes()[128:]
        # Match the eight per-resource filenames in Stellaris 4.6.2 error.log.
        names = [f"resource_{name}_mult"] + [name + "_" + part for part in (
            "cost_add", "cost_mult", "produces_add", "produces_mult",
            "upkeep_add", "upkeep_mult", "logistics_mult")]
        assert len({pixels(icons/"modifiers"/f"mod_{key}.dds", 45) for key in names}) == 1
    print(f"Reserve colors, grayscale alpha, inline sprites, {8*len(slots)} modifier icons and both languages OK")


def verify_completion(locales, used):
    entry, = parse(MOD/"common/message_types/rbg_ssm_4k_orders.txt")
    assert entry[1] == "message_type"
    settings = fields(entry)
    key = P+"4k_completed"
    assert settings["key"] == key and settings["category"] == "economy"
    assert settings.get("hidden_in_message_settings", "no") == "no"
    assert settings["name"] == key+"_title" and settings["message_setting_key"] == key+"_setting"
    used.update((settings["name"], settings["message_setting_key"]))
    assert settings["default_notification"] == "yes"
    assert all(settings["default_"+k] == "no" for k in ("toast", "popup", "autopause"))
    # The native file also invokes unrelated patron scripts. Compare direct definitions only.
    path = GAME/"common/message_types/00_message_types.txt"
    doc = parse_text(path.read_text(encoding="utf-8-sig"), syntax, path.name, role="template")
    native = [fields(project(row, path.name)) for row in doc.items
              if getattr(getattr(row, "key", None), "raw", None) == "message_type"]
    standard, = [row for row in native if row["key"] == "STARBASE_CONSTRUCTION_MESSAGE_TYPE"]
    assert all(row["key"] != key for row in native)
    assert all(settings[k] == standard[k] for k in ("icon", "icon_frame", "sound", "ping"))
    assert settings["message_setting_key"] != standard.get("message_setting_key")
    install = effects[P+"4k_install"]
    assert install[-1][1:4] == ["clear_variables", "=", P+"4k_job_"]
    success = one(install, "else")[3][1][-1]
    assert success[1] == "if"
    owner = one(success[3][1], "owner")
    msg = one(owner[3][1], "create_message")
    assert fields(msg) == dict(type=key, localization=key+"_$SLOT$", days="30", target="root.solar_system")
    assert fields(one(msg[3][1], "variable")) == dict(type="name", localization=key+"_base", scope="prev")
    used.remove(key+"_base")
    for n, number in enumerate(NUMBERS, 1):
        body = key+"_"+str(n)
        used.add(body)
        for lang in locales:
            assert lang[body] == f"§Y$rbg_ssm_4k_completed_base$§! · §Y$rbg_ssm_template_{number}$§!"
            assert lang[key+"_setting"].startswith("SSM") and lang[key+"_title"]


def verify_structure():
    verify_script_bases()
    trial = MOD.parent / "verify" if FOUR_K else WORK / "trial"
    editor = Editor(FOUR_K, RESERVE, SOVIET)
    editor.build(trial)
    if FOUR_K:
        global catalog_items
        catalog_items = {d.code:d for d in editor.items}
    for src in trial.rglob("*"):
        if src.is_file():
            assert src.read_bytes() == (MOD / src.relative_to(trial)).read_bytes(), src
    files = [f for f in MOD.rglob("*") if f.is_file()]
    assert len(files) == (40 + 27*RESERVE if FOUR_K else 11), len(files)
    assert not any(f.suffix not in {".gui", ".gfx", ".mod", ".txt", ".yml", ".dds"} for f in files)
    version = "0.3.0" if FOUR_K else "0.0.2"
    assert f'version="{version}"' in (MOD/"descriptor.mod").read_text()
    assert 'supported_version="v4.6.*"' in (MOD/"descriptor.mod").read_text()
    doc = parse(MOD / (ESS_4K["output"] if FOUR_K else "interface/starbase_view.gui"))
    visit(doc)
    if FOUR_K:
        verify_ess(doc)
        verify_depth()
    assert controls.keys() == buttons.keys()
    assert all("name_test" not in str(f) for f in files)
    all_text = "\n".join(f.read_text(encoding="utf-8-sig") for f in files if f.suffix != ".dds")
    assert not re.search(r"(?i)(?<!kill_)leader(?!_(?:details|traits(?:_box|_label)?|name|species)\")|rbg_ssm_name_test|add_starbase", all_text)
    assert all_text.count("add_resource =") == int(FOUR_K and RESERVE)
    assert all_text.count("set_resource =") == 2*int(FOUR_K and RESERVE)
    if FOUR_K:
        assert ("rb_st_soviet_technology" in all_text) == SOVIET
        assert "finish_pending" not in all_text
        assert not any(d.pending for d in catalog_items.values())
    assert all_text.count("country_event") == (3 if FOUR_K else 0)
    if FOUR_K:
        assert not re.search(r"rbg_ssm_(keyboard|typing|key_|d_len|d_input|rename|write_char|clear_char|g\d+|name_value)", all_text)
        assert not re.search(r"\[GetDate\]|rbg_ssm_4k_(player|probe|report_visibility|title_value|record_only)", all_text)
        for path in (MOD / "common/scripted_effects").glob("*.txt"):
            for line in path.read_text(encoding="utf-8-sig").splitlines():
                if line.lstrip().startswith("log ="):
                    assert not re.search(r"(?<!\\\\)\[", line), (path, line)
        reserve_log = (r"RBG_SSM_4K reserve: slot=\\[This.rbg_ssm_4k_log_slot] balance=\\[This.rbg_ssm_4k_balance] "
                       r"initial=1000000 owner=\\[This.GetName]")
        assert all_text.count(reserve_log) == 3*RESERVE
        for row in effects[P+"4k_deliver"][1:]:
            log = one(one(row[3][1], "owner")[3][1], "log")[3]
            assert "$" not in log and log.count("This."+P+"4k_log_") == 3
        assert all_text.count("value = value:rbg_ssm_4k_missing|") == 100
        assert not any("shortcut" in v for v in controls.values())
        assert {f.relative_to(MOD) for f in files} == {f.relative_to(trial) for f in trial.rglob("*") if f.is_file()}
    icons = {} if FOUR_K else catalog(WORK)
    for name, gfx in icons.items():
        assert controls[P+"icon_"+name]["spritetype"] == gfx
        for j in range(1, 6):
            assert controls[f"{P}v{j}_{name}"]["spritetype"] == gfx
    gfx_files = ("planet_view", "core", "fleet_view", "icons", "main", "keyicons", "texticons")
    known = set()
    for stem in gfx_files:
        raw = (GAME / f"interface/{stem}.gfx").read_text(encoding="utf-8-sig")
        known.update(re.findall(r'(?im)^\s*name\s*=\s*"([^"]+)"', raw))
    for attrs in controls.values():
        assert attrs.get("spritetype", attrs.get("quadtexturesprite")) in known, attrs
    assert {"GFX_text_arrow_up", "GFX_text_arrow_down", "GFX_text_trigger_yes"} <= known
    locales = []
    for lang in ("english", "russian"):
        loc = {}
        for path in (MOD/"localisation"/lang).glob("*.yml"):
            assert path.read_bytes().startswith(b"\xef\xbb\xbf")
            title, *lines = path.read_text(encoding="utf-8-sig").splitlines()
            assert title == "l_" + lang + ":"
            for line in lines:
                k, v = re.fullmatch(r' ((?:mod_(?:shipsize_)?)?rbg_ssm_\w+): "(.*)"', line).groups()
                assert k not in loc
                loc[k] = v
        if FOUR_K:
            assert "[event_target:rbg_ssm_4k_focus.Owner.rbg_ssm_d_used] / 300§!" in loc[P+"summary_text"]
            assert "[event_target:rbg_ssm_4k_focus.GetName]" in loc[P+"station_name"]
            assert not any("[This.Owner." in value for key, value in loc.items() if not key.startswith(P+"4k_tip_"))
            assert not any("event_target:" in re.sub(r"\[event_target:rbg_ssm_4k_df_unit_s\d+_\d+\.GetDesignName\]", "", value)
                           or "rbg_ssm_d_" in value
                           for key, value in loc.items() if key.startswith(P+"4k_tip_"))
            for value in loc.values():
                for ref, command in re.findall(r"\[event_target:rbg_ssm_4k_df_(\w+)\.(\w+)\]", value):
                    assert ref.startswith("unit_") and command == "GetDesignName"
            assert not {P+"4k_linked", P+"4k_check_text", P+"4k_check_tip"} & loc.keys()
        locales.append(loc)
    assert locales[0].keys() == locales[1].keys()
    for key in locales[0]:
        assert re.findall(r"\[[^]]+\]|\$\w+\$", locales[0][key]) == re.findall(
            r"\[[^]]+\]|\$\w+\$", locales[1][key]), key
    used = set(re.findall(r'(?:buttonText|localization_key|custom_tooltip|fail_text|success_text|custom_tooltip_success = \{ text) = "?([\w$]+)', all_text))
    used.discard("none")
    used = {key.replace("$SLOT$", str(n)) for key in used for n in range(1, 11)}
    used.update(re.findall(r"\$(\w+)\$", "\n".join(locales[0].values())))
    if FOUR_K:
        verify_reserve_art(locales)
        verify_completion(locales, used)
        if RESERVE:
            for resource in scripts("strategic_resources"):
                used.update((resource, resource+"_desc"))
        used.add(fields(editor_event)["title"])
        used.update(options)
        used.update(scripts("economic_categories"))
        static = scripts("static_modifiers")
        used.update(static)
        expected = {P+"4k_cost_"+n+"_"+r: P+"4k_order_"+n+"_"+r+"_cost_add"
                    for n in NUMBERS for r in RATES}
        expected.update({P+"4k_speed_"+n: "shipsize_"+P+"template_"+n+"_build_speed_mult" for n in NUMBERS})
        assert static.keys() == expected.keys()
        for name, entries in static.items():
            assert len(entries) == 1 and entries[0][1:4] == [expected[name], "=", "1"], name
            assert "mod_"+entries[0][1] in locales[0]
        sprite_types = one(parse(MOD/"interface/rbg_ssm_4k_icons.gfx"), "spriteTypes")
        textures = {fields(t)["name"]:fields(t)["texturefile"] for t in sprite_types[3][1]}
        assert len(catalog_items) == 77 and len(textures) == 82
        for d in catalog_items.values():
            for j, (name, gfx, path, _) in enumerate(d.variants):
                assert textures[f"GFX_text_rbg_ssm_4k_icon_{d.code}_{j}"] == path
                assert name in used
        assert set(scripts("economic_categories")) == {P+"4k_order_"+n for n in NUMBERS}
        variable = one(one(one(effects[P+"4k_report"], "owner")[3][1], "create_message")[3][1], "variable")
        assert fields(variable) == {"type": "name", "localization": P+"4k_system", "scope": "root.solar_system"}
        used.remove(P+"4k_system")
        used.update(P+"4k_report_"+reason for reason in re.findall(r"4k_report = \{ REASON = (\w+)", all_text))
        for number in NUMBERS:
            hull = P+"template_"+number
            design = P+"4k_design_"+number
            used.update((hull+"_plural", P+"4k_section_"+number, design))
            for lang in locales:
                title = lang[P+"4k_title"].replace("[event_target:rbg_ssm_4k_focus.Owner.rbg_ssm_number]", number)
                assert lang[hull] == title and lang[design] == "$"+hull+"$"
    assert {k for k in used if k.startswith(P)} == {k for k in locales[0] if k.startswith(P)}, (set(k for k in locales[0] if k.startswith(P)) ^ {k for k in used if k.startswith(P)})
    for lang in ("english", "russian"):
        native = set()
        for path in (GAME/"localisation"/lang).glob("*.yml"):
            native.update(re.findall(r"(?m)^ +(\w+):", path.read_text(encoding="utf-8-sig")))
        assert not used - locales[0].keys() - native, used - locales[0].keys() - native
    print(f"{len(buttons)} linked controls, {len(lookups)} lookups, {len(locales[0])} paired keys")
    return {**locales[0], "BLANK_STRING": "", "BUILDING": "$BUILDING$"}


def expand(token, params):
    if "$" in token:
        return re.sub(r"\$(\w+)\$", lambda m: params[m[1]], token)
    return token


class Draft:
    def __init__(self):
        self.payers = {}
        self.audit = []
        self.v = {}
        self.modifiers = {}
        self.bonuses = Counter()
        self.ship_bonuses = Counter()
        self.stock = {resource: 100000 for resource in RATES}
        if STATIONS:
            self.stock["influence"] = 1000
            self.planet_target = False
            self.planet_buildings = set()
            self.planet_queue = set()
        self.nebula = False
        self.focus = False
        self.window_open = False
        self.allow = set()
        self.flags = set()
        self.owned = True
        self.kind = "starbase_starport"
        self.scope = "starbase"
        self.designs = []
        self.sizes = {}
        self.units = {}
        self.design_names = {}
        self.refs = {}
        self.defenses = Counter()
        self.foreign = set()
        self.ship_quote = {}
        self.base_quote = None
        self.registrations = []
        self.creations = []
        self.rejected = set()
        self.messages = []
        self.reports = []
        self.completions = []
        self.station_name = "Khamkad"
        self.current = self.created = None
        self.match = True
        self.platform_use = 0
        self.slots = {"module": 2, "building": 1}
        self.occupied = Counter()
        self.grid = {"module": {}, "building": {}}
        self.writes = []
        self.tech = set()
        self.queued = Counter()
        self.other_bases = []
        self.system_bases = []
        self.delivered = []
        self.ship_flags = set()
        self.deleted = 0
        self.has_base = True
        self.ai = self.multiplayer = False

    def at(self, kind, test):
        previous, self.current = self.current, kind
        try:
            return test()
        finally:
            self.current = previous

    def count(self, kind, name=None):
        row = self.grid[kind]
        return self.occupied[name or kind] + (sum(x == name for x in row.values()) if name else len(row))

    def unit_design(self):
        # Local fleet counts use one representative per design. Empire units have separate IDs.
        if isinstance(self.current, tuple):
            return self.current[1]
        return self.units.get(self.current)

    def num(self, value):
        if self.base_quote is not None:
            assert re.match(r"prev\.rbg_ssm_4k_(?:q(?:[1-9]|[12][0-9]|30)|df)_", value)
            return self.base_quote[value[5:]]
        value = value.removeprefix("event_target:rbg_ssm_4k_focus.").removeprefix("fleet.")
        value = value.removeprefix("prev.").removeprefix("owner.")
        if value == "trigger:used_defense_platform_capacity_percent":
            return self.platform_use
        if value.startswith("ship.modifier:"):
            return self.ship_bonuses[value[14:]]
        if value.startswith("modifier:"):
            return self.bonuses[value[9:]]
        if value.startswith("value:"):
            key, *parts = value[6:].rstrip("|").split("|")
            args = dict(zip(parts[::2], parts[1::2], strict=True))
            if key == "rbg_ess_capacity":
                return self.slots[args["KIND"]]
            if key == "rbg_ess_count_committed":
                kind = args["COUNT"].removeprefix("count_starbase_")[:-1]
                return self.count(kind) + self.queued[kind]
            def evaluate(entries, result):
                for _, op, _, v, *_ in entries:
                    if op == "complex_trigger_modifier":
                        if one(v[1], "trigger")[3] == "resource_stockpile_compare":
                            resource = fields(one(v[1], "parameters"))["resource"]
                            result += self.stock[expand(resource, args)]
                            continue
                        if one(v[1], "trigger")[3] == "count_owned_ship":
                            filters = one(one(v[1], "parameters")[3][1], "limit")[3][1]
                            result += sum(q for d, q in self.defenses.items()
                                          if self.at(("local", d), lambda: self.test(filters, args)))
                            continue
                        kind = one(v[1], "trigger")[3].removeprefix("count_starbase_")[:-1]
                        assert one(v[1], "mode")[3] == "add"
                        options = fields(one(v[1], "parameters"))
                        assert options["include_being_constructed"] == "no"
                        result += self.count(kind, options.get("type"))
                    elif op == "floor":
                        result = int(result)
                    elif op == "ceiling":
                        result = math.ceil(round(result, 5))
                    elif op == "modifier":
                        tests, operations = [], []
                        for part in v[1]:
                            (operations if part[1] in ARITH else tests).append(part)
                        if self.test(tests, args):
                            result = evaluate(operations, result)
                    else:
                        result = ARITH[op](result, self.num(expand(v, args)))
                        if op == "divide" and key.startswith(P+"4k_df_work"):
                            # Truncate each native order to five decimal places before summation.
                            result = math.trunc(round(result*100000, 7))/100000
                return result
            return evaluate(metrics[key], 0)
        if FOUR_K and value in (P+"d_pick", P+"4k_job_failed"):
            return self.v[value]
        if STATIONS and re.fullmatch(P+r"4k_(?:q\d+|job)_due\d+", value):
            return self.v[value]
        if value.startswith(P):
            return self.v.get(value, 0)
        return float(value) if "." in value else int(value)

    def condition(self, key, data, params):
        if STATIONS:
            key = expand(key, params)
            ring = self.kind.startswith("orbital_ring_tier_")
            deep = self.kind.startswith("starbase_deep_space_citadel_")
            if key in ("is_normal_starbase", "is_orbital_ring", "is_space_citadel"):
                return {"is_orbital_ring": ring, "is_space_citadel": deep,
                        "is_normal_starbase": not ring and not deep}[key] == (data == "yes")
            if key == "exists" and data == "event_target:"+P+"4k_planet":
                return self.planet_target
            if key == "exists" and data in ("planet", "fleet", "owner.overlord"):
                return {"planet": ring, "fleet": self.has_base, "owner.overlord": "overlord" in self.allow}[data]
            if key in ("planet", "planet?"):
                return ring and self.test(data[1], params)
            if key == "has_building":
                return data in self.planet_buildings
            if key == "has_building_construction":
                return data in self.planet_queue
            if key == "solar_system" and len(data[1]) == 1 and data[1][0][1] == "count_starbase_buildings":
                args = data[1][0][3][1]
                assert one(args, "include_being_constructed")[3] == "yes"
                name = one(args, "type")[3]
                rhs = one(args, "count")
                count = sum(base.count("building", name) + base.queued[name] for base in [self, *self.system_bases])
                return OPS[rhs[2]](count, int(rhs[3]))
            if key == "any_system_planet_colony" and ring:
                assert one(data[1], "is_owned_by")[3] == "prevprev.owner"
                return key in self.allow
            if key == "has_holding":
                return fields([None,None,None,data])["holding"] in self.allow
            if key == "has_starbase_size":
                return self.kind == data
            if key == "is_owned_by" and data == "from":
                return self.owned
            if key in ("starbase", "event_target:rbg_ssm_4k_focus"):
                if key != "starbase" and not self.focus:
                    return False
                previous, self.scope = self.scope, "starbase"
                try:
                    return self.has_base and self.test(data[1], params)
                finally:
                    self.scope = previous
        if isinstance(data, str):
            data = expand(data, params)
        if key in triggers:
            if isinstance(data, list):
                return self.test(triggers[key], {e[1]: expand(e[3], params) for e in data[1]})
            return self.test(triggers[key], params) == (data == "yes")
        if key == "is_normal_starbase":
            return data == "yes"
        if key == "is_inside_nebula":
            return self.nebula == (data == "yes")
        if key == "exists" and data.startswith("event_target:"+P+"4k_payer_"):
            return data in self.payers
        if key.startswith("event_target:"+P+"4k_payer_"):
            return self.payers[expand(key, params)].test(data[1], params)
        if key == "fleet.starbase":
            return self.has_base and self.test(data[1], params)
        if key == "exists" and data == "event_target:rbg_ssm_4k_focus":
            return self.focus
        if key == "event_target:rbg_ssm_4k_focus":
            return self.focus and self.test(data[1], params)
        if key in ("prev", "prev?") and self.base_quote is not None:
            return expand(one(data[1], "is_variable_set")[3], params) in self.base_quote
        if key.startswith("event_target:"+P+"4k_df_"):
            ref = expand(key.split(":")[1].rstrip("?"), params)
            return ref in self.refs and self.at(self.refs[ref], lambda: self.test(data[1], params))
        if key == "design":
            design = self.unit_design()
            return design is not None and self.at(design, lambda: self.test(data[1], params))
        if key in ("owner?", "solar_system?", "star", "prev", "prev?"):
            return self.test(data[1], params)
        # Stellaris 4.6.2 uses the same evaluation for NOT and NOR.
        if key in ("NOT", "NOR"):
            return not any(self.test([t], params) for t in data[1])
        if key == "switch":
            assert one(data[1], "trigger")[3] == "is_scope_type"
            branch = next((e for e in data[1] if e[1] == self.scope), one(data[1], "default"))
            return self.test(branch[3][1], params)
        if key in ("any_owned_design", "count_owned_design"):
            filters = data[1] if key == "any_owned_design" else one(data[1], "limit")[3][1]
            n = sum(self.at(d, lambda: self.test(filters, params)) for d in self.designs)
            return n > 0 if key == "any_owned_design" else n == int(one(data[1], "count")[3])
        if key == "is_ship_size":
            return data == self.sizes.get(self.unit_design() or self.current, self.current or self.kind)
        if key == "has_ship_owner_type":
            return data == "country" and self.current not in self.foreign
        if key == "last_created_design":
            return self.at(self.created, lambda: self.test(data[1], params))
        if key == "fleet.starbase":
            return self.at(self.kind, lambda: self.test(data[1], params))
        if key == "is_owned_by":
            return self.owned and data in ("root.owner", "prev")
        if key in ("has_starbase_module", "has_starbase_building"):
            return self.count(key.split("_")[-1], data) > 0
        if key == "resource_stockpile_compare":
            resource, amount = data[1]
            assert resource[1] == "resource" and amount[1:3] == ["value", ">="]
            return self.stock.get(expand(resource[3], params), 0) >= self.num(expand(amount[3], params))
        if key == "has_technology":
            return data.strip('"') in self.tech
        if key == "if":
            limit, *body = data[1]
            assert limit[1] == "limit"
            return not self.test(limit[3][1], params) or self.test(body, params)
        if key == "has_ship_flag":
            return data in self.ship_flags
        if key == "has_modifier":
            return data in self.modifiers
        if key in ("solar_system", "custom_tooltip", "custom_tooltip_success"):
            return self.test([entry for entry in data[1] if entry[1] not in ("fail_text", "success_text", "text")], params)
        if key == "check_variable_arithmetic":
            lhs, *operations, rhs = data[1]
            result = self.num(expand(lhs[3], params))
            for op in operations:
                number = self.num(expand(op[3], params))
                if op[1] == "modulo":
                    result = round(result*100000) % round(number*100000) / 100000
                else:
                    result = {"subtract": operator.sub, "add": operator.add,
                              "multiply": operator.mul}[op[1]](result, number)
            return OPS[rhs[2]](result, self.num(expand(rhs[3], params)))
        if key == "owner" and len(data[1]) == 1 and data[1][0][1] == "count_starbase_buildings":
            args = data[1][0][3][1]
            assert one(args, "include_being_constructed")[3] == "yes"
            what = one(args, "type")[3]
            total = sum(base.count("building", what) + base.queued[what]
                        for base in [self, *self.other_bases] if base.owned)
            rhs = one(args, "count")
            return OPS[rhs[2]](total, int(rhs[3]))
        if key in ("count_starbase_modules", "count_starbase_buildings"):
            assert one(data[1], "include_being_constructed")[3] == "yes"
            what = next((e[3] for e in data[1] if e[1] == "type"), key.split("_")[-1][:-1])
            rhs = one(data[1], "count")
            if what in ("shipyard", "beastport", "orbital_ring_shipyard", "orbital_ring_beastport"):
                total = sum(m.count("module", what)+m.queued[what] for m in [self, *self.system_bases])
                return OPS[rhs[2]](total, int(rhs[3]))
            return OPS[rhs[2]](self.occupied[what] + self.queued[what], int(rhs[3]))
        if key == "used_defense_platform_capacity_percent":
            return self.platform_use < int(data)
        if key in ("owner", "from", "starbase", "AND"):
            return self.test(data[1], params)
        if key == "OR":
            return any(self.test([t], params) for t in data[1])
        if key == "NAND":
            return not self.test(data[1], params)
        if key == "is_scope_type":
            return data == self.scope
        if key == "exists":
            if data == "prev":
                return self.base_quote is not None or self.focus and self.scope == "starbase"
            if data == "design":
                return self.unit_design() is not None
            if data.startswith("event_target:"+P+"4k_df_"):
                return data.split(":")[1] in self.refs
            if data == "owner":
                return self.scope != "none"
            if data == "root.solar_system":
                return True
            if data == "last_created_design":
                return self.created is not None
            return self.has_base and data in ("starbase", "ship", "starbase.ship", "starbase.ship.fleet", "fleet.starbase")
        if key == "has_starbase_size":
            if data.startswith("starbase_"):
                return self.kind == data
            return False
        if key == "is_same_value" and data == "root.owner":
            return self.owned
        if key == "is_same_value":
            if data.startswith("event_target:"+P+"4k_df_"):
                return self.current == self.refs.get(data.split(":")[1])
            return self.owned if data == "from" else (self.match and data in ("starbase.ship", "starbase.ship.fleet"))
        if key in ("is_ai", "is_multiplayer", "always"):
            return (data == "yes") == {"always": True, "is_multiplayer": self.multiplayer, "is_ai": self.ai}[key]
        if key == "has_country_flag":
            return data in self.flags
        if key == "is_variable_set":
            return data in self.v
        if key == "check_variable":
            var, rhs = data[1]
            name = expand(var[3], params)
            lhs = self.num(name) if STATIONS or (FOUR_K and name in (P+"d_pick", P+"4k_job_failed")) else self.v.get(name, 0)
            return OPS[rhs[2]](lhs, self.num(expand(rhs[3], params)))
        if FOUR_K and key in NATIVE:
            return (key in self.allow) == (data != "no")
        raise ValueError(key)

    def test(self, items, params=None):
        for i, t in enumerate(items):
            if t[1] == "else":
                continue
            if t[1] == "if" and i+1 < len(items) and items[i+1][1] == "else":
                limit, *body = t[3][1]
                if not self.test(body if self.test(limit[3][1], params) else items[i+1][3][1], params):
                    return False
            elif t[1] == "has_starbase_size" and t[2] == ">=":
                if STATIONS and (t[3].startswith("orbital_ring") or self.kind.startswith(("orbital_ring","starbase_deep_space"))):
                    if self.kind[:-1] != t[3][:-1] or self.kind[-1] < t[3][-1]:
                        return False
                    continue
                if t[3].startswith("orbital_ring"):
                    return False
                ranks = ["starbase_outpost","starbase_starport","starbase_starhold","starbase_starfortress","starbase_citadel"]
                if ranks.index(self.kind) < ranks.index(t[3]):
                    return False
            elif not self.condition(t[1], t[3], params):
                return False
        return True

    def run(self, items, params=None):
        taken = False
        for _, key, _, data, *_ in items:
            if key in effects:
                args = {} if data == "yes" else {t[1]: expand(t[3], params) for t in data[1]}
                self.run(effects[key], args)
            elif key.startswith("event_target:"+P+"4k_df_"):
                ref = expand(key.split(":")[1].rstrip("?"), params)
                if ref in self.refs:
                    self.at(self.refs[ref], lambda: self.run(data[1], params))
                else:
                    assert key.endswith("?")
            elif key in ("clear_global_event_target", "save_global_event_target_as") and data.startswith(P+"4k_df_"):
                if key == "clear_global_event_target":
                    del self.refs[expand(data, params)]
                else:
                    self.refs[expand(data, params)] = self.current
            elif key == "save_global_event_target_as" and data.startswith(P+"4k_payer_"):
                self.payers["event_target:"+data.replace("@prev", "@this")] = self
            elif key.startswith("event_target:"+P+"4k_payer_"):
                self.payers[expand(key, params)].run(data[1], params)
            elif key == "set_resource":
                name, amount = data[1]
                self.stock[name[3]] = self.num(amount[3])
            elif key == "add_resource":
                resource, = data[1]
                name = expand(resource[1], params)
                assert name.startswith(P+"4k_reserve_")
                self.stock[name] += self.num(resource[3])
            elif STATIONS and key == "planet":
                assert self.kind.startswith("orbital_ring_") and self.focus
                assert one(data[1], "save_global_event_target_as")[3] == P+"4k_planet"
                self.planet_target = True
            elif STATIONS and key == "clear_global_event_target" and data == P+"4k_planet":
                assert self.planet_target, "Trying to remove undefined event target: "+data
                self.planet_target = False
            elif key == "clear_global_event_target":
                assert data == P+"4k_focus"
                self.focus = False
            elif key == "save_global_event_target_as":
                assert data == P+"4k_focus" and self.scope == "starbase" and not self.window_open
                self.focus = True
            elif key == "country_event":
                assert one(data[1], "id")[3] == fields(editor_event)["id"]
                assert self.focus and P+"open" in self.flags and not self.window_open
                self.window_open = True
            elif key == "random_owned_ship":
                limit, *body = data[1]
                assert limit[1] == "limit"
                for ship in self.units:
                    if self.at(ship, lambda: self.test(limit[3][1], params)):
                        self.at(ship, lambda: self.run(body, params))
                        break
            elif key == "every_owned_design":
                for design in self.designs:
                    body = data[1]
                    if body[0][1] == "limit":
                        limit, *body = body
                        if not self.at(design, lambda: self.test(limit[3][1], params)):
                            continue
                    self.at(design, lambda: self.run(body, params))
            elif key == "add_global_ship_design":
                name = expand(data, params).strip('"')
                assert name in designs
                self.registrations.append(name)
            elif key == "fleet":
                assert self.current == self.kind
                self.at("base_fleet", lambda: self.run(data[1], params))
            elif key == "create_ship":
                assert self.current == "base_fleet"
                ref = expand(one(data[1], "design")[3], params).removeprefix("event_target:")
                design = self.refs[ref]
                assert design in self.designs and self.sizes[design] in ("ion_cannon", "military_station_small")
                if design not in self.rejected:
                    self.defenses[design] += 1
            elif key == "create_ship_design":
                name = expand(one(data[1], "design")[3], params).strip('"')
                assert name == self.registrations[-1]
                self.creations.append(name)
                # A failed request may leave a previous last_created_design in scope.
                if name not in self.rejected:
                    self.created = designs[name]
            elif key == "add_ship_design":
                assert data == "last_created_design" and self.created
                self.designs.append(self.created)
            elif key == "set_auto_upgrade_components":
                assert data == "no"
            elif key == "set_ship_flag":
                self.ship_flags.add(data)
            elif key in ("set_starbase_module", "set_starbase_building"):
                kind = key.split("_")[-1]
                assert self.current == self.kind
                index = int(one(data[1], "slot")[3])
                assert 1 <= index <= min(300, self.slots[kind])
                item = expand(one(data[1], kind)[3], params)
                if item in self.rejected:
                    continue
                self.grid[kind][index] = item
                self.writes.append((kind, index, item))
                self.delivered.append(item)
            elif key == "fleet.starbase":
                self.at(self.kind, lambda: self.run(data[1], params))
            elif key in ("starbase", "event_target:rbg_ssm_4k_focus", "event_target:rbg_ssm_4k_focus?"):
                if key == "starbase":
                    assert self.has_base and self.scope in ("starbase", "ship", "fleet", "galactic_object")
                elif key.endswith("?") and not self.focus:
                    continue
                else:
                    assert self.focus and self.owned
                previous, self.scope = self.scope, "starbase"
                try:
                    self.at(self.kind, lambda: self.run(data[1], params))
                finally:
                    self.scope = previous
            elif key == "delete_ship":
                assert self.current in designs.values()
                assert one(data[1], "target")[3] == "root" and one(data[1], "kill_leader")[3] == "no"
                self.deleted += 1
            elif key == "while":
                limit, *body = data[1]
                if limit[1] == "count":
                    count = self.num(expand(limit[3], params))
                    assert 1 <= count <= 300 and count == int(count)
                    for _ in range(int(count)):
                        self.run(body, params)
                    continue
                assert limit[1] == "limit"
                steps = 0
                while self.test(limit[3][1], params):
                    steps += 1
                    assert steps <= 100
                    self.run(body, params)
            elif key == "ship?":
                assert self.scope == "starbase"
                # Only the quote is mirrored on the station ship. Retain separate storage.
                previous = self.v
                self.v = self.ship_quote
                self.base_quote = previous
                try:
                    self.run(data[1], params)
                finally:
                    self.ship_quote = self.v
                    self.v = previous
                    self.base_quote = None
            elif key in ("hidden_effect", "from", "prev", "owner", "owner?", "last_created_design"):
                self.run(data[1], params)
            elif key in ("if", "else_if"):
                if key == "if":
                    taken = False
                limit, *body = data[1]
                assert limit[1] == "limit"
                if not taken and self.test(limit[3][1], params):
                    taken = True
                    self.run(body, params)
            elif key == "else":
                if not taken:
                    self.run(data[1], params)
            elif key == "add_modifier":
                args = {k: expand(v, params) for k,v in fields((None, None, None, data)).items()}
                assert self.scope == "starbase" and args["modifier"] not in self.modifiers
                assert args["days"] == "-1" and args["clear_on_owner_change"] == "yes"
                self.modifiers[args["modifier"]] = self.num(args["multiplier"])
            elif key == "remove_modifier":
                assert self.scope == "starbase"
                del self.modifiers[expand(data, params)]
            elif key in ("set_variable", "change_variable", "subtract_variable", "multiply_variable", "divide_variable"):
                var, rhs = data[1]
                name, number = expand(var[3], params), self.num(expand(rhs[3], params))
                assert name.startswith(P)
                if key == "set_variable":
                    self.v[name] = number
                elif key == "multiply_variable":
                    self.v[name] *= number
                elif key == "divide_variable":
                    self.v[name] /= number
                    if name.endswith("_speed") and name[:-5]+"required" in self.v:
                        self.v[name] = math.trunc(round(self.v[name]*100000, 7))/100000
                else:
                    self.v[name] += number if key == "change_variable" else -number
            elif key == "clear_variable":
                self.v.pop(expand(data, params), None)
            elif key == "clear_variables":
                token = expand(data, params)
                assert token.startswith(P)
                self.v = {k:v for k, v in self.v.items() if token not in k}
            elif key == "set_country_flag":
                self.flags.add(data)
            elif key == "remove_country_flag":
                self.flags.discard(data)
            elif key == "log":
                line = re.sub(r"\\\\\[This\.(rbg_ssm_\w+)\]", lambda m: str(self.v[m[1]]),
                              expand(data, params).strip('"'))
                if "RBG_SSM_4K reserve:" in line:
                    self.audit.append((line, self.v.get(P+"4k_balance")))
                else:
                    self.messages.append(line)
            elif key == "create_message":
                attrs = fields((None, None, None, data))
                assert attrs["target"] == "root.solar_system"
                key = expand(attrs["localization"], params)
                assert key in loc
                if attrs["type"] == P+"4k_completed":
                    assert self.current == self.kind and self.owned and self.has_base
                    assert P+"4k_processed" in self.ship_flags and P+"4k_job_index" in self.v
                    self.completions.append((self.station_name, key))
                else:
                    assert attrs["type"] == "FLEET_BUILD_ORDER_CANCELED_MESSAGE_TYPE"
                    self.reports.append(key)
            elif key != "custom_tooltip":
                raise ValueError(key)

    def button_name(self, control):
        if FOUR_K and control.startswith(("add_", "uncheck_")):
            op, item = control.split("_", 1)
            d, = [d for d in catalog_items.values() if d.name == item]
            for j in range(1, self.v[P+"d_"+d.kind+"_count"]+1):
                if self.v[f"rbg_ssm_d_{d.kind}_id{j}"] == d.code:
                    return f"catalog_{d.kind}_{j}_" + ("add" if op == "add" else "remove")
            return None
        return control

    def enabled(self, control):
        if FOUR_K and control in ("save", "cancel", "close", "esc"):
            option = options["SAVE" if control == "save" else "CANCEL"]
            return self.window_open and all(self.test(n[3][1]) for n in option[3][1] if n[1] == "allow")
        control = self.button_name(control)
        if not control:
            return False
        button = buttons[P+control]
        return all(self.test(one(button, key)[3][1]) for key in ("potential", "allow"))

    def hit(self, *names):
        for name in names:
            assert self.enabled(name), (name, self.flags, self.v.get(P+"slot"))
            if FOUR_K and name in ("save", "cancel", "close", "esc"):
                # Exercise the declared default option. Native key routing needs the game.
                option = options["SAVE" if name == "save" else "CANCEL"]
                self.run([n for n in option[3][1] if n[1] == "hidden_effect"])
                self.run(one(editor_event[3][1], "after")[3][1])
                self.window_open = False
            else:
                self.run(one(buttons[P+self.button_name(name)], "effect")[3][1])

    def lookup_text(self, key):
        for item in lookups[key]:
            if item[1] == "text":
                entries = item[3][1]
                if all(self.test(t[3][1]) for t in entries if t[1] == "trigger"):
                    return one(entries, "localization_key")[3]
        raise KeyError(key)

    def resolve(self, key):
        if key in ("military_station_small", "ion_cannon"):
            return "$"+key+"$"
        if key in lookups:
            if lookups[key][1][1] == "value":
                # Model the required precision. Native formatting still needs an in-game check.
                return f"{self.num(one(lookups[key], 'value')[3]):.5f}".rstrip("0").rstrip(".")
            return self.resolve(self.lookup_text(key))
        if key in self.v:
            return str(self.v[key])
        if key.startswith((P+"4k_tip_", P+"4k_df_")):
            def design_name(match):
                unit = self.refs[match[1]]
                return self.design_names[self.units[unit]]
            line = re.sub(r"\$(rbg_ssm_\w+)\$", lambda m: self.resolve(m[1]), loc[key])
            line = re.sub(r"\[event_target:(rbg_ssm_4k_df_unit_\w+)\.GetDesignName\]", design_name, line)
            return re.sub(r"\[(?:This(?:\.Owner)?|event_target:rbg_ssm_4k_focus\.Owner)\.(\w+)\]",
                          lambda m: self.resolve(m[1]), line)
        prefix = r"event_target:rbg_ssm_4k_focus\.Owner" if FOUR_K else r"This(?:\.Owner)?"
        return re.sub(r"\[" + prefix + r"\.(\w+)\]", lambda m: self.resolve(m[1]), loc[key])

    def read(self, prefix="d"):
        v = {k.removeprefix(P+prefix+"_"):x for k, x in self.v.items() if k.startswith(P+prefix+"_")}
        text = "" if FOUR_K else "".join(chr(v[f"c{i+1}"]) for i in range(v["len"]))
        rows = [v[f"r{i+1}"] for i in range(v["n"])]
        assert f"r{len(rows)+1}" not in v and f"c{len(text)+1}" not in v
        if FOUR_K:
            assert len(set(rows)) == len(rows)
            expanded = [code for code in rows for _ in range(v[f"qty{code}"])]
            assert len(expanded) == v["used"] <= 300
            assert all(v[f"last{i}"] == (rows.index(i)+1 if i in rows else 0) for i in catalog_items)
            if prefix != "d":
                return text, expanded
            assert v["modules"] == sum(catalog_items[x].repeat for x in expanded)
            assert v["buildings"] == len(expanded) - v["modules"]
            for j, code in enumerate(rows, 1):
                start = 1 + sum(v[f"qty{i}"] for i in rows[:j-1] if catalog_items[i].kind == catalog_items[code].kind)
                assert v[f"pos{j}"] == start and v[f"stop{j}"] == start + v[f"qty{code}"] - 1
                assert v[f"total{j}"] == expanded.count(code)
                assert self.enabled(f"v{j}_up") == (j > 1)
                assert self.enabled(f"v{j}_down") == (j < len(rows))
                assert self.enabled(f"v{j}_minus") == catalog_items[code].repeat
            return text, expanded
        if prefix == "d":
            if text:
                assert self.resolve(P+"name_value") == text
            counts = Counter(rows)
            assert sum(counts[i] for i in (1, 2, 3)) == v["modules"]
            assert v["modules"] + v["buildings"] == len(rows)
            assert 1 <= v["top"] <= max(1, len(rows)-4)
            for j in range(1, 6):
                n = v["top"]+j-1
                assert v[f"at{j}"] == n
                if n > len(rows):
                    assert v[f"v{j}"] == 0 and not self.enabled(f"v{j}_delete")
                    continue
                code = rows[n-1]
                assert v[f"v{j}"] == code
                assert v[f"pos{j}"] == sum((x<=3) == (code<=3) for x in rows[:n])
                assert self.enabled(f"v{j}_up") == (n > 1)
                assert self.enabled(f"v{j}_down") == (n < len(rows))
                assert self.enabled(f"v{j}_minus") == (code <= 3)
                if code <= 3:
                    assert v[f"total{j}"] == counts[code]
                    assert v[f"tail{j}"] == len(rows)-rows[::-1].index(code)
        return text, rows

def first_record():
    m = Draft()
    m.owned = False
    assert not m.enabled("launch")
    m.owned = True
    for m.kind in ("orbital_ring_tier_1", "starbase_deep_space_citadel_3", "starbase_waystation_3"):
        assert not m.enabled("launch")
    m.kind = "starbase_citadel"
    for m.scope in ("fleet", "galactic_object", "ship", "starbase"):
        assert m.enabled("launch")
    m.hit("launch", "add_shipyard", "add_fleet_academy", "add_anchorage", "add_shipyard",
          "add_crew_quarters")
    assert not m.enabled("add_crew_quarters")
    assert not m.enabled("key_1105")
    m.hit("name", "case", "key_1025", "case", "key_1078", "space", "language", "case",
          "key_65", "key_55", "backspace", "key_56", "done")
    expected = ("\u0401\u0436 A8", [1,4,2,1,5])
    assert m.read() == expected
    m.hit("save")
    assert not m.flags and not any(k.startswith(P+"d_") for k in m.v)
    persisted = json.dumps(m.v)
    m = Draft()
    m.v = json.loads(persisted)
    m.hit("launch")
    assert m.read() == expected
    m.hit("rename", "backspace", "v4_up")
    assert m.read() == (expected[0][:-1], [1,4,1,2,5])
    m.hit("cancel", "launch")
    assert m.read() == expected
    m.hit("v1_minus")
    assert m.read()[1] == [1,4,2,5]
    m.hit("v1_plus", "v1_delete")
    assert m.read()[1] == [4,2,5,1]
    m.hit("v4_minus", "add_shipyard", "uncheck_crew_quarters")
    assert m.read()[1] == [4,2,1]
    m.hit("new", "stay", "close", "launch")
    assert m.read() == expected
    m.hit("rename", *(["backspace"]*5), "language", "key_97", "key_57", "done",
          "v1_delete", "save", "launch")
    assert m.read("s1") == m.read() == ("a9", [4,2,1,5])
    print("Record 01: mixed name, restore, reorder, cancel, delete, minus and shorter overwrite OK")
    return m


def navigation_test():
    for code, action, start, end in ((1, "previous", 2, 1), (2, "next", 1, 2), (3, "new", 2, 3)):
        for choice in (None, "discard", "save_switch"):
            m = Draft()
            m.scope = "fleet"
            m.hit("launch", "add_shipyard", "save", "launch", "new", "add_anchorage", "save", "launch")
            if start == 1:
                m.hit("previous")
            assert m.v[P+"slot"] == start
            if choice:
                m.hit("add_trading_hub", action)
                assert m.v[P+"pending"] == code and m.v[P+"slot"] == start
                m.hit("stay")
                assert m.read()[1] == [start, 3] and P+"pending" not in m.v
                m.hit(action, choice)
            else:
                m.hit(action)
            assert m.v[P+"slot"] == end and P+"pending" not in m.v
            assert m.read()[1] == ([] if end == 3 else [end])
            assert m.read(f"s{start}")[1] == ([start, 3] if choice == "save_switch" else [start])
    print("Fleet selection: previous, next and new with clean drafts, stay, discard and save OK")


def keyboard_test():
    m = Draft()
    m.hit("launch", "rename")
    letters = set()
    for latin in (False, True):
        if latin:
            m.hit("language")
        for upper in (False, True):
            bindings = set()
            for key, props in controls.items():
                if not m.enabled(key[len(P):]):
                    continue
                if "shortcut" in props:
                    assert props["shortcut"] not in bindings
                    bindings.add(props["shortcut"])
                if key.startswith(P+"key_"):
                    code = int(key.split("_")[-1])
                    char = chr(code)
                    if char.isalpha():
                        assert char.isupper() == upper and char.isascii() == latin
                    m.hit(key[len(P):])
                    assert m.read()[0] == char
                    letters.add(char)
                    m.hit("backspace")
            m.hit("case")
    assert len(letters) == 128 and not m.enabled("backspace")
    m.hit("language", "case", "key_1057", "case")
    for code in (1077, 1074, 1077, 1088, 1085, 1099, 1081, 32, 1088, 1091, 1073, 1077, 1078, 32, 55):
        m.hit("space" if code == 32 else f"key_{code}")
    m.hit("done", "save", "launch")
    assert m.read()[0] == "\u0421\u0435\u0432\u0435\u0440\u043d\u044b\u0439 \u0440\u0443\u0431\u0435\u0436 7"
    assert not any(m.enabled(k[len(P):]) for k, attrs in controls.items() if "shortcut" in attrs)
    print("128 letters and digits, space, four keyboard states, shortcut isolation and example name OK")


def full_test(m):
    m.hit("new", "add_trading_hub", "previous", "discard")
    assert m.read() == ("a9", [4,2,1,5])
    m.hit("new")
    for i in range(2, 11):
        m.hit("rename", f"key_{48+i%10}", "done", "add_hydroponics_bay", "add_trading_hub")
        if i < 10:
            m.hit("new", "save_switch")
    m.hit("save", "launch")
    assert not m.enabled("new") and not m.enabled("next")
    m.hit("rename", *(["key_1105"]*31))
    assert not m.enabled("space") and not m.enabled("key_1105")
    m.hit("done", "previous", "save_switch")
    assert m.read("s10") == ("0"+"\u0451"*31, [6,3])
    for i in range(9, 1, -1):
        assert m.read() == (str(i), [6,3])
        m.hit("previous")
    assert not m.enabled("previous")
    assert m.read() == ("a9", [4,2,1,5])
    m.hit("next", "uncheck_hydroponics_bay")
    assert not m.enabled("v1_up") and not m.enabled("v1_down")
    m.hit(*(["add_shipyard"]*98))
    assert m.read()[1] == [3]+[1]*98
    m.hit("add_anchorage")
    assert m.read()[1] == [3]+[1]*98+[2]
    for name in ("add_shipyard", "v1_plus", "add_fleet_academy", "add_hydroponics_bay",
                 "scroll_down", "page_down"):
        assert not m.enabled(name)
    m.hit("v5_up", "v4_delete", "add_fleet_academy")
    assert m.enabled("uncheck_fleet_academy")
    m.hit("page_up", "scroll_up", "scroll_down", "page_down")
    assert m.read()[1] == [3]+[1]*98+[4]
    m.hit("v1_up")
    assert m.v[P+"d_top"] == 95
    m.hit("v5_down")
    assert m.v[P+"d_top"] == 96
    m.hit("save", "launch")
    assert m.read() == ("2", [3]+[1]*97+[4,1])
    m.hit("v1_delete")
    assert m.read()[1] == [1]*97+[4,1]
    m.hit("save")
    assert m.read("s2")[1] == [1]*97+[4,1]
    assert m.read("s1") == ("a9", [4,2,1,5])
    print("Records 01-10: isolation, prompts, 32 characters, 99/100/101, scroll and slot numbering OK")


def order_definitions():
    def objects(folder):
        entries = parse(MOD / "common" / folder / "rbg_ssm_4k_orders.txt")
        if folder in ("ship_sizes", "section_templates", "global_ship_designs"):
            assert len(entries) == 10, folder
        return entries

    def values(entry, key):
        return [item[3].strip('"') for item in entry[3][1] if item[1] == key]

    def normalized(entries, number):
        # Only normalize SSM identifiers. Keep asset names, costs and component suffixes.
        result = json.dumps([semantic(entry) for entry in entries])
        for stem in ("template_", "4k_section_", "4k_design_"):
            result = result.replace(P+stem+number, P+stem+"NN")
        return result

    # Compare direct fields only. Other hulls in the file contain inline invocations.
    path = GAME / "common/ship_sizes/28_infernals_ships.txt"
    doc = parse_text(path.read_text(encoding="utf-8-sig"), syntax, path.name, role="template")
    cannon, = (project(node, path.name) for node in doc.items
               if getattr(getattr(node, "key", None), "raw", None) == "starfire_cannon")
    reference, = (e for e in parse(GAME / "common/global_ship_designs/global_ship_designs.txt")
                  if fields(e).get("name") == "NAME_Starfire_Cannon")
    groups = values(cannon, "required_component_set")
    parts = values(reference, "required_component")
    assert len(set(groups)) == len(set(parts)) == len(groups) == len(parts) == 3
    sizes = {e[1]: e for e in objects("ship_sizes")}
    sections = {fields(e)["key"]: e for e in objects("section_templates")}
    presets = {fields(e)["name"]: e for e in objects("global_ship_designs")}
    assert len(sizes) == len(sections) == len(presets) == 10
    assert P+"4k_visible" in triggers and P+"4k_pilot_only" not in triggers
    assert {P+"4k_purchase_"+n for n in NUMBERS} <= triggers.keys()
    signatures = {}
    linked = {}
    for n in NUMBERS:
        hull = P+"template_"+n
        key = P+"4k_design_"+n
        preset = presets[key]
        assert preset[1] == "ship_design"
        linked[key] = fields(preset)["ship_size"]
        assert linked[key] == hull
        assert not {"graphical_culture", "is_special_buildable"} & {e[1] for e in preset[3][1]}, key
        ref = fields(one(preset[3][1], "section"))
        section = sections[ref["template"]]
        assert fields(section)["ship_size"] == hull and ref["slot"] == fields(section)["fits_on_slot"]
        assert fields(section)["entity"] == "ion_cannon_section_entity"
        assert len(one(section[3][1], "resources")[3][1]) == 1
        size = sizes[hull]
        assert fields(size)["ship_class_icon_frame"] == "71"
        # Check the two slot-specific blocks separately from the shared hull fields.
        slot = str(int(n))
        purchase = "4k_purchase_"+n
        gates = {"potential_construction": ("4k_visible", {"slot": slot, "hull": hull}),
                 "possible_construction": (purchase, {"slot": slot})}
        for gate, (trigger, args) in gates.items():
            call, = one(size[3][1], gate)[3][1]
            assert call[1] == P+trigger and fields(call) == args
        shared = [row for row in size[3][1] if row[1] not in gates and row[1] not in ("base_buildtime", "resources")]
        signatures[n] = normalized([*shared, section, preset], n)
        assert values(size, "required_component_set") == groups
        assert values(preset, "required_component") == parts
        assert one(one(size[3][1], "section_slots")[3][1], '"'+ref["slot"]+'"')
        for key, value in {"class":"shipclass_military_station", "construction_type":"starbase_defenses",
                           "is_designable":"no", "enable_default_design":"no", "auto_upgrade":"no",
                           "takes_name_from_ship_design":"yes", "components_add_to_cost":"no",
                           "base_buildtime": "21600", "size_multiplier":"1"}.items():
            assert fields(size)[key] == value
        resources = one(size[3][1], "resources")
        assert len(resources[3][1]) == 2
        assert one(resources[3][1], "category")[3] == P+"4k_order_"+n
        cost = {"alloys":"0"}
        if RESERVE and int(n) <= 2:
            cost[P+"4k_reserve_"+slot] = "1"
        assert fields(one(resources[3][1], "cost")) == cost
    assert len(set(signatures.values())) == 1, "Extra differences in hulls, sections or designs"
    print("Ten presets omit special and culture flags and match after ID normalization")
    event = one(parse(MOD/"events/rbg_ssm_4k_orders.txt"), "ship_event")
    hook = one(objects("on_actions"), "on_ship_built")
    assert one(hook[3][1], "events")[3] == ["{}", [fields(event)["id"]]]
    assert fields(event)["is_triggered_only"] == fields(event)["hide_window"] == "yes"
    print("Ten designs, vanilla parts, sections, purchase gates 01-10 and completion event OK")
    return linked, sizes, event


def verify_station_sheets():
    import station
    from struct import unpack_from

    overrides = one(parse(MOD/"interface/zz_rbg_ssm_4k_ship_classes.gfx"), "spriteTypes")[3][1]
    assert len(overrides) == 2 and not (MOD/"interface/icons.gfx").exists()
    assert fields(one(parse(GAME/"common/ship_sizes/00_starbases.txt"), "ion_cannon"))["ship_class_icon_frame"] == "26"
    for key, path, width, height, original in station.sheets():
        assert {"name": key, "texturefile": path, "noofframes": "71"} in [fields(s) for s in overrides]
        data = (MOD/path).read_bytes()
        pitch = width*4
        assert len(data) == 128+height*71*pitch
        assert unpack_from("<III", data, 12) == (height, width*71, 71*pitch)
        assert data[:16] == original[:16] and data[24:128] == original[24:128]
        points = set()
        for y in range(height):
            before, after = 128+70*y*pitch, 128+71*y*pitch
            assert data[after:after+70*pitch] == original[before:before+70*pitch]
            frame = data[after+70*pitch:after+71*pitch]
            for x in range(width):
                assert frame[x*4:x*4+3] == b"\xff"*3
                alpha = frame[x*4+3]
                if alpha:
                    assert 0 < x < width-1 and 0 < y < height-1
                if alpha >= 128:
                    points.add((x, y))
        # At half coverage the hub with its three arms and the three arcs stay separate.
        areas = []
        while points:
            queue = [points.pop()]
            area = 0
            while queue:
                x, y = queue.pop()
                area += 1
                for adjacent in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                    if adjacent in points:
                        points.remove(adjacent)
                        queue.append(adjacent)
            areas.append(area)
        assert len(areas) == 4 and min(areas) >= width and max(areas) > sum(areas)/2
    print("Both 71-frame sheets, original pixels 1-70, ion cannon 26, links 22/61 and separated arcs OK")


def order_summary(m, n=1):
    # Read the actual text selected by the quote condition, separately from stock checks.
    args = {"SLOT": str(n), "ID": f"{n:02}"}
    if STATIONS:
        target, condition, fallback, *stock = triggers[P+"4k_purchase"]
        assert expand(target[1], args) == P+f"4k_target_{n}" and m.test([target], args)
        assert len(stock) == 11
    else:
        condition, fallback = triggers[P+f"4k_purchase_{n:02}"]
    assert condition[1] == "if" and fallback[1] == "else"
    selected = condition if m.test(one(condition[3][1], "limit")[3][1], args) else fallback
    quote = next(row for row in selected[3][1] if row[1] == "custom_tooltip")
    key = "success_text" if m.test([quote], args) else "fail_text"
    if key == "success_text":
        assert P+f"4k_q{n}_days" in m.ship_quote
        assert all(m.v[k] == v for k, v in m.ship_quote.items())
    return m.resolve(expand(fields(quote)[key], args))


def shop(m, n):
    # Evaluate only ownership and explicit SSM conditions. Native UI filtering runs in the game.
    hull = hulls[f"{P}template_{n:02}"]
    def passes(key):
        return all(m.test(e[3][1]) for e in hull[3][1] if e[1] == key)
    visible = hull[1] in m.designs and passes("potential_construction")
    return visible, visible and passes("possible_construction")


def complete(m, hull):
    def execute():
        if m.test(one(built[3][1], "trigger")[3][1]):
            m.run(one(built[3][1], "immediate")[3][1])
    m.at(hull, execute)


def visibility_test():
    for selection in ("starbase", "fleet", "ship", "galactic_object"):
        m = Draft()
        m.scope = selection
        m.kind = "starbase_citadel"
        m.tech.add("tech_interstellar_fleet_traditions")
        m.occupied.update(module=150, building=20)
        m.platform_use = 154/552
        m.designs = ["military_station_small"]*12 + ["ion_cannon"]
        m.hit("launch")
        assert len(m.designs) == 23
        assert m.enabled("4k_show") and not m.enabled("4k_hide")
        assert P+"s1_show" not in m.v and P+"s2_show" not in m.v
        assert shop(m, 1) == shop(m, 2) == (False, False)
        m.hit("4k_show", "add_shipyard", "add_anchorage", "add_trading_hub",
              "add_fleet_academy", "add_crew_quarters", "new", "save_switch")
        assert m.enabled("4k_show") and P+"s2_show" not in m.v
        m.hit("cancel", "launch")
        assert m.read("s1") == ("", [1,2,3,4,5]) and m.v[P+"count"] == 1
        assert P+"s2_show" not in m.v
        m.hit("new", "4k_show", "add_crew_quarters", "save")
        assert m.scope == selection
        assert m.v[P+"s2_show"] == 1 and m.read("s2") == ("", [5])
        m.scope = "starbase"
        for m.kind in ("starbase_starport", "starbase_starhold", "starbase_starfortress", "starbase_citadel"):
            assert shop(m, 1) == shop(m, 2) == (True, False)
        m.occupied.clear()
        assert shop(m, 1) == (True, False) and shop(m, 2) == (True, True)
        m.hit("launch", "4k_hide")
        assert shop(m, 2) == (True, True)
        m.hit("close", "launch")
        assert m.enabled("4k_hide") and shop(m, 2) == (True, True)
        m.hit("4k_hide", "save", "launch")
        assert m.enabled("4k_show") and P+"s2_show" not in m.v
        assert shop(m, 1) == (True, False) and shop(m, 2) == (False, False)
        m.hit("close", "launch")
        assert not m.messages and m.registrations == m.creations == list(designs)
    print("Deneb: saved flags only, unavailable rows visible, close discards edits, quiet grants and saves OK")


def order(items, slot=1):
    m = Draft()
    m.hit("launch")
    for _ in range(1, slot):
        m.hit("save", "launch", "new")
    m.hit("4k_show", *("add_"+name for name in items), "save")
    return m


def order_test():
    first, second, *_ = designs
    for flag in ("ai", "multiplayer"):
        blocked = Draft()
        setattr(blocked, flag, True)
        blocked.run(effects[P+"4k_check_designs"])
        assert not blocked.designs and not blocked.registrations and not blocked.enabled("launch")
    for missing in ([first, second], [first], [second]):
        failed = Draft()
        failed.rejected.update(missing)
        failed.hit("launch")
        assert failed.registrations == failed.creations == list(designs)
        assert failed.designs == [v for k, v in designs.items() if k not in missing]
        for key in missing:
            label = "RBG_SSM_4K: " + key[-2:]
            assert label + " creation failed or wrong hull" in failed.messages
            assert label + " missing from owner" in failed.messages
        failed.rejected.clear()
        if first in missing:
            assert failed.resolve(P+"4k_status_value") == loc[P+"4k_missing"]
        failed.hit("add_shipyard", "new", "discard")
        assert failed.registrations == list(designs)
        failed.hit("cancel", "launch", "close", "launch")
        assert failed.registrations == failed.creations == list(designs) + missing
        assert sorted(failed.designs) == sorted(designs.values())
    print("Rejected designs, stale creation target, partial retry and independent diagnostics OK")
    m = Draft()
    for m.scope in ("country", "planet", "leader", "megastructure"):
        assert not m.enabled("launch")
    for m.scope in ("fleet", "ship"):
        m.match = False
        assert not m.enabled("launch")
        m.match = True
        assert m.enabled("launch")
    for m.scope in ("galactic_object", "starbase"):
        assert m.enabled("launch")
    for m.kind in ("orbital_ring_tier_1", "starbase_deep_space_citadel_3", "starbase_waystation_3"):
        assert not m.enabled("launch")
    m.kind = "starbase_citadel"
    m.owned = False
    assert not m.enabled("launch")
    m.owned = True
    m.hit("launch")
    assert m.designs == list(designs.values()) and m.enabled("4k_show")
    assert shop(m, 1) == shop(m, 2) == (False, False)
    m.hit("close", "launch")
    assert m.designs == list(designs.values())
    assert m.registrations == m.creations == list(designs)
    assert not m.messages
    assert m.resolve(P+"4k_status_value") == ""
    m.hit("4k_show", "add_shipyard")
    assert shop(m, 1) == shop(m, 2) == (False, False)
    m.hit("save", "launch", "new", "add_crew_quarters", "save")
    assert shop(m, 1) == (True, True) and shop(m, 2) == (False, False)
    m.hit("launch", "4k_show", "cancel", "launch")
    assert m.enabled("4k_show") and shop(m, 2) == (False, False)
    m.hit("4k_show", "previous", "stay", "previous", "save_switch", "4k_hide", "save")
    m.v = json.loads(json.dumps(m.v))
    assert P+"s1_show" not in m.v and shop(m, 1) == (False, False) and shop(m, 2) == (True, True)
    m.hit("launch", "4k_show", "save", "launch", "next", "v1_delete", "save")
    assert m.read("s2") == ("", []) and shop(m, 2) == (True, False)
    m.hit("launch", "add_crew_quarters", "save")
    assert m.read("s2") == ("", [5]) and shop(m, 1) == (True, True) and shop(m, 2) == (True, True)
    m.designs.pop(1)
    assert shop(m, 2) == (False, False)
    m.hit("launch")
    assert sorted(m.designs) == sorted(designs.values())
    m.designs.append(designs[second])
    assert shop(m, 1) == (True, True) and shop(m, 2) == (False, False)
    m.hit("close", "launch")
    assert len(m.designs) == 11 and m.v[P+"4k_matches_02"] == 2
    assert "RBG_SSM_4K: 02 duplicate designs" in m.messages
    assert m.registrations == m.creations == list(designs) + [second]
    assert m.resolve(P+"4k_status_value") == m.resolve(P+"4k_duplicates_02")
    m.designs.pop()
    assert shop(m, 2) == (True, True)
    m.messages.clear()
    m.hit("close")
    print("Selection, grants, repeated checks, duplicates, draft visibility, reload and empty record OK")


# For the synthetic model these native predicates are false unless provided by the fixture.
NATIVE = set("""is_orbital_ring is_space_citadel is_waystation_starbase has_origin has_civic is_homicidal
is_nomadic has_tradition has_ethic is_gestalt has_cosmic_storms_dlc has_shroud_dlc is_beastmasters_empire
is_wilderness_empire is_dragon_breeder_country has_ascension_perk has_valid_civic is_fallen_empire
is_dimensional_worship_empire has_active_tenet is_sovereign_guardianship_empire has_encountered_tiyanki
has_encountered_space_amoeba has_encountered_crystalline_entity has_encountered_voidworm
has_encountered_cutholoid has_crisis_level is_open_stars_sovereignty_empire any_fleet_in_system
is_scope_valid is_star_class has_megastructure any_system_planet_colony has_star_flag is_system_home_to_tiyanki
is_system_home_to_space_amoeba is_system_home_to_crystalline_entity is_system_home_to_voidworm
is_system_home_to_cutholoid has_natural_wormhole has_astral_rift any_system_planet is_multiple_star
system_has_storm_attraction_tech system_has_storm_repelling_tech
has_policy_flag has_psi_corps_tradition is_capital is_machine_empire is_hive_empire is_regular_empire
country_uses_consumer_goods has_designation has_exploited_disconnected_drones
is_immigration_bureau_valid country_uses_food is_owned_by""".split())


def closed_panel_test():
    # The engine also inspects nested effect limits independently of the outer button guard.
    def check_unbound_limits(rows, scope, expected):
        model = Draft()
        model.scope = "none"
        tested = 0
        for node in rows:
            if node[1] != "if":
                continue
            limits = one(node[3][1], "limit")[3][1]
            if not any(entry[1] in (scope, scope+"?") for entry in limits):
                continue
            assert limits[0][1:4] == ["exists", "=", scope] and limits[1][1] == scope+"?"
            assert not model.test(limits)
            tested += 1
        assert tested == expected, (scope, tested)

    check_unbound_limits(one(effects[P+"4k_capture"], "owner")[3][1], "prev", 6)
    quote = effects[P+"4k_quote"]
    if RESERVE:
        # Unwrap the conditional preservation of the two local quotes.
        quote = [part for entry in quote for part in
                 (entry[3][1][1:] if entry[1] == "if" and entry[3][1][1][1] == "owner?" else [entry])]
    check_unbound_limits(quote, "owner", len(NUMBERS))
    print("Unbound preview limits for variant names, paused status and quote OK")

    def check_unbound_effects(model):
        # Exercise two navigation handlers without the GUI potential/allow gates.
        from copy import deepcopy
        before = deepcopy(vars(model))
        for control in ("previous", "new"):
            model.run(one(buttons[P+control], "effect")[3][1])
            # Payer references point back to this model and are checked separately.
            assert model.payers.keys() == before["payers"].keys()
            assert all(value == before[k] for k, value in vars(model).items() if k != "payers"), control

    # Evaluate visibility separately from button permissions. A disabled
    # control can still receive pointer events if its potential is true.
    def visible(model):
        return {name for name in controls if model.test(one(buttons[name], "potential")[3][1])}

    m = Draft()
    launch = {P+"launch"}
    assert visible(m) == launch
    m.scope = "fleet"
    check_unbound_effects(m)
    for exit_button in ("close", "esc", "cancel", "save"):
        m.hit("launch")
        assert m.window_open and m.focus and not m.enabled("launch")
        assert not m.read()[1]
        # Simulate selecting an unrelated object while the editor is open.
        m.scope, m.has_base = "planet", False
        m.hit("add_anchorage")
        assert {P+"catalog_module_1_sprite", P+"catalog_building_1_sprite",
                P+"v1_strip", P+"plan1_counts"} <= visible(m)
        m.hit(exit_button)
        assert not m.window_open and not m.focus and P+"open" not in m.flags
        assert not any(key.startswith(P+"d_") for key in m.v)
        assert not visible(m)
        m.scope, m.has_base = "starbase", True
        assert visible(m) == launch, exit_button
    for lost in ("owner", "target"):
        m.hit("launch")
        assert P+"v1_strip" in visible(m) and m.read()[1] == [2]
        m.hit("add_anchorage", "new")
        assert not m.enabled("save") and m.enabled("save_switch")
        m.hit("stay")
        if lost == "owner":
            m.owned = False
        else:
            m.focus = False
        assert not visible(m) and not m.enabled("save")
        check_unbound_effects(m)
        m.hit("cancel")
        m.owned = True
        assert m.read("s1")[1] == [2] and m.enabled("launch")
    print("Unbound button effects, bound session, changed selection, cancel, save, reopen and target loss OK")


def removal_test():
    from copy import deepcopy
    m = Draft()
    pick = P+"d_pick"
    m.hit("launch")
    assert m.v[pick] == 0 and m.read()[1] == []
    m.hit("add_shipyard", "add_crew_quarters", "add_anchorage", "save", "launch")
    assert m.v[pick] == 0 and m.read()[1] == [1, 5, 2]
    # No nested limit may need the transient index as a comparison operand during preview.
    assert "value = rbg_ssm_d_pick" not in (MOD/"common/scripted_effects/rbg_ssm_records.txt").read_text("utf8")
    for invalid in (None, 0, -1, 4):
        bad = deepcopy(m)
        if invalid is None:
            del bad.v[pick]
            try:
                bad.num(pick)
            except KeyError:
                pass
            else:
                raise AssertionError("Missing selection silently treated as zero")
        else:
            bad.v[pick] = invalid
        before = bad.v.copy()
        for op in ("remove", "shift_rows"):
            bad.run(effects[P+op])
            assert bad.v == before and P+"dirty" not in bad.flags
    m.hit("uncheck_crew_quarters")
    assert m.read()[1] == [1, 2] and m.v[pick] == 0
    m.hit("cancel", "launch", "new", "add_anchorage", "save", "launch", "previous")
    assert m.read()[1] == [1, 5, 2]
    m.hit("v1_down")
    assert m.v[pick] == 1
    m.hit("next", "discard")
    assert m.v[pick] == 0 and m.read()[1] == [2]
    m.hit("previous")
    assert m.v[pick] == 0 and m.read()[1] == [1, 5, 2]
    m.hit("v3_delete", "v1_plus", "v1_minus")
    assert m.read()[1] == [1, 5]
    m.hit("v1_minus")
    assert m.read()[1] == [5]
    m.hit("v1_delete", "save", "launch")
    assert m.read()[1] == m.read("s1")[1] == [] and m.read("s2")[1] == [2]
    assert m.v[pick] == 0 and not any(k.endswith("_pick") and k != pick for k in m.v)
    print("Strict missing selection, invalid positions, uncheck, decrement, delete and reload OK")


def all_slots_test():
    from copy import deepcopy

    def station():
        m = Draft()
        m.kind = "starbase_citadel"
        m.slots = dict(module=300, building=300)
        m.tech.update(["tech_space_mining_1", "tech_zro_launcher", "tech_storm_manipulation"])
        m.allow.add("has_cosmic_storms_dlc")
        return m

    def check_quote(m, n, target):
        due = max(0, target-m.count("module", "shipyard"))
        summary = order_summary(m, n)
        assert shop(m, n) == (True, bool(due)), n
        assert f"$sm_shipyard$ ×{target}, build {due}" in summary and loc[P+"4k_skip_nebula"] in summary
        q = P+f"4k_q{n}_"
        cost, speed = P+f"4k_cost_{n:02}_alloys", P+f"4k_speed_{n:02}"
        if due:
            assert m.v[q+"days"] == due*180 and m.v[q+"alloys"] == due*50
            assert m.modifiers[cost] == due*50 and math.ceil(round(21600/(1+m.modifiers[speed]), 7)) == due*180
            figures = re.findall(r"§Y([0-9.]+)§!", summary)
            assert "£alloys£" in summary and list(map(float, figures)) == [due*50, due*180], summary
        else:
            assert cost not in m.modifiers and speed not in m.modifiers
            for data in (m.v, m.ship_quote):
                stored = {k:v for k,v in data.items() if k.startswith(q)}
                expected = {q+f"due{i}":0 for i in catalog_items if m.v[P+f"s{n}_qty{i}"] > 0} if STATIONS else {}
                assert stored == expected
            assert "£" not in summary and loc[P+"4k_quote_refresh"] not in summary

    # All ten saved records coexist. Use different prices to catch a cross-wired hull or tooltip.
    first = station()
    first.occupied.update(module=10, shipyard=10)
    targets = (13, 11, 12, 15, 16, 17, 18, 19, 20, 14)
    first.hit("launch")
    for n, target in enumerate(targets, 1):
        assert first.v[P+"slot"] == n and shop(first, n) == (False, False)
        first.hit("4k_show", "add_shipyard", *(["v1_plus"]*(target-1)), "add_nebula_refinery")
        if n < len(targets):
            first.hit("new", "save_switch")
        else:
            first.hit("save")
        check_quote(first, n, target)
    assert not first.focus and first.registrations == list(designs)
    second = deepcopy(first)
    second.station_name = "Deneb"
    second.occupied = Counter(module=12, shipyard=12)
    assert order_summary(second, 10) == loc[P+"4k_quote_refresh"]
    second.hit("launch", "cancel")
    for n, target in enumerate(targets, 1):
        hull = P+f"template_{n:02}"
        for base in (first, second):
            check_quote(base, n, target)
        m = deepcopy(first)
        m.designs.append(hull)
        assert shop(m, n) == (False, False)
        m.designs.pop()
        m.v.pop(P+f"s{n}_show")
        assert shop(m, n) == (False, False)
        m = deepcopy(first)
        m.stock["alloys"] = (target-10)*50-1
        assert shop(m, n) == (True, False) and order_summary(m, n) == order_summary(first, n)
        m.stock["alloys"] += 1
        assert shop(m, n) == (True, True)
        assert not m.completions
        complete(m, hull)
        complete(m, hull)
        assert m.completions == [("Khamkad", P+f"4k_completed_{n}")]
        assert m.delivered == ["shipyard"]*(target-10) and not m.reports and m.deleted == 1
        assert shop(m, n) == (True, False) and m.stock["alloys"] == (target-10)*50
    assert not first.completions and not second.completions
    complete(second, "military_station_small")
    assert not second.completions and not second.deleted
    complete(second, P+"template_01")
    assert second.completions == [("Deneb", P+"4k_completed_1")]
    print("Slots 01-10: save/switch, two stations, quotes, local skips, delivery and notification OK")

    # A second service ship must revalidate its own needs after the first ship completes.
    overlap = deepcopy(first)
    complete(overlap, P+"template_01")
    assert not shop(overlap, 10)[1] and order_summary(overlap, 10) == loc[P+"4k_quote_refresh"]
    overlap.ship_flags.clear()
    overlap.deleted = 0
    complete(overlap, P+"template_10")
    assert overlap.deleted == 1 and overlap.reports == [P+"4k_report_stale_plan"]
    assert overlap.completions == [("Khamkad", P+"4k_completed_1")]
    assert overlap.delivered == ["shipyard"]*3
    overlap.hit("launch", "cancel")
    check_quote(overlap, 1, 13)
    check_quote(overlap, 10, 14)

    # Modify slot 02 while 01 is under construction, then service two independent orders.
    pair = station()
    pair.hit("launch", "4k_show", "add_shipyard", "new", "save_switch", "4k_show", "add_crew_quarters", "save")
    assert shop(pair, 1) == (True, True)
    saved = order_summary(pair)
    pair.hit("launch", "add_anchorage", "save")
    assert order_summary(pair) == saved and shop(pair, 2) == (True, True)
    complete(pair, P+"template_01")
    assert pair.delivered == ["shipyard"] and shop(pair, 2) == (True, True)
    pair.ship_flags.clear()
    complete(pair, P+"template_02")
    assert pair.completions == [("Khamkad", P+"4k_completed_1"), ("Khamkad", P+"4k_completed_2")]
    assert pair.delivered == ["shipyard", "crew_quarters", "anchorage"] and pair.deleted == 2 and not pair.reports
    print("Independent concurrent plans, changed shortfall rejection and clearing 01 alongside 10 OK")

    # Edit the last saved slot while the others still have active quotes.
    first.hit("launch", "v1_delete", "v1_delete", "save")
    assert shop(first, 10) == (True, False)
    check_quote(first, 1, 13)
    first.bonuses.update(starbase_modules_cost_mult=-0.2, starbase_modules_sr_zro_cost_mult=-0.05)
    first.hit("launch", "add_starbase_psionic_torpedo", "add_crew_quarters", "save")
    assert shop(first, 10) == (True, True)
    assert first.modifiers[P+"4k_cost_10_sr_zro"] == 75 and first.modifiers[P+"4k_cost_10_alloys"] == 146
    assert "£sr_zro£ §Y75" in order_summary(first, 10) and "£sr_zro£" not in order_summary(first)
    first.stock["sr_zro"] = 74
    assert shop(first, 10) == (True, False) and shop(first, 1) == (True, True)
    first.bonuses["starbase_modules_cost_mult"] = -0.45
    first.hit("launch", "v1_delete", "v1_delete", "add_shipyard", *(["v1_plus"]*10), "save")
    assert "£alloys£ §Y27.5" in order_summary(first, 10)
    assert P+"4k_cost_10_sr_zro" not in first.modifiers and shop(first, 10) == (True, True)
    first.hit("launch", "add_storm_attraction_computer", "save")
    assert shop(first, 10) == (True, True) and shop(first, 1) == (True, True)
    complete(first, P+"template_10")
    assert first.delivered.count("storm_attraction_computer") == 1
    print("Slot 10: empty record, second resource, discount and approved completion OK")


def defense_catalog_test():
    a = P+"4k_df_"
    m = Draft()
    m.kind = "starbase_citadel"
    m.bonuses["starbase_defense_platform_capacity_add"] = 5
    m.bonuses["starbase_defense_platform_capacity_mult"] = 10.5
    m.bonuses["shipclass_military_station_build_speed_mult"] = 3200
    m.sizes = {f"platform{i}": "military_station_small" for i in range(1, 13)}
    m.sizes["cannon"] = "ion_cannon"
    # Opening the editor also adds the ten order designs to the country.
    catalog_designs = list(m.sizes)
    m.designs = catalog_designs.copy()
    m.units = {"unit_"+d: d for d in catalog_designs}
    m.design_names = {d: "Design "+d for d in m.designs}
    m.hit("launch", "4k_df_defense")
    assert (m.v[a+"cat_n1"], m.v[a+"cat_n8"]) == (12, 1)
    rows = [f"cat1_{i}" for i in range(1, 13)] + ["cat8_1"]
    for row, design in zip(rows, catalog_designs, strict=True):
        assert m.refs.get(a+"unit_"+row) == "unit_"+design, row
        assert m.resolve(a+row+"_text") == m.design_names[design]
    # The empire has samples for every catalog design, but Hamkad has no local defenses.
    for j, (row, goal) in enumerate((("cat1_12", 3), ("cat1_9", 4), ("cat1_10", 6),
                                     ("cat8_1", 4), ("cat1_11", 4)), 1):
        m.hit(*(["4k_df_"+row+"_add"]*goal))
        assert m.resolve(a+f"row{j}_text") == m.resolve(a+row+"_text")
        assert m.v[a+f"view_have{j}"] == 0 and m.v[a+f"view_due{j}"] == goal
    assert [m.v[a+"view_"+key] for key in ("used", "extra", "after", "limit")] == [0, 49, 49, 230]
    assert m.v[a+"view_days"] == 2940 and m.v[a+"view_mismatch"] == 0
    assert "230" in m.resolve(a+"seats") and "3201" not in m.resolve(a+"readings")
    assert m.v[a+"view_duration"] == 1 and "§G1§!" in m.resolve(a+"duration")
    m.hit("new", "discard")
    # Six targets with the same aggregate as the screenshot. The hidden row is synthetic.
    for i, count in ((1, 7), (2, 7), (3, 7), (4, 6), (5, 4)):
        m.hit(*([f"4k_df_cat1_{i}_add"]*count))
    m.hit(*(["4k_df_cat8_1_add"]*7))
    assert m.v[a+"view_after"] == 87 and m.v[a+"view_days"] == 5220
    assert math.isclose(m.v[a+"view_work"], 1.63059)
    assert "5220" in m.resolve(a+"duration") and "§G2§!" in m.resolve(a+"duration")
    m.hit("cancel")
    print("Hamkad: 13 designs, 49 and 87 slots, limit 230 and per-order work 1.63059 OK")


def defense_guard_test():
    a = P+"4k_df_"
    d = a+"d_"
    args = {"REC": "d"}
    compute = effects[a+"compute"]
    start = next(i for i, row in enumerate(compute) if row[1] == "set_variable"
                 and one(row[3][1], "which")[3] == a+"$REC$_mismatch")
    guard = compute[start:start+3]
    class StrictDraft(Draft):
        def num(self, value):
            if value.startswith(d):
                assert value in self.v, value
            return super().num(value)
    m = StrictDraft()
    for used, limit, fraction, expected in ((0, 0, 0, 0), (0, 100, 0, 0), (100, 100, 1, 0),
                                             (101, 100, 1.01, 1), (1, 2, 0.25, 1), (1, 2, 0.75, 1),
                                             (1, 2, 0.25001, 0), (1, 2, 0.74999, 0)):
        m.v = {d+"used": used, d+"limit": limit, d+"fraction": fraction}
        m.run(guard, args)
        assert m.v[d+"mismatch"] == expected
    for missing in ("used", "limit", "fraction", "difference"):
        m.v = {d+k: 0 for k in ("used", "limit", "fraction", "difference") if k != missing}
        m.run(guard[:1], args)
        if missing != "difference":
            m.run(guard[1:2], args)
        m.run(guard[2:], args)
        assert m.v[d+"mismatch"] == 1
    m.v.clear()
    for row in compute:
        if row[1] == "if" and a+"$REC$_used" in str(row):
            assert not m.test(one(row[3][1], "limit")[3][1], args)
    print("Defense preview: empty, full, excess, strict half-slot boundaries and missing readings OK")


def defense_test():
    from copy import deepcopy

    a = P+"4k_df_"
    tab = "4k_df_defense"
    first, gun = "4k_df_cat1_1_add", "4k_df_cat8_1_add"
    m = Draft()
    m.kind = "starbase_citadel"
    m.sizes = {"Ushakov": "military_station_small", "Other": "military_station_small",
               "Basov": "ion_cannon", "Foreign": "ion_cannon", "Ship": "corvette"}
    m.foreign.add("Foreign")
    m.units = {"platform-1": "Ushakov", "platform-2": "Other", "cannon-1": "Basov"}
    m.design_names = {"Ushakov": "Admiral", "Other": "Admiral", "Basov": "Basov"}
    m.designs = list(m.sizes)
    m.defenses.update(Ushakov=10, Basov=8, Other=80)
    limit = "starbase_defense_platform_capacity_add"
    m.bonuses[limit] = 150
    m.occupied["defense_grid"] = 1
    m.ship_bonuses[limit] = 23  # Same local contribution as the hull and grid.
    m.platform_use = 154/173
    m.hit("launch", "4k_show", tab)
    assert m.v[a+"cat_n1"] == 2 and m.v[a+"cat_n8"] == 1
    assert m.refs[a+"cat8_1"] == "Basov" and m.refs[a+"unit_cat8_1"] == "cannon-1"
    assert not m.enabled("add_shipyard") and not m.enabled("4k_df_cat1_3_add")
    assert m.resolve(a+"cat1_1_text") == m.resolve(a+"cat1_2_text") == "Admiral"
    assert m.resolve(a+"cat8_1_text") == "Basov"
    twins = deepcopy(m)
    twins.hit(first, "4k_df_cat1_2_add", "4k_df_cat1_2_add")
    assert twins.v[P+"d_arms"] == 2 and twins.v[P+"d_goal2"] == 2
    assert twins.v[a+"view_have1"] == 10 and twins.v[a+"view_have2"] == 80
    assert twins.resolve(a+"row1_text") == twins.resolve(a+"row2_text") == "Admiral"
    twins.hit("4k_df_row1_delete")
    assert twins.refs[a+"d_1"] == "Other" and twins.v[P+"d_ordinal1"] == 2
    twins.hit("cancel")
    assert not twins.refs
    m.hit(first, first, *(["4k_df_row1_plus"]*11), gun, *(["4k_df_row2_plus"]*9))
    assert m.v[P+"d_arms"] == 2 and m.v[P+"d_goal1"] == 13 and m.v[P+"d_goal2"] == 10
    assert [m.v[a+"view_"+key] for key in ("used", "extra", "after", "limit", "short")] == [154,19,173,173,0]
    m.hit("4k_df_equipment")
    assert not m.enabled(first) and m.v[P+"d_used"] == 0
    m.hit(tab, "save")
    assert not m.focus and set(m.refs) == {a+"s1_1", a+"s1_2", a+"unit_s1_1", a+"unit_s1_2"}
    assert shop(m, 1) == (True, False) and not m.modifiers
    summary = order_summary(m)
    assert "Admiral» ×13, build 3" in summary and "Basov» ×10, build 2" in summary, summary
    assert "154 → 173 (+19)" in summary and "Other" not in summary
    assert "1140" in summary and "≈173" in summary
    assert m.v[a+"s1_work"] == m.v[a+"s1_days"] == 1140
    assert m.v[a+"s1_mismatch"] == 0
    assert all(m.v[k] == v for k, v in m.ship_quote.items())
    limited = deepcopy(m)
    limited.bonuses[limit] -= 1
    limited.platform_use = 154/172
    assert order_summary(limited) == loc[P+"4k_quote_refresh"]
    limited.hit("launch", tab, "cancel")
    assert loc[a+"short"] in order_summary(limited)
    limited.kind = "starbase_starhold"
    assert order_summary(limited) == loc[P+"4k_quote_refresh"]
    limited.hit("launch", "cancel")
    assert loc[a+"tip_skip"] in order_summary(limited) and "Basov" not in order_summary(limited)
    other = deepcopy(m)
    other.defenses.clear()
    other.platform_use = 0
    assert order_summary(other) == loc[P+"4k_quote_refresh"]
    other.hit("launch", tab)
    assert other.resolve(a+"row1_text") == "Admiral" and other.v[a+"view_have1"] == 0
    assert other.resolve(a+"max") == " / ≈173"
    other.hit("cancel")
    assert "0 → 93 (+93)" in order_summary(other) and "154 → 173" in order_summary(m)
    other.defenses.update(Ushakov=14)
    other.hit("launch", "cancel")
    assert "Admiral" not in order_summary(other) and "(+80)" in order_summary(other)
    other.defenses.update(Basov=10)
    other.hit("launch", "cancel")
    assert order_summary(other) == loc[P+"4k_met"]
    mult = "starbase_defense_platform_capacity_mult"
    scaled = deepcopy(m)
    scaled.bonuses[limit] = 5
    scaled.ship_bonuses.clear()
    scaled.occupied["archaeo_rampart"] = 10
    scaled.bonuses[mult] = 10.5
    scaled.platform_use = 0.27898
    scaled.bonuses["shipclass_military_station_build_speed_mult"] = 3200
    scaled.hit("launch", tab)
    assert [scaled.v[a+"view_"+k] for k in ("limit", "used", "after", "due1", "due2")] == [552, 154, 173, 3, 2]
    assert [scaled.v[a+"view_"+k] for k in ("level", "module", "building", "mismatch")] == [15, 20, 8, 0]
    assert math.isclose(scaled.v[a+"view_work"], 0.35612)
    scaled.hit("cancel")
    assert "≈552" in order_summary(scaled) and "1140" in order_summary(scaled)
    scaled.ship_bonuses[limit] = 43
    assert scaled.num("value:"+a+"limit") == 552
    scaled.bonuses[mult] = 0.01
    assert scaled.num("value:"+a+"limit") == 49
    scaled.occupied["reloading_bay"] = 1
    assert scaled.num("value:"+a+"limit") == 51
    slowed = deepcopy(m)
    slowed.bonuses["shipsize_military_station_small_build_speed_mult"] = 1
    slowed.ship_bonuses["shipsize_ion_cannon_build_speed_mult"] = 3
    assert order_summary(slowed) == loc[P+"4k_quote_refresh"]
    slowed.hit("launch", tab)
    assert slowed.v[a+"view_work"] == 3*30 + 2*120
    slowed.hit("cancel")
    slowed.bonuses["shipsize_ion_cannon_build_speed_mult"] = -4
    slowed.hit("launch", tab)
    assert slowed.v[a+"view_paused"] == 1 and loc[P+"4k_paused"] in slowed.resolve(a+"duration")
    slowed.hit("cancel")
    assert loc[P+"4k_paused"] in order_summary(slowed)
    print("Deneb: separate contributions, 552 slots, fractional ceiling, adjusted and paused work OK")
    inconsistent = deepcopy(m)
    # Queued reservations contribute to the fraction but do not inflate the fleet count.
    inconsistent.platform_use = 163/173
    assert order_summary(inconsistent) == loc[P+"4k_quote_refresh"]
    inconsistent.hit("launch", tab)
    assert inconsistent.v[a+"view_limit"] == 173 and inconsistent.v[a+"view_mismatch"] == 1
    assert loc[a+"conflict"] in inconsistent.resolve(a+"readings")
    inconsistent.hit("cancel")
    assert loc[a+"conflict"] in order_summary(inconsistent)
    renamed = deepcopy(m)
    renamed.units["platform-1"] = "Other"
    assert loc[a+"unnamed"] in order_summary(renamed)
    renamed.units["replacement"] = "Ushakov"
    renamed.design_names["Ushakov"] = "Refit"
    renamed.hit("launch", tab)
    assert renamed.resolve(a+"row1_text") == "Refit"
    renamed.hit("cancel")
    assert "Refit" in order_summary(renamed)
    for remove in ("lost", "obsolete", "ambiguous"):
        bad = deepcopy(m)
        if remove == "lost":
            del bad.refs[a+"s1_1"]
        elif remove == "obsolete":
            bad.designs.remove("Ushakov")
        else:
            bad.designs.append("Ushakov")
        assert order_summary(bad) == loc[a+"reselect"]
        bad.hit("launch", tab)
        assert bad.resolve(a+"row1_text") == loc[a+"reselect"], remove
        assert not bad.enabled("4k_df_row1_plus")
        bad.hit("cancel")
        assert order_summary(bad) == loc[a+"reselect"]
    m.hit("launch", tab, "4k_df_row1_delete")
    assert m.refs[a+"d_1"] == "Basov" and m.v[P+"d_goal1"] == 10
    m.hit("4k_df_row1_minus", "cancel")
    assert order_summary(m) == summary
    for i in range(2, 11):
        m.hit("launch", "new", "4k_show", tab, gun, *(["4k_df_row1_plus"]*i), "save")
        assert shop(m, i) == (True, False)
    for i in range(2, 11):
        assert m.v[P+f"s{i}_goal1"] == i+1 and m.refs[a+f"s{i}_1"] == "Basov"
    assert order_summary(m) == summary and "Basov» ×11, build 3" in order_summary(m, 10)
    m.slots["module"] = 300
    m.hit("launch", "add_anchorage", *(["v1_plus"]*299), tab, first, "save")
    assert m.v[P+"s10_used"] == 300 and m.v[P+"s10_arms"] == 2
    mixed = order_summary(m, 10)
    assert "Basov" in mixed and "$sm_anchorage$ ×300" in mixed and "15000" in mixed, mixed
    assert loc[a+"technology"] in mixed and "55440" in mixed, mixed
    assert shop(m, 10) == (True, False) and not m.modifiers
    m.hit("launch", tab, "4k_df_row2_minus", "4k_df_row1_delete", "save")
    assert shop(m, 10) == (True, True) and a+"s10_1" not in m.refs
    assert order_summary(m) == summary
    many = Draft()
    many.sizes = {str(i): "military_station_small" for i in range(74)}
    many.designs = list(many.sizes)
    many.sizes["ion"] = "ion_cannon"
    many.designs.append("ion")
    many.hit("launch", tab)
    assert many.lookup_text(a+"caption") == a+"overflow" and many.enabled(gun)
    many.hit("4k_df_cat1_73_add")
    assert "#73" in many.resolve(a+"row1_text") and loc[a+"unnamed"] in many.resolve(a+"cat1_73_text")
    full = deepcopy(many)
    full.hit(*(f"4k_df_cat1_{j}_add" for j in range(1, 73)))
    assert not full.enabled(gun) and full.enabled(first)
    full.hit(first)
    assert full.v[P+"d_arms"] == 73 and full.v[P+"d_goal2"] == 2
    delivery = deepcopy(full)
    delivery.hit("4k_show", "save")
    delivery.at(delivery.kind, lambda: delivery.run(effects[P+"4k_deliver"], {"SLOT": "1"}))
    assert delivery.messages == [f"RBG_SSM_4K: order=1 row {j} expected={q} actual={q}"
                                 for j in range(1, 74) for q in [2 if j == 2 else 1]]
    assert not any(k.startswith(P+"4k_log_") or k == P+"4k_job_actual" for k in delivery.v)
    full.hit("cancel")
    assert not full.refs
    many.v[P+"d_goal1"] = 300
    many.hit("4k_df_row1_plus", "4k_show", "save")
    assert many.v[P+"s1_used"] == 0 and "×301, build 301" in order_summary(many)
    assert loc[a+"unnamed"] in order_summary(many) and "#73" in order_summary(many)
    print("Two defense catalogs, 73 targets, exact ship names, missing samples and ten slots OK")
    print("Local counts, 154 + 19, 0 + 93, capacity warnings, stale references and missing prices OK")


def reserve_test():
    from copy import deepcopy
    from reserve import LIMIT, RESOURCE
    from equipment import children
    allowed = {d.name for d in catalog_items.values() if children(d.node, "on_finished")}
    assert len(allowed - {"shipyard"}) == 13
    plan = (MOD/"common/scripted_effects/rbg_ssm_4k_plan.txt").read_text("utf8")
    assert all("TYPE = "+name+" }" in plan for name in allowed)
    assert "on_finished" not in plan

    class Eligible(Draft):
        # Isolate the completion restriction. Native prerequisites and local
        # conditions are tested separately and are not jointly satisfiable.
        def condition(self, key, data, params):
            if key == P+"4k_local_"+str(self.code):
                return True
            if key == P+"4k_allowed_"+str(self.code):
                rec = expand(one(data[1], "REC")[3], params)
                return self.v.get(P+rec+"_qty"+str(self.code), 0) > 0
            return super().condition(key, data, params)

    for n in range(1, 11):
        for code, item in catalog_items.items():
            if item.name not in allowed or item.name == "shipyard":
                continue
            station = Eligible()
            station.code = code
            station.kind = "starbase_citadel"
            station.v[P+"selected"] = n
            station.v[P+"count"] = n-1
            station.hit("launch", "4k_show")
            station.v[P+"d_n"] = station.v[P+f"d_qty{code}"] = 1
            station.v[P+"d_r1"] = code
            station.run(effects[P+"refresh"])
            station.hit("save")
            assert shop(station, n) == (True, True), (n, item.name)
            if RESERVE and n <= 2:
                station.stock[RESOURCE+str(n)] -= 1
            complete(station, P+f"template_{n:02}")
            complete(station, P+f"template_{n:02}")
            assert station.delivered == [item.name] and station.deleted == 1, (n, item.name)
            if RESERVE and n <= 2:
                assert station.stock[RESOURCE+str(n)] == LIMIT

    for n in range(1, 11):
        m = Draft()
        m.kind = "starbase_citadel"
        q = P+f"4k_q{n}_"
        for r in RATES:
            m.v[q+r] = 18.75
            m.stock[r] = 14
        # Check the real tooltip links for both branches of each order.
        for branch in triggers[P+f"4k_purchase_{n:02}"]:
            gates = [row for row in branch[3][1] if row[1] == "custom_tooltip"][-len(RATES):]
            assert len(gates) == len(RATES)
            for row, r in zip(gates, RATES):
                m.stock[r] = 14
                assert not m.test([row])
                key = fields(row)["fail_text"]
                assert m.resolve(key) == f"£{r}£ §R4.75§!", (key, m.resolve(key))
                m.stock[r] = 18.75
                assert m.test([row])
                m.stock[r] = 19
                assert m.test([row])
        m.stock["alloys"] = 0
        for amount, text in ((0, "0"), (0.00001, "0.00001"), (100003.00005, "100003.00005")):
            m.v[q+"alloys"] = amount
            assert m.resolve(P+f"4k_tip_{n:02}_shortage_alloys") == f"£alloys£ §R{text}§!"
    print("13 completion gates removed. Ten resources, ten slots, both branches, fractions and equality OK")
    if not RESERVE:
        assert not scripts("strategic_resources")
        return
    one_stock, two_stock = RESOURCE+"1", RESOURCE+"2"
    assert set(scripts("strategic_resources")) == {one_stock, two_stock}
    a = Draft()
    a.kind = "starbase_citadel"
    a.hit("launch", "4k_show", "add_shipyard", "new", "save_switch",
          "4k_show", "add_anchorage", "new", "save_switch", "4k_show", "add_crew_quarters", "save")
    a.hit("launch", "previous", "previous", "add_anchorage")
    assert a.enabled("save") and a.stock[one_stock] == LIMIT
    b, c, other = (deepcopy(a) for _ in range(3))
    b.stock = c.stock = a.stock
    # Model the native charge and native manual refund, never run them in SSM.
    a.stock[one_stock] -= 1
    a.platform_use = 1/15
    assert not a.enabled("save") and not a.enabled("4k_hide")
    a.run(effects[P+"commit"])
    assert a.read("s1")[1] == [1] and other.enabled("save")
    a.hit("next")
    assert not a.enabled("save_switch")
    a.hit("discard")
    assert a.enabled("save")
    a.hit("previous")
    assert not a.enabled("v1_plus") and not a.enabled("add_shipyard")
    a.hit("4k_df_defense", "4k_df_equipment")
    q = P+"4k_q1_alloys"
    paid = a.v[q]
    a.bonuses["starbase_modules_cost_mult"] = -0.5
    a.hit("4k_df_recalculate", "cancel", "launch", "cancel")
    assert a.v[q] == paid and a.stock[one_stock] == LIMIT-1
    b.hit("cancel", "launch", "cancel")
    assert shop(b, 1) == (True, True)
    b.stock[one_stock] -= 1
    c.stock[two_stock] -= 1
    c.hit("cancel", "launch")
    assert [balance for _, balance in c.audit[-2:]] == [LIMIT-2, LIMIT-1]
    assert c.enabled("save")
    c.hit("previous")
    assert not c.enabled("save")
    c.hit("cancel")
    a.stock[one_stock] += 1
    assert not a.completions
    a.hit("launch", "previous", "previous")
    assert not a.enabled("save")
    complete(b, P+"template_01")
    complete(b, P+"template_01")
    assert "slot=1 " in b.audit[-1][0] and b.audit[-1][1] == LIMIT
    assert not any(k.startswith(P+"4k_log_") or k == P+"4k_balance" for k in b.v)
    assert b.delivered == ["shipyard"] and b.deleted == 1
    assert b.completions == [(b.station_name, P+"4k_completed_1")]
    assert a.enabled("save") and a.stock[one_stock] == LIMIT and a.stock[two_stock] == LIMIT-1
    c.owned = False
    complete(c, P+"template_02")
    assert not c.completions
    assert a.stock[two_stock] == LIMIT and not c.writes and c.deleted == 1
    # The winning country cannot receive another country's refund.
    lost = deepcopy(b)
    lost.payers["event_target:"+P+"4k_payer_1@this"] = other
    lost.ship_flags.clear()
    lost.deleted = 0
    lost.owned = False
    other.stock[one_stock] -= 1
    lost.stock[one_stock] -= 2
    complete(lost, P+"template_01")
    assert other.stock[one_stock] == LIMIT and lost.stock[one_stock] == LIMIT-2
    print("Simulated native charges and cancellation, stale draft, two slots, three bases, loss and refund OK")


def combined_order_test():
    # TEST-1.sav, 2210.06.17. Same 37 groups, 6 design references and 4 local exclusions.
    from check_price import FIXTURE
    from copy import deepcopy
    m = Draft()
    m.tech = set(FIXTURE["tech"]) | {"tech_"+s for s in """
        titans archaeo_titan_beam solar_panel_network hydroponics space_mining_1 gravity_wells
        alien_cloning space_trading pyroclastic_resonation interstellar_fleet_traditions
        hyper_drive_2 xeno_linguistics detection_array living_state interstellar_economics
        synchronized_defences command_matrix archaeo_rampart archaeo_overcharger juggernaut
        dark_matter_detection colossus secrets_cybrex secrets_irassian secrets_yuht secrets_zroni
        cosmogenesis_FE_titan""".split()}
    m.kind = "starbase_citadel"
    m.bonuses.update(starbase_defense_platform_capacity_add=5, starbase_defense_platform_capacity_mult=10.5,
                     shipclass_military_station_build_speed_mult=3200, shipsize_military_station_small_build_speed_mult=1.3,
                     ship_military_station_small_cost_mult=-0.1, starbase_modules_cost_mult=-0.45,
                     starbase_buildings_cost_mult=-0.25, starbase_module_build_speed_mult=3200,
                     starbase_building_build_speed_mult=3200)
    m.slots = dict(module=150, building=20)
    m.sizes = {f"p{i}":"military_station_small" for i in range(1, 13)}
    m.sizes["ion"] = "ion_cannon"
    m.designs = list(m.sizes)
    m.units = {"unit_"+d:d for d in m.sizes}
    m.design_names = {d:"Design "+d for d in m.designs}
    m.allow.update(["country_uses_food","has_cosmic_storms_dlc","has_shroud_dlc","has_encountered_tiyanki","has_encountered_space_amoeba"])
    outside = Draft()
    outside.occupied["recruitment_office"] = 1
    m.other_bases = [outside]
    m.hit("launch", "4k_show")
    # Cannon alone with exactly eight free points, then one point short.
    cannon = deepcopy(m)
    cannon.bonuses["starbase_defense_platform_capacity_mult"] = 0
    cannon.bonuses["starbase_defense_platform_capacity_add"] = -7
    cannon.hit("4k_df_defense", "4k_df_cat8_1_add", "save")
    assert shop(cannon, 1)[1] and cannon.modifiers[P+"4k_cost_01_alloys"] == 5250
    short = deepcopy(cannon)
    short.bonuses["starbase_defense_platform_capacity_add"] -= 1
    short.hit("launch", "cancel")
    assert not shop(short, 1)[1]
    complete(cannon, P+"template_01")
    assert cannon.completions == [("Khamkad", P+"4k_completed_1")]
    assert cannon.defenses == {"ion":1} and not cannon.writes and not cannon.reports
    order = [1,2,50,3,25,69,8,56,53,58,57,54,63,55,52,5,4,40,15,6,47,41,43,14,44,45,37,21,23,68,66,24,7,17,27,75,16]
    m.v[P+"d_n"] = len(order)
    for n, i in enumerate(order, 1):
        m.v[P+f"d_r{n}"] = i
        m.v[P+f"d_qty{i}"] = 10 if n <= 15 else 1
    m.run(effects[P+"refresh"])
    # Populate the gear preview normally refreshed by equipment buttons.
    m.run(effects[P+"4k_capture"])
    m.hit("4k_df_defense")
    for design, num in zip(("1_1","1_2","1_3","1_4","8_1","1_7"), (4,5,4,4,4,6)):
        m.hit(*(["4k_df_cat"+design+"_add"]*num))
    a = P+"4k_df_"
    view = a+"view_"
    price = dict(alloys=78602.5, exotic_gases=454, volatile_motes=207, rare_crystals=347,
                 minor_artifacts=13987.75, sr_dark_matter=18.75, sr_zro=53.4, sr_living_metal=53.4)
    base = dict(alloys=90850, exotic_gases=500, volatile_motes=230, rare_crystals=370,
                minor_artifacts=16385, sr_dark_matter=25, sr_zro=58, sr_living_metal=58)
    for key, value in dict(n1=23, n8=4, after=55, limit=230, days=3300, base_days=36060, duration=12).items():
        assert m.v[view+key] == value, key
    for r in RATES:
        assert math.isclose(m.v[view+"base_"+r], base.get(r, 0)), r
        assert math.isclose(m.v[view+"net_"+r], price.get(r, 0)), r
    assert m.v[view+"tab_duration"] == 2
    assert m.v[view+"tab_base_alloys"] == 73900 and m.v[view+"tab_net_alloys"] == 68610
    assert "68610" in m.resolve(a+"cost_net_text") and "78602.5" in m.resolve(a+"price_detail")
    m.hit("4k_df_equipment")
    assert m.v[P+"d_calendar"] == 11 and "9992.5" in m.resolve(P+"4k_final_totals"), (
        m.v[P+"d_calendar"], m.resolve(P+"4k_final_totals"))
    assert m.v[view+"duration"] == 12 and "36060" in m.resolve(a+"price_detail")
    gear = deepcopy(m)
    gear.v[P+"d_arms"] = 0
    gear.hit("4k_hide", "4k_show", "save")
    assert gear.v[P+"4k_q1_days"] == 11 and gear.v[P+"4k_q1_alloys"] == 9992.5
    assert shop(gear, 1) == (True, True)
    assert math.ceil(21600/3201/(3201+gear.modifiers[P+"4k_speed_01"])) == 11
    if SOVIET:
        soviet = deepcopy(m)
        soviet.tech.add("rb_st_soviet_technology")
        soviet.hit("4k_df_recalculate")
        for key, value in dict(tab_base_alloys=106100, tab_net_alloys=98050, net_alloys=108042.5,
                               net_minor_artifacts=15215.75, duration=12, tab_duration=2).items():
            assert math.isclose(soviet.v[view+key], value), (key, soviet.v[view+key])
        soviet.hit("save")
        assert soviet.v[P+"4k_q1_alloys"] == 108042.5 and soviet.v[P+"4k_q1_days"] == 12
        if RESERVE:
            soviet.stock[P+"4k_reserve_1"] -= 1
            soviet.platform_use = 1/230
            soviet.hit("launch", "4k_df_defense", "4k_df_recalculate", "cancel")
            assert soviet.v[P+"4k_q1_alloys"] == 108042.5
            soviet.platform_use = 0
        complete(soviet, P+"template_01")
        assert len(soviet.writes) == 168 and soviet.defenses == dict(p1=4,p2=5,p3=4,p4=4,p7=6,ion=4)
    m.stock["sr_dark_matter"] = 14
    m.hit("save")
    assert shop(m, 1) == (True, False) and not m.writes and not m.defenses
    m.stock["sr_dark_matter"] += 5
    assert shop(m, 1) == (True, True)
    for r, value in price.items():
        assert math.isclose(m.modifiers[P+"4k_cost_01_"+r], value)
        stock = m.stock[r]
        m.stock[r] = value - 0.01
        assert not shop(m, 1)[1], r
        m.stock[r] = stock
    assert math.ceil(21600/3201/(3201+m.modifiers[P+"4k_speed_01"])) == 12
    tip = order_summary(m)
    assert all(s in tip for s in ("36060", "78602.5", "13987.75", "Design ion", "21000", "47610", "9992.5"))
    hull = P+"template_01"
    for case in ("foreign", "revision", "lost", "capacity", "reservation", "quota", "occupied"):
        bad = deepcopy(m)
        if case == "foreign":
            bad.owned = False
        elif case == "revision":
            bad.v[P+"s1_revision"] += 1
        elif case == "lost":
            bad.designs.remove("ion")
        elif case == "capacity":
            bad.bonuses["starbase_defense_platform_capacity_mult"] = 0
        elif case == "reservation":
            bad.platform_use = 8/230
        elif case == "quota":
            bad.slots["module"] = 149
        elif case == "occupied":
            bad.defenses["p1"] = 1
        if case != "foreign":
            assert not shop(bad, 1)[1], case
        if case != "reservation":
            complete(bad, hull)
            assert not bad.completions, case
            assert not bad.writes and "ion" not in bad.defenses and bad.deleted == 1, case
    missing = deepcopy(m)
    missing.has_base = False
    complete(missing, hull)
    assert missing.deleted == 1 and not missing.completions and not missing.writes
    short_gear = deepcopy(m)
    short_gear.rejected.add("shipyard")
    complete(short_gear, hull)
    assert short_gear.reports == [P+"4k_report_shipyard"] and not short_gear.completions
    assert short_gear.deleted == 1 and sum(short_gear.defenses.values()) == 27
    failure = deepcopy(m)
    failure.rejected.add("p2")
    complete(failure, hull)
    assert failure.reports == [P+"4k_report_df_failed"] and failure.defenses == {"p1":4}
    assert not failure.completions and len(failure.writes) == 168
    for rejected in (short_gear, failure):
        assert not any(k.startswith(P+"4k_job_") for k in rejected.v)
    assert failure.messages[-1] == "RBG_SSM_4K: order=1 row 2 expected=5 actual=0"
    complete(m, hull)
    complete(m, hull)
    assert not m.reports and m.deleted == 1 and len(m.writes) == 168
    assert m.completions == [("Khamkad", P+"4k_completed_1")]
    assert m.defenses == dict(p1=4,p2=5,p3=4,p4=4,p7=6,ion=4)
    assert not shop(m, 1)[1]
    m.platform_use = 55/m.num("value:"+a+"limit")
    m.hit("launch", "4k_df_defense")
    assert m.v[view+"duration"] == 0 and not shop(m, 1)[1]
    m.hit("4k_df_row1_plus", "save")
    assert shop(m, 1)[1] and m.modifiers[P+"4k_cost_01_alloys"] == 2070
    m.ship_flags.clear()
    complete(m, hull)
    assert m.defenses["p1"] == 5 and len(m.writes) == 168 and m.deleted == 2
    assert m.completions == [("Khamkad", P+"4k_completed_1")]*2
    assert m.messages[-1] == "RBG_SSM_4K: order=1 row 1 expected=5 actual=5"
    print("Khamkad: 14/19 dark matter, 168 equipment, 23 platforms, 4 cannons, 12 days and single refill OK")


def equipment_rules_test():
    from copy import deepcopy

    # Include inaccessible combinations to check both directions and compacted row IDs.
    base = Draft()
    base.kind = "starbase_citadel"
    base.slots = {"module": 300, "building": 300}
    base.tech.update(("tech_alien_cloning", "tech_interstellar_fleet_traditions", "tech_titans",
                      "tech_detection_array", "tech_dark_matter_detection", "tech_growth_chamber_1",
                      "tech_secrets_irassian", "tech_sensors_2", "tech_space_trading", "tech_storm_manipulation"))
    base.allow.update(("is_scope_valid", "has_civic", "is_fallen_empire", "is_dragon_breeder_country",
                       "has_cosmic_storms_dlc"))
    base.hit("launch", "4k_show")
    codes = {d.name: d.code for d in catalog_items.values()}

    def blocked(m, button):
        # Invoke the effect directly as well, bypassing the native GUI's allow check.
        assert m.button_name(button) and not m.enabled(button), button
        before = (m.v.copy(), m.flags.copy())
        m.run(one(buttons[P+m.button_name(button)], "effect")[3][1])
        assert (m.v, m.flags) == before, button

    pairs = [("shipyard", "beastport"), ("storm_attraction_computer", "storm_repelling_computer"),
             ("dark_matter_listening_post", "detection_array"), ("dark_matter_listening_post", "listening_post"),
             ("dark_matter_listening_post", "dark_matter_detector")]
    for a, b in pairs:
        for first, second in ((a, b), (b, a)):
            m = deepcopy(base)
            if first == "dark_matter_detector":
                m.hit("add_detection_array")
            m.hit("add_"+first)
            blocked(m, "add_"+second)
            # Isolate each pair from the detector's separate module prerequisite.
            key = P+f"4k_rule_{codes[second]}_pair_{codes[first]}"
            item, = [t for t in triggers[P+f"4k_gear_{codes[second]}"] if fields(t)["fail_text"] == key]
            assert not m.test([item]) and all(f"$sm_{s}$" in loc[key] for s in (first, second))
            m.hit("v1_delete")
            if first == "dark_matter_detector":
                m.hit("uncheck_dark_matter_detector")
            if second == "dark_matter_detector":
                m.hit("add_detection_array")
            assert m.enabled("add_"+second) and m.test([item])

    ordered = [("shipyard", "fleet_academy"), ("shipyard", "capital_yards"),
               ("shipyard", "growth_chamber"), ("shipyard", "irassian_naval_yards"),
               ("shipyard", "dragon_hatchery"), ("beastport", "dragon_hatchery"),
               ("anchorage", "naval_logistics_office"), ("trading_hub", "offworld_trading_company"),
               ("astromining_bay", "astromining_hub"), ("detection_array", "dark_matter_detector")]
    for module, building in ordered:
        m = deepcopy(base)
        key = P+f"4k_rule_{codes[building]}_needs"
        assert all(f"$sm_{s}$" in loc[key] for s in (module, building))
        blocked(m, "add_"+building)
        m.queued[module] = 1
        assert not m.enabled("add_"+building)
        m.queued.clear()
        m.hit("add_"+module, "add_"+building, "v1_down")
        assert not m.enabled("save") and m.v[P+"d_state1"] == 3
        m.hit("v2_up", "v1_plus", "v1_minus")
        assert m.enabled("save") and m.v[P+"d_state2"] == 0
        if building == "dragon_hatchery":
            paid = deepcopy(m)
            assert paid.v[P+"d_add_module"] == paid.v[P+"d_add_building"] == 1
            assert paid.v[P+"d_base_days"] == sum(catalog_items[codes[x]].days for x in (module, building))
            paid.hit("save")
            assert shop(paid, 1) == (True, True)
            complete(paid, P+"template_01")
            assert paid.delivered == [module, building] and not paid.reports
        m.hit("v1_minus")
        assert not m.enabled("save")
        m.hit("uncheck_"+building)
        assert m.enabled("save")
        m.grid["module"][1] = module
        m.hit("add_"+building)
        assert m.enabled("save") and not m.v[P+"d_state1"]
    print("Five equipment pairs, nine prerequisites, both hatchery orders and installed modules OK")

    m = deepcopy(base)
    m.hit("add_shipyard", "add_fleet_academy", "add_capital_yards")
    assert m.enabled("save")
    m.grid["module"][1] = "shipyard"
    assert m.enabled("save")
    m.hit("v1_delete")
    assert m.enabled("save")
    m.hit("add_listening_post", "add_detection_array", "add_dark_matter_detector")
    assert m.enabled("save")
    m.grid["building"][1] = "dark_matter_listening_post"
    assert not m.enabled("save")
    blocked(m, "v4_plus")
    for name, other in (("shipyard", "beastport"), ("beastport", "shipyard")):
        m = deepcopy(base)
        m.hit("add_"+name)
        remote = Draft()
        m.system_bases.append(remote)
        remote.queued[other] = 1
        blocked(m, "v1_plus")
        blocked(m, "add_"+name)
        assert not m.enabled("save")
        remote.queued.clear()
        remote.grid["module"][1] = other
        assert not m.enabled("save")
        remote.grid["module"].clear()
        assert m.enabled("save") and m.enabled("v1_plus")
    for this, other in (("attraction", "repelling"), ("repelling", "attraction")):
        m = deepcopy(base)
        m.allow.add(f"system_has_storm_{other}_tech")
        blocked(m, "add_storm_"+this+"_computer")
        assert m.enabled("add_storm_"+other+"_computer")

    # Save at a station with a hub, then open the same record at one without it.
    m = deepcopy(base)
    m.grid["module"][1] = "trading_hub"
    m.hit("add_offworld_trading_company", "save")
    m.grid["module"].clear()
    m.hit("launch")
    assert not m.enabled("save") and not shop(m, 1)[1]
    original = m.read("s1")
    m.hit("add_trading_hub")
    assert not m.enabled("save")
    before = m.v.copy()
    m.run(one(options["SAVE"][3][1], "hidden_effect")[3][1])
    assert m.v == before
    m.hit("new")
    blocked(m, "save_switch")
    m.hit("stay", "v2_up", "new", "save_switch")
    assert m.read("s1")[1] == [codes["trading_hub"], *original[1]]
    m.hit("add_beastport", "save", "launch", "previous", "v1_delete", "next")
    blocked(m, "save_switch")
    m.hit("discard")
    assert m.read()[1] == [codes["beastport"]]
    m.hit("previous", "v1_down", "cancel", "launch")
    assert m.read("s1")[1] == [codes["trading_hub"], *original[1]]
    print("External equipment conflicts, corrective edits, both save guards, discard and cancellation OK")


def equipment_test():
    from copy import deepcopy

    # Exercise both conditional art variants, filtered catalog rows and arbitrary group order.
    sample = Draft()
    indices = Counter()
    for d in catalog_items.values():
        indices[d.kind] += 1
        for j in range(len(d.variants)):
            sample.v[P+f"d_known{d.code}"] = int(j == 0)
            token = f"£rbg_ssm_4k_icon_{d.code}_{j}£"
            for row in {1, indices[d.kind]}:
                sample.v[P+f"d_{d.kind}_id{row}"] = d.code
                button = controls[P+f"catalog_{d.kind}_{row}_sprite"]
                assert sample.resolve(button["buttontext"]) == token
            for row in {1, len(catalog_items)+1-d.code}:
                sample.v[P+f"d_r{row}"] = d.code
                button = controls[P+f"v{row}_sprite"]
                assert sample.resolve(button["buttontext"]) == token
    print("Filtered catalog and reordered composition icon bindings for 82 variants OK")

    def new():
        m = Draft()
        m.kind = "starbase_citadel"
        m.slots = dict(module=300, building=300)
        m.tech.update(["tech_space_mining_1", "tech_zro_launcher", "tech_interstellar_fleet_traditions", "tech_hydroponics"])
        m.hit("launch", "4k_show")
        return m
    def expected(m, alloys, days, **extra):
        for r in RESOURCES:
            amount = alloys if r == "alloys" else extra.get(r, 0)
            assert math.isclose(m.v[P+"d_final_"+r], amount), (r, m.v[P+"d_final_"+r], amount)
        assert math.isclose(m.v[P+"d_final_days"], days)
    def paid(m, alloys, days, **extra):
        assert shop(m, 1) == (True, True)
        for r in RESOURCES:
            key = P+"4k_cost_01_"+r
            amount = alloys if r == "alloys" else extra.get(r, 0)
            assert (key in m.modifiers) == bool(amount)
            assert math.isclose(m.modifiers.get(key, 0), amount)
        rate = 1+m.bonuses["shipclass_military_station_build_speed_mult"]
        daily = rate+m.modifiers.get(P+"4k_speed_01", 0)
        assert math.ceil(round(21600/rate/daily, 7)) == days, m.modifiers

    # Stress the row walker independently of mutually exclusive native unlocks.
    full = new()
    reverse = list(reversed(sorted(catalog_items)))
    full.v[P+"d_n"] = len(reverse)
    for row, code in enumerate(reverse, 1):
        full.v[P+f"d_r{row}"] = code
        full.v[P+f"d_qty{code}"] = 1
    full.v[P+"d_qty1"] += 300-len(reverse)
    full.run(effects[P+"refresh"])
    assert full.read()[1] == reverse+[1]*(300-len(reverse))
    assert full.v[P+"d_cursor"] == len(reverse)
    long_order = deepcopy(full)
    # Test saved row selection without purchasing mutually exclusive equipment.
    for n in range(1, len(NUMBERS)+1):
        long_order.v[P+"slot"] = n
        long_order.run(effects[P+"store"])
        tip = P+f"4k_tip_{n:02}_"
        rows = re.findall(r"\[This\.("+tip+r"row\d+)\]", loc[tip+"rows"])
        assert [long_order.lookup_text(row) for row in rows] == [tip+f"group{i}" for i in reverse]
        assert long_order.v[P+f"s{n}_qty1"] == 224
    print("All 77 groups in reverse order, 300 positions and final row OK")

    # Check the scripted visibility of both layers and the preview as rows disappear.
    def visible(model, control):
        return model.test(one(buttons[P+control], "potential")[3][1])

    shrinking = deepcopy(full)
    for count in (77, 6, 5, 4, 3, 1, 0):
        shrinking.v[P+"d_n"] = count
        assert visible(shrinking, "empty") == (count == 0)
        for j in range(1, 78):
            for control in (f"v{j}_strip", f"v{j}_name", f"v{j}_delete", f"plan{j}_title"):
                assert visible(shrinking, control) == (j <= count), (count, control)
    for kind, maximum in (("module", 22), ("building", 55)):
        for count in (maximum, 4, 3, 1, 0):
            shrinking.v[f"{P}d_{kind}_count"] = count
            for j in range(1, maximum+1):
                assert visible(shrinking, f"catalog_{kind}_{j}_title") == (j <= count)
    print("Scripted visibility: filtered catalogues, composition labels, actions and preview down to zero OK")

    hull = P+"template_01"
    m = new()
    m.tech.clear()
    m.hit("cancel", "launch", "4k_show")
    assert not m.enabled("add_nebula_refinery")
    m.tech.add("tech_space_mining_1")
    m.hit("cancel", "launch", "4k_show", "add_shipyard", *(["v1_plus"]*9), "add_crew_quarters", "add_nebula_refinery")
    assert m.v[P+"d_state3"] == 2 and m.v[P+"d_add_building"] == 1
    expected(m, 550, 1980)
    m.hit("save")
    paid(m, 550, 1980)
    outside = deepcopy(m)
    assert loc[P+"4k_skip_nebula"] in order_summary(outside)
    m.nebula = True
    assert shop(m, 1) == (True, False)
    assert order_summary(m) == loc[P+"4k_quote_refresh"]
    m.hit("launch")
    expected(m, 650, 2340)
    assert m.v[P+"d_add_building"] == 2
    m.hit("cancel")
    paid(m, 650, 2340)
    for base in (outside, m):
        complete(base, hull)
        assert base.delivered == ["shipyard"]*10+["crew_quarters"]+["nebula_refinery"]*base.nebula
        assert base.deleted == 1 and not base.messages and not base.reports
        complete(base, hull)
        assert base.deleted == 1 and shop(base, 1) == (True, False)
    assert m.read("s1") == outside.read("s1")
    m = new()
    m.hit("add_nebula_refinery", "save")
    assert shop(m, 1) == (True, False)
    print("Technology filter, skipped local group, eligible group, zero work and completion guards OK")

    m = new()
    m.tech.add("tech_storm_manipulation")
    m.allow.add("has_cosmic_storms_dlc")
    m.hit("cancel", "launch", "4k_show", "add_storm_attraction_computer")
    assert m.v[P+"d_final_rare_crystals"] == 25 and m.v[P+"d_state1"] == 0
    m.allow.add("has_origin")
    m.hit("4k_hide", "4k_show")
    assert m.v[P+"d_final_rare_crystals"] == 0 and m.v[P+"d_final_alloys"] == 100
    m.hit("save")
    assert shop(m, 1) == (True, True)
    complete(m, hull)
    assert m.delivered == ["storm_attraction_computer"]
    print("Conditional crystal cost and native completion OK")

    office, = [d for d in catalog_items.values() if d.empire_unique]
    assert office.name == "recruitment_office"
    crew, = [d for d in catalog_items.values() if d.name == "crew_quarters"]
    mixed = new()
    mixed.tech.add("tech_xeno_linguistics")
    remote = Draft()
    remote.owned = False
    remote.grid["building"][1] = office.name
    mixed.other_bases.append(remote)
    mixed.hit("cancel", "launch", "4k_show", "add_recruitment_office", "add_crew_quarters")
    assert mixed.v[P+"d_add_building"] == 2
    expected(mixed, 100, 900)

    def installed(base, names):
        complete(base, hull)
        assert base.delivered == names and base.deleted == 1, (base.delivered, base.messages)
        assert not base.messages and not base.reports
        assert not any(k.startswith(P+"4k_job_") for k in base.v)

    both = deepcopy(mixed)
    both.hit("save")
    paid(both, 100, 900)
    installed(deepcopy(both), [office.name, crew.name])
    both.other_bases[0].owned = True
    assert shop(both, 1) == (True, False)
    changed = deepcopy(mixed)
    changed.hit("add_anchorage", "save")
    paid(changed, 150, 1080)
    changed.other_bases[0].owned = True
    changed.grid["building"][1] = crew.name
    complete(changed, hull)
    assert any("stale_plan" in msg for msg in changed.messages) and not changed.delivered
    assert not any(k.startswith(P+"4k_job_") for k in changed.v)
    installed(both, [crew.name])

    for case in ("remote", "queued", "here"):
        m = deepcopy(mixed)
        other = m.other_bases[0]
        m.slots["building"] = 1
        if case == "here":
            m.grid["building"][1] = office.name
            m.slots["building"] = 2
        else:
            other.owned = True
            if case == "queued":
                other.grid["building"].clear()
                other.queued[office.name] = 1
        m.hit("4k_hide", "4k_show")
        assert m.v[P+"d_add_building"] == 1 and m.v[P+"d_due1"] == 0
        assert m.v[P+"d_state1"] == (1 if case == "here" else 2)
        reason = "4k_present" if case == "here" else "4k_skip_empire"
        assert m.resolve(P+"plan1_text") == loc[P+reason]
        if case != "here":
            assert m.resolve(P+"plan1_hint") == loc[P+"4k_empire_cap"]
        expected(m, 50, 180)
        if case == "remote":
            only = deepcopy(m)
            only.hit("uncheck_crew_quarters")
            expected(only, 0, 0)
            only.hit("save")
            assert shop(only, 1) == (True, False)
        m.hit("save")
        assert m.read("s1")[1] == [office.code, crew.code]
        paid(m, 50, 180)
        assert (loc[P+"4k_skip_empire"] in order_summary(m)) == (case != "here")
        installed(deepcopy(m), [crew.name])
        if case == "here":
            installed(m, [crew.name])
            assert m.grid["building"] == {1: office.name, 2: crew.name}
        else:
            other.owned = False
            assert shop(m, 1) == (True, False)
            installed(m, [crew.name])
            m.slots["building"] = 2
            m.hit("launch")
            expected(m, 50, 720)
            assert m.v[P+"d_due1"] == 1 and m.v[P+"d_due2"] == 0
            m.hit("cancel")
    print("Empire limit: foreign, occupied, queued, installed here, zero work and changes after quote OK")

    m = new()
    assert not m.enabled("add_fleet_academy")
    m.hit("add_shipyard", "add_fleet_academy", "v2_up")
    expected(m, 50, 180)
    assert not m.enabled("save")
    m.hit("v2_up", *(["v1_plus"]*9), "add_crew_quarters")
    expected(m, 650, 2340)
    m.bonuses.update(starbase_modules_cost_mult=-0.45, starbase_buildings_cost_mult=-0.25,
                     starbase_module_build_speed_mult=1, starbase_building_build_speed_mult=0.5)
    m.ship_bonuses["starbase_modules_cost_mult"] = -0.15
    m.hit("4k_hide", "4k_show")
    assert m.v[P+"d_read_module_cost_owner"] == -0.45
    assert m.v[P+"d_read_module_cost_ship"] == -0.15
    expected(m, 387.5, 1260)
    m.hit("save")
    assert not m.focus
    paid(m, 387.5, 1260)
    for what in ("busy", "short", "beastport", "tech", "modifier", "speed", "duplicate", "owner"):
        blocked = deepcopy(m)
        if what == "busy":
            blocked.queued["building"] = 1
        elif what == "short":
            blocked.slots["module"] = 9
        elif what == "beastport":
            blocked.queued["beastport"] = 1
        elif what == "tech":
            blocked.tech.clear()
        elif what == "modifier":
            blocked.modifiers.pop(P+"4k_cost_01_alloys")
        elif what == "speed":
            blocked.bonuses["starbase_module_build_speed_mult"] = -1
        elif what == "duplicate":
            blocked.designs.append(hull)
        else:
            blocked.owned = False
            complete(blocked, hull)
            assert not blocked.delivered and blocked.deleted == 1
            continue
        assert not shop(blocked, 1)[1], what
    m.bonuses["starbase_module_build_time_mult"] = 0.1
    m.bonuses["shipclass_military_station_build_speed_mult"] = 1
    assert not shop(m, 1)[1]
    m.hit("launch", "close")
    paid(m, 387.5, 1350)
    m.bonuses["starbase_module_build_speed_mult"] = -1
    m.hit("launch")
    assert m.v[P+"d_paused"] and not shop(m, 1)[1]
    print("Mixed costs, separate rates and time, class compensation, stale orders and invalid stations OK")

    m = new()
    m.bonuses.update(starbase_modules_cost_mult=-0.2, starbase_modules_sr_zro_cost_mult=-0.05)
    m.hit("add_starbase_psionic_torpedo", "add_crew_quarters")
    expected(m, 146, 360, sr_zro=75)
    m.hit("save")
    paid(m, 146, 360, sr_zro=75)
    m.stock.update(alloys=146, sr_zro=74)
    assert shop(m, 1) == (True, False)
    summary = order_summary(m)
    assert summary.count("£alloys£") == summary.count("£sr_zro£") == 1 and "§Y75" in summary
    m.stock.update(sr_zro=75)
    assert shop(m, 1) == (True, True)
    assert order_summary(m) == summary
    m.stock.update(alloys=145)
    assert shop(m, 1) == (True, False)
    m.stock.update(alloys=50, sr_zro=0)
    m.grid["module"][1] = "starbase_psionic_torpedo"
    m.hit("launch")
    expected(m, 50, 180)
    m.hit("cancel")
    paid(m, 50, 180)
    m = new()
    m.occupied.update(module=150, shipyard=10, crew_quarters=1, building=17)
    m.hit("add_shipyard", *(["v1_plus"]*12), "add_crew_quarters", "save")
    paid(m, 150, 540)
    summary = order_summary(m)
    assert summary.count("£") == 2 and "£alloys£ §Y150" in summary and "§Y540" in summary, summary
    assert summary.index("$sm_shipyard$ ×13, build 3") < summary.index("$sm_crew_quarters$ ×1, build 0")
    assert summary.count("×") == 2 and not m.focus
    alternate = deepcopy(m)
    alternate.occupied["shipyard"] = 12
    assert order_summary(alternate) == loc[P+"4k_quote_refresh"]
    alternate.hit("launch", "new", "add_anchorage", "save")
    assert not alternate.focus and alternate.read("s2")[1] == [2]
    assert "×13, build 1" in order_summary(alternate) and "£alloys£ §Y50" in order_summary(alternate)
    assert order_summary(m) == summary
    done = deepcopy(m)
    done.occupied["shipyard"] = 13
    settled = order_summary(done)
    assert "×13, build 0" in settled and "£" not in settled and loc[P+"4k_quote_refresh"] not in settled
    done.hit("launch", "cancel")
    assert not done.ship_quote and order_summary(done) == settled
    discounted = new()
    discounted.bonuses["starbase_modules_cost_mult"] = -0.45
    discounted.hit("add_shipyard", "save")
    assert "£alloys£ §Y27.5" in order_summary(discounted)
    print("Saved composition, ship snapshot, completed groups, skips, stale data and fractional price OK")
    m.slots["module"] = 152
    assert not shop(m, 1)[1]
    m.slots["module"] = 153
    complete(m, hull)
    assert m.writes == [("module", n, "shipyard") for n in (151,152,153)]
    print("Separate Zro charge, stock thresholds, zeroing, Acrux A limits and append order OK")

    m = new()
    m.hit("add_anchorage", *(["v1_plus"]*299))
    assert m.read()[1] == [2]*300 and m.v[P+"d_n"] == 1
    assert not any(m.enabled(key) for key in ("v1_plus", "add_anchorage", "add_crew_quarters"))
    expected(m, 15000, 54000)
    bulk = deepcopy(m)
    bulk.hit("save")
    assert bulk.read("s1")[1] == [2]*300
    paid(bulk, 15000, 54000)
    invalid = deepcopy(bulk)
    invalid.v[P+"s1_used"] = invalid.v[P+"s1_qty2"] = 301
    assert not invalid.test(triggers[P+"4k_record"], {"SLOT": "1"})
    short = deepcopy(bulk)
    short.slots["module"] = 299
    assert not shop(short, 1)[1]
    complete(short, hull)
    assert not short.writes
    complete(bulk, hull)
    assert bulk.writes == [("module", n, "anchorage") for n in range(1, 301)]
    assert not bulk.reports and not shop(bulk, 1)[1]
    print("300 anchorages, price, time, slots 1-300, 299-slot rejection and 301-position guard OK")
    m.hit("v1_minus", "add_crew_quarters", "v2_up", "save", "launch")
    assert m.read()[1] == [5]+[2]*299
    m.hit("v2_delete", "uncheck_crew_quarters")
    assert not m.read()[1]
    m.hit("add_shipyard", "add_anchorage", "add_trading_hub", "add_crew_quarters",
          "add_hydroponics_bay", "add_fleet_academy", "add_nebula_refinery", "v7_up")
    assert len(m.read()[1]) == 7
    m.hit("save")
    for n in range(2,11):
        m.hit("launch", "new", "add_crew_quarters", "4k_show", "save")
        assert m.read(f"s{n}")[1] == [5] and shop(m, n) == (True, True)
    assert len(m.read("s1")[1]) == 7
    print("300 positions, compact rows, reordering past row five, isolated records and test controls OK")


if __name__ == "__main__":
    if STATIONS:
        import sys
        from check_stations import run
        run(sys.modules[__name__])
        sys.exit(0)
    loc = verify_structure()
    if FOUR_K:
        designs, hulls, built = order_definitions()
        verify_station_sheets()
        from check_price import test as platform_price_test
        platform_price_test(Draft, effects, parse, order_summary, loc, shop, MOD, SOVIET)
    navigation_test()
    if FOUR_K:
        removal_test()
        equipment_rules_test()
        visibility_test()
        order_test()
        all_slots_test()
        closed_panel_test()
        defense_catalog_test()
        defense_guard_test()
        defense_test()
        reserve_test()
        combined_order_test()
        equipment_test()
    else:
        model = first_record()
        keyboard_test()
        full_test(model)
