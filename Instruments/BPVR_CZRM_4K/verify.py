"""Check generated layout expressions using the repository's Stellaris parser."""

import ast
import operator
import re
import sys
from functools import cache

from generate import DEFAULT, GUI, LOCAL, PACKAGE, PERSONAL, PRESETS, ROOT, profile_name

for module in ("Stellaris_Parser", "Document_Package"):
    sys.path.insert(0, str(ROOT / "Instruments" / module))
from stellaris_parser.script.nodes import Assignment, Block, Formula, Scalar
from stellaris_parser.script.parser import parse_text
from stellaris_parser.script.syntax import load_syntax
from stellaris_parser.script.traversal import walk

CONFIG = ROOT / "Instruments/Stellaris_Parser/stellaris_parser/config"
SYNTAX = load_syntax(*(CONFIG / f"{key}.json" for key in ("lexical", "constructs", "logical_operators")))
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


@cache
def expression(text):
    return ast.parse(text.strip(), mode="eval").body


def number(node, values):
    if isinstance(node, ast.Name):
        return values[node.id]
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -number(node.operand, values)
    return OPS[type(node.op)](number(node.left, values), number(node.right, values))


def value(raw, values):
    if raw.startswith("@["):
        return number(expression(raw[2:-1]), values)
    if raw.startswith("@"):
        return values[raw[1:]]
    return int(raw)


def fields(block, width, height):
    result = {}
    for item in block.items:
        key = item.key.raw
        if key == "if_scaled_resolution":
            limits = fields(item.value, width, height)
            if (int(limits.get("min_width", 0)) <= width <= int(limits.get("max_width", 99999))
                    and int(limits.get("min_height", 0)) <= height):
                result.update(limits)
        else:
            result[key] = item.value if isinstance(item.value, Block) else item.value.raw.strip('"')
    return result


def named_blocks(block):
    for item in block.items:
        if not isinstance(item.value, Block):
            continue
        if item.key.raw != "background":
            for child in item.value.items:
                if child.key.raw == "name":
                    yield child.value.raw.strip('"'), item.value
                    break
        yield from named_blocks(item.value)


def widgets(block, width, height):
    return {name: fields(child, width, height) for name, child in named_blocks(block)}


def pair(widget, key, values):
    coords = widget[key].items
    assert len(coords) == 2
    return tuple(value(c.value.raw, values) for c in coords)


def check_window(body, values, width, height, expected_height, viewport):
    windows = widgets(body, width, height)
    assert pair(windows["planet_view"], "size", values) == (2520, expected_height)
    assert pair(windows["districts_container"], "size", values) == (1908, 475)
    assert pair(windows["districts_grid_window"], "size", values) == (1908, viewport)
    assert pair(windows["districts_grid_window"], "position", values) == (0, 493)
    for pane in ("districts_container", "districts_grid_window"):
        assert windows[pane]["verticalScrollbar"] == "right_vertical_slider_thick"
    if width == 3840 and height in (2160, 2400):
        assert pair(windows["planet_view"], "position", values) == (81, 108)
        assert pair(windows["planet_portrait_window"], "size", values) == (1602, 605)
        assert 81 + 2520 + values["planet_sidebar_width"] <= width
        assert 108 + expected_height <= height
        summary = windows["summary_side_window"]
        assert pair(summary, "position", values) == (1935, 93 - 585)
        assert value(summary["size"].items[0].value.raw, values) == 576
        assert 18 + 1908 + 9 == 1935 and 1935 + 576 + 9 == 2520
        resources = windows["planetary_resources"]
        assert pair(resources, "position", values) == (1935, 520 - 585)
        assert pair(resources, "size", values) == (576, 320)
        queue = windows["summary_build_queue_window"]
        assert pair(queue, "position", values) == (0, 858 - 93)
        queue_block = dict(named_blocks(body))["summary_build_queue_window"]
        entry = widgets(queue_block, width, height)["build_queue"]
        assert pair(entry, "size", values) == (558, 878)
        assert 858 + 72 + 7 + 878 + 7 + 18 == expected_height


