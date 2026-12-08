"""Verify the CCV Infrastructure layout against the installed UI Overhaul Dynamic."""
import ast
from functools import lru_cache
from itertools import product
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
PARENT = Path("E:/SteamLibrary/steamapps/workshop/content/281990/1623423360/interface/planet_view.gui")
MOD = ROOT / "CCV"
source = (MOD / "interface/planet_view.gui").read_text(encoding="utf-8-sig")
lexer = re.compile(r'\s+|\#[^\n]*|"(?:\\.|[^"\\])*"|@\[[^\]]*\]|[{}=]|[^\s#"{}=]+')


def parse(text):
    stack = []
    current = []
    tokens = []
    offset = 0
    for match in lexer.finditer(text):
        assert offset == match.start(), (offset, text[offset:offset+40])
        offset = match.end()
        word = match[0]
        if not word.isspace() and not word.startswith("#"):
            tokens.append(word)
    assert offset == len(text)
    i = 0
    while i < len(tokens):
        k = tokens[i]
        if k == "}":
            current = stack.pop()
            i += 1
            continue
        assert tokens[i+1] == "=", (k, tokens[i:i+6])
        v = tokens[i+2]
        if v == "{":
            child = []
            current.append((k,child))
            stack.append(current)
            current = child
        else:
            assert v not in ("}", "="), (k, v)
            current.append((k,v))
        i += 3
    assert not stack
    return current


def get(node, key):
    matches = [v for k,v in node if k.lower() == key.lower()]
    assert len(matches) == 1, (key,len(matches))
    return matches[0]


def widgets(node):
    for k,v in node:
        if isinstance(v,list):
            name = next((s.strip('"') for key,s in v if key.lower()=="name"),None)
            if name is not None:
                yield k,name,v
            yield from widgets(v)


def find(node,name,kind=None):
    matches = [block for k,n,block in widgets(node) if n==name and (kind is None or k.lower()==kind.lower())]
    assert len(matches) == 1,(name,kind,len(matches))
    return matches[0]


def top_types(doc):
    entries=get(doc,"guiTypes")
    result={(k,get(v,"name").strip('"')):v for k,v in entries}
    assert len(result)==len(entries)
    return result


@lru_cache(maxsize=None)
def expression(raw):
    expr = raw[2:-1].strip() if raw.startswith("@[") else raw.removeprefix("@")
    # Stellaris inline math uses paired bars for absolute value.
    expr = re.sub(r"\|([^|]+)\|", r"abs(\1)", expr)
    tree=ast.parse(expr,mode="eval")
    for call in (node for node in ast.walk(tree) if isinstance(node, ast.Call)):
        assert isinstance(call.func, ast.Name) and call.func.id == "abs" and len(call.args) == 1 and not call.keywords
    assert all(isinstance(n,(ast.Expression,ast.Name,ast.Load,ast.Constant,ast.UnaryOp,ast.USub,ast.BinOp,
                             ast.Add,ast.Sub,ast.Mult,ast.Div,ast.Call)) for n in ast.walk(tree))
    return compile(tree,"<layout>","eval")


def measure(raw, settings):
    return eval(expression(raw), {"__builtins__": {}, "abs": abs}, settings)


def rect(node,key,values):
    p=get(node,key)
    keys=("x","y") if any(k=="x" for k,v in p) else ("width","height")
    return tuple(measure(get(p,k), values) for k in keys)


def resolved(node,key,screen,values):
    result = rect(node, key, values)
    def apply(branch, current):
        for kind, rule in branch:
            if kind != "if_scaled_resolution":
                continue
            constraints = dict(rule)
            if screen[0] < int(constraints.get("min_width", 0)) or screen[1] < int(constraints.get("min_height", 0)):
                continue
            if (screen[0] > int(constraints.get("max_width", screen[0])) or
                    screen[1] > int(constraints.get("max_height", screen[1]))):
                continue
            if key in constraints:
                current = rect(rule, key, values)
            current = apply(rule, current)
        return current
    return apply(node, result)


def direct(node, name):
    return next(v for _, v in node if isinstance(v, list) and dict(v).get("name") == f'"{name}"')


parent = top_types(parse(PARENT.read_text(encoding="utf-8-sig")))
document = parse(source)
mod = top_types(document)
assert mod.keys() == parent.keys()
changed = [name for (kind, name), node in mod.items() if node != parent[kind, name]]
card_names = [f"planet_district_entry_width_{i}" for i in (1, 2, 3)]
assert set(changed) == {"planet_view", "zone_entry", *card_names}, changed

for key, raw in document:
    if key.startswith("@CCV_ZONE_HEIGHT_"):
        assert raw.isdecimal(), f"{key} requires an integer literal, got {raw}"
