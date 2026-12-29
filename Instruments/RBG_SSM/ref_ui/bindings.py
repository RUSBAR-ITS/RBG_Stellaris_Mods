"""Produce literal button and localization bindings. No interface layout is emitted."""

from collections import defaultdict
from catalog import PROFILE, PREFIX as P, columns, require


def reachable(items, col):
    """Union of all order-preserving filters and independent section folds."""
    starts, heads, odd = defaultdict(set), defaultdict(set), defaultdict(set)
    for family in "srd":
        lengths = {0}
        for g, codes in columns(items, col, family):
            if not codes:
                continue
            new = set(lengths)
            for length in lengths:
                heads[length + 1].add(g)
                new.add(length + 1)
                for j in range(len(codes)):
                    y = length + 2 + 2 * j
                    starts[y].update(codes[j:])
                    odd[y | 1].update(codes[j:])
                    new.add(y + 1)
            lengths = new
        require(max(lengths) <= PROFILE["columns"][col], f"Column overflow: {family}/{col}")
    return starts, heads, odd


def compare(field, value):
    # A hidden control can request text while its country field is absent.
    return f"is_variable_set = {P}{field} check_variable = {{ which = {P}{field} value = {value} }}"


def selector(rule, entries):
    rows = [f"defined_text = {{\n\tname = {rule}\n\trandom = no"]
    for trigger, result in entries:
        rows.append("\ttext = { trigger = { " + trigger + " } localization_key = " + result + " }")
    rows.append("\ttext = { localization_key = BLANK_STRING }\n}")
    return "\n".join(rows)


def bind(tag, condition, tooltip, action):
    target = "event_target:" + P + "player"
    return f"""{P}{tag} = {{
    potential = {{ exists = {target} {target} = {{ {condition} }} }}
    allow = {{ always = yes }}
    effect = {{
        custom_tooltip = {P}{tooltip}
        hidden_effect = {{
            if = {{
                limit = {{ exists = {target} {target} = {{ {condition} }} }}
                {target} = {{ {P}{action} }}
            }}
        }}
    }}
}}"""


def bindings(items):
    loc, selectors, buttons, icons = {}, [], [], []
    target = "event_target:" + P + "player."

    def label(key, value):
        require(key not in loc, f"Duplicate key: {key}")
        loc[key] = value
        return P + key

    def define(key, choices):
        rule = P + "get_" + key
        selectors.append(selector(rule, choices))
        return label(key, f"[{target}{rule}]")

    table = {}
    for c, item in sorted(items.items()):
        names, sprites = [], []
        label(f"key{c}", item["key"])
        for i, variant in enumerate(item["variants"]):
            alias = f"{P}texture_{c}_{i}"
            icons.append(f'\tspriteType = {{ name = "GFX_text_{alias}" texturefile = "{variant["texture"]}" }}')
            sprites.append(label(f"sprite{c}_{i}", f"£{alias}£"))
            names.append(label(f"label{c}_{i}", f'§Y{c}§!   ${variant["loc"]}$'))
        for field, values in (("name", names), ("icon", sprites)):
            if len(values) == 1:
                table[c, field] = values[0]
            else:
                table[c, field] = define(f"{field}_of{c}", [
                    (compare(f"ui_variant{c}", i), value) for i, value in enumerate(values)])
    define("chosen", [(compare("ui_selected", c), P + f"key{c}") for c in sorted(items)])
    for g, group in enumerate(PROFILE["order"], 1):
        label("expanded" + str(g), f"§H−§!     ${group}$")
        label("folded" + str(g), f"§H+§!     ${group}$")
    for col in "mb":
        starts, heads, odd = reachable(items, col)
        for y, choices in sorted(odd.items()):
            for field in ("name", "icon"):
                define(f"{field}_{col}{y}", [(compare(f"ui_{col}{y}", c), table[c, field])
                                             for c in sorted(choices)])
        for y in sorted(starts):
            args = f"COL = {col} Y = {y} NEXT = {y + 1}"
            buttons.append(bind(f"{col}{y}", P + "pair = { " + args + " }",
                                f"name_{col}{y | 1}", "pick = { " + args + " }"))
        for y, groups in sorted(heads.items()):
            key = f"head_{col}{y}"
            choices = []
            for g in sorted(groups):
                group = list(PROFILE["order"])[g - 1]
                match = compare(f"ui_{col}{y}", -g)
                choices.append((match + f" has_country_flag = {P}ui_fold_{col}_{group}", P + f"folded{g}"))
                choices.append((match, P + f"expanded{g}"))
            define(key, choices)
            args = f"COL = {col} Y = {y}"
            buttons.append(bind(f"h{col}{y}", P + "header = { " + args + " }", key,
                                "fold = { " + args + " }"))
    yield f"common/button_effects/{P}bindings.txt", "\n\n".join(buttons)
    yield f"common/scripted_loc/{P}bindings.txt", "\n\n".join(selectors)
    yield f"interface/{P}icons.gfx", "spriteTypes = {\n" + "\n".join(icons) + "\n}"
    for lang in PROFILE["languages"]:
        content = [f"l_{lang}:"] + [f' {P}{k}: "{v}"' for k, v in loc.items()]
        yield f"localisation/{lang}/{P}bindings_l_{lang}.yml", "\n".join(content)
