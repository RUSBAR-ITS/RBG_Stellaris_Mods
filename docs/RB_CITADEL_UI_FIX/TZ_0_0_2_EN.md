# RB Citadel UI Fix — specification 0.0.2

## Contents

- [Objective](#objective)
- [Proposed change](#proposed-change)
- [Verification](#verification)

## Objective

Approved for an in-game trial on 10 December 2026.

When building a Deep Space Citadel at 3840×2400 and 200% UI scale, the entire “Select Design” window should open in the centre. The player should immediately see the list and be able to select a design without dragging either window. In version 0.0.1, manually moving the first window revealed only the second window's title bar at the bottom of the screen. [Test record](CHANGELOG_EN.md#version-001)

## Proposed change

Test whether the game respects the vertical offset of the root `design_selection_window` when opening it from the megastructure list. In `interface/megastructure_selection.gui`, use `if_scaled_resolution` to apply an upward offset to this container at an effective resolution of 1920×1200. This condition also covers other combinations of display resolution and UI scale that produce the same effective size.

The first trial uses `x = 0 y = -900` in UI units. In these units the screen is 1200 high and the window is 600 high. The top of a centred window should be at 300. An upward offset of 900 tests the distance from the bottom edge to this position. The exact coordinate of the visible title bar was not measured. The picker's starting position with the first window in its default location is also unknown.

## Verification

1. Compare the GUI with version 0.0.1. Verify that the only layout change is the conditional position of the second window. Check its dimensions and the positions of its list and close button.
2. In the game, start construction with the first window in its normal position. At 3840×2400 and 200% scale, the expected bounds of the design window in screen pixels are (1320, 600) to (2520, 1800). Check that the list and close button are visible, select a design, close with Esc and reopen the picker.
3. If the list is still inaccessible, repeat the earlier test with the first window in the upper-left corner and compare the title bar position with version 0.0.1. If the title bar stays at the bottom with the first window in the same position, investigate a different placement mechanism before trying another numeric offset. Check the log for GUI errors.
