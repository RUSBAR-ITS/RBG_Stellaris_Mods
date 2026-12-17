# Compact Outliner 4K 0.0.4 — panel width and icon sizes

## Contents

- [Scope](#scope)
- [Panel width](#panel-width)
- [Object and button icons](#object-and-button-icons)
- [Verification](#verification)

## Scope

Approved on 18 December 2026. [Русский](TZ_WIDTH_SHIPYARD_RU.md)

Widen the Outliner by a further 20% from [version 0.0.3](TZ_OUTLINER_SIZE_EN.md) and enlarge icons for shipyards, starbases, waystations and their networks, sectors, colonies, sector management and settings buttons, and army types. Keep the 37 templates, standard row height of 44, background height of 42, 35 × 35 status slots, fonts and right edge of the panel. Target 3840 × 2160 and 3840 × 2400 at 100% UI scale.

After approval, update the [GUI](../../RBG_TOL_4K/mod/interface/zz_rbg_tol_4k_outliner.gui), [GFX](../../RBG_TOL_4K/mod/interface/rbg_tol_4k_outliner.gfx), both descriptors to 0.0.4 for Stellaris `v4.6.*`, guide, changelog, template inventory and Steam description in both languages. Keep the dependencies and launcher path. Leave the playset, localisation and other mods untouched. Publishing is outside this task.

## Panel width

Round the increase to whole UI units. Apply the same 20% increase to the wide layout so the panel continues to grow at the 6192 threshold.

| Element | Below 6192 | From 6192 |
|---|---:|---:|
| Player and observer panel | 648 → 778 | 720 → 864 |
| List, background and progress bar | 623 → 753 | 695 → 839 |
| Standard row container | 639 → 769 | 711 → 855 |
| Group and Arkship headers | 630 → 760 | 702 → 846 |
| Options and sorting window X position | −666 → −796 | −738 → −882 |

Keep the gap of 18 between the panel and the options and sorting windows. Align tabs, opening and hiding positions, nested lists, selection and scrolling. Preserve the sizes of tab cells, numeric fields, stockpiles and queues. Reserve room for secondary labels in the wide layout.

At a screen width of 3840, widen fleet names from 245 to 375, planet names from 230 to 360 and shipyard names from 220 to 345. Widen civilian ship names from 208 to 265 and ship types from 211 to 284. The Russian Construction Ship label measures about 268 in the target font. Truncate longer labels within their fields.

## Object and button icons

The table gives visible artwork dimensions at 100% UI scale. For comparison, measure the bounds of pixels with an alpha value of at least 50 out of 255. For clipping checks include the entire outline with nonzero alpha. Allow 1 pixel of rounding within the available space. Preserve aspect ratios, frame order and engine selection of frames.

| Element | Artwork in 0.0.3 | Target for 0.0.4 |
|---|---:|---:|
| Starport in shipyard and starbase groups | 27 × 14 | 36 × 19 |
| All 16 station frames, longer side | 14–37 | 36–37 |
| First tier waystation | 18 × 29 | 22 × 36 |
| Waystation network | 28 × 29 | 35 × 36 |
| Sector header icon | 31 × 31 | 33 × 33 |
| Cycle sector colonies | 31 × 20 | 36 × 23 |
| Manage sector | 16 × 16 | 32 × 32 |
| Sector settings | 17 × 17 | 32 × 31 |
| Army types, longer side | 12–20 | 22 |

**Stations.** Proper 4K UI supplies `GFX_starbase_outliner` with frames measuring 59 × 67. The second frame (`starbase_starport`) contains artwork measuring 45 × 24. A uniform scale of 0.80 would clip frames 10–12. Fit each frame using its own margins, keeping the outline inside 38 × 40. Preserve the largest frame’s size. Apply this to the left icon of shipyards, starbases, Arkship starbases, waystations and the megastructure icon when it uses this texture. Preserve dynamic sprite substitution by the engine. For shipyards, set the centre to (25, 21) and start the name at X = 54. Adjust `GFX_waystation_network_outliner` separately. Check the stockpile collection overlays. Keep the station count icon and queue indicators unchanged.

**Sectors.** Enlarge `sectors` and `cycle_colonies`. Keep a gap before the name. Enlarge the artwork on `manage_sector` and `settings` in all 3 frames of each button. Keep the 36 × 36 hit areas, centre spacing of 44 and gap of 8. Tooltips and click actions must remain independent.

**Armies.** Fit all 17 frames of `GFX_army_icons` in `outliner_army_type_entry_window`. Keep the artwork and outline within 25 × 25 centred at (13, 18). Preserve the entry width of 58, counter start at X = 27 and counter width of 31. Leave construction queue icons unchanged.

**Scope limits.** Use local `GFX_rbg_tol_4k_*` definitions referencing the existing textures. Where GUI scaling is insufficient, local `gfx/FX/rbg_tol_4k_*.shader` files may adjust the artwork within each frame. Prevent sampling of adjacent frames. Preserve highlighting and disabled states. Leave shared game sprites and shaders untouched. Do not bundle textures supplied by dependencies. Keep the existing sizes of planet, fleet, faction and status icons.

## Verification

1. Parse GUI and GFX, compare bindings with 0.0.3. Check both target heights, the 6191 → 6192 transition, spacing, statuses, backgrounds, progress and queues of 6, 20 and 14 items. Check Russian and English labels, descriptors and documentation.
2. Check the sizes and margins of all 42 frames. The total covers 16 station frames, 17 army types, 6 sector button frames and 3 individual images for the network, sector and colonies. Check outline bounds, separation of button hit areas and space for 3 army types with counters. Geometry calculations cannot confirm in-game rendering.
3. In game, the user checks Deneb station before and after upgrading, an orbital ring, a citadel, waystations, an Arkship and a megastructure when available. Check frame changes, army types, labels, hover and click behaviour at sector button edges, tooltips and navigation. Compare tabs, settings, sorting, scrolling, collapsing, observer mode and `logs/error.log` with 0.0.3. If shaders are used, check loading and rendering.
