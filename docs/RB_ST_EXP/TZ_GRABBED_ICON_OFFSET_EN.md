# RB_ST_EXP 0.0.11 — Component icon above and to the left of the pointer tip

## Contents

- [Icon position](#icon-position)
- [Checks](#checks)

## Icon position

Approved addendum to the [0.0.10 specification](TZ_GRABBED_ICON_EN.md) for Stellaris 4.6.2 (`v4.6.*`). [Русская версия](TZ_GRABBED_ICON_OFFSET_RU.md)

Place the selected component icon above and to the left of the arrow tip. Leave a small gap between the bottom right corner of the icon and the tip. The tip stays visible and points to the selected slot. Keep the icon at half size.

In the [designer](../../RB_ST_EXP/mod/interface/ship_designer.gui), change only `position` on `grabbed_icon/icon_bg` and `grabbed_icon/icon` to `{ x = -16 y = -16 }`. Both layers retain their common centre, `scale = 0.5` and `alwaysTransparent = yes`. Keep the 48 × 48 window, cursor, highlighting and grids in place. Update both descriptors to 0.0.11, the changelog and the list of affected objects in both languages.

The hotspot of `gfx/cursors/normal.cur` is at the top left corner (0, 0). For a 29 × 29 icon, the bottom right corner will be at (−1.5, −1.5) relative to the previous centre. The calculated gap on each axis is 16 − 14.5 = 1.5 interface units. Check the position of the tip relative to the window in game.

## Checks

Before launch, parse the layout, check both layer positions and confirm that only two interface lines changed. Verify both descriptors and confirm that the rest of the mod is unchanged.

In game, point at adjacent and outer slots in both grids. Check that the entire icon appears above and to the left of the tip, including at the first slot in the top row. The highlight should remain visible under the tip and the component should go into the indicated slot. Check right-click cancellation and `error.log`.
