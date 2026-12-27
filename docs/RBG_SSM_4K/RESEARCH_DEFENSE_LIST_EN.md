# SSM 4K — entries in the defense design list

## Contents

- [Red box and grouping](#red-box-and-grouping)
- [Yellow box and the class label](#yellow-box-and-the-class-label)
- [Blue box and the icon](#blue-box-and-the-icon)
- [Testing the options](#testing-the-options)

[Русский](RESEARCH_DEFENSE_LIST_RU.md) · [Specification 0.0.24](TZ_AUTO_DESIGNS_EN.md) · [Design research](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md) · [Shared group](RESEARCH_GROUPING_EN.md)

Reviewed Stellaris 4.6.2 (9281), Proper 4K UI (Workshop 3846408463) and SSM 4K 0.0.23 using player screenshots, game and mod files and static inspection of the installed game’s UI handling. Addresses are relative to the image base of this build. The proposed in-game experiments have not been run.

## Red box and grouping

In `interface/starbase_view.gui`, the `starbase_view_buildable_list_sublist_header` header and the `starbase_view_buildable_ship_list_entry` row are separate elements. For regular ships, the game checks hull type identity first (`0x16BFD30`, regular branch at `0x16BFEB5`). Header lookup uses the plural form through `0x174B9C0` and `0x4C66E0` with the `_plural` suffix. Comparison precedes text substitution.

- Setting `rbg_ssm_template_01_plural` to “Templates” leaves `rbg_ssm_4k_design_01` and the singular hull name intact. Identical translations still give each visible hull type its own collapse arrow.
- Regular platforms list multiple designs of one hull under one heading. For SSM, one shared hull with a distinct design per slot merits investigation. Simply changing `ship_size` would break the mod.
- A separate branch groups space fauna by `ship_category` (`0x16BFE20`). It requires the `is_space_fauna_ship` flag and changes icon handling. Setting `ship_category` alone is insufficient for regular platforms. Bioship family names also leave ordinary hull comparison unchanged.

SSM identifies each slot by `rbg_ssm_template_01` through `10`. Grants skip owned hulls and visibility requires exactly one matching design. The hull holds the purchase condition and `resources.category`. The `on_ship_built` handler selects the record by `is_ship_size`. A shared hull requires slot identification during grants, listing, price and duration calculations, queuing and completion. Whether this can be done before purchase is unconfirmed. In 0.0.23 only 01 is enabled for actual purchases.

## Yellow box and the class label

The game supplies a formatted string for the `type` field. Regular designs use `BUILDABLE_SHIP_NAME` with a `$TYPE$` substitution (`0x174AC10`, `0xC1CAB0`). The value in `localisation/english/main_2_l_english.yml` is `$TYPE$-class`. Both the game and Russian Localization Fix RE use `Класс «$TYPE$»` in `main_2_l_russian.yml`.

The `rbg_ssm_4k_design_01` key controls the substituted name. Replacing `BUILDABLE_SHIP_NAME` globally would affect regular designs, including platforms and ion cannons. No separate per-hull format was found for this regular row. Leave the shared key intact. Custom template naming is outside this investigation.

## Blue box and the icon

The `ship_type` field in vanilla and Proper 4K UI uses `GFX_ship_class_medium`. In the regular display path (`0x174AB50`, `0x1249320`) the game picks a frame number from the hull. All ten SSM hulls and `ion_cannon` set `ship_class_icon_frame = 26`. Changing the SSM number alone selects another existing icon. Replacing the artwork in frame 26 would also change the ion cannon.

In `interface/icons.gfx`, `GFX_ship_class_medium` and `GFX_ship_class_small` each have 70 frames. Every frame in both versions has visible pixels. The table gives single-frame sizes in pixels from the DDS headers.

| Sheet under `gfx/interface/icons/` | Stellaris | Proper 4K UI |
|---|---:|---:|
| `ship_classes_medium.dds` | 32 × 36 | 58 × 65 |
| `ship_classes.dds` | 24 × 27 | 43 × 49 |

A candidate for original artwork is a new frame 71 in matching sheets at both sizes. Shared sprite definitions must match the frame count. Preserve the appearance and numbering of frames 1–70. This affects shared UI resources and depends on mod load order. No independent per-hull texture path was found for this widget.

## Testing the options

1. [The shared group was rejected](RESEARCH_GROUPING_EN.md#decision). Each slot retains its own heading.
2. The [addition to specification 0.0.24](TZ_AUTO_DESIGNS_EN.md#template-icon) describes a dedicated frame 71 and checks of the other icons at both sizes.
3. The class label change was canceled. This investigation is closed.