def check_profile(windows, values, options):
    s, g, ms, r = options
    upper, lower, entry = windows
    height = 63 + max(18 + g // 6 * 94, s * (ms // 6 * 94 + 22))
    height = max(475, height)
    bottom = max(504, 99 + r // 4 * 94 + 18)
    assert pair(upper["main_districts_grid_box"], "size", values) == (1908, height)
    assert pair(upper["districts_window"], "size", values) == (1908, height)
    assert pair(upper["planet_district_entry_width_2"], "size", values) == (1908, height)
    assert pair(upper["zone"], "position", values) == (257, 63)
    assert pair(upper["zone"], "size", values) == (578, g // 6 * 94)
    zones = upper["zones_grid_box"]
    assert value(zones["max_slots_vertical"], values) == s
    step = ms // 6 * 94 + 22
    assert pair(zones, "position", values) == (842, 63)
    assert pair(zones, "slotSize", values) == (1048, step)
    assert pair(zones, "size", values) == (1048, step * s - 18)
    assert pair(entry["zone_entry"], "size", values) == (1048, step - 18)
    assert 257 + 578 <= 842 and 842 + 1048 <= 1908
    assert 63 + s * step <= height and 63 + g // 6 * 94 + 18 <= height
    cards = upper["districts_grid_box"]
    assert pair(cards, "slotSize", values) == (626, bottom + 18)
    assert pair(cards, "size", values) == (1878, 3 * (bottom + 18))
    assert pair(lower["planet_district_entry_width_1"], "size", values) == (621, bottom)
    assert 9 + 2 * 626 + 621 + 26 == 1908
    assert pair(lower["zone"], "size", values) == (390, r // 4 * 94)
    assert pair(lower["zone"], "position", values) == (-9, 99)
    assert 99 + r // 4 * 94 + 18 <= bottom
    for part, capacity, columns, frame in ((upper, g, 6, 578), (entry, ms, 6, 1048), (lower, r, 4, 390)):
        grid = part["buildings_box"]
        x, y = pair(grid, "position", values)
        rows = value(grid["max_slots_vertical"], values)
        assert columns == value(grid["max_slots_horizontal"], values)
        assert columns * rows == capacity
        assert pair(grid, "slotSize", values) == (94, 94)
        assert pair(grid, "size", values) == (columns * 94, rows * 94)
        assert x >= 0 and x + (columns - 1) * 94 + 90 <= frame
        assert y == 0 and (rows - 1) * 94 + 90 <= rows * 94
    for part, limit in ((upper, height - 306), (lower, bottom - 342)):
        grid = part["district_box_grid"]
        assert value(grid["max_slots_horizontal"], values) == 5
        assert value(grid["max_slots_vertical"], values) == limit // 18


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable validation")
    active = (PACKAGE / GUI).read_bytes()
    assert active == (PACKAGE / PRESETS / profile_name(*DEFAULT) / GUI).read_bytes()
    assert (LOCAL / GUI).read_bytes() == (PACKAGE / PRESETS / profile_name(*PERSONAL) / GUI).read_bytes()
    doc = parse_text(active.decode("utf-8"), SYNTAX, str(GUI))
    body = doc.items[-1].value
    nested = [node for node in walk(body.items) if isinstance(node, Assignment)]
    fixed = {node.key.raw[1:]: int(node.value.raw) for node in nested if node.key.raw.startswith("@")}
    references = {node.value.raw for node in nested if isinstance(node.value, (Scalar, Formula))
                  and node.value.raw.startswith("@")}
    assert doc.items[-1].key.raw == "guiTypes"
    roots = {fields(o.value, 3840, 2400)["name"]: o.value for o in body.items}
    assert len(body.items) == len(roots) == 4
    view, low, high, zone = (roots[k] for k in ("planet_view", "planet_district_entry_width_1",
                                                "planet_district_entry_width_2", "zone_entry"))
    top, middle, base, row = (widgets(o, 3840, 2400) for o in (view, high, low, zone))
    middle["planet_district_entry_width_2"] = fields(high, 3840, 2400)
    base["planet_district_entry_width_1"] = fields(low, 3840, 2400)
    row["zone_entry"] = fields(zone, 3840, 2400)
    views = (top | middle, base, row)
    common = active.split(b"guiTypes = {", 1)[1]
    profiles = sorted((PACKAGE / PRESETS).iterdir())
    assert len(profiles) == 500
    assert {p.name for p in profiles} == {p.name for p in (ROOT / "BPVR_CZRM" / PRESETS).iterdir()}
    for profile in profiles:
        prefix, layout = (profile / GUI).read_bytes().split(b"guiTypes = {", 1)
        assert layout == common, profile.name
        values = {k: int(v) for k, v in re.findall(r"(?m)^@(\w+) = (\d+)", prefix.decode("utf-8"))}
        assert len(values) == 80, profile.name
        values.update(fixed)
        for ref in references:
            value(ref, values)
        try:
            check_profile(views, values, tuple(map(int, re.findall(r"\d+", profile.name))))
        except AssertionError as error:
            raise AssertionError(profile.name) from error
    for case in [(3840, 2159, 1732, 511), (3840, 2160, 1840, 511), (3840, 2400, 1840, 511),
                 (4607, 2592, 1840, 439), (4608, 2592, 1912, 511)]:
        check_window(body, values, *case)
    print("Verified four widgets, 500 profiles, five resolutions and both active layouts")


if __name__ == "__main__":
    main()
