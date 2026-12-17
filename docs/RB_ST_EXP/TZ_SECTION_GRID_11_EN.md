# RB_ST_EXP 0.0.8 — 11 × 11 section grid

## Contents

- [Goal](#goal)
- [Layout](#layout)
- [Pre-launch checks](#pre-launch-checks)
- [In-game check](#in-game-check)

## Goal

Approved specification for Stellaris 4.6.2 (`v4.6.*`). [Русская версия](TZ_SECTION_GRID_11_RU.md) · [Cause of the position reset](VANILLA_CHANGES_EN.md#scroll-position-retention)

Show every slot in a section at once. The base grid has 11 columns and up to 11 rows. Slots stay in place when selecting, installing, replacing or removing a component. Preserve each section's slot count and order. Unused grid positions do not create additional slots.

## Layout

In the [designer](../../RB_ST_EXP/mod/interface/ship_designer.gui), set `min_component_slots` to `position = { x = 11 y = 11 }`. Set the initial `max_slots_horizontal = 11` on both grids in `section_instance_entry`. Keep `weapon_slots` and `utility_slots` as direct children of the section. Retain row-first filling, `CENTERED_UP_BY_LINE` at the top and `LOWER_LEFT` at the bottom. Center the entire lower grid and start a partial row on the left.

| Section width | Pitch of both grids | Slot window side | Element scale | Width of 11 columns | Initial lower grid X |
|---:|---:|---:|---:|---:|---:|
| 266 | 22 | 18 | 0.40 | 242 | 12 |
| 294 | 24 | 22 | 0.45 | 264 | 15 |
| 332 | 27 | 27 | 0.50 | 297 | 18 |

Use the same resolution profile for the slot window, its contents and grid pitch. The last row requires both a UI width of at least 2560 and a height of at least 1440. Keep the section dimensions, the section selector, spacing of 16 and vertical anchors. Align the center of both grids with the selector center to within half a UI unit.

In the shared `component_slot` template, halve the scale of `slot_bg`, `icon`, `component_slot_button`, `deselect` and `allowed`. This also affects vanilla sections and space fauna slots. Preserve the original textures, the pitch of the separate fauna grids, the component picker, the icon under the cursor and the required components column on the right.

Remove `horizontalScrollbar`, `smooth_scrolling`, `drag_scroll` and the dedicated drag background from regular sections. Remove the unused `rb_st_exp_section_scrollbar` definition from the release. Keep clipping and the hidden decorative grids. Leave other scrollbars, the UI Overhaul Dynamic dependency, the main RB_ST mod and gameplay definitions unchanged.

## Pre-launch checks

The [designer formula](../RB_ST/VANILLA_CHANGES_EN.md#dimensions-and-fill-order) gives a width of `max(11, ceil(N / 11))`. Expect eight rows of 11 plus two slots for 90 positions, and ten rows of 11 plus five for 115. At 121 positions the grid is full. Starting at 122, the engine adds a twelfth column automatically. The pitch leaves enough room for the previous 125-position test. Do not add test sections to the release.

Check syntax, bindings, removal of all references to the old scrollbar and preservation of unrelated UI. Calculate centers and bounds for 1–125 positions at all three widths, including the 11/12 and 121/122 transitions. Check the four vanilla corvette slots, 25, 90, 115 and 125 positions explicitly. On implementation, update both descriptors to 0.0.8, the changelog and the affected objects list in both languages.

## In-game check

1. At 3840 × 2400 and 200% UI scale, open a vanilla corvette and both Soviet sections. Check alignment, label legibility, access to outer slots and the absence of a scrollbar.
2. Check hover, click and highlight behavior at adjacent slot boundaries. Install, replace and remove components in both grids. Check the first and last slots, including the 80th A slot, and verify that nothing shifts after each action.
3. Check section switching, a ship with multiple sections, space fauna slots if available and `error.log`. Record which scenarios were tested.
