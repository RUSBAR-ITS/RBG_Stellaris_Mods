# Compact Options 4K — affected vanilla files and functions

## Contents

- [Templates](#templates)
- [Scope](#scope)

## Templates

Version 0.0.2 for Stellaris `v4.6.*`. The [mod layout](../../RBG_TO_4K/mod/interface/zz_rbg_to_4k_options.gui) overrides individual templates by name. The package omits the full vanilla files.

- `interface/planet_view.gui` — `planet_deposit_entry`, `planet_construction_entry`, `planet_designation_entry`, `planet_district_construction_entry`, `planet_zone_construction_entry`.
- `interface/starbase_view.gui` — `starbase_view_buildable_component_list_entry`.
- `interface/megastructure_selection.gui` — `megastructure_selection_window_entry`.

## Scope

Changes cover row dimensions, icon positions and scaling, text fields, selection and clearing targets. The multiline effect and detail fields remain bound at 1 × 1. Parent lists, district grids, ship selection and construction rules remain with the game and dependencies.

[Guide](README_EN.md) · [Русский](VANILLA_CHANGES_RU.md)
