# BPV Reborn - Configure Zone Rows Mode 4K specification

## Contents

- [Analysis](#analysis)
- [Release scope](#release-scope)
- [Window geometry](#window-geometry)
- [Preset calculations](#preset-calculations)
- [Implementation checks](#implementation-checks)

## Analysis

Specification approved on 17 December 2026. [Русский](TZ_RU.md)

The comparison covers [BPVR_CZRM 2.0.1](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui), Stellaris 4.6.2, [UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360), [Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776) and the installed version 0.1 of [Proper 4K UI](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463). Workshop folder `3846408463` includes the author's `_proper4k/report.txt` and the resulting layouts. The files already incorporate the 1.8 factor. The game requires 100% UI scale.

The UIOD and Proper 4K UI versions of `interface/planet_view.gui` share all 63 top-level names. CZRM overrides four and inherits `planet_building_entry`. Its `open_building_button` grew from 50 × 50 to 90 × 90 while the current CZRM grid pitch is 52. That combination produces a 38-unit overlap between adjacent button bounds along each axis. This calculation uses the files. Mouse behaviour needs in-game verification.

## Release scope

This specification covers only the BPVR_CZRM planet view and its 500 presets for Proper 4K UI. Keep regular BPVR_CZRM 2.0.1 and its active local preset unchanged. Load one edition of CZRM per playset.

| Setting | Value |
|---|---|
| Mod folder at the repository root | `BPVR_CZRM_4K/` |
| Display name in the launcher and Steam Workshop | **BPV Reborn - Configure Zone Rows Mode 4K** |
| Descriptor | `BPVR_CZRM_4K/descriptor.mod` |
| Cover amendment of 17 December 2026 | `picture="thumbnail.png"` with `Rows Mode 4K` on the last line for release and local builds |
| Name field | `name="BPV Reborn - Configure Zone Rows Mode 4K"` |
| Compatibility | `supported_version="v4.6.*"` |

Append a space and `4K` to the [original mod name](../../BPVR_CZRM/descriptor.mod). Omit the original mod's `remote_file_id` from the 4K descriptor.

Load UI Overhaul Dynamic → UI Overhaul Dynamic - Improved Text → Proper 4K UI (x1.8) for UIOD → BPV Reborn - Configure Zone Rows Mode 4K. Inherit fonts, textures, scrollbars and shared templates from the dependencies. Keep only `planet_view`, `planet_district_entry_width_1`, `planet_district_entry_width_2` and `zone_entry` in the active layout. Keep the existing [preset selection workflow](../BPVR_CZRM/README_EN.md#choosing-a-profile). The game and MZBS determine the available slot counts.

All 500 files in the [preset set](../../BPVR_CZRM/PIF_PRESET_INDEX_EN.md) have the same byte sequence for the UTF-8 `guiTypes` block. Only ten of the 80 preceding variables vary. Prepare a single layout and derive every preset from its original S, G, MS and R. Ship `S05_G024_MS012_R020_default` as the active profile. Use a separate build with `S30_G120_MS024_R060` for personal testing. Supply guides, the index, the affected elements list and the changelog in both languages. Exclude work files from the package.

## Window geometry

Target dimensions use interface units at 100%. Both 3840 × 2160 and 3840 × 2400 select the same layout. Proper 4K UI moves thresholds 1200, 1440 and 2560 to 2160, 2592 and 4608. Keep adjacent resolution branches contiguous, including 4607/4608.

| Element | Proposed value |
|---|---|
| CZRM window at both target resolutions | 2520 × 1840 at (81, 108), following the Proper 4K UI anchor |
| Cityscape and right column | Widths of 1602 and 576 respectively |
| Districts | Width 1908, independent scroll areas of heights 475 and 511 with an 18-unit gap |
| Lower districts | Three cards of width 621, gap 5, left and right insets 9 and 26, pitch 626 |
| Buildings | Pitch 94 × 94, button 90 × 90, six columns in each upper grid and four in the lower grid |
| District markers | Five per card row, 50 × 5 in the header |

Keep font keys. For example, `font_text_14` already went from 14 to 25 in `interface/ui_overhaul_qhd-gfx/ui_overhaul_qhd_fonts.gfx`. Match the two portrait scales inside the window to Proper 4K UI (2.002 and 1.224). Account for the upscaled DDS files. Preserve percentages, dimensionless factors, frame indices and grid counts. Check buttons, content and clipping bounds individually. Proper 4K UI changed `district_rows` from 12 to 22. CZRM takes row counts from the preset.

## Preset calculations

The symbols follow the [MZBS preset specification](../BPVR_CZRM/TZ_MZBS_2_0_PRESETS_EN.md). The original formulas reproduce all 500 original profiles. With the new pitch of 94 and rounded padding, multiplying old heights by 1.8 and rounding to the nearest integer yields at least one undersized card in 496 profiles. The difference affects 490 upper cards and 300 lower cards. Calculate heights after rounding pitches and insets.

- Building rows are `g = ceil(G / 6)`, `m = ceil(MS / 6)` and `r = ceil(R / 4)`.
- The upper card and its scroll content have height `H = max(475, 63 + 18 + 94 × g, 63 + S × (94 × m + 4 + 18))`. The final gap counts as bottom padding. Marker rows equal `floor((H − 306) / 18)`.
- Lower card height is `L = max(504, 99 + 94 × r + 18)`. Marker rows equal `floor((L − 342) / 18)`. Card pitch is `L + 18` and grid height is `3 × (L + 18)`.

| Preset | H | L | Upper / lower marker rows | Lower grid height |
|---|---:|---:|---:|---:|
| `S03_G012_MS006_R004` | 475 | 504 | 9 / 9 | 1566 |
| `S05_G024_MS012_R020_default` | 1113 | 587 | 44 / 13 | 1815 |
| `S30_G120_MS024_R060` | 12003 | 1527 | 649 / 65 | 4635 |

For 30 specializations, scaling the old height of 6635 gives 11943. The new pitch requires 12003. The 60-unit difference exceeds the 18-unit bottom padding and would leave part of the final specialization outside the scroll content.

## Implementation checks

1. Before launch, check the folder and `name` field against the table. Verify package contents, dependencies, 500 unique preset names, the active file matching the default, and the same four definitions throughout. Validate syntax and references to variables, fonts and sprites.
2. Calculate the bounds of buttons, the last row, right column, build queue and both scroll areas in every profile. Verify the reference table, the combined width of three lower cards and access to the rightmost button.
3. In game, test the default and personal profiles with matching MZBS settings at 3840 × 2400 and, if available, 3840 × 2160 at 100%. Check the first and last slots, the 30th specialization, 120th city building and 60th lower building, both scroll areas, queue, tabs, side panels, text and `error.log`. Start with the specified dependencies and MZBS, then compare with the user's usual playset.
