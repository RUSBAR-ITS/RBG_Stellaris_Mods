# RB_ST_EXP 0.0.10 — Component icon under the cursor

## Contents

- [Change](#change)
- [Checks](#checks)

## Change

Approved addendum to the [11 × 11 grid specification](TZ_SECTION_GRID_11_EN.md#layout) for Stellaris 4.6.2 (`v4.6.*`). [Русская версия](TZ_GRABBED_ICON_RU.md)

Halve the width and height of the selected component icon under the cursor so that adjacent slots stay visible. This supersedes only the 0.0.8 requirement to preserve the size of the icon under the cursor.

In the [RB_ST_EXP designer](../../RB_ST_EXP/mod/interface/ship_designer.gui), change only the two layers of the `grabbed_icon` window. Set `scale = 0.5`, `orientation = center` and `centerPosition = yes` with zero offset for both `icon_bg` and `icon`. Use the same scale at every resolution. Keep the 48 × 48 window at its current position and retain `alwaysTransparent = yes` on both layers. The engine continues to select the slot under the cursor.

Preserve icon sizes in the picker, slots and right column, highlighting, grids and textures. Update both descriptors to 0.0.10, the changelog and the list of affected objects in both languages.

## Checks

Before launch, parse the interface file and compare both layers, their centre and scale against the original settings. A 58 × 58 texture should render at 29 × 29 in interface units. Verify that the remaining layout and mod files stay unchanged except for the version number.

In game, select a component from the left list. On a Soviet cruiser, check icon alignment with the highlighted slot while moving between adjacent positions, at the corners of the lower grid and on the top row. Check placement, repeated selection, right-click cancellation, a standard section and `error.log`.
