# RBG_SSM_4K 0.0.15 — crash when opening a starbase

## Contents

- [Diagnosis](#diagnosis)
- [Changes](#changes)
- [Checks](#checks)

**Specification · Approved** · [Русский](TZ_GROUP_ROWS_RU.md) · [Catalogue](../RBG_SSM/TZ_CATALOG_EN.md)

## Diagnosis

On 26 December 2026 at 15:01:24 Stellaris 4.6.2 reported an access violation when opening a starbase or the editor. The report records 25 mods including SSM 4K and Leader Editor 4K. The log contains no Leader Editor error. The diagnosis applies to this crash.

The dump shows a worker processing GUI elements. In a group of 1,463 elements the first 1,024 follow a repeating sequence of 19 types. The 0.0.14 composition list `rbg_ssm_groups` matches that sequence. Each row contains 11 buttons, eight with text. All 77 rows share the same parent. The estimates for modules, buildings and the completion preview are 132, 385 and 462 respectively. Exceeding the group capacity while processing the composition is the most likely cause. In-game testing must confirm the diagnosis.

The player also reported empty space after the last row, a thumb in an empty list and no wheel response. Each SSM list preallocates the maximum number of buttons with visibility conditions. Each background has `alwaysTransparent = yes`. The dump does not show how the game recalculates height when buttons disappear or routes wheel events.

## Changes

- In `RBG_SSM_4K`, group composition elements by column. Move the index, icon, name and slot into one nested `rbg_ssm_group_labels` without its own scrolling or clipping. Align its top with the content origin and keep its height within the viewport. Keep row frames and actions in the parent list. Estimated element counts are 848 and 616. Preserve all button coordinates including rounding at 1.8 scale. Avoid fixed windows spanning all 77 rows.
- For modules, buildings, composition and completion preview, enable `autohide_scrollbars = yes` and keep the thick thumb, viewport clipping and smooth scrolling. Allow the background to receive input and set `scroll_wheel_factor` following `interface/galaxy_view.gui`. Decorative elements with no action or tooltip should pass input through. Keep the refresh button accessible after switching bases and preserve tooltips.
- Hide bars when empty or short. On overflow the wheel and thumb should control only the targeted list. The range should reflect visible rows. Removal, template changes, filtering and base changes must not leave the viewport past the final row. A closed SSM editor must not obstruct the interface.
- Preserve 77 groups, 100 positions, visibility conditions, effects, quotes, localisation and record format. Keep the ESS 4K base. Leave regular SSM, both Leader Editor editions, playsets and saves unchanged.
- Update the generator and verifier. Rebuild 4K and update the version and existing launcher entry to 0.0.15. Update documentation and changelogs. Publication is excluded.

## Checks

1. Estimate direct elements per container including text labels for the four lists and the nested area. The check must reject the old flat group and accept the new structure with headroom below 1,024. Verify all 77 rows, coordinates, bindings, dimensions and scroll settings. Check geometry for zero rows, an exact fit, the first extra row and the final row.
2. Run the standard 4K checks and repeat the build. Only the starbase window and the descriptor version may differ from 0.0.14 in the mod package.
3. After a restart, use a copy of the same save. Reopen the starbase and editor several times. Check all four lists with empty, short and long templates. Test wheel input over the background, text and buttons, thumb dragging to the bottom, excess scroll after removal and filtering, switching bases, counters, reordering and saving. Close the editor and check input behind the former panel. Check the fresh error log. If hidden rows still count, record the result for a separate decision before changing list mechanics.
