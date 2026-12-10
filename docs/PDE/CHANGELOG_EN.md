# PDE changelog

## Contents

- [2026-12-10 — PDE 2.2.1](#2026-12-10--pde-221)
- [2026-12-10 — Circular pagination proposal](#2026-12-10--circular-pagination-proposal)
- [2026-12-10 — Decisions for the 4.6.2 update](#2026-12-10--decisions-for-the-462-update)
- [2026-12-09 — Generator and PDE 2.1.3 candidate](#2026-12-09--generator-and-pde-213-candidate)
- [2026-11-24 — Steam Workshop description](#2026-11-24--steam-workshop-description)
- [2026-11-24 — PDE 2.1.2](#2026-11-24--pde-212)
- [2026-11-24 — PDE 2.1.1](#2026-11-24--pde-211)
- [2026-11-24 — PDE 2.1.0](#2026-11-24--pde-210)
- [2026-11-24 — Console description draft](#2026-11-24--console-description-draft)
- [2026-11-24 — Cover and decision icon concepts](#2026-11-24--cover-and-decision-icon-concepts)
- [2026-11-23 — PDE 2.0.4](#2026-11-23--pde-204)
- [2026-11-23 — PDE review for Stellaris 4.6.0](#2026-11-23--pde-review-for-stellaris-460)
- [2026-11-23 — Blocker review for Stellaris 4.6.0](#2026-11-23--blocker-review-for-stellaris-460)
- [2026-11-23 — PDE 2.0.3](#2026-11-23--pde-203)
- [2026-11-23 — Proposed menu structure](#2026-11-23--proposed-menu-structure)
- [2026-11-23 — PDE 2.0.2](#2026-11-23--pde-202)
- [2026-11-23 — PDE 2.0.1](#2026-11-23--pde-201)
- [2026-11-23 — Effects in tooltips](#2026-11-23--effects-in-tooltips)
- [2026-11-23 — PDE 2.0.0 implementation](#2026-11-23--pde-200-implementation)
- [2026-11-23 — PDE 2.0.0 specification](#2026-11-23--pde-200-specification)
- [2026-11-23 — Empire technologies and events](#2026-11-23--empire-technologies-and-events)
- [2026-11-23 — Final placement rules](#2026-11-23--final-placement-rules)
- [2026-11-23 — Shared targets for resource amounts](#2026-11-23--shared-targets-for-resource-amounts)
- [2026-11-23 — Manual placement targets](#2026-11-23--manual-placement-targets)
- [2026-11-23 — PDE 2.0.0 project layout](#2026-11-23--pde-200-project-layout)
- [2026-11-23 — Quest warnings](#2026-11-23--quest-warnings)
- [2026-11-23 — Required planet modifiers](#2026-11-23--required-planet-modifiers)
- [2026-11-23 — Effects of deposit placement and removal](#2026-11-23--effects-of-deposit-placement-and-removal)
- [2026-11-23 — Direct blocker removal](#2026-11-23--direct-blocker-removal)
- [2026-11-23 — Deposit removal requirements](#2026-11-23--deposit-removal-requirements)
- [2026-11-23 — Placement and navigation requirements](#2026-11-23--placement-and-navigation-requirements)
- [2026-11-23 — Completed Stellaris 4.5.4 deposit classification](#2026-11-23--completed-stellaris-454-deposit-classification)
- [2026-11-23 — Portal research and habitat deposits](#2026-11-23--portal-research-and-habitat-deposits)
- [2026-11-23 — Rare planetary features and story deposits](#2026-11-23--rare-planetary-features-and-story-deposits)
- [2026-11-23 — Event and unique planetary features](#2026-11-23--event-and-unique-planetary-features)
- [2026-11-23 — Remaining deposits for classification](#2026-11-23--remaining-deposits-for-classification)
- [2026-11-23 — Completed blocker classification](#2026-11-23--completed-blocker-classification)
- [2026-11-23 — Sixth batch of planetary blockers](#2026-11-23--sixth-batch-of-planetary-blockers)
- [2026-11-23 — Fifth batch of planetary blockers](#2026-11-23--fifth-batch-of-planetary-blockers)
- [2026-11-23 — Fourth batch of planetary blockers](#2026-11-23--fourth-batch-of-planetary-blockers)
- [2026-11-23 — Third batch of planetary blockers](#2026-11-23--third-batch-of-planetary-blockers)
- [2026-11-23 — Second batch of planetary blockers](#2026-11-23--second-batch-of-planetary-blockers)
- [2026-11-23 — First batch of planetary blockers](#2026-11-23--first-batch-of-planetary-blockers)
- [2026-11-23 — Astral thread deposits](#2026-11-23--astral-thread-deposits)
- [2026-11-23 — Minor artifact deposits](#2026-11-23--minor-artifact-deposits)
- [2026-11-23 — Orbital engineering research deposits](#2026-11-23--orbital-engineering-research-deposits)
- [2026-11-23 — Planetary features with society research output](#2026-11-23--planetary-features-with-society-research-output)
- [2026-11-23 — Orbital society research deposits](#2026-11-23--orbital-society-research-deposits)
- [2026-11-23 — Shrouded Crater and Chronophase Observatory](#2026-11-23--shrouded-crater-and-chronophase-observatory)
- [2026-11-23 — Orbital physics research deposits](#2026-11-23--orbital-physics-research-deposits)
- [2026-11-23 — Unity deposits](#2026-11-23--unity-deposits)
- [2026-11-23 — Nanite deposits](#2026-11-23--nanite-deposits)
- [2026-11-22 — Liquid Dark Matter and habitat deposits](#2026-11-22--liquid-dark-matter-and-habitat-deposits)
- [2026-11-22 — Orbital dark matter deposits](#2026-11-22--orbital-dark-matter-deposits)
- [2026-11-22 — Planetary zro deposits](#2026-11-22--planetary-zro-deposits)
- [2026-11-22 — Orbital zro deposits](#2026-11-22--orbital-zro-deposits)
- [2026-11-22 — Living metal deposits](#2026-11-22--living-metal-deposits)
- [2026-11-22 — Rare crystals, Exotic Mountains and Mutation Vats](#2026-11-22--rare-crystals-exotic-mountains-and-mutation-vats)
- [2026-11-22 — Orbital exotic gas deposits](#2026-11-22--orbital-exotic-gas-deposits)
- [2026-11-22 — Orbital trade and volatile mote deposits](#2026-11-22--orbital-trade-and-volatile-mote-deposits)
- [2026-11-22 — Event and origin deposits with alloy output](#2026-11-22--event-and-origin-deposits-with-alloy-output)
- [2026-11-22 — Orbital alloy deposits](#2026-11-22--orbital-alloy-deposits)
- [2026-11-22 — Consumer goods deposits](#2026-11-22--consumer-goods-deposits)
- [2026-11-22 — Planetary food deposits](#2026-11-22--planetary-food-deposits)
- [2026-11-22 — Orbital food deposits](#2026-11-22--orbital-food-deposits)
- [2026-11-22 — Planetary deposits with mineral output](#2026-11-22--planetary-deposits-with-mineral-output)
- [2026-11-22 — Arc Furnace](#2026-11-22--arc-furnace)
- [2026-11-22 — Orbital mineral deposits](#2026-11-22--orbital-mineral-deposits)
- [2026-11-22 — Special energy deposits](#2026-11-22--special-energy-deposits)
- [2026-11-22 — Orbital energy deposits](#2026-11-22--orbital-energy-deposits)
- [2026-11-22 — Broken Shackles](#2026-11-22--broken-shackles)
- [2026-11-22 — Volcanic worlds](#2026-11-22--volcanic-worlds)
- [2026-11-22 — Agriculture deposit classification](#2026-11-22--agriculture-deposit-classification)

## 2026-12-10 — PDE 2.2.1

Controls after the entries now appear in the order Next, Previous, Back, Close. With two or more pages both arrows appear on every page and wrap at both ends of the list. Root and nested menus use a shared pair of paging options.

Built the Stellaris 4.6.2 candidate with 270 screens. Compared with 2.2.0, two templates and the descriptor changed, and the shared paging block was added. Verification covered 0, 1, 10, 11, 20 and 21 visible entries and page bounds after removal. The replay produced 289 byte-identical files. [Specification](TZ_NAVIGATION_EN.md) · [Verification](../../TMP/PDE/4.6.2-pde-2.2.1-verification/verification.json)

After the in-game run on Stellaris 4.6.2, the tested build was promoted to the permanent `PDE/` directory. All 289 runtime files match the candidate byte for byte. The fresh `error.log` contains no PDE entries. [Release descriptor](../../PDE/descriptor.mod)

## 2026-12-10 — Circular pagination proposal

Drafted the specification for control order and paging between the first and last pages. [Specification](TZ_NAVIGATION_EN.md)

## 2026-12-10 — Decisions for the 4.6.2 update

The author resolved questions 1–5. Both forgotten cryo-pod tooltips now include the local requirement for Install Cryo-Pods alongside the civic removal condition in the build rules. PDE continues to remove a single instance directly. [Author decisions](../../Instruments/PDE_Build_Support/review_state.json)

The author resolved questions 6–10. Both renewed cryo-pod tooltips now describe the two acquisition routes and the role of the pods in the installation and deep sleep decisions. The machine prototype tooltips identify which specializations lose the machine world bonus to mining jobs. The author retained the menu sections and placement rules for the orbital mineral deposit and nature preserve. [Tooltip rules](../../Instruments/PDE_Build_Support/rules/external_checks.json)

The author resolved questions 11–15. The nature preserve and spawning complex removal tooltips explain what happens to the local blocker and the associated holding. The Old Towns warning names Synthetic Tourism and its requirement on the capital. The spawning complex remains in the Utility section, and the symbiotic link remains available for removal only. [Warnings](QUEST_TOOLTIP_WARNINGS_EN.md#removal-button)

The author resolved questions 16, 19 and 20. The symbiotic link removal tooltip explains the loss of its growth bonus and the continued operation of the holding with its existing counter. Both fumarole tooltips retain the building, specialization and shared technology requirement. The stifling atmosphere removal tooltip explains that another qualifying local deposit continues to meet the volatile motes requirement. [Tooltip rules](../../Instruments/PDE_Build_Support/rules/external_checks.json)

The author resolved all 23 questions. The Abandoned Wing and Destroyed Promenade remain under Star Mall with manual placement on habitats. Invasive Overgrowth remains under Utility. Its removal tooltip explains that a district slot is freed and the holding, link counter and bonus on the overlord's capital are retained. The +2 Zro deposit remains an ordinary orbital deposit with manual placement on toxic and shrouded worlds. [Author decisions](../../Instruments/PDE_Build_Support/review_state.json)

The PDE 2.1.3 candidate for Stellaris 4.6.2 (9281) incorporates the approved decisions. It includes 529 placement actions, 592 removal actions and 270 screens. A repeat build produced 288 byte-identical files. Changes from 2.1.2 affect the descriptor, the cryo-pod preview and 22 keys in each of the two localization files. The review report has no open questions. [Candidate](../../TMP/PDE/4.6.2-author-reviewed/PDE/) · [Verification](../../TMP/PDE/4.6.2-author-reviewed-verification/verification.json) · [Review report](../../TMP/PDE/4.6.2-author-reviewed/decision_review_EN.md)

Candidate 2.2.0 was built for in-game testing from the same JSON inputs and author decisions. A comparison of all 288 files with the verified 2.1.3 candidate found a single change to the `version` field in `descriptor.mod`. [2.2.0 candidate](../../TMP/PDE/4.6.2-pde-2.2.0/PDE/)

## 2026-12-09 — Generator and PDE 2.1.3 candidate

The builder lists editorial decisions affected by changes to definitions, requirements, grants and consumers. Each question includes the current PDE choice, the expressions on both sides of the patch and their sources. Authors can resolve one tooltip, retain other open questions and separately adopt a game snapshot. [Specification](../../Instruments/PDE_Build_Support/TZ_DECISION_REVIEW_EN.md) · [Review workflow](../../Instruments/PDE_Build_Support/README_EN.md#author-decisions)

The 4.6.0 → 4.6.2 comparison produced 23 questions across 16 deposits with the same inventory of 593 definitions. The fumarole entry links both tooltips to the new building and specialization checks. The accepted 4.6.0 snapshot remains the reference for subsequent builds. [Editorial report](../../TMP/PDE/4.6.2-review-final/decision_review_EN.md)

The persistent build tool generates the catalog, actions, placement conditions, menus and localization from a shared-parser snapshot. The 4.6.2 candidate updates the fumarole, stifling atmosphere and cryo pod tooltips. Cryo pod values use current game variables. [Build command](../../Instruments/PDE_Build_Support/README_EN.md)

The isolated 4.6.2 (9281) run produced 593 definitions, 529 placement actions and 592 removal actions. All 288 files matched on replay. The checks covered discovery of a synthetic deposit and removal of an obsolete tooltip after changing a technology requirement. In-game verification of the candidate is pending. [Report](../../TMP/PDE/4.6.2-build-2.1.3/report.json) · [Verification results](../../TMP/PDE/4.6.2-build-2.1.3-checks/verification.json)

## 2026-11-24 — Steam Workshop description

Prepared Russian and English descriptions in Steam markup covering Stellaris v4.6.* support, dynamic menu behavior and the number of types available for placement and removal. [English description](WORKSHOP_DESCRIPTION_EN.txt) · [Russian description](WORKSHOP_DESCRIPTION_RU.txt)

## 2026-11-24 — PDE 2.1.2

The Effects text in the planetary decisions list now explains that the decision opens a menu for adding or removing deposits and blockers on the selected body. [PDE decision](../../PDE/common/decisions/cdpd_decisions.txt)

## 2026-11-24 — PDE 2.1.1

The mod cover and planetary decision icon revisit the main menu’s “Filling the Basin” scene. The 512 × 512 cover shows the full instrument. The button has its own illustration of the amber globe, brass stylus and turquoise basin. [Cover](../../PDE/thumbnail.png) · [Decision icon at its native 45 × 45 size](artwork/cdpd_decision_editor_45x45.png)

## 2026-11-24 — PDE 2.1.0

The main menu opens with “Filling the Basin”. The 270 menu screens use 27 panoramas at 450 × 150 pixels. District and orbital resource sections have dedicated pictures. Other branches inherit the nearest parent's picture. The release includes the final two textures for minor artifacts and astral threads.

Every screen greets the operator and shows the selected body's class, name, climate where applicable, and system. Submenus show their section name below the target details. The page indicator appears when the filtered list spans at least two pages. [Console layout and in-game checks](TZ_EVENT_PANEL_EN.md)

Verified picture bindings for every screen, matched the game textures to the approved PNGs, and checked 144 combinations of language, climate and list state across root and nested screens. The mod and local launcher descriptors now report 2.1.0. Rendering in the game window awaits an in-game check.

## 2026-11-24 — Console description draft

Drafted the console layout for Stellaris 4.6. The greeting repeats on every page. Submenus show the current section and optional page number one blank line below the target details. Added examples of single-page and multi-page sections. [Full console text](TZ_EVENT_PANEL_EN.md)

The console specification now covers 27 section illustrations, how submenus inherit them and visual references from vanilla Stellaris events. It specifies a horizontal 3:1 aspect ratio and a final texture size of 450 × 150 pixels for the entire series. [Section illustrations](TZ_EVENT_PANEL_EN.md#section-illustrations)

Created three 3:1 main menu concepts depicting a green phosphor CRT, an armillary sphere and a field observatory. Each is available at its original resolution and at the 450 × 150 pixel event picture size. [Compare the concepts](../../TMP/PDE/art_concepts/2026-11-24/main_menu/comparison.png)

Two variations on the shipboard observatory concept show the globe raising a mountain range and filling a basin. [Compare at game size](../../TMP/PDE/art_concepts/2026-11-24/main_menu/comparison_armillary.png)

“Filling the Basin” (variant 05) was approved for the main menu. The original and the game-size image are stored alongside the specification. [Approved illustration](artwork/cdpd_main_menu_basin.png)

Added the “Filling the Basin” texture to the mod's event pictures for later use in the main menu. It matches the vanilla event picture format of 450 × 150 pixels in uncompressed RGB24 DDS. [Texture](../../PDE/gfx/event_pictures/cdpd_main_menu_basin.dds)

Prepared a geological cross section for the Planetary deposits screen and an orbital survey for the Orbital deposits screen. The comparison sheet shows both concepts alongside the approved main menu image at 450 × 150 pixels. [Compare the concepts](../../TMP/PDE/art_concepts/2026-11-24/deposit_sections/comparison.png)

Archived the approved planetary and orbital deposit illustrations alongside the specification and prepared 450 × 150 RGB24 DDS textures for later integration. Created concepts for the Blockers and Remove deposits sections. [All five main screens at game size](../../TMP/PDE/art_concepts/2026-11-24/blockers_and_removal/comparison.png)

Approved the Blockers and Remove deposits illustrations and verified both 450 × 150 RGB24 DDS textures against the approved PNGs pixel for pixel. Created concepts for generator, mining and agriculture districts. [Compare district illustrations](../../TMP/PDE/art_concepts/2026-11-24/ordinary_districts/comparison.png)

Approved the generator, mining and agriculture illustrations and verified their 450 × 150 RGB24 DDS textures against the PNGs pixel for pixel. New concepts depict a heat exchanger over a magma chamber for thermotechnic districts and an ore vein above a lava river for mixed volcanic districts. [Compare the volcanic districts](../../TMP/PDE/art_concepts/2026-11-24/volcanic_districts/comparison.png)

Approved the thermotechnic and mixed volcanic illustrations and verified both 450 × 150 RGB24 DDS textures against the PNGs pixel for pixel. Created the first three orbital resource concepts for energy credits, minerals and food. [Compare the orbital resources](../../TMP/PDE/art_concepts/2026-11-24/orbital_basic_resources/comparison.png)

Approved the orbital energy credits, minerals and food illustrations and verified all three 450 × 150 RGB24 DDS textures against their PNGs pixel for pixel. New concepts show a metallic asteroid sample under examination for alloys and a container transfer above a gas giant for trade. [Alloys and trade at game size](../../TMP/PDE/art_concepts/2026-11-24/orbital_alloys_trade/comparison.png)

Approved the orbital alloys and trade illustrations and verified both 450 × 150 RGB24 DDS textures against their PNGs pixel for pixel. Created concepts for volatile motes, exotic gases and rare crystals using the vanilla resource icon colors. [Compare the three strategic resources](../../TMP/PDE/art_concepts/2026-11-24/orbital_strategic_resources_1/comparison.png)

Approved the volatile motes, exotic gases and rare crystals illustrations and verified all three 450 × 150 RGB24 DDS textures against their PNGs pixel for pixel. Created orbital concepts for living metal, zro, dark matter and nanites. [Compare the four concepts](../../TMP/PDE/art_concepts/2026-11-24/orbital_strategic_resources_2/comparison.png)

Approved the orbital living metal, zro, dark matter and nanite illustrations and verified all four 450 × 150 RGB24 DDS textures against their PNGs pixel for pixel. Created orbital concepts for physics, society and engineering research. [Compare the research disciplines](../../TMP/PDE/art_concepts/2026-11-24/orbital_research/comparison.png)

Approved all three orbital research illustrations and verified their 450 × 150 RGB24 DDS textures against the PNGs pixel for pixel. The final two concepts depict minor artifacts for both station branches and astral threads. [Final two concepts](../../TMP/PDE/art_concepts/2026-11-24/orbital_artifacts_threads/comparison.png) · [All 27 illustrations at review time](../../TMP/PDE/art_concepts/2026-11-24/orbital_artifacts_threads/all_27.png)

## 2026-11-24 — Cover and decision icon concepts

Three cover and decision icon pairs are available for review. They depict an orbital survey, an asteroid sample and a surface expedition. Each pair includes a 512×512 cover and a 45×45 DDS decision icon. The comparison shows the icons enlarged and at game size. [Compare concepts](../../TMP/PDE/art_concepts/2026-11-24/comparison.png)

## 2026-11-23 — PDE 2.0.4

The release and launcher descriptors declare support for Stellaris `v4.6.*`. The English and Russian add and remove tooltips for Ghostly Canyon now list all three ethics that grant the owner’s colony +10% stability, including Absolute Spiritualist. [Vanilla dependencies](VANILLA_CHANGES_EN.md)

## 2026-11-23 — PDE review for Stellaris 4.6.0

Checked the full catalog, menus, actions, placement conditions and localization of PDE 2.0.3. Vanilla retains all 593 IDs. Seven features have a broader spiritualist condition, and the canyon tooltips in both languages list the previous ethics. The report records changes to vanilla events and decisions, synthetic check results and event registration at 4.6.0 startup. [Full report](../../TMP/PDE/v4.6.0/REPORT_EN.md)

## 2026-11-23 — Blocker review for Stellaris 4.6.0

Corona Borealis 4.6.0 (3d1a) retains all 134 blockers from 4.5.4. All 27 deposit and category source files, 12 planet class files, and the expanded placement conditions, effects and clearance rules for each blocker matched the snapshot. Across 2,379 scripts, all 735 references to these IDs matched in context and conditions. The audit also checked 33 installed DLC archives. PDE offers 127 blockers for placement and all 134 for removal. The summary lists the seven placement exclusions and the four features in the clearing results menu. [Summary](../../TMP/PDE/v4.6.0/blockers/audit.json) · [Definition comparison](../../TMP/PDE/v4.6.0/blockers/definition_comparison.json)

In Willpower, the Environmentalism tenet reduces pop upkeep on colonies within the ideology's reach for settled empires that do not use consumer goods. Each instance in `deposit_cat_blockers_natural` reduces upkeep by 5%, 10% or 15% according to the tenet tier. The category contains 21 IDs. To verify in game, add one natural blocker on an eligible colony, remove it through PDE and compare the upkeep modifier before and after each action. [Tenet](E:/SteamLibrary/steamapps/common/Stellaris/common/ideologies/tenets/00_tenets.txt:5666) · [Blocker count](E:/SteamLibrary/steamapps/common/Stellaris/common/script_values/00_script_values.txt:2328)

The full parser library build stopped at `increase_pop_political_power {` in a new Willpower file. The deposit audit skipped this file and checked all 115 effect names it declares for dependencies in expanded blocker definitions. None appeared. [Vanilla script line](E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/forceofwill_scripted_effects.txt:1879)

## 2026-11-23 — PDE 2.0.3

The main menu opens Planetary deposits, Orbital deposits, Blockers and Remove deposits. Each of the 529 placeable deposits has one path. Terminal folders contain actions only. Natural blockers share one list filtered for the selected world. The flat removal list covers deposits present on the body across all 592 known types. [PDE menu structure](MENU_STRUCTURE_EN.md)

## 2026-11-23 — Proposed menu structure

The proposed menu has separate top-level entries for planetary deposits, orbital deposits, blockers and removal. The outline lists every folder and marks each terminal list. [Proposed menu structure](MENU_STRUCTURE_EN.md)

## 2026-11-23 — PDE 2.0.2

Placement rules accept either an uncolonized world eligible for colonization or an existing colony when testing habitability. The orbital branch excludes both. A continental world qualifies for five ordinary blockers before and after colonization.

All 529 placement buttons preview the actual deposit or blocker on the selected body. All 592 removal buttons describe its properties. Conditional production, job and habitat bonuses, upkeep and shared modifiers appear in both languages. Direct removal awards no clearance rewards.

## 2026-11-23 — PDE 2.0.1

- Placement and removal tooltips for Buzzing Plains, Deep Sinkhole and Titanic Lifeforms now include a Feature effects section in English and Russian. Placement previews the vanilla effect on the selected planet. Removal lists the properties of one instance with their original signs.
- The sinkhole tooltips describe the Ranger Lodge production bonus and the Planetscapers penalties, including their conditions. Titanic Lifeforms shows its separate planet bonus, shared by all instances. [In-game verification scenarios](TZ_TOOLTIP_EFFECTS_EN.md#first-verification)

## 2026-11-23 — Effects in tooltips

Documented how the placement and removal buttons will describe planetary features and blockers. The first in-game check covers three deposits with a constant effect, a conditional bonus and a shared modifier. [Tooltip specification](TZ_TOOLTIP_EFFECTS_EN.md)

## 2026-11-23 — PDE 2.0.0 implementation

- Created the local launcher descriptor `mod/PDE.mod` for testing. It points directly to the repository’s `PDE/` directory.
- The decision opens a standalone PDE menu on an owned colony or uncolonized body in player-owned space. Placement uses the selected body’s rules. Empty branches are hidden, with up to ten available entries per page.
- Placement covers 529 IDs. The flat removal list covers 592 IDs and shows only types present on the body. Each click affects one instance. PDE removes blockers directly and maintains the paired modifier and three vanilla counters. [Effects and limitations](VANILLA_CHANGES_EN.md#planet-state)
- Both localizations display red warnings before the name and description for 205 placement actions and 84 removal actions. For seven deposits without a vanilla description, the tooltip shows monthly station output.
- Script checks compared the catalog with the 4.5.4 snapshot, expanded nested scripts and verified references, pagination and repeated operations. In-game verification of the interface, instance counts and actual bonuses is pending. [Acceptance scenarios](TZ_EN.md#acceptance)

## 2026-11-23 — PDE 2.0.0 specification

Prepared the [specification for approval](TZ_EN.md) and the [vanilla dependency register](VANILLA_CHANGES_EN.md). The requirements and project layout now specify player-only access, the same deposits across empire types and repeat placement of every eligible ID. Acceptance covers single-instance removal, required modifiers and shared blocker counters.

## 2026-11-23 — Empire technologies and events

The requirements now make placement available regardless of researched technologies or the stage of the associated empire event. Added a verification scenario for the ancient mining site before, during and after the special project.

## 2026-11-23 — Final placement rules

Recorded the final 17 per-ID placement decisions, including eligible classes, Sentinel climates and irradiation requirements. The Arcane Generator uses a full habitable ring section and the utility blocker `d_resource_consolidation_1` uses a Machine World. Both astral rift deposits remain in the register and are removable when present on a body. The requirements and catalog layout cover 529 IDs for placement and 592 for removal. The quest warning register now reflects the available buttons.

## 2026-11-23 — Shared targets for resource amounts

The PDE requirements now specify one eligible body list shared by all amounts of each basic orbital resource. All 101 IDs in the 13 basic series now use their regular vanilla resource filters. Per-amount scripted grants remain in the source descriptions. Added a verification example for energy, physics and food.

## 2026-11-23 — Manual placement targets

Recorded physical add targets, sources and outstanding cases for all 531 approved IDs in the classification register. Updated the requirements and project layout to reference it. Listed 13 shared classes and their sources for the nine Earth features and two blockers.

## 2026-11-23 — PDE 2.0.0 project layout

Documented the placement and removal button bindings for `d_energy_3`, including where to edit labels, tooltips and warning text and where to implement checks and effects. [Parts of a deposit button](PROJECT_LAYOUT_EN.md#parts-of-a-deposit-button)

Proposed the 2.0.0 package layout and file responsibilities. Documented how placement sections and the flat removal list share entries. Recorded the agreed planetary decision access rules in the requirements. [Layout proposal](PROJECT_LAYOUT_EN.md) · [Requirements](REQUIREMENTS_EN.md)

## 2026-11-23 — Quest warnings

- Updated the tooltip order for both buttons. The warning appears first, followed by a blank line, the deposit name and its full description.
- Listed placement and removal warning IDs separately and documented the risk conditions and vanilla checks for removal. [Warning register](QUEST_TOOLTIP_WARNINGS_EN.md)
- Documented both phrases, red text and the condition for using double-size lettering. [Requirements](REQUIREMENTS_EN.md#quest-warnings)

## 2026-11-23 — Required planet modifiers

- Specified how to place and remove a deposit together with its required modifier, including pre-existing and shared modifiers. Recorded the verified Titanic Life pair and its verification scenarios. [Requirements](REQUIREMENTS_EN.md#required-planet-modifiers)

## 2026-11-23 — Effects of deposit placement and removal

- Extended the rules for applying and removing intrinsic effects to every deposit. Specified how manual placement interacts with events and quests. Added verification scenarios for Savage Wildlands and Dust Caverns. [Requirements](REQUIREMENTS_EN.md#effects-of-placement-and-removal)

## 2026-11-23 — Direct blocker removal

- Specified how to remove blocker effects on direct removal. Added scenarios for district capacity, a counter shared by two blocker types, and effects supplied by an active holding. [Blocker removal requirements](REQUIREMENTS_EN.md#direct-blocker-removal)

## 2026-11-23 — Deposit removal requirements

- Documented the top-level entry with a flat list of deposits present on the selected body. Clarified in the register that exclusions apply to placement. [Remove deposits](REQUIREMENTS_EN.md#remove-deposits)

## 2026-11-23 — Placement and navigation requirements

- Recorded the agreed class and climate restrictions and rules for orbital and unique deposits, nebulae and empire origins. Documented hiding empty branches at every depth and paginating visible entries. Linked the requirements from the classification register. [Draft requirements](REQUIREMENTS_EN.md)

## 2026-11-23 — Completed Stellaris 4.5.4 deposit classification

- Recorded the final 27 deposits, including four knight quest rewards. The Promenade was already listed under blocker clearing results. [Classification register](DEPOSIT_CLASSIFICATION_EN.md)
- Excluded the three subterranean civilization markers and the Splinter Hive Symbiotic Link from manual placement. The final Stellaris 4.5.4 tally is 531 agreed deposits, 61 exclusions and one placeholder counted separately.
- The remaining CSV retains its original 49-column header and has no deposit rows. [Remaining deposits](../../TMP/PDE/v4.5.4/DEPOSITS_REMAINING_RU.csv)

## 2026-11-23 — Portal research and habitat deposits

- Recorded 19 deposits, including one Portal Research Area entry covering six modes. The Atmospheric Infuser joins the previously recorded Technological Cache. [Register](DEPOSIT_CLASSIFICATION_EN.md)
- Excluded 15 habitat crystal, gas and mote deposits from the manual menu. Recorded the three preset placements in Ithome’s Gate. The register now contains 504 IDs, with 57 exclusions and 31 deposits remaining in 31 rows. [Remaining CSV](../../TMP/PDE/v4.5.4/DEPOSITS_REMAINING_RU.csv)

## 2026-11-23 — Rare planetary features and story deposits

- Recorded 35 agreed deposits, including volcanic starting features, ordinary rare fauna and story outcomes. The six Operational Manufactorium modes share one entry. [Classification](DEPOSIT_CLASSIFICATION_EN.md)
- Excluded the temporary vault exploration marker and two deposits whose gameplay outcomes use zones. The register now contains 485 deposits, with 42 exclusions. The remaining CSV lists 65 unique IDs across 70 rows including mode variants. [Remaining deposits](../../TMP/PDE/v4.5.4/DEPOSITS_REMAINING_RU.csv)

## 2026-11-23 — Event and unique planetary features

- Added 28 agreed deposits, including Reclaimed Level under blocker clearing results and Dense Ruins under relic worlds. Added a planetary civics subsection for the Genesis Preserve. [Classification register](DEPOSIT_CLASSIFICATION_EN.md)
- The register now contains 450 unique IDs, with 39 excluded from the menu. The remaining 103 deposits occupy 113 rows including mode variants. [Remaining deposits](../../TMP/PDE/v4.5.4/DEPOSITS_REMAINING_RU.csv)

## 2026-11-23 — Remaining deposits for classification

- The remaining 131 unclassified deposits are available in a separate table. It preserves all 148 matching rows of the source matrix, including their modes and all 49 columns. The count omits the `d_null_deposit` placeholder. [Remaining deposits CSV (Russian)](../../TMP/PDE/v4.5.4/DEPOSITS_REMAINING_RU.csv)

## 2026-11-23 — Completed blocker classification

- Added 18 unusual blockers, including four Shattered Ring malfunctions and four stages of the Scholarium’s Destructive Research chain. The Overlord Spawning Complex (`d_spawning_complex_blocker`) is listed under Utility. [Blockers](DEPOSIT_CLASSIFICATION_EN.md#blockers) · [Utility](DEPOSIT_CLASSIFICATION_EN.md#utility)
- Checked all 134 IDs marked as blockers in the 4.5.4 catalog. The register includes 127 blockers, with 7 more documented as exclusions. The full register contains 422 unique deposits.

## 2026-11-23 — Sixth batch of planetary blockers

- Added 18 blockers. The eight Wilderness ruins are grouped by the original district and its count. The two Invasive Thicket entries distinguish espionage and holding placement and their respective clearing rules. [Blockers](DEPOSIT_CLASSIFICATION_EN.md#blockers) · [Utility](DEPOSIT_CLASSIFICATION_EN.md#utility)
- Excluded Wandering Forests and both Wilderness industrial ruins from manual placement. None of the three has an active placement in the 4.5.4 scripts. [PDE menu exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)

## 2026-11-23 — Fifth batch of planetary blockers

- Added 12 unusual blockers, including five Ancient Rubble variants, two Seed Bombing growths, two Shroud blockers, Scorched Plains, the Shattered Solar Array and the clearable Ship Debris from Payback. [Blockers](DEPOSIT_CLASSIFICATION_EN.md#blockers)
- Excluded `d_shimmering_structure` and `d_ship_debris_broken_shackles_blocker` from manual placement. Normal clearing is disabled, and placement alone does not start the event chain or create the dig site. [PDE menu exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)

## 2026-11-23 — Fourth batch of planetary blockers

- Added 18 blockers to the register. Raging Lavafalls and Rugged Landscape form the Volcanic subcategory. Mothballed Facilities, the overlord holding’s Nature Preserve and Malfunctioning Replicator Bay are listed under Utility with their placement and clearing behavior. [Blockers](DEPOSIT_CLASSIFICATION_EN.md#blockers) · [Volcanic](DEPOSIT_CLASSIFICATION_EN.md#volcanic) · [Utility](DEPOSIT_CLASSIFICATION_EN.md#utility)

## 2026-11-23 — Third batch of planetary blockers

- Added 18 unusual blockers with placement sources, penalties and clearing outcomes, including the kaiju armies that appear on clearance. Large Volcano and Seasonal Lava Flooding are already listed under Fire Cult. [Blockers](DEPOSIT_CLASSIFICATION_EN.md#blockers)

## 2026-11-23 — Second batch of planetary blockers

- Added 3 ordinary and 16 unusual blockers. Documented the separate placement sources of the two Decrepit Tunnels variants used in the game. Added the third variant, which has no confirmed placement, to the exclusions. [Blockers](DEPOSIT_CLASSIFICATION_EN.md#blockers) · [Exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)

## 2026-11-23 — First batch of planetary blockers

- Classified 2 ordinary and 12 unusual blockers, recording placement sources, planetary effects and clearing outcomes. Added the archaeology event blocker to the manual menu exclusions. [Blockers](DEPOSIT_CLASSIFICATION_EN.md#blockers) · [Exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)

## 2026-11-23 — Astral thread deposits

- Recorded the three orbital astral thread deposits with their monthly output, habitat research district capacity and placement sources. Listed the three derivative habitat features under manual menu exclusions. [Astral threads](DEPOSIT_CLASSIFICATION_EN.md#astral-threads) · [Exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)

## 2026-11-23 — Minor artifact deposits

- Added three mining station deposits, three research station deposits and three planetary features. Recorded monthly output, effects on district capacity and placement sources for each series. [Orbital deposits](DEPOSIT_CLASSIFICATION_EN.md#minor-artifacts) · [Planetary deposits](DEPOSIT_CLASSIFICATION_EN.md#minor-artifacts-1)

## 2026-11-23 — Orbital engineering research deposits

- Recorded all 11 orbital engineering research deposits with station output, habitat district capacity and generation weight. Documented the description and both sources for +8, and how the rift places and removes +25 together with the physics deposit. [Engineering research](DEPOSIT_CLASSIFICATION_EN.md#engineering-research)

## 2026-11-23 — Planetary features with society research output

- Added Ancient One, Avian Reserve, Cryonic Clones Monument, Ancient Stasis Pods and Titanic Lifeforms. Recorded the rewards for clearing pods, the effect of Ancient Tunnels on district capacity, and the separate effects of Titanic Lifeforms and its planet modifier. [Event deposits](DEPOSIT_CLASSIFICATION_EN.md#event-deposits) · [Cryonic clones](DEPOSIT_CLASSIFICATION_EN.md#cryonic-clones) · [Blockers](DEPOSIT_CLASSIFICATION_EN.md#blockers) · [By planet modifier](DEPOSIT_CLASSIFICATION_EN.md#by-planet-modifier)

## 2026-11-23 — Orbital society research deposits

- Recorded all 12 orbital society research deposits with their output, habitat research district capacity and generation weight. Documented which astral rift outcomes place and remove the +15 and +25 deposits and when removal occurs. [Society research](DEPOSIT_CLASSIFICATION_EN.md#society-research)

## 2026-11-23 — Shrouded Crater and Chronophase Observatory

- Recorded Shrouded Crater under Eater of Worlds events and Chronophase Observatory under Storm Chasers rewards, with placement conditions and output for both features. [Event deposits](DEPOSIT_CLASSIFICATION_EN.md#event-deposits)

## 2026-11-23 — Orbital physics research deposits

- Recorded all 11 denominations under Orbital deposits → Physics research, including monthly output, habitat research district capacity and generation weight. Documented how the rift event chain places and removes the +25 deposit. [Physics research](DEPOSIT_CLASSIFICATION_EN.md#physics-research)

## 2026-11-23 — Unity deposits

- Recorded eight unity deposits. `d_vast_unity_deposit` opens the orbital subcategory “From events”. Listed three monuments without active placement under menu exclusions. [Orbital deposits → From events](DEPOSIT_CLASSIFICATION_EN.md#from-events) · [Exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)

## 2026-11-23 — Nanite deposits

- Recorded the L-Cluster deposit, three Nanotech deposits, three replicators and the Nanite Harvest Basin. Listed the four derivative habitat features under menu exclusions. [Nanites](DEPOSIT_CLASSIFICATION_EN.md#nanites) · [Exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)

## 2026-11-22 — Liquid Dark Matter and habitat deposits

- Added Liquid Dark Matter to colony events and listed all four derivative habitat dark matter deposits under manual menu exclusions. [Event deposits](DEPOSIT_CLASSIFICATION_EN.md#event-deposits) · [Exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)

## 2026-11-22 — Orbital dark matter deposits

- Recorded all four sizes under Orbital deposits → Dark matter, with generation weights and habitat research district capacity. The +3 entry identifies its regular survey anomaly and the +10 entry identifies its unique Great Wound placement. [Dark matter](DEPOSIT_CLASSIFICATION_EN.md#dark-matter)

## 2026-11-22 — Planetary zro deposits

- Added Ghostly Canyon and Fields of Zro from Shroud Storms, two Shroud-Forged features and the Ruined Sanctum of the Dreamer from the Mindwardens chain. Listed all five derivative habitat zro deposits under manual menu exclusions. [Event deposits](DEPOSIT_CLASSIFICATION_EN.md#event-deposits) · [By origin](DEPOSIT_CLASSIFICATION_EN.md#by-origin) · [Blockers](DEPOSIT_CLASSIFICATION_EN.md#blockers) · [Exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)

## 2026-11-22 — Orbital zro deposits

- Added all five deposits under Orbital deposits → Zro. The entries list monthly output, habitat research district capacity and ordinary generation weights. Placement sources include a survey anomaly, dig sites, enclave systems and Shroud Storms. [Zro](DEPOSIT_CLASSIFICATION_EN.md#zro)

## 2026-11-22 — Living metal deposits

- Added the ordinary orbital living metal deposit, the starting deposit for galvanic empires, three vat sizes and the Sentinels’ wreckage. The derived habitat deposit is listed under manual menu exclusions. The selection rules now explain how regular survey anomalies affect the classification of orbital resources. [Living metal](DEPOSIT_CLASSIFICATION_EN.md#living-metal) · [PDE menu exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)

## 2026-11-22 — Rare crystals, Exotic Mountains and Mutation Vats

- Added five orbital rare crystal deposits, the Exotic Mountains starting deposit and the Mutation Vats archaeology deposit. [Rare crystals](DEPOSIT_CLASSIFICATION_EN.md#rare-crystals) · [Unique planetary deposits](DEPOSIT_CLASSIFICATION_EN.md#unique-planetary-deposits) · [Archaeology](DEPOSIT_CLASSIFICATION_EN.md#archaeology)

## 2026-11-22 — Orbital exotic gas deposits

- Added five orbital exotic gas deposits with mining station output, habitat reactor district capacity, generation weights and examples of scripted placement for +3 to +5. [Exotic gases](DEPOSIT_CLASSIFICATION_EN.md#exotic-gases)

## 2026-11-22 — Orbital trade and volatile mote deposits

- Added ten trade deposits and five volatile mote deposits, with base monthly mining station output and random generation weight for each. [Trade](DEPOSIT_CLASSIFICATION_EN.md#trade) · [Volatile motes](DEPOSIT_CLASSIFICATION_EN.md#volatile-motes)

## 2026-11-22 — Event and origin deposits with alloy output

- Added Arcane Device, Blue Lava, Blue Lotus Ruin, Mag-Forges and the three successive Enigmatic Robot deposits. [Event deposits](DEPOSIT_CLASSIFICATION_EN.md#event-deposits) · [By origin](DEPOSIT_CLASSIFICATION_EN.md#by-origin)

## 2026-11-22 — Orbital alloy deposits

- Excluded the entire `d_hab_alloy_*` series from every menu category, including the +4 variant in Ithome’s Gate. [Menu exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)
- Added seven orbital alloy deposits, with monthly mining station output and random generation weights. [Alloys](DEPOSIT_CLASSIFICATION_EN.md#alloys)

## 2026-11-22 — Consumer goods deposits

- Added the Arcane Replicator and Spire of Commodities to the agreed classifications. Recorded the related habitat feature, Consumer Goods Deposit, as a manual menu exclusion. [PDE menu exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)

## 2026-11-22 — Planetary food deposits

- Added Meals in Pods, Organic Slurry and Processing Pens. Recorded monthly food output, owner requirements and placement sources. [Event deposits](DEPOSIT_CLASSIFICATION_EN.md#event-deposits)

## 2026-11-22 — Orbital food deposits

- Added six ordinary orbital food deposits and their placement sources under Orbital deposits → Food. The register now contains 168 agreed deposits. [Food](DEPOSIT_CLASSIFICATION_EN.md#food)

## 2026-11-22 — Planetary deposits with mineral output

- Added Crashed Cargo Ship, Destroyed Vault, Seasonal Lava Flooding and Consolidated Resources. The register now contains 162 agreed deposits. [Register](DEPOSIT_CLASSIFICATION_EN.md#agreed-classifications)

## 2026-11-22 — Arc Furnace

- Recorded all four Arc Furnace deposits as exclusions from the PDE menu. [Menu exclusions](DEPOSIT_CLASSIFICATION_EN.md#pde-menu-exclusions)

## 2026-11-22 — Orbital mineral deposits

- Added `d_minerals_1` through `d_minerals_10` under Orbital deposits → Minerals. Recorded base output, habitat Astro-Mining Bay capacity, generation weights and examples of scripted placement. [Register](DEPOSIT_CLASSIFICATION_EN.md#minerals)

## 2026-11-22 — Special energy deposits

- Added 11 deposits, including four unique orbital deposits and the output modes of three virtual power plants. Documented the sources of Charged Atmosphere, the Order’s X-Calibrator and the Storm Capture Array. Recorded the Arcane Generator as a ring world feature with an unconfirmed placement source. [Register](DEPOSIT_CLASSIFICATION_EN.md#unique-orbital-deposits)

## 2026-11-22 — Orbital energy deposits

- Registered `d_energy_1` through `d_energy_10` under Orbital deposits → Energy, with base output, generation weight and habitat Reactor District capacity for each. [Register](DEPOSIT_CLASSIFICATION_EN.md#energy)

## 2026-11-22 — Broken Shackles

- Added the Crashed Slaver Ship to the register as a planetary deposit unique to the Broken Shackles origin. [Register entry](DEPOSIT_CLASSIFICATION_EN.md#by-origin)

## 2026-11-22 — Volcanic worlds

- Promoted Volcanic worlds to a top-level category in the register. It contains 10 mining deposits, 6 thermotechnic deposits and 1 mixed deposit. Sulfuric Lava has a single entry showing +2 mining districts and +2 Thermotechnic Forums. [Register](DEPOSIT_CLASSIFICATION_EN.md#volcanic-worlds)

## 2026-11-22 — Agriculture deposit classification

- Added 36 deposits to the register. The existing Nemma Corpses entry now shows both district types in one row. The register covers 120 deposits.
- Anomalies take priority when a deposit is available from both an anomaly and an origin. Harvester Fields are listed under Anomalies. Reviewed the three existing Multiple sources entries. [Register](DEPOSIT_CLASSIFICATION_EN.md)
- Assigned primary categories to three deposits. Organic Landfills are a blocker clearing result, Impact Crater belongs to the pre-FTL asteroid impact event, and Metal Boneyards belongs to Anomalies. Each entry lists its other sources. Removed the empty Multiple sources section.
