# RB_ST_EXP 0.0.6 — Section grids and scrollbar thumb

## Contents

- [Results for 0.0.5](#results-for-005)
- [Interface changes](#interface-changes)
- [Position retention](#position-retention)
- [Checks](#checks)

## Results for 0.0.5

Approved specification for Stellaris 4.6.2 (`v4.6.*`). [Русская версия](TZ_SECTION_SCROLL_FIX_RU.md) · [Previous specification](TZ_SECTION_SCROLL_EN.md) · [Implementation and calculations](VANILLA_CHANGES_EN.md#centering-and-scrolling)

The screenshot shows the standard Interceptor at 3840 × 2400 and UI scale 2, with three upper slots and four lower slots. The player reports that the thumb starts in the intended position. Installing a component sends it back to the start. The player cannot drag it. Two quick clicks on the thumb move it all the way to the left. Only the left arrow is visible and it does not respond to clicks. The session log contains no section GUI loading errors.

The gray outlines come from two static 5 × 2 images in UI Overhaul Dynamic. At this resolution the lower image sits 13 UI units (26 screen pixels) to the left of the upper image. The section selector is centered at X = 132 in a window whose center is at 147. This screenshot does not establish whether the outer columns of the Soviet section are accessible.

## Interface changes

Limit edits to `section_instance_entry` in the [designer](../../RB_ST_EXP/mod/interface/ship_designer.gui) and [its scrollbar](VANILLA_CHANGES_EN.md#centering-and-scrolling). Keep direct grid bindings, slot pitches, fill order, five rows, the 25-column limit and independent section scrolling.

1. Center `change_section` in the window at opening. For window widths 266, 294 and 332 and button widths 204, 224 and 224, set X to 31, 35 and 54 respectively. The title moves with the grids when scrolling.
2. Hide both decorative 5 × 2 backgrounds with `GFX_invisible`. Keep the outlines of all real slots, including empty ones. Five fixed background columns cannot align with both five and eighteen centered grid columns. The standard corvette uses the first four positions in a five-column lower grid. The center of the Soviet grid falls between columns 9 and 10.
3. Remove both direction buttons and their hit areas. Replace the round marker with the 86 × 16 horizontal thumb `GFX_ui_horizontal_scroll_slider` and use `GFX_ui_horizontal_scroll_bg` for the track. Reference both resources from the existing UI Overhaul Dynamic dependency. Keep `startValue = 0` and wheel scrolling.
4. Test dragging with a background and track that pass mouse input through. Keep the entire thumb width interactive. A single or double click without movement should preserve the position. If the engine requires an interactive track, test its behavior outside the thumb separately. A jump to the left when pressing the thumb is a failure.

## Position retention

Adding a component marks the section list for an update. Rebuilding the list creates new instances of `section_instance_entry` with their own scrollbars. Each new container starts at zero offset. Changing the constant `startValue` cannot restore the previous position.

Test position retention separately when selecting a slot, installing, replacing and removing a component. Each action should leave the same column at the same point in the window. If rebuilding resets the position, keep this issue open. No way to pass the previous offset to a new instance has been identified in the 4.6.2 layout. Switching to a shared ship-wide scrollbar would affect adjacent sections and requires a separate decision.

## Checks

- Before launch, check GUI syntax, assets, scope and centers at all three widths. Check layouts for 4, 25, 90, 115 and 125 positions, thumb width and available travel. At release, update both descriptors, the changelog and the list of affected objects.
- In game, check the standard corvette and both Soviet variants. Verify the title, real empty slots, starting position and absence of extra frames and arrows. Check for empty travel on compact sections.
- At a quarter and three quarters of travel, test single clicks, double clicks and dragging from both ends and the middle of the thumb. Reverse direction, release and grab again. Test the wheel and access to the first and last S and A slots, including the 80th A.
- Away from the center, test each component action and closing the panel. Check the neighboring section on a multi-section design. Review `error.log`. Record successes and failures separately for each action.
