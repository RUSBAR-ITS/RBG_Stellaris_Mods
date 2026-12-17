# Building BPVR_CZRM_4K

## Contents

- [Commands](#commands)
- [Inputs and checks](#inputs-and-checks)

## Commands

Run these commands from the repository root with Python 3.12+. The generator uses the standard library. Layout validation requires the [Stellaris Parser](../Stellaris_Parser/README_EN.md) dependencies.

```powershell
python -B Instruments/BPVR_CZRM_4K/generate.py --local
python -B Instruments/BPVR_CZRM_4K/generate.py --check --local
python -B Instruments/BPVR_CZRM_4K/verify.py
```

The first command overwrites the [active release GUI](../../BPVR_CZRM_4K/interface/zz_bpv_planet_view.gui), 500 preset files and both indexes. The `--local` option also builds the personal profile under `TMP/BPVR_CZRM_4K/local/BPVR_CZRM_4K/`. Generation works with an empty TMP. The `--check` option compares files without writing.

## Inputs and checks

The [generator](generate.py) fills ten values in the [template](planet_view.gui.in) and adds tables to the `PIF_PRESET_INDEX_*.md.in` headers. Inputs are this template, the four sets of options and the rules in the [specification](../../docs/BPVR_CZRM_4K/TZ_EN.md). The test build also uses the descriptor and thumbnail from the release directory. Keep the template and calculation rules in sync when editing dimensions.

The [validator](verify.py) parses the shared layout using the repository parser, compares it across all profiles and checks the names against the BPVR_CZRM 2.0.1 preset folders. It evaluates grid formulas for every profile and checks layout branches at five resolutions. Build with `--local` before running validation. [In-game checks](../../docs/BPVR_CZRM_4K/README_EN.md#personal-test) · [Русский](README_RU.md)
