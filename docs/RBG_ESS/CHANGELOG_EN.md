# Expanded Starbase Slots changelog

## Contents

- [Approved artwork](#approved-artwork)
- [Version 1.0.0](#version-100)
- [Version 0.0.14](#version-0014)
- [Version 0.0.13](#version-0013)
- [Version 0.0.12](#version-0012)
- [Version 0.0.11](#version-0011)
- [Version 0.0.10](#version-0010)
- [Version 0.0.9](#version-009)
- [Version 0.0.8](#version-008)
- [Version 0.0.7](#version-007)
- [Version 0.0.6](#version-006)
- [Version 0.0.5](#version-005)
- [Version 0.0.4](#version-004)
- [Version 0.0.3](#version-003)
- [Version 0.0.2](#version-002)
- [Version 0.0.1](#version-001)

## Approved artwork

10 December 2026. The automatic coupler emblem was approved for the Bureau button. The [source image](artwork/interface/rbg_ess_bureau_mark.png) and [24 × 24 button](artwork/interface/rbg_ess_bureau_button_24.png) are available.

The approved panorama for the Bureau’s main window shows a dispatcher guiding a freighter into an open dock. [Source image](artwork/interface/rbg_ess_bureau.png) · [450 × 150 in-game size](artwork/interface/rbg_ess_bureau_450x150.png)

The approved Manage Module Docking panorama shows a tug positioning a multi-deck module at the station’s docking collar. [Source image](artwork/interface/rbg_ess_module_docking.png) · [450 × 150 in-game size](artwork/interface/rbg_ess_module_docking_450x150.png)

The approved Manage Compartments panorama shows a new compartment under construction. Beyond the open bulkhead, a crane lowers a deck plate as an engineer connects the power supply. [Source image](artwork/interface/rbg_ess_compartments.png) · [450 × 150 in-game size](artwork/interface/rbg_ess_compartments_450x150.png)

## Version 1.0.0

The Russian and English tooltips explain that the button opens the Bureau menu for the selected station. The tooltip omits the internal event call. Only players can use the Bureau. If the AI takes over an empire with a menu already open, its only available option is Exit.

Prepared version 1.0.0 with the Growing Station cover and Steam Workshop descriptions. The player confirmed the mod worked in Stellaris 4.6.2. All 1,357 entries in the latest error log matched the 10 December baseline after removing timestamps. [Cover](artwork/rbg_ess_workshop_cover.png) · [Workshop description](WORKSHOP_DESCRIPTION_EN.txt)

## Version 0.0.14

Revised the Bureau descriptions in Russian and English. The module screen describes docking a finished hull. The compartment screen describes adding a room alongside a deck.

## Version 0.0.13

The Command tab fits ten module or building slots per row. On waystations, the stockpile panel matches the width of the module grid panel. The construction picker now sits beside the wider window. [Specification and checks](TZ_0_0_13_EN.md)

## Version 0.0.12

Both Command windows now open the Bureau with the coupler button. The main menu shows the dispatch room, the module section shows a tug docking a module, and the compartment section shows a deck under construction. Quantity screens keep their section’s picture. [Specification and checks](TZ_0_0_12_EN.md)

## Version 0.0.11

10 December 2026. Added the Bureau with a shared header, two independent counters and sections for the station’s supported slot types. Quantity screens show only valid numbers from 1 through 10. Queued construction reserves space when removing slots. A completed operation refreshes the same screen and retains the selected station. Added Back, Exit and the Bureau button tooltip. [Specification and in-game checks](TZ_0_0_11_EN.md#verification)

## Version 0.0.10

Both station tier rows now have a single opaque background with cut corners. The final-tier cover is disabled through `allow`. Its failure reason is hidden from the tooltip and its hover and click sounds are suppressed. On Deneb Citadel the player confirmed that the row looked seamless and clicking the former arrow position was silent. [In-game result](TZ_TECHNICAL_LEVELS_EN.md#second-experiment-result)

## Version 0.0.9

Added a panel-colored cover over the upgrade arrow in both Command views. The starbase view also covers the next tier name. Its `potential` checks the selected station hull and shows the cover only on the four playable tiers that link to a technical target. Visibility and hover behavior still need an in-game check. [Second experiment](TZ_TECHNICAL_LEVELS_EN.md#second-experiment)

## Version 0.0.8

Linked four vanilla upgrade chains to technical targets with `upgrade_possible = { always = no }`. Each technical hull defines 300 module slots and 300 building slots. Both lists use the same keys 1–300. Added English and Russian names to identify each target in the native interface. The player verified adding and removing slots on a regular Citadel. [Result and remaining checks](TZ_TECHNICAL_LEVELS_EN.md#in-game-result)

## Version 0.0.7

9 December 2026. Added keys 5 and 6 to the regular Citadel's building slot list. The experiment tests whether a Citadel with a base capacity of 4 and a +2 bonus can queue a building in its sixth slot. [Specification and in-game checks](TZ_0_0_7_EN.md)

On Deneb the modifier was present, but the station window showed four building slots even at a +5 bonus. [In-game result](TZ_0_0_7_EN.md#deneb-result)

Drafted the [specification for testing an unavailable technical tier](TZ_TECHNICAL_LEVELS_EN.md) for all four station types.

## Version 0.0.6

9 December 2026. During the 0.0.5 game test, increasing capacity unlocked existing slots. Additional slots beyond the visible set did not appear. Remove remained unavailable.

- Removal now checks the station bonus, current vanilla hull capacity, owner adjustment, and installed and queued items of the relevant type. The action repeats the check before changing the bonus. Zero bonus and full occupancy have separate tooltips.
- Fixed a diagnostic line the game parser interpreted as a macro. The event now logs the station name and the values used for removal when the menu opens or refreshes.

The player confirmed that Deneb Station allowed removal of a spare slot and protected occupied slots. [In-game test result](TZ_0_0_4_EN.md#verification)

Prepared the [specification for the Citadel's sixth-slot experiment](TZ_0_0_7_EN.md).

## Version 0.0.5

9 December 2026. During the 0.0.4 game test, the event received four Add clicks, but the station window showed no additional slots. The log recorded an unreadable counter in the menu text and a scope error when checking capacity on the starbase.

- Moved the counter to the selected station's ship. The menu displays that value and the station uses it as the multiplier of its modifier. Each action verifies the station's owner and its current ship.
- Removal compares installed and queued items with the ship's capacity. Each change logs the counter, modifier presence and capacity before and after the action in `game.log`. Construction in the extra slot still needs an in-game test with this version.

## Version 0.0.4

9 December 2026. Added Add 1 slot and Remove 1 slot actions that refresh the selected station's menu. Each station stores its own increment count, which sets the multiplier for its building or module capacity modifier. Removal accounts for installed and queued items. Each action checks the current owner. [Specification and in-game checks](TZ_0_0_4_EN.md#verification)

## Version 0.0.3

9 December 2026.

- Restored vanilla capacity for all four station types. Removed four hull overrides, four tier overrides and the capacity variables file.
- Added a station management button to the Command tab in both UI Overhaul Dynamic windows. The descriptor declares UI Overhaul Dynamic as a dependency.
- The button opens an English or Russian RB_SDM menu with the selected station's name and a Close action. If the selected object cannot be matched to an owned station, the menu displays a diagnostic and the handler logs the selection type in `game.log`.
- The user verified in game that the menu showed the correct name for all four station types. [Test result](TZ_0_0_3_EN.md#verification)

Drafted the [0.0.4 specification](TZ_0_0_4_EN.md) for testing a cumulative capacity bonus on the selected station.

## Version 0.0.2

9 December 2026. First gameplay release for Stellaris `v4.6.*`.

- Set base slot counts for all five starbase tiers and all three tiers of orbital rings, deep space citadels, and waystations.
- Defined all 21 capacities in `rbg_ess_capacity.txt` and listed the corresponding slot keys in each tier definition.
- Updated the README with the implemented capacities and how to change them. Listed the affected vanilla hull and tier files.

Drafted the [0.0.3 specification](TZ_0_0_3_EN.md) to restore vanilla capacity and verify station selection from the dynamic menu.

## Version 0.0.1

9 December 2026. Created the mod template with a descriptor and a separate folder for bilingual documentation.

9 December 2026. Added vanilla module and building catalogs for four installation types in Stellaris v4.6.1 (25d2), covering game IDs, Russian names, effects, copy limits and mutual exclusions. Flagged four orbital ring buildings and the waystation resource silo limit for in-game verification.

9 December 2026. Recorded the planned number of module slots per orbital ring and starbase tier in the README.

9 December 2026. Added planned building slot counts for each starbase, orbital ring, and deep space citadel tier to the README.

9 December 2026. Added shared waystation module slots to the plan, with 50 at tier I, 100 at tier II, and 250 at tier III.

9 December 2026. Drafted the 0.0.2 specification with capacities by tier, named variables and slot verification steps.
