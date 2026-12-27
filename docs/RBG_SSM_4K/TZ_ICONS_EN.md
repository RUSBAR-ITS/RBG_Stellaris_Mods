# RBG_SSM_4K 0.0.22 — larger window, icons and full names

## Contents

- [Diagnosis](#diagnosis)
- [Proposed layout](#proposed-layout)
- [Checks](#checks)

**Specification · Approved** · [Русский](TZ_ICONS_RU.md) · [Standalone window](TZ_WINDOW_EN.md)

## Diagnosis

The screenshot of the Khamkad base shows blank spaces before names in both catalogs and the template composition. Resource icons and check marks remain visible. Version 0.0.21 checks the bindings of 82 variants for 77 designs, including conditional icons and reordered rows. The latest game log contains no errors loading those textures.

All 82 references resolve to 58 × 58 pixel images in vanilla and 104 × 104 pixel images in the active Proper 4K UI. Both dimensions of the fields are smaller than the 4K images. This could explain the missing icons. Confirmation requires an in-game check.

The 77 designs use 82 icon variants and 78 name keys. The width estimate resolves English localization, Russian translations in project priority order under `Localisation_Base` and vanilla Stellaris 4.6.2 Russian localization. The installed game supplies keys missing from the translation base. Using glyph advances for Proper 4K UI's `font_text_14`, the longest static Russian name measures about 623 pixels (Noto Sans, 23). English static names reach 373 pixels (Lato, 25). These estimates exclude engine rounding per glyph. The length of `sm_ideology_beacon_built` depends on the ideology name in the current game.

## Proposed layout

Increase the standalone window from 1188 × 1476 to **2016 × 1944** pixels at 100% UI scale. Open it at screen center regardless of the base window position. Use `orientation = center` and `origo = center` as in `interface/diplomacy_event_view.gui`. Retain header dragging, the original base as the data source and native closing behavior. The editor may overlap the base. Place template selection, creation, design status and the design check on one row below the header.

| List | Icon field, px | Current name width, px | New name width, px | Full rows before → after |
|---|---|---|---|---|
| Each catalog | 112 × 112 | 376 | 738 | 3 → 4 |
| Template composition | 112 × 112 | 311 | 896 | 5 → 5 |
| Construction estimate | No design icons | 432 | 900 | 3 → 4 |

Keep the existing font and name keys. Show static names in full and retain tooltips for dynamic and unusually long labels. Reference native textures with a single icon per row. Vertically align icons, text and controls. Arrange counters, ordering controls, skip reasons, totals, the visibility toggle and confirmation buttons across the new width. Center the unsaved changes prompt.

Keep all four scrollbars, wheel factor 16, separate graphics groups and native event bindings. Preserve filtering, ten templates with 300 positions each, order and installation rules. Update the generator, checks, documentation, build and local 4K descriptor. Leave regular SSM, ESS and playsets unchanged.

## Checks

- Check the initial top left at (912, 108) on 3840 × 2160 and (912, 228) on 3840 × 2400. Check access to the header, close button and both native options. Verify the location of the template switch prompt.
- Verify name widths, icon field dimensions, row boundaries, gaps between icons, text and controls and access to the last row. Preserve separate graphics groups with fewer than 1,024 elements each.
- Check icon bindings for all variants in both catalogs and the composition after filtering and reordering. Test both SSM builds and compare the 4K trial with the distribution.
- After restarting, the player uses a save copy to check Shipyard and Fleet Academy icons and full long names in both catalogs, the composition and estimate, including available lures and the beacon. Test window dragging, selection changes, group reordering and scrolling to the end. Save, reopen, test Cancel, Esc and the close button and review the latest `logs/error.log`.
