# RBG_SSM_4K 0.0.23 — narrower window and name wrapping

## Contents

- [Size and placement](#size-and-placement)
- [Name wrapping](#name-wrapping)
- [Checks](#checks)

**Specification · Approved** · [Русский](TZ_WRAP_RU.md) · [0.0.22 layout](TZ_ICONS_EN.md)

## Size and placement

Reduce window width from 2016 to **1440 pixels**. Retain the **1944 pixel** height at 100% UI scale, screen centering and header dragging. Keep the original base as the editor's data source.

Preserve row heights, vertical list positions and 112 × 112 icon fields. Bring columns and controls closer together horizontally. Keep template selection, creation, status and design verification on one row. Fit the visibility toggle, totals, native choices and close button within the window. Keep the unsaved changes prompt centered.

| List | Name width in 0.0.22 | New width | Name field height | Full rows |
|---|---:|---:|---:|---:|
| Each catalog | 738 | 450 | 112 | 4 |
| Template composition | 896 | 450 | 112 | 5 |
| Construction estimate | 900 | 698 | 59 | 4 |

## Name wrapping

Set `multiline = yes` and `vertical_alignment = center` for module and building names. Keep left alignment, `font_text_14`, native keys, conditional names and tooltips. Short names stay on one line. The engine wraps longer names at word boundaries. Reserve space for three lines in the catalogs and composition. Keep a wide estimate column to fit static names on one line. Leave icons, quantities and controls on a single line.

The native `interface/anomaly_view.gui` uses `multiline`. In the installed Stellaris 4.6.2, the `effectButtonType` handler handles `effect` separately and delegates other properties to `buttonType`, which recognizes wrapping and vertical alignment. In-game rendering determines the actual line breaks.

Proper 4K UI font metrics give approximately 96 pixels for three Russian lines and 90 for English. In a 450-pixel field with a 24-pixel allowance, the model fits all 77 static names into at most two lines. The length of `sm_ideology_beacon_built` depends on the current ideology.

Keep four scrollbars, wheel factor 16, the control count, separate graphics groups, ten templates of 300 positions each and existing order rules. Update the generator, checks, documentation, SSM 4K build and local descriptor. Leave regular SSM, ESS and playsets unchanged.

## Checks

- Verify initial placement at (1200, 108) on 3840 × 2160 and (1200, 228) on 3840 × 2400. Check the header, prompt, controls, headings, rows, totals and scrollbar clearance.
- Validate wrapping and field sizes for the 77 catalog rows, 77 composition rows and 77 estimate rows. Check Russian and English widths, including long names and extreme counter values. Check for overlaps, graphics group limits, both SSM versions and parity between trial and distributed builds.
- After restarting, the player checks a save copy with the short Shipyard label, a long available lure or Nebula Refinery name and available conditional names. Check icons, wrapping without clipping, tooltips, reordering, scrolling to the end, template switching, saving, closing and the latest `logs/error.log`.
