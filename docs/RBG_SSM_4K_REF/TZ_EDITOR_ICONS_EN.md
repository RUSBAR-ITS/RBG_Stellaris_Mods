# RBG_SSM_4K_REF — defense and reserve icons

## Contents

- [Scope](#scope)
- [Defense icons](#defense-icons)
- [Eight reserve textures](#eight-reserve-textures)
- [Generation and verification](#generation-and-verification)
- [In-game acceptance](#in-game-acceptance)

[Русский](TZ_EDITOR_ICONS_RU.md) · **Approved on 29 December 2026** · REF baseline `0.0.34` · Stellaris `v4.6.*`

## Scope

Change how the two design types appear in the [defense catalog](TZ_DEFENSE_CATALOG_EN.md) and how REF generates icons for the 30 internal resources in the [editor specification](TZ_EDITOR_FIXES_EN.md). Preserve the separate design groups, ordering, prices, quantities, reserve keys and order locks. Each template keeps its own balance even when icons share a texture. Leave other mods and game files unchanged.

## Defense icons

Show the white symbols from the native defense design list in both catalog columns and in the template composition. In the [defense bindings](../../Instruments/RBG_SSM/ref_ui/defense_bindings.py), replace the technology illustrations with direct frame references to `GFX_ship_class_medium` from `interface/icons.gfx`. The game uses this sprite in `starbase_view_buildable_ship_list_entry` in `interface/starbase_view.gui`. Leave the sprite sheet in the game.

| Type | REF code | One-based frame |
|---|---:|---:|
| Defense platform, `military_station_small` | 1 | 27 (shield) |
| Ion cannon, `ion_cannon` | 8 | 26 (cannon) |

In the composition, select the frame by the design type in each row. Center it in the existing field without clipping or distortion. Preserve disabled shading and button hit areas.

## Eight reserve textures

**Amendment for 0.0.37 on 29 December 2026.** Restore files named after each resource following the vanilla comparison. All 27 resources in `common/strategic_resources/00_strategic_resources.txt` have individual DDS pairs. The definitions contain no shared texture path.

Use two 34 × 34 variants of the [original lock artwork](../RBG_SSM_4K/artwork/rbg_ssm_4k_reserve.png). For each of the 30 keys `R`, generate a color `R.dds` and a grayscale `R_grey.dds` in `gfx/interface/icons/resources/`. Point the `GFX_resource_`, `GFX_text_resource_` and `GFX_text_` sprites to the file matching the key and variant. Keep the modifier files shared.

Generate six distinct 45 × 45 DDS files in `gfx/interface/icons/modifiers/`. Keep the lock and add symbols for the operation and the type of change, following the energy credit icons. A plus sign indicates an additive amount and a green graph indicates a multiplier. In the table, `R` stands for the full key `rbg_ssm_4k_ref_reserve_N`, with N from 1 to 30. Register each listed icon name as a sprite with the `GFX_mod_` prefix.

| Markings on the lock | Names after the prefix | References |
|---|---|---:|
| Production and plus sign | `R_produces_add` | 30 |
| Production and graph | `R_produces_mult`, `resource_R_mult` | 60 |
| Tool and plus sign | `R_upkeep_add` | 30 |
| Tool and graph | `R_upkeep_mult`, `R_logistics_mult` | 60 |
| Coins and plus sign | `R_cost_add` | 30 |
| Coins and graph | `R_cost_mult` | 30 |

## Generation and verification

1. Update the [REF generator](../../Instruments/RBG_SSM/ref_ui/editor_ui.py) and [icon tests](../../Instruments/RBG_SSM/ref_ui/tests/test_ui.py). Keep permanent inputs outside `TMP/`. Retain the REF prefix and the single [reserve sprite file](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_reserve.gfx).
2. Compare all 60 packaged resource files byte for byte with the two source variants and verify six distinct modifier files. This gives 66 files with eight designs. Remove the previous shared REF resource pair after verification. The editor warning icon is outside this count. Regenerating the package should produce the same result.
3. Check all 180 resource sprite names and 240 modifier sprite names against the mapping and files on disk. Check dimensions, transparency and the visual differences between all six designs. For both defense types, verify the catalog and composition frame references, field dimensions and absence of a copied vanilla sheet from the package.

## In-game acceptance

In [version 0.0.25](CHANGELOG_EN.md#0025--editor-launch-and-equipment-calculations), two shared resource textures led to 60 missing icon messages. [Version 0.0.26](CHANGELOG_EN.md#0026--editor-crash-and-window-dragging) added text sprites and individual files at the same time. Versions 0.0.35 and 0.0.36 had the full set of names and a shared DDS pair. The same 60 messages returned. No shared modifier icon errors appeared.

The user confirmed both defense icons in 0.0.36. After starting 0.0.37, check registration of all 30 keys in `setup.log` and absence of `strategic_resource.cpp:512` and `strategic_resource.cpp:537` messages for REF reserves in `error.log`. Check that there are no modifier icon errors. Opening the editor, saving templates and placing orders again are unnecessary.
