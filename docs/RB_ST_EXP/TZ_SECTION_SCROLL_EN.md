# RB_ST_EXP 0.0.5 — Section centering and scrolling

## Contents

- [Goal and scope](#goal-and-scope)
- [Section behavior](#section-behavior)
- [Experiment steps](#experiment-steps)
- [Preflight checks](#preflight-checks)
- [In-game checks](#in-game-checks)

## Goal and scope

Approved specification for Stellaris 4.6.2 (`v4.6.*`). [Русская версия](TZ_SECTION_SCROLL_RU.md) · [Implementation and calculations](VANILLA_CHANGES_EN.md#centering-and-scrolling)

When a design opens, the player sees the middle of each section. The player can grab any part of the scrollbar thumb and drag it smoothly in either direction. The selected area stays visible while the player installs components.

Limit changes to the standard `section_instance_entry` in the [RB_ST_EXP ship designer](../../RB_ST_EXP/mod/interface/ship_designer.gui) and its own horizontal scrollbar. Keep the [0.0.4 sections and settings](TZ_CORVETTE_SECTIONS_EN.md), UI Overhaul Dynamic dependency and launcher path. Update both descriptors, the changelog and the affected objects list during implementation. Leave the main RB_ST mod, shared styles, planet and starbase views, ship size list, build queue and design list unchanged.

## Section behavior

| Action | Expected result |
|---|---|
| Open a design or replace a section | Both grids share the vertical centerline of the section window. Where scrolling is possible, the thumb sits halfway along its travel. Replacing a section affects only that section. |
| Press the thumb without moving the mouse | Both the content and the thumb stay put, including when pressed near either end of the thumb. |
| Drag and release the thumb | The grab point follows the pointer within the travel limits. The player can stop between the ends, reverse direction and grab the thumb again without a jump. |
| Select a slot, install, replace or remove a component, close the selection panel | The position persists while the section stays the same. Recentering when ship stats update counts as a failure. |
| Scroll one section using the wheel, buttons or mouse | Neighboring sections hold their positions. Both edges are reachable. The title and both grids move together. |
| Open a compact section | All slots are accessible immediately. Empty columns add no travel. |

Center each grid according to its actual layout. The three upper slots on a Soviet corvette should be symmetric about the middle of the window. Its 90 lower positions occupy 18 columns, with the midpoint between columns 9 and 10. For 115 positions the calculated midpoint is column 12 of 23. The 25-column limit reserves space. It does not determine each section's center.

## Experiment steps

1. Keep `horizontalScrollbar` on the container. Define a dedicated `extendedScrollbarType` named `rb_st_exp_section_scrollbar` in `interface/rb_st_exp_section_scrollbar.gui`. Bind it only to `section_instance_entry`. Keep `weapon_slots` and `utility_slots` as direct children. Extra nesting broke the slot bindings in an [earlier RB_ST experiment](../RB_ST/VANILLA_CHANGES_EN.md#dimensions-and-fill-order).
2. To investigate dragging, compare `right_horizontal_slider_thick` in `interface/ui_overhaul_qhd-gfx/ui_overhaul_qhd_scrollbar.gui` with the vanilla `bottom_horizontal_slider` in `interface/core.gui`. Use the vanilla transparent background, separate track and thumb as a reference. Retain both directional buttons. Check that the draggable area matches the visible thumb. Test the effect of `smooth_scrolling` separately if needed. The build queue provides a behavioral reference. Its `smoothListBoxType` uses a different scrollbar type.
3. Account for the designer's existing grid width calculation when testing alignment. Try `CENTERED_UP_BY_LINE` for the incomplete upper row as used in `fixed_components_slots` in the vanilla `interface/ship_designer.gui`. Test `CENTERED_DOWN` for the lower grid while preserving bottom-up slot order. Avoid applying the offset twice. Keep the section selector, clipping, spacing of 16 and the 25-column range.
4. Check how the container handles `startValue` when creating and recalculating its scroll area. The midpoint is halfway between the actual travel limits. A value of `50` alone does not establish 50%. If the engine resets the position or lacks relative positioning, record the limitation and the result for each action. Avoid using empty columns or a fixed offset for one corvette to simulate centering.

## Preflight checks

Check GUI syntax, a single definition and binding for the new scrollbar, sprite references and both grid bindings. Compare the changes with 0.0.4 and check both descriptors. For cell pitches of 44, 49 and 56, calculate the center and edge reachability for 4, 25, 90, 115 and 125 positions. Check both documentation languages. Geometry calculations cannot verify mouse handling in the engine.

## In-game checks

For testing, the user loads UI Overhaul Dynamic followed by RB_ST_EXP with the main RB_ST mod disabled. Record resolution and interface scale. Start at 3840 × 2400 and 200% if available.

1. Open the standard corvette and both Soviet variants. Compare alignment, starting position and any empty travel. Open the section replacement list and dismiss it without selecting a section. The position should persist.
2. Move the thumb to roughly one quarter and three quarters of its travel. Test a stationary press, slow dragging from the left, middle and right of the thumb, reversing direction, releasing and grabbing again. Distinguish a track click from a thumb press.
3. Check the wheel and both directional buttons. Fill the first and last S and A slots, including A slot 80. Replace and remove a component away from the center. Record which action triggers any reset.
4. Check section independence on an available multi-section design. Save and reopen the design, check the components and initial centering, and inspect `error.log`.
5. Evaluate centering, dragging and position retention separately. Passing one test does not establish that the others pass.
