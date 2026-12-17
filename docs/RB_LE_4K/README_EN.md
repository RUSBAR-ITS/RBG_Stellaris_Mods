# Leader Editor 4K

## Contents

- [Installation](#installation)
- [Usage](#usage)
- [In-game checks](#in-game-checks)
- [References](#references)

## Installation

Version **1.1.0** for Stellaris `v4.6.*`. Set the UI scale to **100% (1.0)**. Target resolutions are 3840 × 2160 and 3840 × 2400. Enable this edition and disable the [regular edition 1.1.0](https://steamcommunity.com/sharedfiles/filedetails/?id=3852124885) in your playset. Both use the same game identifiers. Load order

1. [UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360)
2. [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776)
3. [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463)
4. **Leader Editor 4K**

The local `RB_LE_4K.mod` points to the [distribution directory](../../RB_LE_4K/mod/).

## Usage

Open Decisions → Personnel Department on an owned colony. Select the ruler, a commander, an official or a scientist. The personnel file provides access to experience, traits, specialization, appearance and background. The selected leader determines which actions are available.

## In-game checks

At 100% UI scale, check the [five portrait screens](TZ_PORTRAIT_ROOMS_EN.md#verification). Open Personal Details and Background, then Change Gender. The operating table and overhead lamp should be visible. When selecting a portrait and cycling appearances, look for the chair and mirror on the right in the salon. On returning to the interview room, the background should fill the frame without empty strips.

Compare `error.log` with a control run using the same mods and the regular edition. Bottom padding belongs to the [shared event window](../../TO_DO_EN.md#ui-4k-001--bottom-padding-in-event-windows).

## References

[Specification](TZ_EN.md) · [Changelog](CHANGELOG_EN.md) · [Vanilla files and functions](VANILLA_CHANGES_EN.md) · [Steam](WORKSHOP_DESCRIPTION_EN.txt) · [Build](../../Instruments/Proper_4K_Artwork/README_EN.md)
