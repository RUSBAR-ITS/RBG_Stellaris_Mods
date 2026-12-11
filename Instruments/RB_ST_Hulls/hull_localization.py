"""Localize component display names and ship-size modifiers for the RB_ST hulls."""

import json
import re
from fnmatch import fnmatchcase
from pathlib import Path

RULES = json.loads(Path(__file__).with_name("localization_rules.json").read_text("utf-8"))
SETUP_SUFFIXES = ("build_speed_mult", "build_cost_mult", "upkeep_mult", "hull_mult", "hull_add")
ECONOMIC_LABELS = {"build_cost_mult": "mod_ships_cost_mult", "upkeep_mult": "mod_ships_upkeep_mult"}


def russian_name_in_phrase(key, original, lines, ancestors=()):
    """Lowercase the initial common noun or adjective, retaining shared aliases and the rest of the name."""
    if key in ancestors:
        raise ValueError(f"Recursive component name: {key}")
    value = original[key]
    alias = re.match(r"\$([\w.]+)\$", value)
    if alias:
        base = alias[1]
        helper = "rb_st_term_" + base
        if helper not in lines:
            lines[helper] = russian_name_in_phrase(base, original, lines, (*ancestors, key))
        return f"${helper}$" + value[alias.end():]
    if not value or not value[0].isupper() or value.split()[0].isupper():
        return f"${key}$"
    return value[0].lower() + value[1:]


def component_title(key, language, original, lines):
    if language == "english":
        return f"Soviet ${key}$"
    forms = [form for form, patterns in RULES["russian_component_agreement"].items()
             if any(fnmatchcase(key, pattern) for pattern in patterns)]
    if len(forms) != 1:
        raise ValueError(f"Review Russian component agreement: {key}, matches {forms}")
    name = russian_name_in_phrase(key, original, lines)
    return f"$rb_st_soviet_{forms[0]}$ {name}"


def hull_modifier_labels(hull_key, original):
    labels = {}
    for suffix in (*RULES["shipsize_modifier_suffixes"], *ECONOMIC_LABELS):
        term = ECONOMIC_LABELS.get(suffix, "MOD_SHIP_" + suffix.upper())
        if term not in original:
            raise ValueError(f"Missing vanilla modifier label: {term}")
        full_key = f"mod_shipsize_{hull_key}_{suffix}"
        labels[full_key] = f"${hull_key}$ — ${term}$"
        if suffix in SETUP_SUFFIXES:
            labels[f"{hull_key}_{suffix}"] = f"${full_key}$"
    return labels
