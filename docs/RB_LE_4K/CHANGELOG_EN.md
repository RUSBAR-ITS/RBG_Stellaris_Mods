# Leader Editor 4K changelog

## Contents

- [Version 1.1.1](#version-111)
- [Version 1.1.0](#version-110)
- [Version 0.0.2](#version-002)
- [Version 0.0.1](#version-001)
- [Verification](#verification)

## Version 1.1.1

- Enabled shared storage with `optimize_memory` for 115 parameterless effects and 1,545 parameterless triggers. This covers repeated checks and actions in trait, occupation, portrait and dossier menus. [Specification and memory measurements](../RB_LE/TZ_MEMORY_EN.md)
- Rebuilt the 4K edition from regular 1.1.1. Preserved UI dependencies and 43 × 43 trait icons. Updated descriptors, guide and local Workshop description.
- The repeat build matched byte for byte. Only directives in 21 files and the version number changed in the package compared with 1.1.0. Checks covered 793 grant options, 797 removals, 101 occupations and 31,494 preview variants. Actual memory usage requires in-game measurement.

## Version 1.1.0

17 December 2026. The 4K release now matches [RB_LE 1.1.0](../../RB_LE/mod/descriptor.mod). Updated both descriptors, the builder, the guide, the vanilla file inventory and the Steam description. The only change in the distribution is the `version` field in `descriptor.mod`.

The player confirmed the portrait background fix from version 0.0.2 in game.

## Version 0.0.2

17 December 2026. Removed the extra scaling step for the interview room, operating room and salon. The builder copies three 952 × 340 DDS files from RB_LE 1.1.0 without re-encoding them. Proper 4K UI controls the scene scale. The frame and leader position are unchanged. Updated both descriptors, the guide, the Steam description and the build instructions.

Both builds matched by SHA-256. Of the 1718 files, only the three backgrounds and `descriptor.mod` changed from 0.0.1. Verified 1638 DDS files and all 30 room mip levels. Control builds of PDE_4K and PCE_4K matched their distributions. [Framing on five screens](TZ_PORTRAIT_ROOMS_EN.md#verification) still needs an in-game check.

## Version 0.0.1

17 December 2026. Prepared a standalone edition for Proper 4K UI based on [RB_LE 1.1.0](../../RB_LE/mod/descriptor.mod). Added a [4K cover](artwork/workshop_cover.png), [Steam description](WORKSHOP_DESCRIPTION_EN.txt), [guide](README_EN.md) and separate launcher entry.

Prepared 15 illustrations at 810 × 270, an 81 × 81 decision icon and three BC3 backgrounds at 1714 × 612 with 11 mip levels. Rendered 1619 trait icons at 43 × 43 from the source layers. Added size selection to the builder and verifier. The default remains 24 × 24.

## Verification

Checked 1718 files and 1638 DDS textures, including every mip level of all three backgrounds. Template expansion confirmed 69 illustrated screens, five portrait screens and four hidden events. Verification covered 797 removal options, 793 grant options and references to 1619 icons in both languages. The control build matched RB_LE 1.1.0.

SHA-256 hashes matched for every file in two separate builds. Scripts, localisation and GFX files matched the regular release byte for byte. [In-game acceptance](TZ_EN.md#in-game-acceptance) remains with the player.
