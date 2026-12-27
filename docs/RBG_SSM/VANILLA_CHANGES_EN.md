# RBG_SSM 0.0.2 — affected vanilla objects

## Contents

- [Files and interface](#files-and-interface)
- [Game functions](#game-functions)
- [Localization](#localization)

[Русский](VANILLA_CHANGES_RU.md) · [Guide](README_EN.md) · Stellaris 4.6.2 (9281), `v4.6.*`

## Files and interface

The only override is [interface/starbase_view.gui](../../RBG_SSM/mod/interface/starbase_view.gui). Clipping is disabled on the host and `starbase_tab`. A narrower `modules_label` makes room for Templates. The new 660 × 602 panel sits on the right at both native window heights. Another mod providing the same file may replace the entire window.

| Read-only source | Use |
|---|---|
| `common/starbase_modules/00_starbase_modules.txt`, `common/starbase_buildings/00_starbase_buildings.txt`, `interface/icons.gfx` | [Six native icons](TZ_EDITOR_EN.md#object-icons-and-images) for catalog entries and rows. No textures are shipped. |
| `interface/core.gui`, `core.gfx`, `main.gfx`, `planet_view.gfx`, `fleet_view.gfx` | Catalog scrolling, background, frames, buttons and arrows. |
| `interface/keyicons.gfx`, `interface/texticons.gfx` | Scroll direction and checkmark icons. |
| `common/starbase_levels/00_starbase_levels.txt` | Five ordinary sizes from outpost through citadel for the entry filter. |

## Game functions

- `effectButtonType` uses definitions in `common/button_effects`. Conditions check the selected object type, ownership, single-player mode and editor state. The `starbase` scope resolves ships, fleets and systems. The player uses `from`.
- Effects and triggers use country flags, `set_variable`, `change_variable`, `subtract_variable`, `check_variable`, `is_variable_set`, `clear_variable` and `clear_variables`. Overwriting clears only the selected record prefix. The draft uses its own prefix.
- `defined_text`, `This.GetName` and `This.Owner` supply names, slots and quantities. Verify them on a selected starbase in game.
- The 0.0.1 edict and events have been removed. The build has no operations on leaders, equipment, construction or resources.

## Localization

Vanilla text stays unchanged. The editor uses `STARBASE_MODULES`, `STARBASE_BUILDINGS`, `sm_shipyard`, `sm_anchorage`, `sm_trading_hub`, `sm_fleet_academy`, `sm_crew_quarters`, `sm_hydroponics_bay`, `concept_component`, `BUILDING`, `MEGASTRUCTURE_MODULE_DEFAULT`, `BLANK_STRING`, `PLUS`, `DASH`, `TRIGGER_PASS`, `PREV`, `NEXT`, `RENAME`, `DONE`, `SAVE`, `CANCEL`, `SETTINGS_DISCARD`, `REMOVE` and `CLOSE`. The singular Module key was verified in the installed game because the Russian translation snapshot lacks it.
