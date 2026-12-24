# Compact Outliner 4K artwork build

## Contents

- [Sources](#sources)
- [Running the builder](#running-the-builder)
- [Checks](#checks)

## Sources

[Artwork and frame order](../../docs/RBG_TOL_4K/artwork/icons.py) use a coordinate grid. The [builder](build.py) runs on Python and Pillow. Tested with Python 3.12.14 and Pillow 13.0.0. It requires no game or Workshop images. Check the names and indices in the [binding inventory](../../docs/RBG_TOL_4K/VANILLA_CHANGES_EN.md).

## Running the builder

Run the following in PowerShell from the repository root using the installed Codex runtime.

```powershell
$python = "$HOME\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
& $python -B Instruments\RBG_TOL_4K\build.py
```

Output defaults to `TMP/RBG_TOL_4K/build/`. For an isolated run, select an empty subdirectory with `--output TMP/RBG_TOL_4K/test-build`. After verification, transfer the 57 DDS files from `gfx/rbg_tol_4k/` and `interface/rbg_tol_4k_outliner.gfx` to the same relative paths in `RBG_TOL_4K/mod/`. The mod keeps the four background and bar textures, layout and descriptors separately. The builder leaves these files untouched.

## Checks

The builder reads DDS files back and checks pixels, transparent margins, visible bounds, distinct frames and digit alignment. The alpha threshold for visible bounds is 50 out of 255. Python's `-O` option skips assertions. Follow the [guide](../../docs/RBG_TOL_4K/README_EN.md) to verify frame order, dynamic images and controls in the game.

[Русский](README_RU.md)
