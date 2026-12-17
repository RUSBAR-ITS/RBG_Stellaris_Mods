# RB_ST_EXP 0.0.7 — Dragging a section by its background

## Contents

- [Experiment scope](#experiment-scope)
- [Preflight checks](#preflight-checks)
- [In-game check](#in-game-check)

## Experiment scope

Approved specification for Stellaris 4.6.2 (`v4.6.*`). [Русская версия](TZ_SECTION_DRAG_SCROLL_RU.md) · [Mouse input analysis](VANILLA_CHANGES_EN.md#standalone-slider-and-section-offset)

Check whether holding the left mouse button on a free area of the background moves a wide section at 200% UI scale. The only GUI change from 0.0.6 is to set `drag_scroll = yes` on `section_instance_entry` in the [designer](../../RB_ST_EXP/mod/interface/ship_designer.gui).

Keep the `GFX_invisible` background, initial centering, direct `weapon_slots` and `utility_slots` bindings, wheel input and the [section scrollbar](VANILLA_CHANGES_EN.md#centering-and-scrolling). Keep thumb handling unchanged. Retaining the offset when installing a component is deferred. Do not add control windows.

## Preflight checks

Check GUI syntax, a single occurrence of the option in the section, absence of a conflict with moving the window and unchanged remaining layout. Check the drag calculation at 100% and 200%, both edges and return to zero. Update both descriptors to 0.0.7, the changelog and the affected objects list in both languages.

## In-game check

1. At 3840 × 2400 and 200%, open a Soviet corvette. Verify that the initial center lies between columns 9 and 10. Start within the section width between the upper and lower grids, away from slots, the header and the scrollbar.
2. Press and release without moving. Then drag left and right, release and grab the background again. Content should follow the mouse while the thumb moves in the opposite direction. Note any model rotation or lack of response.
3. Reach columns 1 and 18 in several movements. Cross the center slowly in both directions. Separately check stopping exactly at the center where the calculation indicates a possible skipped update.
4. Check slot access in both grids, section selection, the wheel and absence of excess travel on a regular corvette. Check `error.log`. Success means controlled background dragging without jumping to an edge or losing access to slots.
