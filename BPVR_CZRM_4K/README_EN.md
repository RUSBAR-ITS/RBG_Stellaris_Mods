# BPV Reborn - Configure Zone Rows Mode 4K · 1.0.0

## Contents

- [Setup](#setup)
- [Choosing a preset](#choosing-a-preset)
- [Dimensions and calculations](#dimensions-and-calculations)
- [In-game checks](#in-game-checks)
- [Credits](#credits)

## Setup

[Русский](README_RU.md) · [Index of 500 presets](PIF_PRESET_INDEX_EN.md)

This planet view targets Stellaris `v4.6.*` at 3840 × 2160 or 3840 × 2400 with **100% UI scale**. Proper 4K UI already applies a factor of 1.8.

Load the mods in this order.

1. [UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360)
2. [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776)
3. [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463)
4. **BPV Reborn - Configure Zone Rows Mode 4K**

Disable the regular BPV Reborn - Configure Zone Rows Mode in this playset. Both editions define the same window.

## Choosing a preset

The game and PIF_MZBS settings control the available buildings and zones. The preset allocates space for them. The release uses [S05_G024_MS012_R020_default](_presets/PIF_More_Secondary_Zones_and_Building_Slots/S05_G024_MS012_R020_default).

| Token | Count | Options |
|---|---|---|
| S | Main district specializations | 3, 5, 10, 20, 30 |
| G | Government zone buildings | 12, 24, 48, 96, 120 |
| MS | Buildings per specialization | 6, 12, 18, 24 |
| R | Buildings per lower district zone | 4, 8, 20, 40, 60 |

1. Find your four settings in the [index](PIF_PRESET_INDEX_EN.md#presets). For example, 30 specializations and capacities of 120, 24 and 60 buildings correspond to [S30_G120_MS024_R060](_presets/PIF_More_Secondary_Zones_and_Building_Slots/S30_G120_MS024_R060).
2. Copy the preset's `interface` folder to the `BPVR_CZRM_4K` root, replacing the [layout file](interface/zz_bpv_planet_view.gui).
3. Restart the game. To restore the original layout, repeat the copy from the profile ending in `_default`.

## Dimensions and calculations

The window measures 2520 × 1840 UI units. The upper and lower district panes scroll independently and show 475 and 511 units respectively. Three lower cards fit across, each 621 units wide with a pitch of 626. Three rows reserve space for nine lower district types.

Buttons measure 90 units on a 94-unit pitch. Upper grids use six columns and lower grids use four. Calculate card heights from row counts after rounding the pitch.

| Parameter | Calculation |
|---|---|
| Building rows | `g = ceil(G/6)`, `m = ceil(MS/6)`, `r = ceil(R/4)` |
| Upper card and scroll content | `H = max(475, 81 + 94 × g, 63 + S × (94 × m + 22))` |
| Lower card | `L = max(504, 117 + 94 × r)` |
| Upper and lower district marker rows | `floor((H − 306)/18)` and `floor((L − 342)/18)` |
| Lower grid pitch and total height | `L + 18` and `3 × (L + 18)` |

## In-game checks

Check the outermost slots of both grids. Scroll the specializations to the last row, then scroll the lower cards and confirm the upper list stays put. Check access to the build queue and side panels. Verify that each tooltip belongs to the building under the cursor.

## Credits

The window builds on [BPV Reborn - Zone Double Row Mode](https://steamcommunity.com/sharedfiles/filedetails/?id=3556222090) and UI Overhaul Dynamic. The 4K edition uses Improved Text fonts and Proper 4K UI graphics.
