# RB_ST_EXP — Changelog

## Contents

- [Version 0.0.11](#version-0011)
- [Version 0.0.10](#version-0010)
- [Version 0.0.9](#version-009)
- [Version 0.0.8](#version-008)
- [Version 0.0.7](#version-007)
- [Scrollbar analysis after 0.0.6](#scrollbar-analysis-after-006)
- [Version 0.0.6](#version-006)
- [Version 0.0.5](#version-005)
- [Version 0.0.4](#version-004)
- [Version 0.0.3](#version-003)
- [Version 0.0.2](#version-002)
- [Version 0.0.1](#version-001)

## Version 0.0.11

- Under the [approved specification](TZ_GRABBED_ICON_OFFSET_EN.md), moved the selected component icon and its background 16 units to the left and 16 units up. Both layers remain at half size. Updated both descriptors.
- Verified [both layer positions](VANILLA_CHANGES_EN.md#icon-under-the-cursor). Only two interface lines changed. Placement at the pointer tip, visibility at grid edges and installation in the highlighted slot still need an in-game check.

## Version 0.0.10

- Under the [approved specification](TZ_GRABBED_ICON_EN.md), the component icon under the cursor and its background are now half their original width and height, centred in the existing `grabbed_icon` window. Updated both descriptors.
- Checked the [layer dimensions and centre](VANILLA_CHANGES_EN.md#icon-under-the-cursor). Comparison with 0.0.9 confirmed that the remaining layout and all 43 sections are unchanged. Alignment with the highlighted slot still needs an in-game check.

## Version 0.0.9

- Under the [approved addendum](TZ_ALL_SECTIONS_EN.md), 41 sections join the two corvette sections. There are now [43 variants for 13 types](VANILLA_CHANGES_EN.md#ship-and-station-sections), including both platform sides and all three deep space citadel stages. Vanilla sections, reactors, the 11 × 11 grids and global settings remain in place.
- All variants require `rb_st_exp_soviet_technology` and four retain additional requirements. AI selection weight is zero. The 22 sections with 60 A in RB_ST now have 80 A. The colossus retains 15 L and no A slots.
- Added a [generator](../../Instruments/RB_ST_EXP_Sections/README_EN.md) with a profile and naming rules. Moved red names to separate files for both languages. Updated the edict and technology descriptions and both descriptors.
- Checked 170 upper slots, lower grids, models, costs, localisation and 406 technology combinations. The repeat build matched byte for byte. Section selection, saving and reopening designs and `error.log` still need in-game verification.

## Version 0.0.8

- Applied the [approved specification](TZ_SECTION_GRID_11_EN.md) for an 11 × 11 layout in both section grids. Adjusted their pitch and the lower grid alignment. Both Soviet corvette variants retain 90 lower slots each.
- Reduced the slot window size and halved the icon, background, button and highlight scales in the shared `component_slot` template. This includes vanilla ships and space fauna. The separate fauna grids retain their pitch.
- Removed the section scrollbar, its file, background dragging and the dedicated drag background. Updated both descriptors and links in the earlier experiment documents.
- Verified syntax, bindings and [calculated bounds](VANILLA_CHANGES_EN.md#grid-without-scrolling) for 1–125 positions at eight resolutions. In-game testing is pending.

## Version 0.0.7

- Following the [approved specification](TZ_SECTION_DRAG_SCROLL_EN.md), enabled `drag_scroll = yes` only on `section_instance_entry` in the [designer](../../RB_ST_EXP/mod/interface/ship_designer.gui). To scroll, drag an open area of the background between the grids. Thumb handling and the position reset when installing a component are unchanged.
- Updated both descriptors. The comparison with 0.0.6 confirmed a single added GUI line. Checked geometry and [drag calculations](VANILLA_CHANGES_EN.md#standalone-slider-and-section-offset). The player confirmed background dragging. Stopping exactly at the center has no separate test result.
- [Investigated the position reset when installing a component](VANILLA_CHANGES_EN.md#scroll-position-retention). Compared the planet and starbase grids, the design list and section recreation. The investigation left the release unchanged.

## Scrollbar analysis after 0.0.6

- Drafted the [section background drag test](TZ_SECTION_DRAG_SCROLL_EN.md). The experiment only enables `drag_scroll` on the existing section.
- [Traced the standalone slider value](VANILLA_CHANGES_EN.md#standalone-slider-and-section-offset) in settings and container code. Checked the offset calculation for background dragging with `drag_scroll`. The distributed mod is unchanged.
- [Checked section and design list bindings](VANILLA_CHANGES_EN.md#can-a-list-host-the-section) and documented the limits of `smoothListBoxType` in the Stellaris 4.6.2 designer.
- [Compared drag handlers](VANILLA_CHANGES_EN.md#how-dragging-works) for construction queues, the design list and the section scrollbar. Checked drag calculations at 100% and 200% scale.
- Deferred the [two-window experiment](TZ_SCROLL_RANGE_EN.md). Neither window is included in 0.0.7.

## Version 0.0.6

- Following the [0.0.5 test results](TZ_SECTION_SCROLL_FIX_EN.md#results-for-005), centered the section selector at all three window widths. Hid both decorative 5 × 2 grids and kept the live slots intact.
- Removed both arrows and the round marker. The [section scrollbar](VANILLA_CHANGES_EN.md#centering-and-scrolling) uses the UI Overhaul Dynamic track and 86 × 16 thumb. Configured the background and track to pass mouse input through and the thumb to accept dragging. Kept the initial offset at zero.
- Updated both descriptors and checked [assets and geometry](VANILLA_CHANGES_EN.md#centering-and-scrolling). The in-game test showed a different thumb shape with unchanged behavior. Retaining the offset when a section is rebuilt remains an open issue.

## Version 0.0.5

- Added a [dedicated horizontal scrollbar](TZ_SECTION_SCROLL_EN.md#experiment-steps) for standard ship designer sections only. It uses a transparent background, a separate track, a 19 × 19 thumb and left and right buttons. Disabled scroll smoothing on the section container for this experiment.
- The upper grid spans the window and centers each row. Recalculated the three initial offsets for the lower grid and removed its side padding. Kept the standard fill order, the 25-column range and the direct bindings of both grids.
- Updated both descriptors. Section definitions, settings, dependencies and other windows remain unchanged. Checked the [geometry and interface assets](VANILLA_CHANGES_EN.md#centering-and-scrolling).
- The player confirmed the starting position in game and reported misaligned outlines, failed dragging, a reset on component installation and a jump to the left on double-click. Only one of the two configured arrows appeared and it did not respond to clicks.

## Version 0.0.4

- Replaced six diagnostic sections with two Soviet sections for the standard corvette. Each provides 10 small defensive slots and 80 auxiliary slots. Both retain the original models, mounts, costs and standard reactors. This release covers the corvette only.
- The one-time “RB_ST_EXP — Soviet Sections” edict grants “Soviet Shipbuilding”. Both standard sections remain available. The new names appear in red in English and Russian. Added glossary entries for the designer, the corvette and both sections.
- Ported the RB_ST ship designer with independent horizontal scrolling for each section. The lower grid supports up to 25 columns. Both descriptors list UI Overhaul Dynamic as the only dependency.
- The mod sets the command limit cap to 8,000, the naval capacity cap to 80,000, the upgrade time multiplier to 0.01 and both vivarium caps to 100,000 on load.
- Updated the [list of affected objects](VANILLA_CHANGES_EN.md). Checked package files, localisation references, settings and grid calculations. The user still needs to perform the [in-game checks](TZ_CORVETTE_SECTIONS_EN.md#verification).

## Version 0.0.3

- Replaced EXP NOT, EXP NOR and EXP NAND with two pairs of sections. EXP AND and EXP AND NOT test `AND` directly inside `prerequisites`. EXP OR AND and EXP OR AND NOT repeat the test inside `OR`.
- Within each pair, the first section requires the test technology and the second checks for its absence through a nested `NOT`. Each variant has its own file for diagnostics.
- Updated both descriptors, section labels and technology descriptions in English and Russian. Kept the one-time edict, technology grant, EXP 0 and EXP + unchanged.

During [in-game verification](TZ_AND_NOT_EN.md#verification), EXP +, EXP AND and EXP OR AND appeared after the edict. Both sections with nested `NOT` were absent before and after the edict. The game reported `NOT` as an unknown technology in both files in `error.log`.

## Version 0.0.2

- The free, one-time “RB_ST_EXP — Test section prerequisites” edict grants the player `rb_st_exp_soviet_technology`. The edict lasts one day. The technology stays with the empire and prevents repeated use. Removed the previous flag and cancellation handler.
- Removed EXP A, B and C. EXP 0 remains unconditional. EXP + requires the test technology. EXP NOT, EXP NOR and EXP NAND test negation inside `prerequisites` in separate files.
- Updated both descriptors and localisations. Added a warning that the technology grant is permanent.

In [experiment 0.0.2](TZ_PREREQUISITES_EN.md#checks), Stellaris 4.6.2 read `NOT`, `NOR` and `NAND` directly inside `prerequisites` as technology names. The three sections were absent from both lists. EXP + appeared after the edict was enacted.

## Version 0.0.1

Created a standalone experimental mod for Stellaris 4.6.2 (`v4.6.*`). It defines four sections for the standard corvette with the same slot layout as the Interceptor.

- The free, indefinite, player-only “RB_ST_EXP — Corvette section test” edict sets the `rb_st_exp_sections` flag when enabled and clears it when disabled.
- EXP 0 is an unconditional control. EXP A, B and C test the flag through `potential`, `potential_country` and `from` inside `potential`, respectively. Each variant has a separate file for game log diagnostics.
- Added English and Russian edict text and section names. The mod has its own descriptor and can be enabled independently of RB_ST.

In the [first experiment](TZ_EN.md#checks), the game reported `Unexpected token` for section-level `potential` and `potential_country`. All three variants remained visible after toggling the edict. [Affected objects](VANILLA_CHANGES_EN.md) · [Русская версия](CHANGELOG_RU.md)