values = {key[1:]: int(raw) for key, raw in document if key.startswith("@") and raw.isdecimal()}
view = mod["containerWindowType", "planet_view"]
summary = direct(view, "summary_window")
overview = direct(summary, "colonizable_planet_window")
main, others = [direct(overview, name) for name in ("districts_window", "districts_grid_window")]
header = direct(overview, "districts_header_bg")
markers = direct(header, "available_districts_window")
grid = direct(markers, "available_districts_grid_box")
columns = int(get(grid, "max_slots_horizontal"))
rows = int(get(grid, "max_slots_vertical"))
assert (columns, rows) == (50, 5)
assert get(grid, "add_horizontal") == "no" and get(grid, "format") == '"UPPER_RIGHT"'
assert dict(markers).get("clipping", "no") == "no", "The district marker window must allow native entries to draw."
box_w, box_h = rect(markers, "size", values)
gx, gy = rect(grid, "position", values)
slot_w, slot_h = rect(grid, "slotSize", values)
grid_width_setting, grid_h = rect(grid, "size", values)
grid_w = box_w - gx + grid_width_setting if grid_width_setting < 0 else grid_width_setting
assert (slot_w, slot_h) == (10, 10)
assert (grid_w, grid_h) == (columns * slot_w, rows * slot_h)
assert gx == 0 and gy == box_h - gy - grid_h == 5
marker_entry = mod["containerWindowType", "available_planet_district_grid_box_entry"]
entry_x, entry_y = rect(marker_entry, "position", values)
entry_w, entry_h = rect(marker_entry, "size", values)
for column, row in product(range(columns), range(rows)):
    left = gx + grid_w - (column + 1) * slot_w + entry_x
    top = gy + row * slot_h + entry_y
    assert 0 <= left and left + entry_w <= box_w, (column, left, box_w)
    assert 0 <= top and top + entry_h <= box_h, (row, top, box_h)
header_x, header_y = rect(header, "position", values)
width_offset, header_h = rect(header, "size", values)
assert header_h == box_h == 60 and rect(markers, "position", values)[1] == 0
title = direct(header, "districts_title")
counter = direct(header, "planet_num_districts")
for node in (title, counter):
    assert rect(node, "position", values)[1] * 2 + rect(node, "size", values)[1] == header_h
for node in (markers, counter):
    assert get(node, "orientation") == get(node, "origo") == "upper_right"
counter_x = rect(counter, "position", values)[0] - rect(counter, "size", values)[0]
markers_right = rect(markers, "position", values)[0]
assert markers_right <= counter_x
title_text = direct(title, "districts_text")
title_right = rect(title, "position", values)[0] + rect(title_text, "position", values)[0] + int(get(title_text, "maxWidth"))
summary_width_offset = int(get(get(summary, "size"), "width"))
print(f"Header fits {columns} columns and {rows} rows ({columns * rows} markers).")

colonized = direct(summary, "colonized_planet_window")
column = direct(summary, "summary_side_window")
information = direct(column, "planet_summary")
designation = direct(column, "designation_button_container")
resources = direct(colonized, "planetary_resources")
queue = direct(column, "summary_build_queue_window")
queue_body = direct(queue, "build_queue_subwindow")
queue_list = direct(queue_body, "build_queue")
parent_view = parent["containerWindowType", "planet_view"]
parent_summary = direct(parent_view, "summary_window")
parent_column = direct(parent_summary, "summary_side_window")
parent_queue = direct(parent_column, "summary_build_queue_window")

assert get(get(summary, "size"), "height") == "100%%"
assert get(get(overview, "size"), "height") == "100%"
assert get(get(colonized, "size"), "width") == "100%"
for widget in (column, resources):
    assert get(widget, "orientation") == "upper_right"
    assert dict(widget).get("origo", "upper_left") == "upper_left"

