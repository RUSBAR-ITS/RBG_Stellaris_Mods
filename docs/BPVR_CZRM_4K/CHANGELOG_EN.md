# BPVR_CZRM_4K changelog

## Contents

- [1.0.1](#101)
- [1.0.0](#100)
- [0.0.2](#002)
- [0.0.1](#001)

## 1.0.1

24 December 2026 · [Specification](../TZ_Personal_EN.md)

Restored `BPVR_CZRM_4K.mod` to the standard `S05_G024_MS012_R020_default` release with ID 3857632885. The new `BPVR_CZRM_4K_custom.mod` registers the full copy in `Personal/BPVR_CZRM_4K/` with `S30_G120_MS024_R060`, a `(custom)` suffix and no ID. The generator builds this copy with `--local` and checks it with `--check --local`. Updated guides and Workshop description.

## 1.0.0

18 December 2026

- Switched `BPVR_CZRM_4K.mod` to the [personal build](README_EN.md#personal-test) with the `S30_G120_MS024_R060` profile. It matches the settings in all 20 active `PIF_MZBS` files. Synchronized the personal build descriptor with the published version. The release folder retains `S05_G024_MS012_R020_default`.

17 December 2026

- Raised the version from 0.0.2 to 1.0.0 for Steam Workshop publication. Updated the descriptors, [Steam description](WORKSHOP_DESCRIPTION_EN.txt) and documentation.
- All 500 profiles are unchanged. The release uses the default `S05_G024_MS012_R020_default` profile.

## 0.0.2

17 December 2026

- Appended `4K` after `Rows Mode` on the last line of the [cover](artwork/bpvr_czrm_4k_workshop_cover.png). The descriptors reference [thumbnail.png](../../BPVR_CZRM_4K/thumbnail.png).
- The generator also copies the thumbnail to the personal build. The active layout and all 500 presets are unchanged.

## 0.0.1

17 December 2026

- Created a separate planet view for Proper 4K UI, UI Overhaul Dynamic and Improved Text at 100% game UI scale. Kept independent scrolling and three lower cards per row.
- Adapted four interface definitions, window geometry and font bindings, building buttons on a 94-unit pitch, panels, queue and resolution thresholds.
- Recalculated all 500 presets after rounding. The release uses `S05_G024_MS012_R020_default` and the separate test build uses `S30_G120_MS024_R060`.
- Created `BPVR_CZRM_4K.mod` for the local test build in `TMP/BPVR_CZRM_4K/local/BPVR_CZRM_4K/`. Preserved the playset and original BPVR_CZRM.
- Added the [generator and checks](../../Instruments/BPVR_CZRM_4K/README_EN.md), [guides and indexes](../../BPVR_CZRM_4K/README_EN.md) and [affected elements list](AFFECTED_VANILLA_FILES_EN.md) with Russian and English documentation.
- After in-game confirmation, switched `BPVR_CZRM_4K.mod` to the release folder with the `S05_G024_MS012_R020_default` profile. The personal build remains available separately.
- Prepared [English](WORKSHOP_DESCRIPTION_EN.txt) and [Russian](WORKSHOP_DESCRIPTION_RU.txt) Steam Workshop descriptions covering UI scale, load order and credit to vexo for Proper 4K UI.
