# Soviet Technologies — changelog

## Contents

- [Version 2.0.3](#version-203)
- [Version 2.0.2](#version-202)
- [Version 2.0.1](#version-201)
- [Version 2.0.0](#version-200)
- [Version 1.0.4](#version-104)
- [Version 1.0.3](#version-103)
- [Version 1.0.2](#version-102)
- [Version 1.0.1](#version-101)
- [Version 1.0.0](#version-100)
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

## Version 2.0.3

18 December 2026. [Design name input](TZ_DESIGN_NAME_INPUT_EN.md).

- Raised `NInterface.SHIP_NAME_CAP_LENGTH` from 175 to 297 to match the design card label width. This setting applies at every resolution. Preserved the designer layout, fonts and `SHIP_NAME_SIZE_MAX`.
- Updated the version in both descriptors and the [Steam description](WORKSHOP_DESCRIPTION_EN.txt). Added the name width setting to the [affected element inventory](VANILLA_CHANGES_EN.md#designer-and-load-order).
- Verified the single override in the new file. All 25 existing files other than the descriptor match 2.0.2 by SHA-256. Russian font measurements place all 29 names within 297 pixels. Name entry, saving, reopening designs and fleet renaming still need [in-game verification](TZ_DESIGN_NAME_INPUT_EN.md#verification).

## Version 2.0.2

18 December 2026. [Ship design cards](TZ_DESIGN_CARDS_EN.md).

- At UI widths of 3456 pixels and above, each design card in the bottom strip measures 360 × 200 pixels. Widened the name field to 297 pixels and expanded the ship preview, selection frame and click area with the card. Preserved the font and the 16-pixel gap before the delete button.
- Updated both descriptors, the [Steam description](WORKSHOP_DESCRIPTION_EN.txt) and the [affected element inventory](VANILLA_CHANGES_EN.md#designer-and-load-order).
- Checked 18 width and height combinations. Russian font measurements show that all [29 design names](../game_docs/FLEET_TYPES_RU.md) fit on one line. The layout outside the card matches 2.0.1 byte for byte. SHA-256 hashes match for the other 24 files in the package. [In-game verification](TZ_DESIGN_CARDS_EN.md#checks) remains with the player.

## Version 2.0.1

17 December 2026. [Proper 4K UI adaptation](TZ_PROPER_4K_UI_EN.md).

- Updated the main mod’s ship designer for 3840 × 2160 and 3840 × 2400 at 100% UI scale. Both descriptors specify version 2.0.1 and three dependencies. Preserved the name, thumbnail, path and Workshop ID `3854381620`. Updated the [Steam description](WORKSHOP_DESCRIPTION_EN.txt) and [affected element inventory](VANILLA_CHANGES_EN.md#designer-and-load-order).
- The 11 × 11 grids use a 44-pixel pitch without scrolling. Sections stay 120 pixels to the right of center regardless of the component picker position. The ship model stays in place. At a screen width of 3840, the section picker shows four cards per row. The selected component icon sits above and to the left of the pointer tip.
- Checked the interface structure, all 43 sections and geometry for 1–125 positions. The other 24 distributed files match 2.0.0 by SHA-256. [In-game verification](TZ_PROPER_4K_UI_EN.md#in-game-acceptance) remains with the player.

## Version 2.0.0

- Replaced the main mod with the tested [RB_ST_EXP 0.0.11 build](../RB_ST_EXP/CHANGELOG_EN.md#version-0011). Kept the Soviet Technologies name, cover, local path and Workshop ID `3854381620`. Both descriptors now use version 2.0.0. UI Overhaul Dynamic is the only dependency.
- The one-time Soviet Sections edict grants Soviet Shipbuilding for the rest of the campaign. Standard sections remain available alongside [43 variants for 13 types](VANILLA_CHANGES_EN.md#ship-and-station-sections). The designer uses 11 × 11 grids and a smaller component icon above and to the left of the pointer tip.
- Removed hull switching, separate equipment, double-output reactors, the custom citadel construction path and old hull event handlers. Fleet, Vivarium and upgrade settings are unchanged. Start a new game for 2.0.0. There is no save migration from 1.x or RB_ST_EXP.
- Updated the Workshop descriptions. Moved the original 1.0.4 section data into the [generator directory](../../Instruments/RB_ST_EXP_Sections/README_EN.md) outside the release. Checked the package, 406 technology combinations, 47 strings per language and a byte-for-byte match of the designer with 0.0.11. A new campaign still needs in-game verification.

## Version 1.0.4

- Raised the Vivarium capacity limit from 1,000 to 100,000 for all empires whether the “Switch to a Planned Economy” edict is active or inactive. The Grand Archive still provides 250 capacity. Structures and modifiers provide additional capacity. [Specification](TZ_VIVARIUM_EN.md)

## Version 1.0.3

- Conquest focus tasks now count completed Soviet corvettes, defense platforms, destroyers, battleships, titans and juggernauts. Vanilla and Soviet hulls share the same counters. Toggling the edict during construction preserves progress.
- In existing campaigns, new completions count toward the goals. Loading a save leaves progress unchanged and does not recount existing ships or platforms. [Specification](TZ_FOCUS_COUNTERS_EN.md)

## Version 1.0.2

- Raised the maximum command limit of a single fleet from 1,000 to 5,000 and the maximum naval capacity of each empire from 9,999 to 40,000.

## Version 1.0.1

- Lowered the global ship upgrade time multiplier from `0.50` to `0.01` for all empires, whether the planned economy edict is active or inactive.

## Version 1.0.0

- Updated both descriptors to version 1.0.0 and set the “SOVIET TECHNOLOGIES” cover. In a shipboard greenhouse, an agronomist hands a girl the first ripe tomato. Outside the window, the orbital shipyard’s mirrors focus sunlight to weld two hull sections together. [512 × 512 cover](../../RB_ST/mod/thumbnail.png)
- Added short Steam BBCode descriptions with a link to the source repository. [English text](WORKSHOP_DESCRIPTION_EN.txt) · [Русский текст](WORKSHOP_DESCRIPTION_RU.txt)

## Version 0.0.13

- The Citadel Uplink uses the Planetary Infrastructure Framework definition and its 11 inline scripts. PIF supplies the cost, build time, availability and jobs. The regular and gestalt tooltips recognize Soviet stage III citadels. RB_ST declares PIF as a dependency. [Building specification](TZ_DEEP_SPACE_CITADELS_EN.md#pif-buildings)

## Version 0.0.12

- Switch to a Planned Economy now switches all three Deep Space Citadel hulls between standard and Soviet variants in New Design. Previously, owning a site or a station also made its family available for new designs. [Availability and in-game check](TZ_DEEP_SPACE_CITADELS_EN.md#acceptance-checks)

## Version 0.0.11

- Switch to a Planned Economy unlocks the Soviet Deep Space Citadel. Placing a construction site selects the I → II → III upgrade path. Both families share the per-system limit, including stations under construction.
- Citadel stages I, II and III have 15, 20 and 30 large defensive slots respectively, each with 60 auxiliary slots. Added 12 double-output reactors, six combat computers and eight auras with English and Russian names. Citadels retain stock weapon mounts, equipment restrictions and bonuses. [Specification and in-game checks](TZ_DEEP_SPACE_CITADELS_EN.md)

## Version 0.0.10

- Doubled the power output of all 92 Soviet reactors. The generator and release check use the stock output for each hull and tier, including biological variants.

## Version 0.0.9

- Switch to a Planned Economy now switches ten hull classes between their standard and Soviet variants, subject to their stock unlock requirements. The corresponding standard hulls require the absence of `rb_st_soviet_tech`. Disabling the edict restores them for new designs.
- The verifier compares all ten standard definitions with vanilla and checks both sides of each pair against the edict flag. [Availability and in-game checks](TZ_SOVIET_HULLS_EN.md#edict-and-hull-availability)

## Version 0.0.8

- All 278 hull-specific components now have Soviet display names in both languages. Russian names use the correct gender and number. Computer role qualifiers, descriptions and proper names are preserved.
- Added modifier labels for ten hulls, including the 50 keys reported at startup. The generator and verifier cover the Stellaris 4.6.2 ship-size modifier registry. [Localization requirements](TZ_SOVIET_HULLS_EN.md#component-and-modifier-localization)

## Version 0.0.7

- Added the Switch to a Planned Economy edict. While the player's country has the `rb_st_soviet_tech` flag, researched ship sizes offer both their Soviet and regular hulls. Turning off the edict clears the flag.
- Added ten hulls, forty sections and 278 copies of hull-restricted components. Each side of a defense platform can be equipped separately. The experimental corvette and battleship sections have been replaced with sections for their Soviet hulls.
- Registered the Colossus weapon actions and the Juggernaut mobile shipyard level. The scroll range accommodates the nineteen columns of the 95-slot section.
- Added a generator and a verifier for the shipped definitions. In-game acceptance covers toggling the edict during a campaign, saving designs, firing special weapons and checking ship limits. [Specification and acceptance steps](TZ_SOVIET_HULLS_EN.md#acceptance-checks)

## Version 0.0.6

- The scrolling experiment declares the lower grid's left bound for ten columns. Both grids start with a nominal 1 × 1 rectangle so that the live cells can determine their content extents. The lower grid has side insets and clearance above the thumb.
- Added a 16-unit gap between section windows. At an effective resolution of 1920 × 1200 each window is 294 units wide, up from 251. Narrowed the empty-section prompt. Anchored the live section name button to the upper left of the scrolling content to test its movement. [In-game check](TZ_SECTION_NAVIGATION_EN.md#scroll-range-and-spacing-adjustments)

## Version 0.0.5

- Configured UI Overhaul Dynamic's horizontal scrollbar with buttons and a thumb on each regular ship section window. Clipping follows the window bounds. Both slot grids and the section selector keep their original bindings in the layout. The in-game experiment checks whether the scrollbar covers all ten columns and whether the upper weapons stay in place. [In-game checks](TZ_SECTION_NAVIGATION_EN.md#in-game-checks-and-decision)

## Version 0.0.4

- Added three artillery sections to the regular battleship designer for testing adjacent grids. The bow has 50 lower S slots, the core has 50 A, and the stern has 50 L. Both English and Russian section names start with these labels. [In-game check](TZ_BATTLESHIP_SECTIONS_EN.md#checking-the-section-boundaries)
- The in-game test confirmed an overlap of about five columns at each boundary. Hovering changes which grid is in front. Drafted a test of independent section scrolling. [In-game result](TZ_BATTLESHIP_SECTIONS_EN.md#in-game-result) · [Draft specification](TZ_SECTION_NAVIGATION_EN.md)

## Version 0.0.3

- Restored the stock lower grid binding through UI Overhaul Dynamic's layout. On section selection the engine looked for `gridBoxType "utility_slots"` directly in `section_instance_entry`. Nesting the grid inside the previous prototype's scrolling window hid every interactive utility slot.
- Removed the experimental layout from the distribution. The section still defines five small defensive and forty auxiliary slots. Scrolling beyond the fifth row remains an open specification item.
- In-game verification confirmed that all 45 lower slots appear in five rows of nine. Documented [how the designer calculates grid width on section selection](VANILLA_CHANGES_EN.md#ship-designer-interface).
- Documented cell placement order, the capacity check and [boundary cases for both fill directions](VANILLA_CHANGES_EN.md#boundary-cases-and-verification).
- Verified and documented how the layout parser handles scrollbars. Setting `verticalScrollbar` or `horizontalScrollbar` on the equipment grid itself does not enable scrolling.
- Prepared a [draft specification for testing three adjacent battleship sections](TZ_BATTLESHIP_SECTIONS_EN.md) with 50 lower slots each.

## Version 0.0.2

- Added a transparent background to the utility slot scrolling area. With version 0.0.1 the game logged a missing background for the scrollable `rb_st_utility_viewport` window at startup.

## Version 0.0.1

- Added the Soviet Interceptor section to the regular corvette designer. It has three small weapons, five small armor or shield slots, and forty auxiliary slots. Availability, model and cost match the stock Interceptor.
- Added a five-row scrolling area to the lower grid of each section in UI Overhaul Dynamic's ship designer, with room for the scrollbar to the right of the fifth column. Scroll behavior is covered by the [in-game verification scenarios](TZ_EN.md#verification).
