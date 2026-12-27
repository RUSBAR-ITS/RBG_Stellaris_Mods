# RBG_SSM — changelog

## Contents

- [4K design checks](#4k-design-checks)
- [Equipment catalog and economics](#equipment-catalog-and-economics)
- [ESS 4K window diagnosis](#ess-4k-window-diagnosis)
- [Planning the two-design test](#planning-the-two-design-test)
- [Templates in the build queue](#templates-in-the-build-queue)
- [ESS integration planning](#ess-integration-planning)
- [Version 0.0.2](#version-002)
- [Editor design](#editor-design)
- [Version 0.0.1](#version-001)

## 4K design checks

- The general specification now covers the [4K 0.1.3 layout](../RBG_SSM_4K/TZ_DEFENSE_LAYOUT_EN.md) with two defense catalogs. The standard distribution is unchanged.

- Recorded the [two 4K editor tabs and defense tooltip contents](../RBG_SSM_4K/TZ_DEFENSE_EDITOR_EN.md) in the general specification. Documentation only.
- The general specification now covers [orders from 01–10 in 4K 0.1.1](../RBG_SSM_4K/TZ_ALL_SLOTS_EN.md). The standard distribution is unchanged.
- The [general specification](TZ_EN.md) distinguishes standard and 4K limits. It records the plan for purchases through 01–10 and defense targets by specific design in the same template. Defenses count separately from the 300 equipment positions.

- Added the automatic 4K design check workflow and links to the specification and defense list research in [section 3](TZ_EN.md#3-creating-an-order-and-listing-the-template-in-the-purchase-menu).
- Updated references to the icon proposal and the shared 4K group investigation. The class label change was canceled. Standard SSM distribution remains unchanged.
- Recorded rejection of a shared 4K group and the requested [order tooltip](../RBG_SSM_4K/RESEARCH_TOOLTIP_EN.md).
- Section 3 records the agreed 4K tooltip trial for 01 with price, duration and composition below the native lines.
- Recorded the choice of [icon 02, Station](../RBG_SSM_4K/TZ_AUTO_DESIGNS_EN.md#template-icon), for all ten 4K templates in the general specification.
- Section 3 now records approval of the 4K 0.0.24 specification. Standard SSM passed its checks with no changes to its distribution.

## Equipment catalog and economics

- Recorded approval of the [4K 0.0.13 specification](TZ_CATALOG_EN.md) in the general specification. [Implementation and tests](../RBG_SSM_4K/CHANGELOG_EN.md#version-0013) apply to the 4K build. The standard distribution is unchanged.
- Updated [sections 5 and 6](TZ_EN.md#5-base-cost-and-construction-time) for a single equipment order. Discounts follow economic categories and resources, while duration and speed follow component types. Linked the 4K tests.
- Compiled an [inventory](RESEARCH_CATALOG_EN.md) of 251 vanilla definitions with costs, durations and seven economic categories. [Section 2](TZ_EN.md#2-finding-available-modules-and-buildings) covers `potential` filtering, universal templates and scrolling. Only documentation changed.

## ESS 4K window diagnosis

The shared tool now supports `--4k` for the separate [RBG_SSM_4K 0.0.1 build](../RBG_SSM_4K/CHANGELOG_EN.md). Extended record navigation and station selection checks. Standard editor 0.0.2 and its registration remain unchanged.

Compared the 3840 × 2400 launch configuration, window definitions and Stellaris 4.6.2 log. The [draft integration specification](TZ_ESS_EN.md#launch-diagnosis-and-effect-depth) now covers the conflicting layouts and call depth checks for record navigation. No fixes have been applied to build 0.0.2.

## Planning the two-design test

The shared build and checks now support [4K version 0.0.2](../RBG_SSM_4K/CHANGELOG_EN.md#version-002). Standard distribution 0.0.2 is unchanged. Its keyboard tests run separately.

Updated the [name research](RESEARCH_PLATFORM_DESIGN_EN.md#name-before-construction) with checks of input fields, design localization keys and queue references. Clarified how to test granting fixed designs without the ship designer.

Moved the two-design test to the [draft RBG_SSM_4K 0.0.2 specification](TZ_PLATFORM_DESIGN_EN.md). Updated references in the integration specification. The standard build and its registration remain unchanged.

The initial 0.0.3 draft covered granting and renaming two designs, reading a name before construction and checking direct installation of a shipyard or crew quarters from a saved record.

## Templates in the build queue

The [order platform research](RESEARCH_PLATFORM_DESIGN_EN.md) compares the owner's design records across 13 saves and checks required progress for 521 orders. It covers native renaming limits, filtering SSM hulls and a proposed test of two numbers. Code and specifications are unchanged.

Updated the selection criteria in the [platform design research](RESEARCH_TEMPLATE_OBJECT_EN.md#a-named-design). Verified platform links to starbase fleets in the save. Added examples of direct platform creation, component pricing and hull-specific speed modifiers.

The [queue object comparison](RESEARCH_TEMPLATE_OBJECT_EN.md#comparing-queue-objects) now covers 13 saves, visibility settings for individual templates and the limits of five order types. Added the documented queue entry and removal effects and a test for storing the ordered loadout on the base.

The [template object research](RESEARCH_TEMPLATE_OBJECT_EN.md) compares module, building and defense platform entries in a 4.6.2 save with game scripts and Workshop examples. It covers renaming limitations and a test of two names in the purchase menu and queue. Build 0.0.2 and the specifications are unchanged.

## ESS integration planning

Compared the ESS and ESS 4K windows and prepared the [draft integration specification](TZ_ESS_EN.md) for both SSM builds. Changes to name input are deferred until integration has been tested.

Collected Workshop examples and Gigastructures source references in the [naming section](TZ_EN.md#naming-and-renaming) for the next stage.

Verified the versions and name transfer mechanisms of Subject Rename and War Titles against local sources. The war name comes from the fleet containing the corvette. Added source locations for both mods and the game.

## Version 0.0.2

[Русский](CHANGELOG_RU.md) · [Approved specification](TZ_EDITOR_EN.md) · [In-game test](README_EN.md) · [Vanilla objects](VANILLA_CHANGES_EN.md)

- Replaced the edict and leader experiment with an editor on the Command tab of owned regular starbases. Removed the previous events, window, effects, triggers and localization.
- Added two catalogs with six native icons, a five-row template viewport, scrolling, shared counts in repeatable rows, unique building checkboxes, reordering and two removal actions.
- Added a draft, ten empire records, up to 100 positions per record, a switch prompt and cleanup when shortening a record.
- Added an on-screen RU and EN keyboard, case selection, digits, space, backspace and Ctrl shortcuts. This experiment supports up to 32 characters. Names are assembled from character codes.
- Updated the glossary, bilingual documentation and both descriptors. The external path and playsets remain unchanged.
- Added [build and verification tools](../../Instruments/RBG_SSM/README_EN.md). Checked 270 bindings, 194 paired keys, six icons, names, contents and bounds in a model. In-game testing starts with saving and reloading the first template.

## Editor design

Added the [window mockup](EDITOR_EN.svg) and [draft specification for 0.0.2](TZ_EDITOR_EN.md) to test the name and contents on the template record. Linked the mockup and experiment from the main specification. The registered 0.0.1 build is unchanged.

Both mockups now show native game icons for three modules and three buildings, including all five template rows. The specification identifies [artwork sources](TZ_EDITOR_EN.md#object-icons-and-images) and checks for their references.

Set a combined limit of 100 positions per template. Added counters for repeatable components and used positions to the mockups and specifications. Documented checks for removal order and full templates.

Moved repeatable component counters from the catalogs to the “Total of type” column in the lower Template panel. The mockup uses × to remove a specific row.

## Version 0.0.1

[Русский](CHANGELOG_RU.md) · [Approved specification](TZ_NAME_INPUT_EN.md) · [In-game test](README_EN.md) · [Vanilla objects](VANILLA_CHANGES_EN.md)

- Prepared the first experimental build for Stellaris 4.6.2. A free edict opens a single-player test of one template name.
- Added a text field in an event option. Confirmation opens a result window. A way to pass the text from the field to the script remains unidentified.
- Added player-initiated creation of one visible and one hidden test leader. The test displays both names, supports saving and canceling, and validates targets before cleanup. Reopening creates no additional leaders.
- Added RU and EN localization and glossary entries. Linked the test from the main specification.
- Registered the local build through the external `RBG_SSM.mod` file pointing to `RBG_SSM/mod/`. Playsets were left unchanged.
- Parsed the syntax and checked references, scopes and localization. A model covered 324 state combinations. Field behavior, name transfer, reloads and test leader removal still need in-game checks.