def geometry(node, key, settings, parent_size):
    # GUI dimensions are integer pixels. Percentages use the parent dimension.
    props = get(node, key)
    axes = ("x", "y") if "x" in dict(props) else ("width", "height")
    result = []
    for axis, extent in zip(axes, parent_size):
        field = get(props, axis)
        if field.endswith("%"):
            result.append(extent * int(field.rstrip("%")) // 100)
        else:
            result.append(int(measure(field, settings)))
    return tuple(result)


def check_district_grid(area, viewport_name, content_name, grid_name, columns, settings, area_size):
    gap = settings["CCV_DISTRICT_CARD_GAP"]
    viewport = direct(area, viewport_name)
    assert "verticalScrollbar" not in dict(area)
    assert get(get(area, "background"), "spriteType") == '"GFX_dark_area_cut"'
    assert get(viewport, "verticalScrollbar") == '"right_vertical_slider_thick"'
    assert all(get(viewport, key) == "yes" for key in ("clipping", "smooth_scrolling", "autohide_scrollbars"))
    x, y = geometry(viewport, "position", settings, area_size)
    inner_width, bottom_offset = geometry(viewport, "size", settings, area_size)
    inner_height = area_size[1] - y + bottom_offset
    assert (x, y, area_size[0] - inner_width - x, area_size[1] - inner_height - y) == (gap,) * 4

    content = direct(viewport, content_name)
    slots = direct(content, grid_name)
    assert slots is find(view, grid_name, "gridBoxType")
    assert get(slots, "format") == '"UPPER_LEFT"' and get(slots, "add_horizontal") == "yes"
    assert get(slots, "resizeparent") == "yes" and "max_slots_vertical" not in dict(slots)
    assert int(get(slots, "max_slots_horizontal")) == columns
    reference = geometry(slots, "size", settings, (inner_width, inner_height))
    content_width, initial_height = geometry(content, "size", settings, (inner_width, inner_height))
    compact_height = settings["CCV_DISTRICT_CARD_HEIGHT"]
    frame_height = settings["CCV_SPECIALIZATION_ROWS"] * (settings["CCV_ZONE_HEIGHT_1_ROW"] + settings["CCV_BUILDING_ROW_GAP"]) - settings["CCV_BUILDING_ROW_GAP"]
    zone_count = settings["CCV_SPECIALIZATION_COUNT"]
    stack_height = zone_count * frame_height + (zone_count - 1) * settings["CCV_ZONE_FRAME_GAP"]
    footer_y = 35 + max(settings["CCV_ZONE_HEIGHT_4_ROWS"], stack_height)
    wide_height = footer_y + settings["CCV_WIDE_DISTRICT_FOOTER_OFFSET"]
    card_height = wide_height if columns == 1 else compact_height
    assert reference == (content_width, card_height)
    assert initial_height == (wide_height if columns == 1 else 0)
    assert rect(content, "position", settings) == rect(slots, "position", settings) == (0, 0)
    pitch, row_pitch = geometry(slots, "slotSize", settings, reference)
    assert row_pitch - card_height == gap
    trim = int(measure(get(get(slots, "padding"), "bottom"), settings))
    assert trim == -gap

    for span, name in enumerate(card_names, 1):
        if columns == 1 and span != 2:
            continue  # The native main grid defaults to width_2.
        card = mod["containerWindowType", name]
        width, height = geometry(card, "size", settings, reference)
        assert height == card_height
        for control in ("district_button", "selection_highlight"):
            button_width, button_height = geometry(direct(card, control), "size", settings, (width, height))
            if button_width > width:
                assert get(card, "clipping") == "yes"
            assert min(button_width, width) == width and button_height == (height if span == 1 else wide_height)
        for control, left in (("district_box", 62), ("planet_district_cap_container", 8)):
            box = direct(card, control)
            assert rect(box, "position", settings) == (left, height - 35 if span == 1 else footer_y)
            assert rect(box, "size", settings)[1] <= 35
        if columns == 1:
            zones = direct(card, "zones_grid_box")
            zone_left, _ = rect(zones, "position", settings)
            zones_width, _ = rect(zones, "size", settings)
            assert width == pitch == content_width == inner_width
            assert zone_left + zones_width - 16 <= width  # Right gutter beyond the building buttons.
            if gap == values["CCV_DISTRICT_CARD_GAP"]:
                assert zone_left + zones_width == width
            continue
        if span == columns:
            assert width == inner_width
            continue
        # Grid pitch and template size are evaluated as separate integer dimensions.
        nominal_width = span * pitch - gap
        rounding = width - nominal_width
        if span == 1 or gap == values["CCV_DISTRICT_CARD_GAP"]:
            assert rounding == 0, (span, width, pitch)
        else:
            assert 0 <= rounding <= 1, (span, width, pitch)
        for first_column in range(columns - span + 1):
            left = first_column * pitch
            visible_right = min(left + width, inner_width)
            if first_column + span == columns:
                assert visible_right == inner_width
            else:
                assert (first_column + span) * pitch - visible_right == gap - rounding
    for count, main_rows, additional_rows in ((0, 0, 0), (1, 1, 1), (3, 3, 1),
                                              (4, 4, 2), (7, 7, 3), (37, 37, 13)):
        rows = (count + columns - 1) // columns
        assert rows == (main_rows if columns == 1 else additional_rows)
        extent = max(0, rows * row_pitch + trim)
        assert extent == rows * card_height + max(0, rows - 1) * gap
        if extent >= inner_height:
            scroll = extent - inner_height
            assert y + extent - scroll == area_size[1] - gap


assert values["CCV_DISTRICT_GAP"] == 10 and values["CCV_DISTRICT_CARD_GAP"] == 5
extra_width = values["CCV_WINDOW_EXTRA_WIDTH"]
district_width = values["CCV_DISTRICT_AREA_WIDTH"] + extra_width
assert (extra_width, district_width) == (150, 1030)
assert tuple(values[key] for key in ("CCV_SPECIALIZATION_COUNT", "CCV_GOVERNMENT_BUILDING_ROWS",
                                     "CCV_SPECIALIZATION_ROWS", "CCV_RESOURCE_BUILDING_ROWS")) == (5, 4, 2, 4)
assert values["CCV_ZONE_FRAME_GAP"] == 3
district_areas = (
    (main, "CCV_main_district_viewport", "CCV_main_district_content", "main_districts_grid_box", 1),
    (others, "CCV_additional_district_viewport", "CCV_additional_district_content", "districts_grid_box", 3),
)
screens = list(product((1600, 1920, 2559, 2560), (1080, 1199, 1200, 1439, 1440)))
def check_window_width(screen, extra):
    settings = dict(values, CCV_WINDOW_EXTRA_WIDTH=extra)
    base_w, base_h = resolved(parent_view, "size", screen, settings)
    view_w, view_h = resolved(view, "size", screen, settings)
    extra_h = settings["CCV_WINDOW_EXTRA_HEIGHT"]
    assert extra_h == 40 and view_w == base_w + extra and view_h == base_h + extra_h
    anchored_below = screen[0] >= 2560 and screen[1] >= 1440
    def window_top(root, height):
        _, y = resolved(root, "position", screen, settings)
        return screen[1] + y - height if anchored_below else y
    old_top, new_top = window_top(parent_view, base_h), window_top(view, view_h)
    assert old_top == new_top and new_top + view_h == old_top + base_h + 40
    workspace = view_w + summary_width_offset
    assert workspace == 900 + extra
    portrait = direct(view, "planet_portrait_window")
    portrait_w, portrait_h = resolved(portrait, "size", screen, settings)
    assert portrait_w == workspace - 10
    assert resolved(direct(portrait, "portrait_frame"), "size", screen, settings) == (portrait_w + 10, portrait_h + 10)
    image = direct(portrait, "portrait")
    assert geometry(image, "size", settings, (portrait_w, portrait_h))[0] == portrait_w
    scale = measure(get(direct(image, "portrait"), "scale"), settings)
    assert abs(scale * 800 - portrait_w) < 1
    ark = direct(view, "arkship_portrait_window")
    assert geometry(ark, "size", settings, (view_w, view_h))[0] == portrait_w
    assert rect(direct(ark, "arkship_blueprint_background"), "size", settings) == (850 + extra, 630)
    ark_scale = measure(get(direct(ark, "arkship_header_background"), "scale"), settings)
    assert abs(890 * ark_scale - portrait_w) < 1
    strip = direct(view, "planet_actions_window")
    strip_w = view_w + rect(strip, "size", settings)[0]
    strip_background = find(strip, "planet_actions_window", "containerWindowType")
    assert geometry(strip_background, "size", settings, (strip_w, 40)) == (portrait_w, 40)
    for name, original_x in (("planet_pops", 86), ("planet_stability", 174),
                             ("crime_status_window", 262), ("ideology_window", 685)):
        assert rect(direct(strip, name), "position", settings) == (original_x + extra / 2, 0)
    sidebar = direct(view, "side_bar_window")
    assert get(sidebar, "orientation") == "upper_right"
    assert geometry(sidebar, "size", settings, (view_w, view_h))[0] == 450
    sidebar_left = view_w + resolved(sidebar, "position", screen, settings)[0]
    assert sidebar_left == base_w + (3 if screen[0] >= 1920 else -320) + extra

    # Native tab art overlaps by 45 units. Both fourth-tab variants occupy the same position.
    for fourth in ("armies_tab", "arkship_tab"):
        right = 0
        for index, tab in enumerate(("summary_tab", "management_tab", "population_tab", fourth, "corporate_tab")):
            inactive, active = [direct(view, tab + suffix) for suffix in ("", "_active")]
            assert all(get(tab_widget, "orientation") == "lower_left" for tab_widget in (inactive, active))
            for field in ("position", "size"):
                assert rect(inactive, field, settings) == rect(active, field, settings)
            left, top = rect(inactive, "position", settings)
            width, height = rect(inactive, "size", settings)
            assert (left, top) == (right - 45 if index else 0, 0) and height == 40
            right = left + width
        assert right == workspace
    assert rect(direct(view, "tabs_transparent_bg"), "size", settings) == (workspace - 20, 42)


for screen in screens:
    for extra in (0, extra_width):
        check_window_width(screen, extra)
    view_w, view_h = resolved(view, "size", screen, values)
    summary_w = view_w + summary_width_offset
    summary_y = resolved(summary, "position", screen, values)[1]
    header_width = summary_w - header_x + width_offset
    assert header_width == district_width
    assert title_right <= header_width + markers_right - box_w, screen
    for gap in (6, values["CCV_DISTRICT_GAP"], 14):
        settings = dict(values, CCV_DISTRICT_GAP=gap)
        bounds = []
        for area, *_ in district_areas:
            x, y = resolved(area, "position", screen, settings)
            width, height = resolved(area, "size", screen, settings)
            assert x == header_x and summary_w - x + width == header_width
            prior_height = resolved(area, "size", screen, dict(settings, CCV_WINDOW_EXTRA_HEIGHT=0))[1]
            assert height == prior_height + 20
            bounds.append((y, y + height))
        (upper_top, upper_bottom), (lower_top, lower_bottom) = bounds
        assert upper_top == header_y + header_h + gap
        assert lower_top == upper_bottom + gap and view_h - summary_y == lower_bottom + gap, screen
        assert upper_bottom - upper_top == lower_bottom - lower_top > 0, screen
        for aux in (direct(overview, "planet_desc_window"), direct(colonized, "planet_primitives_window")):
            aux_x, aux_y = resolved(aux, "position", screen, settings)
            assert aux_x == -10 - settings["CCV_DISTRICT_CARD_GAP"]
            assert aux_y == upper_top + settings["CCV_DISTRICT_CARD_GAP"] + 32

    column_x, column_y = resolved(column, "position", screen, values)
    edges = []
    vertical = []
    for panel in (information, designation, resources, queue):
        x, y = resolved(panel, "position", screen, values)
        if panel is not resources:
            x += column_x
            y += column_y
        width, height = rect(panel, "size", values)
        edges.append((summary_w + x, summary_w + x + width))
        top = summary_y + y
        bottom = view_h + height if height < 0 else top + height
        vertical.append((top, bottom))
    assert edges == [(summary_w, summary_w + 310)] * 4, (screen, edges)
    assert all(a[1] < b[0] for a, b in zip(vertical, vertical[1:])), (screen, vertical)
    assert vertical[3][0] - vertical[2][1] == values["CCV_QUEUE_GAP"]
    assert rect(parent_queue, "position", values)[1] + column_y == resolved(resources, "position", screen, values)[1]
    list_w, list_h = resolved(queue_list, "size", screen, values)
    list_top = vertical[3][0] + rect(queue_body, "position", values)[1] + rect(queue_list, "position", values)[1]
    assert list_w == 300 and list_h > 0 and list_top + list_h == view_h - 14, screen
print(f"Checked equal district viewports, three shared gaps, four aligned column panels and queue bounds at {len(screens)} scaled resolutions.")

# Exercise full, partial and multi-row grids on both viewport heights.
for viewport_height, gap, card_height in product((263, 283), range(2, 10), (178, 253, 330)):
    settings = dict(values, CCV_DISTRICT_CARD_HEIGHT=card_height, CCV_DISTRICT_CARD_GAP=gap)
    for area in district_areas:
        check_district_grid(*area, settings, (district_width, viewport_height))
print("Checked frame and hit bounds, four insets, wide cards, row gaps and simulated overflow.")


building = mod["containerWindowType", "planet_building_entry"]
button_w, button_h = rect(find(building, "open_building_button"), "size", values)
assert (button_w, button_h) == (50, 50)
scrollbar = 16  # Thickness in UI Overhaul Dynamic's scrollbar definition.


def check_building_rows(viewport):
    rows = direct(viewport, "CCV_building_rows")
    grid = direct(rows, "buildings_box")
    assert get(viewport, "verticalScrollbar") == '"right_vertical_slider_thick"'
    assert get(viewport, "clipping") == get(viewport, "autohide_scrollbars") == "yes"
    assert get(grid, "format") == '"UPPER_LEFT"' and get(grid, "add_horizontal") == "yes"
    assert get(grid, "resizeparent") == "yes" and "max_slots_vertical" not in dict(grid)
    assert get(grid, "max_slots_horizontal") == "@CCV_BUILDINGS_PER_ROW"
    count = values["CCV_BUILDINGS_PER_ROW"]
    dx, dy = rect(grid, "slotSize", values)
    full_width = (count - 1) * dx + button_w
    assert count == 6 and rect(rows, "size", values) == (full_width, 0)
    assert rect(grid, "position", values) == (0, 0)
    assert rect(grid, "size", values) == (count * dx, 0)
    assert int(get(get(grid, "padding"), "right")) == button_w - dx
    assert dy == button_h + values["CCV_BUILDING_ROW_GAP"]
    trim = measure(get(get(grid, "padding"), "bottom"), values)
    assert trim == button_h - dy
    viewport_w, viewport_h = rect(viewport, "size", values)
    offset_x, offset_y = rect(rows, "position", values)
    for n in (1, 3, 6, 7, 12, 13, 24, 25, 37):
        last_row, last_col = divmod(n - 1, count)
        extent_w = offset_x + min(n - 1, count - 1) * dx + button_w
        extent_h = offset_y + last_row * dy + button_h
        inner_w = viewport_w - (scrollbar if extent_h > viewport_h else 0)
        if extent_w > inner_w:
            assert get(viewport, "horizontalScrollbar") == '"right_horizontal_slider_thick"'
        inner_h = viewport_h - (scrollbar if extent_w > inner_w else 0)
        assert inner_h >= button_h and inner_w >= button_w
        left, top = offset_x + last_col * dx, offset_y + last_row * dy
        left -= min(left, max(0, extent_w - inner_w))
        top -= min(top, max(0, extent_h - inner_h))
        assert 0 <= left <= inner_w - button_w and 0 <= top <= inner_h - button_h
    return full_width


entry = mod["containerWindowType", "zone_entry"]
buildings = direct(entry, "CCV_building_viewport")
visible_buttons = check_building_rows(buildings)
building_x, building_y = rect(buildings, "position", values)
row_width, frame_height = rect(entry, "size", values)
assert rect(buildings, "size", values) == (visible_buttons + scrollbar, frame_height)
assert frame_height == values["CCV_SPECIALIZATION_ROWS"] * (button_h + values["CCV_BUILDING_ROW_GAP"]) - values["CCV_BUILDING_ROW_GAP"]
assert building_x + visible_buttons + scrollbar == row_width and building_y == 0
caption = direct(entry, "zone_title")
caption_width = measure(get(caption, "maxWidth"), values)
assert get(caption, "truncate") == "yes" and caption_width == 159
assert rect(caption, "position", values)[0] + caption_width + 2 == building_x == 195
for key in ("zone_info_button", "selection_highlight"):
    assert rect(direct(entry, key), "size", values) == (row_width - scrollbar, frame_height)

row_gap = values["CCV_BUILDING_ROW_GAP"]
assert row_gap == 2
for rows, key in enumerate(("1_ROW", "2_ROWS", "3_ROWS", "4_ROWS"), 1):
    assert values["CCV_ZONE_HEIGHT_" + key] == rows * button_h + (rows - 1) * row_gap

compact = mod["containerWindowType", card_names[0]]
compact_zone = direct(compact, "zone")
compact_grid = direct(compact_zone, "CCV_building_viewport")
assert check_building_rows(compact_grid) == 310
cx, cy = rect(compact_grid, "position", values)
cw, ch = rect(compact_grid, "size", values)
zw, zh = rect(compact_zone, "size", values)
assert (zw, cw) == (235, 221)
for key in ("selection_highlight", "zone_info_button"):
    assert rect(direct(compact_zone, key), "size", values)[0] == zw
assert cx + cw <= zw and cy + ch <= zh
assert rect(compact_zone, "position", values)[1] + zh < rect(direct(compact, "district_box"), "position", values)[1]

for name in card_names[1:]:
    card = mod["containerWindowType", name]
    primary = direct(card, "zone")
    assert check_building_rows(primary) == 310
    px, py = rect(primary, "position", values)
    pw, ph = rect(primary, "size", values)
    assert ph == values["CCV_ZONE_HEIGHT_4_ROWS"] == 206
    portrait = direct(card, "district_icon_frame")
    assert px == rect(portrait, "position", values)[0] + rect(portrait, "size", values)[0]
    first = px + rect(direct(primary, "CCV_building_rows"), "position", values)[0]
    assert (int(first), px + pw - scrollbar) == (129, 478)
    for key in ("zone_info_button", "selection_highlight"):
        assert rect(direct(primary, key), "size", values) == (pw, ph)
    # Unlike a recursive widget search, native district ownership requires a direct grid.
    slots = direct(card, "zones_grid_box")
    assert ("gridBoxType", slots) in card and slots is find(card, "zones_grid_box")
    assert get(slots, "format") == '"UPPER_LEFT"' and get(slots, "add_horizontal") == "yes"
    assert get(slots, "max_slots_horizontal") == "1" and get(slots, "max_slots_vertical") == "@CCV_SPECIALIZATION_COUNT"
    assert get(card, "verticalScrollbar") == '"right_vertical_slider_thick"'
    assert all(key not in dict(slots) for key in ("orientation", "origo", "resizeparent"))
    assert get(card, "horizontalScrollbar") == '"right_horizontal_slider_thick"'
    assert get(card, "clipping") == get(card, "autohide_scrollbars") == "yes"
    split, top = rect(slots, "position", values)
    assert top == py and split - (px + pw) == values["CCV_DISTRICT_CARD_GAP"]
    assert (split, split + building_x, split + building_x + visible_buttons) == (499, 694, 1004)
    col_pitch, row_pitch = rect(slots, "slotSize", values)
    frame_gap = values["CCV_ZONE_FRAME_GAP"]
    assert col_pitch == row_width == 521 and row_pitch == frame_height + frame_gap
    grid_w, grid_h = rect(slots, "size", values)
    footer = direct(card, "district_box")
    footer_top = rect(footer, "position", values)[1]
    assert grid_w == row_width and top + grid_h - frame_gap == footer_top
    assert py + ph <= footer_top and grid_h == values["CCV_SPECIALIZATION_COUNT"] * row_pitch


def check_preset_buildings(viewport, limit, settings):
    rows = direct(viewport, "CCV_building_rows")
    grid = direct(rows, "buildings_box")
    dx, dy = rect(grid, "slotSize", settings)
    last_row, last_column = divmod(limit - 1, settings["CCV_BUILDINGS_PER_ROW"])
    extent = direct(viewport, "CCV_building_scroll_extent")
    assert set(dict(extent)) == {"name", "size"}
    marker_width, content_h = rect(extent, "size", settings)
    assert marker_width == 1 and content_h == last_row * dy + button_h
    x, y = rect(rows, "position", settings)
    content_w = x + rect(rows, "size", settings)[0]
    view_w, view_h = rect(viewport, "size", settings)
    inner_w = view_w - (scrollbar if content_h > view_h else 0)
    inner_h = view_h - (scrollbar if content_w > inner_w else 0)
    if content_h > inner_h:
        inner_w = view_w - scrollbar
    if content_w > inner_w:
        assert get(viewport, "horizontalScrollbar") == '"right_horizontal_slider_thick"'
    last_x = x + last_column * dx - max(0, content_w - inner_w)
    last_y = y + last_row * dy - max(0, content_h - inner_h)
    assert 0 <= last_x <= inner_w - button_w and 0 <= last_y <= inner_h - button_h


def check_specialization_access(settings, zone_count, expected_height):
    viewport = direct(main, "CCV_main_district_viewport")
    content = direct(viewport, "CCV_main_district_content")
    district_grid = direct(content, "main_districts_grid_box")
    assert "horizontalScrollbar" not in dict(viewport)
    visible_w, bottom = rect(viewport, "size", settings)
    _, inset = rect(viewport, "position", settings)
    canvas = rect(content, "size", settings)
    assert canvas == rect(district_grid, "size", settings) and canvas[0] == visible_w
    assert rect(district_grid, "slotSize", settings) == (visible_w, canvas[1] + inset)
    select = direct(entry, "zone_button")
    select_x, select_y = rect(select, "position", settings)
    assert get(select, "spriteType") == '"GFX_new_zone"'
    last_x = building_x + (settings["CCV_BUILDINGS_PER_ROW"] - 1) * 52
    gap = settings["CCV_ZONE_FRAME_GAP"]
    for name in card_names[1:]:
        card = mod["containerWindowType", name]
        assert geometry(card, "size", settings, canvas) == canvas
        zones = direct(card, "zones_grid_box")
        left, top = rect(zones, "position", settings)
        width, total = rect(zones, "size", settings)
        dx, dy = rect(zones, "slotSize", settings)
        assert (width, dy) == (dx, expected_height + gap)
        assert measure(get(zones, "max_slots_vertical"), settings) == zone_count
        assert total == zone_count * dy and left + width == visible_w
        frame_tops = [top + index * dy for index in range(zone_count)]
        end = frame_tops[-1] + expected_height
        government = direct(card, "zone")
        gov_end = rect(government, "position", settings)[1] + rect(government, "size", settings)[1]
        footer = rect(direct(card, "district_box"), "position", settings)[1]
        assert footer == max(gov_end, end) and canvas[1] == footer + settings["CCV_WIDE_DISTRICT_FOOTER_OFFSET"]
        for control in ("selection_highlight", "district_button"):
            assert rect(direct(card, control), "size", settings) == canvas
        if (zone_count, expected_height) == (5, 102):
            assert frame_tops == [35, 140, 245, 350, 455] and end == 557
        for area_height in (263, 283):
            visible_h = area_height - inset + bottom
            travel = max(0, canvas[1] - visible_h)
            inner_w = visible_w - (scrollbar if travel else 0)
            assert 0 <= left + select_x <= inner_w - 32
            assert 0 <= left + last_x <= inner_w - button_w
            for y in frame_tops:
                scroll = min(y, travel)
                assert 0 <= y + select_y - scroll <= visible_h - 32
                assert 0 <= y - scroll and y + expected_height - scroll <= visible_h
        # In the lower grid a wide district scrolls inside its own fixed-height cell.
        lower_grid = find(others, "districts_grid_box")
        lower_size = rect(lower_grid, "size", settings)
        card_w, card_h = geometry(card, "size", settings, lower_size)
        assert card_h == settings["CCV_DISTRICT_CARD_HEIGHT"] and card_w <= visible_w
        inner_w = card_w - (scrollbar if canvas[1] > card_h else 0)
        inner_h = card_h - (scrollbar if canvas[0] > inner_w else 0)
        right_scroll = min(max(0, left + last_x + button_w - inner_w), canvas[0] - inner_w)
        down_scroll = min(max(0, end - inner_h), max(0, canvas[1] - inner_h))
        assert 0 <= left + last_x - right_scroll <= inner_w - button_w
        assert 0 <= end - button_h - down_scroll <= inner_h - button_h


preset_root = ROOT / "PIF_MZBS/_presets"
groups = ("01_secondary_zone_slots", "02_government_zone_capacity",
          "03_main_secondary_zone_capacity", "04_resource_zone_capacity")
choices = [sorted(int(p.name.split("_")[0]) for p in (preset_root / group).iterdir() if p.is_dir())
           for group in groups]
combinations = 0
for zone_count, government, specialization, resource in product(*choices):
    spec_rows = specialization // 6
    expected_height = spec_rows * (button_h + row_gap) - row_gap
    settings = dict(values, CCV_GOVERNMENT_BUILDING_ROWS=government // 6, CCV_SPECIALIZATION_ROWS=spec_rows,
                    CCV_RESOURCE_BUILDING_ROWS=resource // 6, CCV_SPECIALIZATION_COUNT=zone_count)
    assert rect(entry, "size", settings) == (row_width, expected_height)
    assert rect(buildings, "size", settings)[1] == expected_height
    for key in ("zone_info_button", "selection_highlight"):
        assert rect(direct(entry, key), "size", settings) == (row_width - scrollbar, expected_height)
    check_specialization_access(settings, zone_count, expected_height)
    check_preset_buildings(compact_grid, resource, settings)
    for name in card_names[1:]:
        card = mod["containerWindowType", name]
        check_preset_buildings(direct(card, "zone"), government, settings)
    combinations += 1
assert combinations == 500
print(f"Checked content sizes, building slots and every specialization selection button for {combinations} MZBS combinations.")

for _, name, widget in widgets(get(document, "guiTypes")):
    if name.startswith("CCV_") and {"verticalScrollbar", "horizontalScrollbar"}.intersection(dict(widget)):
        bg = get(widget, "background")
        assert get(bg, "spriteType") == '"GFX_invisible"' and get(bg, "alwaysTransparent") == "yes", name


def omit_fields(widget, *fields):
    widget[:] = [(key, value) for key, value in widget if key not in fields]


def compare_grid(owner, wrapper_name, grid_name, original):
    wrapper = direct(owner, wrapper_name)
    nested = find(wrapper, grid_name, "gridBoxType")
    owner[owner.index(("containerWindowType", wrapper))] = ("gridBoxType", nested)
    for grid in (nested, direct(original, grid_name)):
        omit_fields(grid, "position", "size", "slotSize", "max_slots_horizontal",
                    "max_slots_vertical", "resizeparent", "padding")


# Compare every other GUI property and native binding with the parent.
for tree in (view, parent_view):
    summary = direct(tree, "summary_window")
    overview = direct(summary, "colonizable_planet_window")
    colonized = direct(summary, "colonized_planet_window")
    header = direct(overview, "districts_header_bg")
    omit_fields(header, "size")
    title = direct(header, "districts_title")
    omit_fields(title, "position")
    omit_fields(direct(title, "districts_text"), "maxWidth")
    markers = direct(header, "available_districts_window")
    omit_fields(markers, "size")
    omit_fields(direct(markers, "available_districts_grid_box"), "size", "max_slots_vertical", "max_slots_horizontal")
    omit_fields(direct(header, "planet_num_districts"), "position")
    for area_name, viewport_name, content_name, grid_name in (
        ("districts_window", "CCV_main_district_viewport", "CCV_main_district_content", "main_districts_grid_box"),
        ("districts_grid_window", "CCV_additional_district_viewport", "CCV_additional_district_content", "districts_grid_box"),
    ):
        area = direct(overview, area_name)
        slots = find(area, grid_name)
        if tree is view:
            viewport = direct(area, viewport_name)
            fields = {"name", "position", "size", "verticalScrollbar", "autohide_scrollbars",
                      "smooth_scrolling", "clipping", "containerWindowType", "background"}
            assert set(dict(viewport)) == fields
            content = direct(viewport, content_name)
            assert get(content, "clipping") == "no"
            assert {key for key, _ in content} == {"name", "position", "size", "clipping", "gridBoxType"}
            area[area.index(("containerWindowType", viewport))] = ("gridBoxType", slots)
        omit_fields(slots, "position", "size", "slotSize", "max_slots_vertical", "resizeparent", "padding")
        omit_fields(get(area, "background"), "spriteType")
        omit_fields(area, "position", "size", "orientation", "origo", "if_scaled_resolution",
                    "clipping", "verticalScrollbar", "smooth_scrolling", "autohide_scrollbars")
    omit_fields(direct(overview, "planet_desc_window"), "position")
    omit_fields(direct(colonized, "planet_primitives_window"), "position")
    resources = direct(colonized, "planetary_resources")
    omit_fields(resources, "position", "size", "origo", "if_scaled_resolution")
    for name in ("planetary_production_output_title", "planetary_consumption_output_title",
                 "planetary_production_output_amount", "planetary_consumption_output_amount"):
        omit_fields(find(resources, name), "maxWidth")
    queue = direct(direct(summary, "summary_side_window"), "summary_build_queue_window")
    omit_fields(queue, "position")
    omit_fields(find(queue, "build_queue"), "size", "if_scaled_resolution")
for definitions in (mod, parent):
    for name in card_names:
        card = definitions["containerWindowType", name]
        omit_fields(card, "size")
        if name in card_names[1:]:
            omit_fields(card, "clipping", "verticalScrollbar", "horizontalScrollbar", "autohide_scrollbars", "smooth_scrolling")
        for control in ("selection_highlight", "district_button"):
            omit_fields(direct(card, control), "size")
        for control in ("district_box", "planet_district_cap_container"):
            omit_fields(direct(card, control), "position")
for name in card_names:
    actual, original = [definitions["containerWindowType", name] for definitions in (mod, parent)]
    zone, stock_zone = [direct(card, "zone") for card in (actual, original)]
    compact = name == card_names[0]
    compare_grid(zone, "CCV_building_viewport" if compact else "CCV_building_rows", "buildings_box", stock_zone)
    for item in (zone, stock_zone):
        omit_fields(item, "size")
    if compact:
        continue
    zone.remove(("containerWindowType", direct(zone, "CCV_building_scroll_extent")))
    for card in (actual, original):
        omit_fields(direct(card, "zones_grid_box"), "position", "size", "slotSize",
                    "add_horizontal", "max_slots_horizontal", "max_slots_vertical")
    for item in (zone, stock_zone):
        omit_fields(item, "position", "clipping", "autohide_scrollbars")
        for key in ("selection_highlight", "zone_info_button"):
            omit_fields(direct(item, key), "size")
        for key in ("zone_available", "zone_unavailable"):
            omit_fields(direct(item, key), "maxWidth", "maxHeight")

stock_entry = parent["containerWindowType", "zone_entry"]
compare_grid(entry, "CCV_building_viewport", "buildings_box", stock_entry)
for item in (entry, stock_entry):
    omit_fields(item, "size")
    omit_fields(direct(item, "zone_title"), "maxWidth", "truncate")
    for key in ("selection_highlight", "zone_info_button"):
        omit_fields(direct(item, key), "size")
# Verify new explicit sizes and scaling separately above. All remaining width
# expressions must reproduce the parent's value when the extra width is zero.
actions = direct(view, "planet_actions_window")
omit_fields(find(actions, "planet_actions_window", "containerWindowType"), "size")
ark_header = direct(direct(view, "arkship_portrait_window"), "arkship_header_background")
assert measure(get(ark_header, "scale"), values) == 1040 / 890
omit_fields(ark_header, "scale")
for tab in ("summary_tab", "management_tab", "population_tab", "arkship_tab", "armies_tab", "corporate_tab"):
    for suffix in ("", "_active"):
        omit_fields(direct(view, tab + suffix), "size")

base_settings = dict(values, CCV_WINDOW_EXTRA_WIDTH=0, CCV_WINDOW_EXTRA_HEIGHT=0)


def compare_baseline(actual, original, path):
    if actual == original:
        return
    if isinstance(actual, str):
        assert any(k in actual for k in ("CCV_WINDOW_EXTRA_WIDTH", "CCV_WINDOW_EXTRA_HEIGHT")), (path, actual, original)
        assert measure(actual, base_settings) == measure(original, base_settings), (path, actual, original)
        return
    assert [k for k, _ in actual] == [k for k, _ in original], path
    for (key, current), (_, prior) in zip(actual, original):
        compare_baseline(current, prior, (*path, key))


for key in mod:
    compare_baseline(mod[key], parent[key], key)
manifest = (MOD / "descriptor.mod").read_text(encoding="utf-8")
assert all(item in manifest for item in ('version="0.0.23"', 'supported_version="v4.6.1"', '"UI Overhaul Dynamic"'))
print(f"Compared all {len(parent)} parent definitions. All {len(parent) - len(changed)} other definitions match exactly.")
