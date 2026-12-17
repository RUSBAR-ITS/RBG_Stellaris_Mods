# Expanded Starbase Slots 4K specification

## Contents

- [Release scope](#release-scope)
- [Station windows](#station-windows)
- [Bureau artwork](#bureau-artwork)
- [Verification](#verification)

## Release scope

Approved on 17 December 2026 with an amendment to the cover art. [Русский](TZ_RU.md)

Prepare a standalone 4K edition of [Expanded Starbase Slots 1.0.0](../../RBG_ESS/mod/descriptor.mod) following the [BPVR_CZRM_4K](../BPVR_CZRM_4K/TZ_EN.md) approach. The player selects one edition of ESS per playset. Leave the regular edition, its launcher entry and installed Workshop mods unchanged. No automatic resolution switching is required.

| Setting | Value |
|---|---|
| Project and distribution directories | `RBG_ESS_4K/` and `RBG_ESS_4K/mod/` |
| Launcher and Workshop name | `Expanded Starbase Slots 4K` |
| First build | `0.0.1`, `supported_version="v4.6.*"` |
| Local test registration | `RBG_ESS_4K.mod` pointing to `RBG_ESS_4K/mod` |
| Dependencies in load order | [UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360) → [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776) → [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463) → Expanded Starbase Slots 4K |

Keep the `Gameplay` tag. Append `4K` to the title on the cover. Include all three dependencies and `picture="thumbnail.png"` in both descriptors. Omit the regular edition’s `remote_file_id`. Leave the playset unchanged and keep the build unpublished. Maintain a guide, changelog and list of affected vanilla files and functions in both languages under `docs/RBG_ESS_4K/`.

Keep `common/`, `events/` and `localisation/` identical to ESS 1.0.0, including the `rbg_ess_*` identifiers, [station selection](../../RBG_ESS/mod/common/button_effects/rbg_ess_station.txt), [availability checks](../../RBG_ESS/mod/common/scripted_triggers/rbg_ess_station.txt) and [technical levels](../RBG_ESS/TZ_TECHNICAL_LEVELS_EN.md). Preserve the cap of 300 slots of each supported type, quantities of 1–10, queue reservations and AI restrictions. Prefix any new custom identifiers with `rbg_ess_4k_`.

## Station windows

The installed UIOD and Proper 4K UI 0.1 have the same names and order for all 18 top-level templates in `starbase_view.gui` and both templates in `waystation_view.gui`. The ESS [starbase window](../../RBG_ESS/mod/interface/starbase_view.gui) and [waystation window](../../RBG_ESS/mod/interface/waystation_view.gui) change four templates. Apply the ESS differences to the Proper 4K UI layouts. Ship only these four definitions in separate `interface/zz_rbg_ess_4k_*.gui` files. Inherit the other 16, including the slot template, from the dependencies. Define the side panel list width in the file that uses it.

At 100% in-game UI scale, 3840 × 2160 and 3840 × 2400 use the same layout. All dimensions below are in GUI units. Proper 4K UI already uses a pitch of 108 but has five slots per row. Keep [ten slots per row in ESS](../RBG_ESS/TZ_0_0_13_EN.md) and vertical scrolling.

| Template | Target layout |
|---|---|
| `starbase_view` | Window 1782 × 1584 anchored at the lower left (81, −164). Left panel 1188, right column 540, gap and outer margins 18 each. Separate module and building grids. Preserve the station design in place of modules for deep space citadels. |
| `starbase_side_view` | Construction panel 810 × 1568 at (1787, 16), with a gap of 5 to the right of the main window. List width 774. |
| `waystation_view` | Same window dimensions. Place the module grid below the 1188-wide stockpile panel. Anchor the cloaking panel, its replacement and design information to the right. |
| `waystation_stockpile_entry` | Row and text width 1152, row height 29, margins of 18 on each side of the list. |

Each of the three grids is 1080 wide, with 54 on either side, a 108 × 108 pitch and `max_slots_horizontal = 10`. Slots are 104 wide, leaving a gap of 4. Preserve Proper 4K UI fonts, anchors and resolution thresholds. Center the 1188-wide defenses, macro builder and shipyard tabs with an offset of 297. Keep the command tab queue and modifiers on the right.

## Bureau artwork

- From the [original coupler artwork](../RBG_ESS/artwork/interface/rbg_ess_bureau_mark.png) at 1254 × 1254, produce three distinct 56 × 56 frames in a 168 × 56 DDS. Display at native size in both windows to the right of the details button, anchored at the lower left (72, −63) inside `class_info`. Keep the tooltip, action and highlight. Check mask alignment across all frames.
- Preserve the opaque level bar with clipped corners. At the final playable levels the cover must hide only the technical upgrade and its label. For starbases use 443 × 56 at (−450, 7) in `upgrade_info`. For waystations use 56 × 56 at (−63, 7) in `class_info`. Anchor both at the upper right and keep them disabled and silent.
- Export the [three approved originals](../RBG_ESS/CHANGELOG_EN.md#approved-artwork) at 2172 × 724 as 810 × 270 DDS textures. Show the control room for the main menu `rbg_ess.2`, module docking for `.3`, `.5`, `.6` and compartment installation for `.4`, `.7`, `.8`. Keep the standard event mask. At the event window’s `scale = 1.5` the picture will occupy 1215 × 405.
- Inherit the shared `eventwindow.gui` from the dependencies. Description bottom padding remains [separate task UI-4K-001](../../TO_DO_EN.md#ui-4k-001--bottom-padding-in-event-windows).

## Verification

1. Before launch, verify descriptors, distribution contents and byte-for-byte equality of gameplay scripts and localizations with ESS 1.0.0. Check GUI and GFX syntax, the four definitions, sprite and variable references, button actions and picture assignments for all seven visible events. Verify DDS dimensions and the three button frames.
2. Calculate the bounds of slots 1, 10, 11 and 300, margins, scrollbars, covers, queue and construction panel. Confirm that the three grids fit ten columns and that the tabs are accessible at both resolutions.
3. In game the player checks at 100% scale on 3840 × 2400 and, if possible, 3840 × 2160. Test both slot types on starbases and orbital rings, building slots on deep space citadels and modules on waystations. Verify the wrap from slot ten to eleven, scrolling to the last row, construction, stockpiles and normal upgrades through the last playable level.
4. Check all seven Bureau screens, long names, Russian and English labels, quantity selection, back, exit and station selection persistence. Verify that occupied and reserved slots cannot be removed. Compare `error.log` against a baseline launch and inspect `RBG_ESS station button` and `RBG_ESS capacity` in `game.log`.
