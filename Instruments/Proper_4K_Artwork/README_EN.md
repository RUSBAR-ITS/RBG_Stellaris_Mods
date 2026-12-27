# Building artwork for Proper 4K UI

## Contents

- [Inputs](#inputs)
- [Build](#build)
- [Checks](#checks)

## Inputs

[build.py](build.py) prepares separate editions of [PDE 2.2.1](../../docs/PDE_4K/TZ_EN.md), [PCE 2.0.2](../../docs/PCE/TZ_CONSTRUCTION_TEAMS_EN.md) and [RB_LE 1.1.1](../../docs/RB_LE_4K/TZ_EN.md). The regular release supplies the file inventory. Original PNGs live in `docs/<project>/artwork/`. The 4K cover lives in `docs/<project>_4K/artwork/workshop_cover.png`. When changing versions, compare the approved choices in each specification with `ORIGINALS` and update the source inventory.

PCE 2.0.2 uses the original [Construction Teams Assemble](../../docs/PCE/artwork/interface/pce_team_assembly.png) and [Construction Teams](../../docs/PCE/artwork/deposits/pce_construction_teams.png) artwork. The builder resolves the panorama through `pce_team_assembly` in `ORIGINALS` and matches the icon by DDS basename under `deposits/`. The [original PCE 4K specification](../../docs/PCE_4K/TZ_EN.md) lists the other artwork choices.

Use Python 3.12+ and Pillow with DDS support. Tested with Python 3.13.18 and Pillow 13.0.0. RB_LE trait generation requires the [Leader Editor build environment](../RB_LE_Build_Support/README_EN.md#trait-icons-for-4k).

## Build

Run the relevant commands from the repository root. Choose a new directory for each run. Only RB_LE requires the first command. Wait for `verified candidate` and pass its `candidate` subdirectory to `--traits`.

```powershell
python -B Instruments/RB_LE_Build_Support/build.py --trait-icon-size 43 --work TMP/RB_LE_4K/traits
python -B Instruments/Proper_4K_Artwork/build.py PDE --work TMP/PDE_4K/candidate
python -B Instruments/Proper_4K_Artwork/build.py PCE --work TMP/PCE_4K/candidate
python -B Instruments/Proper_4K_Artwork/build.py RB_LE --traits TMP/RB_LE_4K/traits/candidate --work TMP/RB_LE_4K/candidate
```

The builder takes only the 43 × 43 icons from the RB_LE candidate. For Leader Editor 4K 1.1.1 it copies the [three portrait rooms](../../docs/RB_LE_4K/TZ_PORTRAIT_ROOMS_EN.md) byte for byte from `RB_LE/mod/gfx/portraits/city_sets/`. Proper 4K UI scales the room with the leader. Gameplay definitions, localisation and sprite bindings come from the regular edition.

## Checks

For RB_LE compare the SHA-256 hashes of the rooms with the regular edition and check each DDS for 952 × 340 dimensions and ten BC3 levels down to 1 × 1.

Check contents and paths against each specification. Expect 28 DDS files for PDE, 52 for PCE and 1638 for RB_LE. To verify reproducibility, compare relative paths and SHA-256 hashes for two independent runs.

The output matches the layout of `PDE_4K/`, `PCE_4K/` or `RB_LE_4K/mod/`. The tool only creates a test build under `TMP/`. Moving files into the distribution and registering the mod in the launcher are separate steps.
