# Soviet Technologies 2.0.2 ship design card specification

## Contents

- [Scope](#scope)
- [Card dimensions](#card-dimensions)
- [Checks](#checks)

## Scope

Approved on 18 December 2026. [Русский](TZ_DESIGN_CARDS_RU.md)

Amend the [2.0.1 specification](TZ_PROPER_4K_UI_EN.md#designer-and-section-selection) only where it preserves the original dimensions of existing design cards in the bottom strip. Edit only `ship_design_entry` in the [ship designer](../../RB_ST/mod/interface/ship_designer.gui). Target 3840 × 2160 and 3840 × 2400 at 100% UI scale. Set both descriptors to 2.0.2 and retain the dependencies, path, Workshop ID and `supported_version="v4.6.*"`.

## Card dimensions

Use the same screen width breakpoint as `designs_list` (`min_width = 3456`). Keep the 2.0.1 layout below it. Apply the following dimensions in pixels from 3456 upwards, including the 4608 branch.

| Element | Width in 2.0.1 at 3840 | New width | Height at 3840 |
| --- | ---: | ---: | ---: |
| Card | 252 | 360 | 200 |
| Design name `label` | 189 | 297 | 108 |
| Preview `render_target` | 248 | 356 | 86 |
| Selection frame `selected` | 270 | 378 | 180 |
| Click area `button` | 256 | 364 | 166 |

Preserve all heights and offsets, including the 101-pixel preview height from 4608 upwards. Keep `font_text_14` (23 pixels in Russian), the right-aligned delete button and the 16-pixel gap between the name field and the button. Preserve the auto-design label, status icons, class headers, New Design button and horizontal scrolling. A 2736-pixel strip fits up to seven full cards instead of ten when excluding headers and the New Design button.

## Checks

- Verify GUI structure, dimensions on both sides of the 3456 and 4608 breakpoints, margins, versions and integrity of the rest of the package.
- Measure the [29 design names](../game_docs/FLEET_TYPES_RU.md) with the Russian font. Both “Адмирал Нахимов” and “Маршал Рокоссовский” must fit on one line.
- At both target resolutions, the player checks names, previews, clicks near both card edges, highlighting, icons and scrolling to the last card. Test the delete control on a temporary design.
