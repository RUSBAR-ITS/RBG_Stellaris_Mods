# Soviet Technologies 2.0.3 ship design name input specification

## Contents

- [Observations](#observations)
- [Change](#change)
- [Verification](#verification)

## Observations

Approved on 18 December 2026. [Русский](TZ_DESIGN_NAME_INPUT_RU.md)

Version 2.0.2 widened the [label in the bottom strip](TZ_DESIGN_CARDS_EN.md). The right-hand field `ship_designer.controls.rename_box` stops accepting input after “Адмирал Нахи”. The player confirmed that more narrow letters fit than wide letters.

Both Stellaris and Proper 4K UI set `NInterface.SHIP_NAME_CAP_LENGTH = 175` in `unchecked_defines/00_interface.txt`. The Russian font size increased from 13 to 23 pixels. Noto Sans metrics give 163 pixels for “Адмирал Нахи”, 180 for “Адмирал Нахим” and 207 for the full name. This threshold matches the observation. Its effect on design names needs an in-game test.

## Change

Add `RB_ST/mod/unchecked_defines/rb_st_ship_name_width.txt` with a single override setting `NInterface.SHIP_NAME_CAP_LENGTH` to 297 to match the label width. This interface setting is global and may also affect fleet names at all resolutions. Preserve `SHIP_NAME_SIZE_MAX`, fonts, layout and other settings. Update both descriptors and documentation to 2.0.3. Keep `supported_version="v4.6.*"`, dependencies, path and Workshop ID unchanged.

## Verification

- Verify the single override, check that all previously shipped files except the descriptor version are unchanged and measure the [29 names](../game_docs/FLEET_TYPES_RU.md) against the 297-pixel limit.
- After restarting at 3840 × 2400 or 3840 × 2160 and 100% UI scale, the player enters “Адмирал Нахимов” and “Маршал Рокоссовский” on temporary designs. Check saving, reopening and the labels in the strip. Also test renaming a fleet and inspecting its name in the outliner.
- If the input limit stays the same, record the result and reassess the hypothesis before making further changes.
