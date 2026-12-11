# RB_ST — ship designer section scrolling experiment

## Contents

- [Purpose of the experiment](#purpose-of-the-experiment)
- [Checking slot binding and scroll range](#checking-slot-binding-and-scroll-range)
- [In-game checks and decision](#in-game-checks-and-decision)
- [Scroll range and spacing adjustments](#scroll-range-and-spacing-adjustments)

## Purpose of the experiment

Experiment approved for RB_ST 0.0.5. Test whether the player can see five columns each from the bow, core and stern side by side and scroll each section independently. Moving the core scrollbar should expose the remaining A columns while the bow and stern stay in place. The horizontal axis follows the layout the game already builds for these 50 slots. The original vertical scrolling requirement is documented separately. [Corvette specification](TZ_EN.md) · [Battleship test result](TZ_BATTLESHIP_SECTIONS_EN.md#in-game-result)

## Checking slot binding and scroll range

Test `horizontalScrollbar` on UI Overhaul Dynamic's existing `containerWindowType` named `section_instance_entry`. Keep `utility_slots` and `weapon_slots` as direct child grids. Use `unlimited_use_actions_row` in `interface/discoveries_view.gui` as a reference. Its `right_horizontal_slider_thick` has a draggable thumb and built-in buttons for both directions.

First check whether the window accounts for the actual width of ten columns. The lower grid declares 100% width and zero height. The designer centers the live cells, moving the left edge outside the section as the grid grows. If the scrollbar stays hidden or one end is unreachable, an explicit content width in a diagnostic run can distinguish a scroll range issue from a lost slot binding. Small ships must not gain an empty scrolling area.

## In-game checks and decision

- At 3840 × 2400 and 200% UI scale, scroll each battleship section to both ends. Click the first and tenth columns at the respective limits. Fit an appropriate S, A or L component in the selected section and verify that the components at the ends remain fitted after reopening the design.
- Leave the core scrolled to the right, move the pointer across both boundaries and select a slot in a neighboring section. All three views must retain their positions. Neighboring sections must neither cover a visible cell nor receive its click.
- Test the section selector and upper weapon slots at both scroll limits. They belong to the same window. Acceptance requires them to stay in place and accept clicks. Switch from the battleship to a stock corvette and check that the initial position is restored and that there is no empty scroll range. Verify that all 25 lower Juggernaut slots remain accessible without scrolling.
- On the Soviet Interceptor, verify access to both ends of its nine columns and fit both S and A components within the same section.
- If the window cannot scroll the lower slots independently of the upper controls, investigate section selection by click separately. Bow, Core and Stern tabs require a binding to a specific section of the design being edited, selection that persists when the pointer moves, and access to that section's live slots. The existing `change_section` button opens the section replacement dialog. A suitable tab handler has yet to be identified in the inspected designer layout.

## Scroll range and spacing adjustments

The player confirmed horizontal scrolling in 0.0.5. The start of the lower grid remained out of reach at the left stop. On the battleship, adjacent section views touch and the scrollbar thumbs run along the bottom edges of the cells.

For the 0.0.6 experiment, account for ten columns when declaring the left bound, widen each section slightly, leave a gap between sections and raise the lower slots above the track. All cells in a stock section with up to 25 slots should be accessible from the starting position. At the player's request, try moving the section name with its own content. The name button must remain available for section replacement.

At 200% UI scale, check all five bottom-row S slots on the Soviet Interceptor at the left stop and the last A at the right stop. On the battleship, mark the first and tenth columns of each section with suitable components. Move the core thumb from end to end, inspect the three titles and marked slots, then save and reopen the design. Check for empty scroll travel on a stock corvette and the Juggernaut.
