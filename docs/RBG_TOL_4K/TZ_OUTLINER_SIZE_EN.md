# Compact Outliner 4K 0.0.3 — Outliner sizing specification addendum

## Contents

- [Release scope](#release-scope)
- [Dimensions and fields](#dimensions-and-fields)
- [Layout bindings](#layout-bindings)
- [Verification](#verification)

## Release scope

Approved on 17 December 2026. [Русский](TZ_OUTLINER_SIZE_RU.md)

[Panel width and icons in 0.0.4](TZ_WIDTH_SHIPYARD_EN.md)

Widen the Outliner in the existing [Compact Outliner 4K](../../RBG_TOL_4K/mod/descriptor.mod) for Stellaris `v4.6.*`. Target 3840 × 2160 and 3840 × 2400 at 100% UI scale. Preserve the fonts, right edge and dependencies. The dimensions and template inventory below supersede the corresponding parts of the [original specification](TZ_EN.md). Preserve the [GUI fixes](../RBG_TO_4K/TZ_COMPACT_GUI_ERRORS_EN.md) from 0.0.2.

Update the [GUI](../../RBG_TOL_4K/mod/interface/zz_rbg_tol_4k_outliner.gui), [row and progress graphics](../../RBG_TOL_4K/mod/interface/rbg_tol_4k_outliner.gfx), both descriptors to 0.0.3, the guide, changelog, affected template inventory and Steam description in both languages. Keep the existing launcher path. Leave the playset, other mods and localisation untouched. Publishing is outside this task.

## Dimensions and fields

| Element at screen width 3840 | Previous | Target |
|---|---:|---:|
| Player and observer panel | 540 | 648 |
| List and background width | 515 | 623 |
| Standard row container width | 531 | 639 |
| Row and sector header height | 40 | 44 |
| Standard row background height | 38 | 42 |
| Group and Arkship header height | 50 | 55 |
| Status cell and icon | 27 × 27 | **35 × 35** |

Fit the main object icons on the left within **40 × 40**, preserving proportions. Align level badges and other overlays with the icons. Center them vertically on the visible background. Keep 5, 3 and 2 slots for planet, fleet and starbase statuses in single rows measuring 175, 105 and 70 respectively. Scale the sprites inside their cells. Preserve tooltips and hit areas.

Prioritize names when distributing the extra 108 pixels. Target field widths of 245 for fleet names, 230 for planets, 220 for shipyards, 208 for civilian ships and 211 for their type. Reserve space for fleet size, power, stockpiles and queues. Keep standard entries on one line and truncate long labels within their fields. Check that the Russian label for Science Ship fits. The longer Russian label for Construction Ship may be shortened.

## Layout bindings

Align tabs, panel opening and closing positions, nested lists, headers, selection and scrolling. At panel width 648 set the X position of the options and rearrangement windows to −666 for a gap of 18. Keep the 6192 threshold, wide panel width of 720 and list width of 695. Recalculate positions for the new heights and status cells in both layouts. Keep two lines of observer information.

Extend the existing 30 overrides with the Proper 4K UI templates `tabs_outliner_window`, `outliner_tab_window`, `observer_window_outliner`, `outliner_options_window`, `outliner_rearrange_window`, `fleet_status_entry` and `ai_fleet_status_entry`. Align dimensions, pitch and offsets in the existing `planet_or_starbase_status_entry` and seven status grids, including Arkships and waystations.

## Verification

1. Before launching, parse the GUI and GFX, verify bindings, three background frames and progress bars at 0%, 50% and 100%. Check both screen heights, the 6191 → 6192 transition, first and last entries, full status rows and queues with 6, 20 and 14 positions.
2. In game, the user checks “Авангард”, “Ударная группа”, civilian ship types and shipyard names. Check icons, numbers and long labels in Russian and English, object navigation, tabs, options, reordering, scrolling, collapsing and observer mode. Compare `error.log` with 0.0.2.
