# Planetary Capacity Extender 4K changelog

## Contents

- [Version 2.0.2](#version-202)
- [Version 2.0.1](#version-201)
- [Version 0.0.1](#version-001)
- [Version 0.0.1 verification](#version-001-verification)

## Version 2.0.2

18 December 2026. Approved the [construction teams specification](../PCE/TZ_CONSTRUCTION_TEAMS_EN.md). The planning center now includes three screens for recruiting and disbanding 1–10 teams at a time, with the current count and change previews. Each colony or arkship has a separate feature granting one build queue slot per team. Transfer, owner loss or colony destruction disbands the teams. District capacity remains independent.

Built the 810 × 270 Construction Teams Assemble panorama and 176 × 135 icon from shared originals. Updated the [builder and instructions](../../Instruments/Proper_4K_Artwork/README_EN.md), guide, localization, Steam description, vanilla function inventory and both descriptors.

Two builds from source matched byte for byte. Verified 52 DDS textures and identical shared directories with PCE. Simultaneous construction, disbandment during construction and screen layout still require in-game verification.

## Version 2.0.1

17 December 2026. The 4K release now matches [PCE 2.0.1](../../PCE/descriptor.mod). Updated both descriptors, the builder, the guide, the vanilla file inventory and the Steam description. The only change in the distribution is the `version` field in `descriptor.mod`.

## Version 0.0.1

17 December 2026. Prepared a standalone edition for Proper 4K UI based on [PCE 2.0.1](../../PCE/descriptor.mod). Added a [4K cover](artwork/workshop_cover.png), [Steam description](WORKSHOP_DESCRIPTION_EN.txt), [guide](README_EN.md) and separate launcher entry.

Prepared an 810 × 270 planning center illustration, an 81 × 81 decision icon and 48 feature icons at 176 × 135. Six icons use approved v2 and v3 variants. Habitats and arkships share the Galleries of the Order artwork.

## Version 0.0.1 verification

Checked 69 files, 50 DDS textures and 50 sprites. Verified references from the three screens, one decision and all 49 feature definitions. All four refresh events remain hidden.

SHA-256 hashes matched for every file in two separate builds. Scripts, localisation and GFX files matched the regular release byte for byte. [In-game acceptance](TZ_EN.md#in-game-acceptance) remains with the player.
