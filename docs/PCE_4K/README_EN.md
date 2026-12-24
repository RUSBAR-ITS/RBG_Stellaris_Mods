# Planetary Capacity Extender 4K

## Contents

- [Installation](#installation)
- [Usage](#usage)
- [In-game checks](#in-game-checks)
- [References](#references)

## Installation

Version **2.0.2** for Stellaris `v4.6.*`. Set the UI scale to **100% (1.0)**. Target resolutions are 3840 × 2160 and 3840 × 2400. Enable this edition and disable the [regular edition 2.0.2](https://steamcommunity.com/sharedfiles/filedetails/?id=3736987219) in your playset. Both use the same game identifiers. Load order

1. [UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360)
2. [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776)
3. [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463)
4. **Planetary Capacity Extender 4K**

The local `PCE_4K.mod` points to the [distribution directory](../../PCE_4K/).

## Usage

Open Decisions on an owned colony or arkship and choose Colony Infrastructure Planning. Choose whether to add or remove slots. The index changes immediately. The district limit updates within a few game days. A positive index produces one feature card showing the total bonus.

Choose **Construction teams** in the same menu. Each team allows one more project to run on this colony. Recruit or disband 1–10 teams per action. Repeat as needed. The disband option disappears at zero. The menu shows the count and additional slots, and a separate feature card displays the bonus. Ownership changes disband the teams and preserve the district index.

## In-game checks

Check Russian and English labels at 100%. Compare the decision and feature icons with adjacent items. Check that the banner fits the main, add and remove screens. In a test game, add 1 and 10 slots, remove some and choose Remove All. Confirm that the card disappears at zero. Where possible, compare different colonies and an arkship.

Open the three construction team screens and check the second panorama. Run the [acceptance scenarios](../PCE/TZ_CONSTRUCTION_TEAMS_EN.md#in-game-acceptance), including simultaneous projects, disbandment during construction and colony transfer.

Compare `error.log` with a control run using the same mods and the regular edition. Bottom padding belongs to the [shared event window](../../TO_DO_EN.md#ui-4k-001--bottom-padding-in-event-windows).

## References

[Construction teams](../PCE/TZ_CONSTRUCTION_TEAMS_EN.md) · [Specification](TZ_EN.md) · [Changelog](CHANGELOG_EN.md) · [Vanilla files and functions](VANILLA_CHANGES_EN.md) · [Steam](WORKSHOP_DESCRIPTION_EN.txt) · [Build](../../Instruments/Proper_4K_Artwork/README_EN.md)
