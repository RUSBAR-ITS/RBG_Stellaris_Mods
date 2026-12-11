# Expanded Starbase Slots

## Contents

- [Purpose](#purpose)
- [Opening the menu](#opening-the-menu)
- [Vanilla modules and buildings](#vanilla-modules-and-buildings)
- [Mod files](#mod-files)

## Purpose

Version 1.0.0 for Stellaris `v4.6.*` adds the Bureau of Orbital Infrastructure Maintenance to the Command tab. It changes the selected station’s capacity. Starbases and orbital rings can dock modules and build compartments. Deep space citadels offer compartments and waystations offer modules.

The Command tab fits up to ten module or building slots per row. The eleventh slot starts the next row.

The final vanilla tier in each of the four chains links to a technical tier. Its hull sets a ceiling of 300 modules and 300 buildings. The station's own hull supplies its starting capacity, and the menu grants the local bonus. The technical target has a blocking upgrade condition. The Command view uses an opaque background for the tier row. At the final playable tier a disabled cover hides the technical upgrade. The player verified adding and removing slots beyond the base capacity on a regular Citadel. [In-game result](TZ_TECHNICAL_LEVELS_EN.md#in-game-result)

## Opening the menu

1. Load **UI Overhaul Dynamic** before **Expanded Starbase Slots**. The mod includes the RB_SDM template.
2. Open one of your starbases, orbital rings, deep space citadels or waystations. On the Command tab, click the turquoise coupler button immediately to the right of the details button.
3. The main window shows the station name, additional modules and additional compartments. Choose a section, an operation and a quantity from 1 to 10. Only valid quantities appear. Selecting a number applies it immediately and refreshes the same screen.
4. Removal requires spare capacity and an ESS bonus in that category. Installed and queued items reserve capacity. Back returns one level. Exit closes the Bureau.

In `logs/game.log`, the `RBG_ESS station button` entries identify the type of target selected. After each capacity change an `RBG_ESS capacity` entry records the station name, modifier, operation, quantity and resulting bonus. [Specification and in-game checks](TZ_0_0_11_EN.md#verification)

## Vanilla modules and buildings

Each catalog contains two tables for Stellaris **v4.6.1 (25d2)**. Counts cover distinct IDs across eligible owners and systems. Calculating the capacity of one installation also requires accounting for mutual exclusions and repeatable modules.

| Catalog | Module types | Building types |
| --- | ---: | ---: |
| [Starbase](STARBASE_CATALOG_EN.md) | 22 | 55 |
| [Orbital Ring](ORBITAL_RING_CATALOG_EN.md) | 18 | 41 + 4 disputed |
| [Deep Space Citadel](DEEP_SPACE_CITADEL_CATALOG_EN.md) | 0 | 18 |
| [Waystation](WAYSTATION_CATALOG_EN.md) | 53 | 0 |

## Mod files

- [Steam Workshop description](WORKSHOP_DESCRIPTION_EN.txt)
- [Mod descriptor](../../RBG_ESS/mod/descriptor.mod)
- [Button handler](../../RBG_ESS/mod/common/button_effects/rbg_ess_station.txt)
- [Menu event](../../RBG_ESS/mod/events/rbg_ess_station_menu.txt)
- [Bureau button and event sprites](../../RBG_ESS/mod/interface/rbg_ess_bureau.gfx)
- [Capacity modifiers](../../RBG_ESS/mod/common/static_modifiers/rbg_ess_capacity.txt)
- [Specification for 0.0.4](TZ_0_0_4_EN.md)
- [Specification for 0.0.3](TZ_0_0_3_EN.md)
- [Changelog](CHANGELOG_EN.md)
- [Affected vanilla files and functions](VANILLA_CHANGES_EN.md)
- [Русский](README_RU.md)
