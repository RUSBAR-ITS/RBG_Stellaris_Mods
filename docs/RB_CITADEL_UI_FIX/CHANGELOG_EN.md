# RB Citadel UI Fix — changelog

## Contents

- [Version 0.0.2](#version-002)
- [Version 0.0.1](#version-001)

## Version 0.0.2

10 December 2026. Added a trial vertical offset for the “Select Design” window when building a Deep Space Citadel at an effective resolution of 1920×1200. The player reported the same behaviour at 3840×2400 and 200% scale. The `y = -900` offset did not solve the problem. The launch configuration listed patch 0.0.2 last. The run's `error.log` contained no parsing errors for the window. [Test procedure](TZ_0_0_2_EN.md#verification)

In the installed Stellaris 4.6.2 build, the megastructure selection handler creates `design_selection_window` and calls the routine that shows it. On first display, this routine reads both mouse coordinates, subtracts half the window size on each axis and passes the result to the window as a new position. The game's diagnostics distinguish raw mouse coordinates from coordinates converted for the GUI. The display routine reads the raw pair and omits the conversion used by the diagnostics for GUI coordinates.

The calculated test point on the citadel row is (960, 600) in pixels from the top-left corner of the 3840×2400 display. This point corresponds to the centre of a 1920×1200 interface when its coordinates are read as screen pixels. The resulting window position still needs an in-game check. Other players have also observed that scrolling the first list changes where the picker opens. [Player report](https://www.reddit.com/r/Stellaris/comments/1klvavt/)

## Version 0.0.1

10 December 2026. Anchored the centre of the “Select Design” window for Deep Space Citadel construction to the centre of the screen. The layout comes from UI Overhaul Dynamic for Stellaris 4.6.2. The [specification](TZ_0_0_1_EN.md#verification) describes the in-game test at 200% UI scale.

In the in-game test at 3840×2400 and 200% UI scale, the player initially could not see the design picker. The run configuration listed the patch last, after UI Overhaul Dynamic. The error log contained no GUI parsing errors. After dragging the first window towards the upper-left corner, the player saw the design picker's title bar at the bottom edge of the screen. The design list was still off-screen.
