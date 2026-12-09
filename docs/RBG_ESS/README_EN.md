# Expanded Starbase Slots

## Contents

- [Purpose](#purpose)
- [Opening the menu](#opening-the-menu)
- [Vanilla modules and buildings](#vanilla-modules-and-buildings)
- [Mod files](#mod-files)

## Purpose

Version 0.0.10 for Stellaris `v4.6.*` lets you change a selected station's capacity bonus through its RB_SDM menu. The bonus affects building slots on starbases, orbital rings and deep space citadels. On waystations it affects module slots.

The final vanilla tier in each of the four chains links to a technical tier. Its hull sets a ceiling of 300 modules and 300 buildings. The station's own hull supplies its starting capacity, and the menu grants the local bonus. The technical target has a blocking upgrade condition. The Command view uses an opaque background for the tier row. At the final playable tier a disabled cover hides the technical upgrade. The player verified adding and removing slots beyond the base capacity on a regular Citadel. [In-game result](TZ_TECHNICAL_LEVELS_EN.md#in-game-result)

## Opening the menu

1. Load **UI Overhaul Dynamic** before **Expanded Starbase Slots**. The mod includes the RB_SDM template.
2. Open one of your starbases, orbital rings, deep space citadels or waystations. On the Command tab, click the gear immediately to the right of the details button.
3. Check the name and slot type in Station Management. Click Add 1 slot or Remove 1 slot. The count next to the slot type shows the total bonus from the mod on that station. Removal requires a positive bonus and spare capacity after accounting for queued items.
4. Click Close and check the slots in the station window. During the 0.0.5 game test, adding capacity unlocked visible padlocked slots. After the last padlock opened, further increments did not display additional slots.

If the game supplies an object that cannot identify one of your stations unambiguously, the menu displays a diagnostic. Look for `RBG_ESS station button` in `logs/game.log`.

Opening or refreshing the menu writes an `RBG_ESS capacity` line. The `base` field gives the vanilla hull capacity adjusted for the owner, `bonus` is this station's increment, and `used` counts installed and queued items of the relevant type. Removal requires `bonus > 0` and `used < base + bonus`. The `attached` field is 1 when the station has the mod's modifier and 0 otherwise.

## Vanilla modules and buildings

Each catalog contains two tables for Stellaris **v4.6.1 (25d2)**. Counts cover distinct IDs across eligible owners and systems. Calculating the capacity of one installation also requires accounting for mutual exclusions and repeatable modules.

| Catalog | Module types | Building types |
| --- | ---: | ---: |
| [Starbase](STARBASE_CATALOG_EN.md) | 22 | 55 |
| [Orbital Ring](ORBITAL_RING_CATALOG_EN.md) | 18 | 41 + 4 disputed |
| [Deep Space Citadel](DEEP_SPACE_CITADEL_CATALOG_EN.md) | 0 | 18 |
| [Waystation](WAYSTATION_CATALOG_EN.md) | 53 | 0 |

## Mod files

- [Mod descriptor](../../RBG_ESS/mod/descriptor.mod)
- [Button handler](../../RBG_ESS/mod/common/button_effects/rbg_ess_station.txt)
- [Menu event](../../RBG_ESS/mod/events/rbg_ess_station_menu.txt)
- [Capacity modifiers](../../RBG_ESS/mod/common/static_modifiers/rbg_ess_capacity.txt)
- [Specification for 0.0.4](TZ_0_0_4_EN.md)
- [Specification for 0.0.3](TZ_0_0_3_EN.md)
- [Changelog](CHANGELOG_EN.md)
- [Affected vanilla files and functions](VANILLA_CHANGES_EN.md)
- [Русский](README_RU.md)
