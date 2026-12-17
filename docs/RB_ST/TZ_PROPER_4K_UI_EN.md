# Soviet Technologies 2.0.1 specification for Proper 4K UI

## Contents

- [Release scope](#release-scope)
- [Designer and section selection](#designer-and-section-selection)
- [Grids and pointer](#grids-and-pointer)
- [Preflight checks](#preflight-checks)
- [In-game acceptance](#in-game-acceptance)

## Release scope

Approved on 17 December 2026. [Русский](TZ_PROPER_4K_UI_RU.md)

Update the existing [RB_ST 2.0.0](../../RB_ST/mod/descriptor.mod) to **2.0.1** for Stellaris `v4.6.*`. Keep the `RB_ST/mod/` directory, `Soviet Technologies` name, thumbnail, Workshop ID `3854381620` and path in `RB_ST.mod`. Do not create a separate `RB_ST_4K` edition. Target 3840 × 2160 and 3840 × 2400 at 100% UI scale (1.0).

List the first three items as dependencies in both descriptors in this load order

1. [UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360)
2. [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776)
3. [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463)
4. **Soviet Technologies**

Update the changelog, affected file inventory and Steam descriptions in both languages. State the new dependencies and UI scale and thank vexo in the descriptions. The user manages the playset. Publishing is outside the scope of this update.

Only `descriptor.mod` and the [ship designer](../../RB_ST/mod/interface/ship_designer.gui) may change in the distribution. Preserve `common/`, `localisation/` and `thumbnail.png` byte for byte, including [all sections, the edict, technology and global settings](VANILLA_CHANGES_EN.md).

## Designer and section selection

Use `interface/ship_designer.gui` from the installed Proper 4K UI 0.1 as the baseline. Preserve the dependency layout outside the changes listed here, including the design list, stats panel, component picker, required systems and 3D view. Use the dependencies’ sprites. Preserve engine element names and hierarchy.

Restore the UI Overhaul Dynamic card counts in `section_entries_per_row`. At the target resolutions a row of width 2610 holds four cards of width 630 with three gaps of 18. Proper 4K UI specifies seven. Use counts of 3, 4 and 5 for row widths of 1944, 2610 and 3249 respectively. Preserve the card dimensions and list scrolling.

## Grids and pointer

Preserve the [RB_ST layout](../RB_ST_EXP/TZ_SECTION_GRID_11_EN.md). Set `min_component_slots` to 11 × 11. Keep clipping and both hidden decorative backgrounds in `section_instance_entry`. Keep `weapon_slots` and `utility_slots` as direct children with `max_slots_horizontal = 11` and no section scrolling. Center each upper row separately with `CENTERED_UP_BY_LINE`. Center the entire lower grid with `LOWER_LEFT`, starting the partial row on the left.

| Element at screen width 3840 | Size and position in pixels |
|---|---|
| `sections` area | X = 258, width 2532, spacing 28. The center stays 120 to the right of the 3D view center with the picker open or closed |
| Individual section | Width 530, height 1656. Center the selector button and the empty section label |
| Upper and lower grids | Pitch 44, upper grid starts at Y = 108, lower grid at X = 23 and Y = −38 from the lower edge |
| Shared `component_slot` | 42 × 42, scale 0.40 for `slot_bg`, `icon`, `component_slot_button`, `deselect` and `allowed` |
| [Dragged icon](../RB_ST_EXP/TZ_GRABBED_ICON_OFFSET_EN.md) | In the 86 × 86 `grabbed_icon` window, center both `icon_bg` and `icon` with offset (−29, −29), scale 0.5 and `alwaysTransparent = yes` |

Three sections with gaps span 1646 pixels. The calculated left and right edges in designer coordinates are 701 and 2347. A component picker of width 684 leaves 17 pixels of clearance on the left. The offset applies to the shared section area. Keep the model position and the pitch of the separate fauna grids. The shared slot template also affects ordinary sections and fauna. Scaling a 104 × 104 icon down to 52 × 52 leaves 3 pixels of clearance above and to the left of the pointer tip.

## Preflight checks

1. Verify both descriptors, dependency order, path and ID. Compare other distributed files with 2.0.0. Check 43 unique sections across 13 types, 170 weapon slots, 22 sections with 80 A slots and a Colossus with no A slots.
2. Check GUI syntax and bindings against Proper 4K UI. Verify card row capacity and geometry for one, two and three sections at both screen heights.
3. Check centering and bounds for 1–125 positions, including 90 on a corvette and 115 on a Juggernaut. Verify room for the additional column starting at position 122. Do not add test sections to the game.

## In-game acceptance

The user checks at 100% on 3840 × 2400 and, where possible, 3840 × 2160.

1. Compare section lists before and after the edict. Check multi-row selection, red names and mixed standard and Soviet sections.
2. On a three-section ship, open Add Component. Check access to the first bow slot and the last stern slot. Install, replace and remove components in both grids. Check pointer accuracy, right-click cancellation and layout stability.
3. Check auxiliary slot 80 on a corvette and a Juggernaut, both platform sides, the Colossus and available citadels. Save and reopen a design, check the fauna tab where available and review new entries in `error.log`.
