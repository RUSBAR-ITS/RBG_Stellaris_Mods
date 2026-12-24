# FEL build and verification

## Contents

- [Inputs](#inputs)
- [Commands](#commands)
- [Verification scope](#verification-scope)

## Inputs

[Русская версия](README_RU.md) · [Specification](../../docs/FEL/TZ_EN.md) · [Affected files](../../docs/FEL/VANILLA_CHANGES_EN.md)

The [profile](profile.json) identifies the vanilla Stellaris 4.6.2 folder and the technology file. The [generator](build.py) uses `Stellaris_Parser` and `Document_Package` from this repository. The shared parser preserves item order and line numbers in `TMP/FEL/technology.json`. Calls to `inline_script` remain intact for evaluation in the game.

The generator reads the JSON and inserts additional weight conditions at the parser coordinates. Stage I uses each pair's original crisis threshold. Stage II checks for Cosmogenesis. `build.py` defines `@fel_building_draw`. The [perk definition](../../FEL/mod/common/ascension_perks/fel_ascension_perks.txt) supplies the thresholds of 3 and 4 used in the tooltips.

The [artwork build](icon.ps1) uses two permanent sources from `docs/FEL/artwork/` per the [artwork specification](../../docs/FEL/TZ_ARTWORK_EN.md). The icon comes from `fel_artificial_star.png` and the cover with its title comes from `fel_cover.png`. Both sources are 1254×1254. Check the hexagonal crop when replacing the first image. Edit the descriptor, perk definition, sprite registration and localizations directly in `FEL/mod/`.

## Commands

Run these commands in order from the repository root in Windows PowerShell with Python 3.12. To check an existing package, run only the last command.

```powershell
python -B Instruments/FEL/build.py
& .\Instruments\FEL\icon.ps1
python -B Instruments/FEL/verify.py
```

The first command replaces only the technology file. The second uses System.Drawing to build the 52×60 DDS icon with transparent corners and the 512×512 cover at `FEL/mod/thumbnail.png`. Icon previews and intermediate files go in `TMP/FEL/`, which is created automatically. None of these commands registers the mod with the game.

## Verification scope

Verification compares parsed definitions to vanilla, computes draw weights for test conditions and checks the package contents. Artwork checks cover the descriptor reference, PNG format and dimensions, sprite binding, DDS format and corner transparency. Verification models each pair's crisis threshold. Planet conditions and the federation bonus use test values, with their original definitions and references compared to vanilla. Launcher display and [in-game testing](../../docs/FEL/TZ_EN.md#in-game-acceptance) require a separate run.
