# Expanded Starbase Slots 4K

## Contents

- [Installation](#installation)
- [Opening the Bureau](#opening-the-bureau)
- [In-game checks](#in-game-checks)
- [Resources](#resources)

## Installation

Version 1.0.0 for Stellaris `v4.6.*` adapts the station windows from ESS 1.0.0 for Proper 4K UI. Set the in-game UI scale to 100%. Enable only one edition of ESS in the playset. Use the following load order for the 4K edition.

1. [UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360)
2. [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776)
3. [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463)
4. **Expanded Starbase Slots 4K**

The local launcher file `RBG_ESS_4K.mod` points to `RBG_ESS_4K/mod/`. If you see only five slots per row with ten slots available, check the load order and any other mods that change station windows.

## Opening the Bureau

1. Select a station you own. On the Command tab, click the turquoise coupler immediately to the right of the details button.
2. Check the station name in the Bureau of Orbital Infrastructure Maintenance. Starbases and orbital rings support both modules and compartments. Deep space citadels support compartments and waystations support modules.
3. Choose an operation and a quantity from 1 to 10. The change takes effect immediately. Each supported category has a limit of 300 slots including the station's base capacity. Only free extra slots can be removed. Queued orders reserve slots.

## In-game checks

The layout calculations cover 3840 × 2400 and 3840 × 2160. The player still needs to verify the following in the game.

- On a starbase and an orbital ring, check that slot 11 starts the second row, scroll to the last row and try construction. Check the design panel on a deep space citadel and the stockpile and module scrolling on a waystation.
- Check that ordinary upgrades work and the technical upgrade stays hidden at the final playable tier. Visit all seven Bureau screens and check the artwork, long names, Back and Exit. Try removing an occupied or reserved slot.
- Compare `logs/error.log` with a baseline run. Look for `RBG_ESS station button` in `logs/game.log` on station selection and `RBG_ESS capacity` after a capacity change.

## Resources

[Steam Workshop description](WORKSHOP_DESCRIPTION_EN.txt) · [Русский](WORKSHOP_DESCRIPTION_RU.txt)

[Descriptor](../../RBG_ESS_4K/mod/descriptor.mod) · [Cover](../../RBG_ESS_4K/mod/thumbnail.png) · [Specification](TZ_EN.md) · [Changelog](CHANGELOG_EN.md) · [Affected vanilla files and functions](VANILLA_CHANGES_EN.md) · [Русский](README_RU.md)
