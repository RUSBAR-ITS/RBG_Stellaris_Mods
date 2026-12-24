# Stellaris release and personal builds

## Contents

- [Build contents](#build-contents)
- [Registration](#registration)
- [Checks](#checks)

## Build contents

The user approved this specification for Stellaris 4.6.2 on 24 December 2026.

Profile values specify secondary zones, government zone buildings, buildings per main district secondary zone and buildings per resource zone, in that order.

| Mod | Version | Release folder at repository root | Personal folder |
| --- | --- | --- | --- |
| PIF_MZBS | 2.1.1 | Restore 20 files from the four default presets 5/24/12/20 | `Personal/PIF_MZBS/` with the 20 current files for 30/120/24/60 |
| BPVR_CZRM_4K | 1.0.1 | Keep `S05_G024_MS012_R020_default` active | `Personal/BPVR_CZRM_4K/` with `S30_G120_MS024_R060` |

Create full independent copies of both release folders under `Personal/`, including all presets, documentation, indexes and thumbnails. Limit differences to active presets, descriptors and an explanation of the active profile in each personal guide. Append ` (custom)` to each personal descriptor name and omit `remote_file_id`. Preserve the original game compatibility, tags and dependencies. Keep Workshop IDs in the root release folders.

Direct the 4K generator's `--local` output to `Personal/BPVR_CZRM_4K/`. When explicitly requested, this option rebuilds the full personal 4K copy with its own profile and descriptor. Normal generation without `--local` leaves personal files untouched. Both builds must be recoverable from repository files without `TMP/`. Keep existing temporary folders intact.

Update `RUS_LOC_RB_FIX/` to 0.0.4 with 32 keys following the [0.0.3 specification](RUS_LOC_RB_FIX/TZ_0_0_3_EN.md). Remove only the `unrest.4200.joiner_tooltip.nomadic` override so the installed Russian Localization Fix RE 4.6.2 supplies the text. Keep all other strings including `end_ella` and all settings. Approval of this specification authorizes removal. Record in-game verification separately.

Update bilingual documentation and changelogs for all three mods, including the localization change list and build instructions. Base PIF stays at 2.1.0.

## Registration

Update three existing files and add two files in the user's `Documents/Paradox Interactive/Stellaris/mod/` directory. Paths below are relative to `D:/Repos/RBG_Stellaris_Mods/`.

| File | Folder | Workshop ID |
| --- | --- | --- |
| `PIF_MZBS_2_0_0_local.mod` | `PIF_MZBS/` | 3737495945 |
| `BPVR_CZRM_4K.mod` | `BPVR_CZRM_4K/` | 3857632885 |
| `PIF_MZBS_custom.mod` | `Personal/PIF_MZBS/` | — |
| `BPVR_CZRM_4K_custom.mod` | `Personal/BPVR_CZRM_4K/` | — |
| `RUS_LOC_RB_FIX.mod` | `RUS_LOC_RB_FIX/` | — |

Leave playsets, the launcher database, `dlc_load.json` and saves untouched. Do not publish. Existing registrations will load the default builds. Before loading a personal campaign, the user selects both `(custom)` builds in place of the defaults.

## Checks

- Match the 20 files in each MZBS build and both layouts against the source presets. Check all 500 4K profiles, the personal descriptor and independence of registered paths from `TMP/`.
- Check all five descriptor pairs, paths, versions, unique names and IDs. Compare file lists and contents of both full copies with the releases, allowing only the differences above. Compare the 32 keys with the test copy, verify encoding and confirm the installed RE includes the removed key.
- The user checks five launcher entries and the two Workshop associations. In game, test each matching pair separately, including the last slots, scrolling, the nomadic tooltip and `error.log`. Use a new campaign for the default pair.
