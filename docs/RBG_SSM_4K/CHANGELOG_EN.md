# RBG_SSM_4K — changelog

## Contents

- [0.5.0 — porting the redesign to SSM 4K](#050--porting-the-redesign-to-ssm-4k)
- [Button effects study 0.4.0](#button-effects-study-040)
- [Refactoring 0.4.0](#refactoring-040)
- [Draft specification for 0.3.7](#draft-specification-for-037)
- [Editor cleanup 0.3.6](#editor-cleanup-036)
- [Orbital ring restrictions 0.3.5](#orbital-ring-restrictions-035)
- [Deep space citadel editor 0.3.4](#deep-space-citadel-editor-034)
- [Stations 0.3.3](#stations-033)
- [Fix 0.3.2](#fix-032)
- [Station test 0.3.1](#station-test-031)
- [Version 0.3.0](#version-030)
- [Trial version 0.2.5](#trial-version-025)
- [Trial version 0.2.4](#trial-version-024)
- [Trial version 0.2.3](#trial-version-023)
- [Trial version 0.2.2](#trial-version-022)
- [Trial version 0.2.1](#trial-version-021)
- [Plan after 0.2.0](#plan-after-020)
- [Version 0.2.0](#version-020)
- [Version 0.1.9](#version-019)
- [Version 0.1.8](#version-018)
- [Draft specification 0.1.8](#draft-specification-018)
- [Static platform prices](#static-platform-prices)
- [Diagnostics 0.1.7](#diagnostics-017)
- [Diagnostics 0.1.6](#diagnostics-016)
- [Draft specification 0.1.6](#draft-specification-016)
- [Version 0.1.5](#version-015)
- [Version 0.1.4](#version-014)
- [Version 0.1.3](#version-013)
- [Version 0.1.2](#version-012)
- [Version 0.1.1](#version-011)
- [Version 0.1.0](#version-010)
- [Version 0.0.24](#version-0024)
- [Version 0.0.23](#version-0023)
- [Version 0.0.22](#version-0022)
- [Version 0.0.21](#version-0021)
- [Version 0.0.20](#version-0020)
- [Version 0.0.19](#version-0019)
- [Version 0.0.18](#version-0018)
- [Version 0.0.17](#version-0017)
- [Version 0.0.16](#version-0016)
- [Version 0.0.15](#version-0015)
- [Version 0.0.14](#version-0014)
- [Version 0.0.13](#version-0013)
- [Full catalog proposal](#full-catalog-proposal)
- [Version 0.0.12](#version-0012)
- [Cost and duration research](#cost-and-duration-research)
- [Notification proposal](#notification-proposal)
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
- [Draft specification for 0.0.2](#draft-specification-for-002)
- [Version 0.0.1](#version-001)

## 0.5.0 — porting the redesign to SSM 4K

- Replaced the entire `RBG_SSM_4K/mod/` distribution with the `RBG_SSM_4K_REF` version `0.0.43` implementation. It includes equipment and defense editing, the price window, design registry, preview, ordering and installation through the station queue.
- Files, identifiers, references and events use the regular SSM 4K names. The calculations, installation order, memory optimization, graphics and both localizations are preserved. The distribution contains 366 files including 69 DDS files.
- Both descriptors specify `0.5.0`. The `Expanded Starbase Slots 4K` dependency and Stellaris `v4.6.*` target are unchanged.
- No backward compatibility. Templates, prices and orders from the old build and REF do not migrate.
- Clarified how to test with a save from before either SSM 4K or REF was enabled. [Startup guide](README_EN.md#starting-050) · [Specification](TZ_PORT_EN.md).

## Button effects study 0.4.0

The [button effects study](RESEARCH_BUTTONS_EN.md) tested sharing 774 duplicate definitions without click actions. The in-memory comparison covered all three variants. The generator, distribution and connection were unchanged.

## Refactoring 0.4.0

Trial for all three station types. At the user's request the [optimization specification](TZ_OPTIMIZATION_EN.md) was implemented as 0.4.0 in place of the working version 0.3.7.

- Equipment appears in catalogue order in the tooltip. The 30 templates use 1,580 quantity checks. Removed 102,220 position-based alternatives and 2,628 unreachable name, icon and detail alternatives. Editing and installation retain template order.
- Seven shared effects handle 604 row actions. The 30 orders share quote cleanup, storage and a purchase trigger. The generated trigger contains 11 stock checks, down from 660. Both purchase branches and rejection messages remain.
- The station quote and its ship copy store `due` only for selected items, including explicit zero shortfalls. Contents and quantities are checked before purchase and installation. Recalculation clears obsolete fields and protects paid orders. Empire limits were tested in both directions.
- Each of the 30 templates in the main build has its own reserve, label and icon. Issuing the 24 new reserves preserves existing debits. Editing, including saving a previously opened draft, stays locked until the last unit returns. Completion refunds the payer. Both reserve-free variants omit these resources.

| Variant | Bytes in 0.3.6 | Bytes in 0.4.0 | Conditions in `scripted_loc`, before → after |
|---|---:|---:|---:|
| RB_ST with reserves | 39,231,369 | 25,663,407 | 155,860 → 52,592 |
| RB_ST without reserves | 38,607,549 | 22,880,859 | 155,859 → 52,591 |
| Without RB_ST or reserves | 36,765,927 | 21,039,237 | 155,859 → 52,591 |

Effect call depth stayed within four levels in all variants. In the main build `scripted_loc/rbg_ssm_editor.txt` shrank from 232,685 to 129,417 lines. The `verify_depth` estimate of fully expanded operations without sharing rose from 22,876,623 to 23,089,715. Neither disk size nor this estimate measures process memory.

Synthetic tests covered all three builds, including row boundaries for 113 components, 30 orders, 11 resources, delivery and notifications. Parameter-expanded actions, purchase conditions and GUI bindings were compared with 0.3.6. For the seven groups from `autosave_2210.07.01.sav` the three-citadel model retained 42 fields after recalculation, down from 678. Khamkad retained 168 equipment units, 23 platforms, 4 cannons and 12 days. Tests covered two orders of slot 10, cancellation and completion in either order, owner changes and repeated events.

Before promotion, a rebuild of 0.3.0 matched the previous release byte for byte. Following the trial, [release 0.4.0](README_EN.md#stations-040) with RB_ST and reserves was promoted to `RBG_SSM_4K/mod/`. The external `RBG_SSM_4K.mod` points to this folder. All 376 files matched the trial and the fresh build byte for byte. Promotion left the game scripts and playsets unchanged.

## Draft specification for 0.3.7

- The [optimization draft](TZ_OPTIMIZATION_EN.md) records 0.3.6 measurements and proposes catalogue order for equipment tooltips and shared functions for button actions, quotes and purchase checks. Builds and the active connection are unchanged.
- Recorded the [agreed localization rules](TZ_OPTIMIZATION_EN.md#optimizing-order-tooltip-localization). Saved quantities select tooltip rows while the template determines construction order. Added baseline data for all three station types.
- Refined [order calculation and validation](TZ_OPTIMIZATION_EN.md#calculating-selected-components). The plan distinguishes absent `due` from zero remaining and includes a three-citadel example. Moving rows up and down shares one handler, bringing the total to seven effects.
- Specified a [shared purchase check](TZ_OPTIMIZATION_EN.md#purchase-checks) for 30 orders with one block of 11 stockpile comparisons. Retained quote freshness requirements and failure reasons.
- Planned [protection for all 30 templates](TZ_OPTIMIZATION_EN.md#protecting-every-template) in the main 4K trial. Added tests for concurrent orders, cancellation, reloading a save and unlocking after the final refund.
- Refined the [catalogue and template row bounds](TZ_OPTIMIZATION_EN.md#unreachable-row-and-component-combinations) in the specification. The 0.3.6 baseline contains 2,628 unreachable checks. Added examples and display tests for filtering and reordering groups.

## Editor cleanup 0.3.6

- The editor now checks that `rbg_ssm_4k_planet` exists before clearing it. Closing a starbase or deep space citadel editor no longer attempts to remove an undefined target. Closing an orbital ring editor still releases its planet.
- The model reproduced the 0.3.5 error. All three 0.3.6 variants passed save and cancel checks for each station type. Only the version and the cleanup condition changed in the mod files. [In-game verification](README_EN.md#stations-036) is pending.

## Orbital ring restrictions 0.3.5

- Updated the [ordering instructions](README_EN.md#purchase-and-completion) to explain how to open Templates and click Recalculate on each station before building, even within the same system. This update only affects documentation.
- The [4K trial](README_EN.md#stations-036) lets players save [six buildings with planetary equivalents and four with system limits](TZ_RING_CONFLICTS_EN.md) directly or when switching slots. A local restriction on the selected ring preserves the target and displays the reason. Skipped rows consume no slots, resources or time and are omitted from delivery.
- Recalculate refreshes ring equipment along with the order quote. Fixed negation of compound cancellation conditions for the stock exchange, noble estates, Psi Corps and slave processing facility. The jammer limit is independent of the transit hub and command center.
- All three 4K variants were checked for queues, capital changes, designation, both save paths, discounts, mixed orders, repeat application and stale quotes. Using Avangard data from `GAME.sav`, the model skipped all four items and delivered only the added platform. On an eligible empty ring the four items required 700 alloys, 900 rare crystals and 1,260 base days. Verified 67 files against release 0.3.0. In-game checks are pending.

## Deep space citadel editor 0.3.4

- The [4K trial](TZ_RING_CITADEL_EN.md#target-and-editor) removes the full-width building list overlapped by two scroll regions. Deep space citadels now show an empty Modules list on the left and the standard Buildings checkboxes on the right. Orbital ring rules are unchanged.
- Checked list boundaries, selecting and clearing checkboxes, switching to Defense, saving and reopening in three 4K variants. Using data from the three Deneb citadels in the 2210.07.01 autosave, the model retained the six available installed buildings without ordering duplicates. Mouse clicks and scrolling still need in-game verification.

## Stations 0.3.3

- The 4K trial opens the editor on owned rings and deep space citadels at all three levels. The 0.3.2 two-citadel registration probe and test ships are excluded. Selection, pricing and completion in 0.3.3 use the actual station. The ring header shows the planet. Deep space citadels have a single building list.
- Added independent sets 01–10, 30 service designs and six reserves for 01 and 02. The first visit to each type creates ten designs. A single editor uses 113 codes across three catalogues. Checks cover prerequisites, planet and system conflicts, queues, empire conditions and a cap of 300 equipment units. Four disputed ring entries stay disabled pending in-game confirmation. See the [catalogue](CATALOG_RING_CITADEL_EN.md).
- The quote includes influence, volatile motes, conditional charges, capacity, research and RB_ST. Rings I and II skip cannons. Tabs show separate figures. Equipment edits reuse the defense subtotals. The purchase combines eligible items and rounds the total duration once. Delivery checks the station, owner, composition and designs and sends one SSM notification on full success.
- Updated both languages, glossary, generator and checks. Verified three 4K variants, 30 slots, six levels, 299/300/301 boundaries, independent discounts, locks, delivery and the regular mixed Khamkad order in the model. All 67 release 0.3.0 files matched a rebuild. In-game verification for 0.3.3 is pending, including native effects for 12 definitions with `on_finished`.

## Fix 0.3.2

- The 0.3.1 log confirmed selection of the Avangard ring and a tier III deep space citadel in Deneb. Substitution of `$LANE$` produced invalid names `rbg_ssm_4k_probering$_design` and `rbg_ssm_4k_probea$_design`. The generator now resolves design names, targets, effect calls and log labels for the ring and both citadels before loading.
- Once a design is ready, the Templates button becomes inactive and its tooltip directs the player to the order. A separate explanation appears when other stations hold all test designs of that type. Updated both languages and test instructions.
- Connected the [0.3.2 trial](README_EN.md#station-test-032). Both 77-file builds matched. Tests covered six grant calls against actual designs, three button states and modelled returns to the selected station. All six incorrect name substitutions were rejected. Release 0.3.0 is unchanged. In-game verification is pending.

## Station test 0.3.1

- Connected the separate [station selection trial](README_EN.md#station-test-032) for a ring and two deep space citadels. Three free designs check the return route and a temporary ship tests defense placement. Paid orders on ordinary bases retain the 0.3.0 behaviour.
- Prepared generator catalogues with 77, 63 and 18 entries, ring and citadel eligibility checks, six levels, capacity modifiers, ion cannon access, influence and volatile motes for equipment. Added Orbital Ring to the glossary. The full editor for the new types remains outside the trial.
- Added tests for object selection, destination fleet, equipment, availability and costs. The 77-file trial is reproducible. It retains 65 release files, changes the window and descriptor and adds 10 files. A fresh release build matched all 67 original files. In-game verification is pending.

## Version 0.3.0

- Completed the standard starbase stage. Promoted player-tested 0.2.5 with RB_ST support and reserves for 01 and 02 to `RBG_SSM_4K/mod/`. Only its version changed. The external descriptor points to release 0.3.0 for `v4.6.*`.
- The [generator](../../Instruments/RBG_SSM/README_EN.md#ess-4k-variant) now uses four original editor files under `templates/4k/` to avoid appending rules and strings twice. Updated the version check and `refinement_030*` staging paths. 4K builds still write to `TMP`.
- All three 4K variants passed their checks and matched repeat builds byte for byte. The RB_ST variant without reserves passed a separate rerun after a shared JSON read failed during parallel checks. Standard SSM checks also passed.
- Drafted the [orbital ring and deep space citadel specification](TZ_RING_CITADEL_EN.md) and catalogue. Gameplay changes for those objects remain pending.

## Trial version 0.2.5

- Under the [approved specification](TZ_025_EN.md), the owner receives one notification with the starbase name and template number after delivery checks pass. SSM has a separate Economy setting and uses the native starbase construction icon and sound. Clicking the notification targets the starbase system.
- Equipment verification covers items accepted for installation. Normal skips are allowed. Equipment shortfalls, defense delivery failures and rejected orders suppress the success message. Existing failure reports remain available.
- Loading a draft resets the row selection. Unchecking a building or decrementing a group to zero uses a guarded removal. Shifting rows no longer compares 77 positions against `rbg_ssm_d_pick` on the right side of the condition.
- Added checks in `check.py`, Russian and English labels and two glossary entries. [In-game checks](README_EN.md#trial-025) cover settings, sound, map navigation and the editor log.
- Connected the RB_ST trial with reserves at `refinement_025/mod`. All three 4K variants passed the model checks and matched their repeat builds byte for byte. Standard SSM was checked separately. The 0.2.0 release and playsets are unchanged.

## Trial version 0.2.4

- Following the [approved specification](TZ_EQUIPMENT_RULES_EN.md), the editor checks five incompatible pairs in both directions and nine dependencies. Both add controls account for installed equipment, group order and external restrictions. Tooltips give the reason for each restriction.
- Deletion and reordering remain available. The editor checks the composition on save and when saving during a slot switch. An installed or earlier Shipyard or Beastport qualifies for the Dragon Hatchery. Quotation, purchase and installation accept both options.
- Added checks to `check.py`, RU and EN tooltips for all three 4K variants and 14 glossary entries. All three builds passed the model tests and byte comparisons against repeat builds. Standard SSM passed its separate checks. Both records from `TEST-2` were checked without changing the save.
- Connected `refinement_024/mod` with RB_ST and reserves. The tested 0.2.0 and playsets are unchanged. Tooltips, both save paths and a live hatchery order require [in-game testing](README_EN.md#trial-024).

## Trial version 0.2.3

- Under the [0.2.3 specification](TZ_023_EN.md), defense validation checks occupancy, capacity, usage fraction and discrepancy before comparing them. Empty bases with zero occupancy are valid. Incomplete calculations block defense purchases.
- Delivery logging now reads the slot, target and actual count from temporary owner variables and clears them immediately. The independent fleet check is preserved. Reserve issue and refund logs receive the slot as a number.
- Repeated pricing blocks and button conditions use shared effects and triggers with `optimize_memory`. Shortages for all 100 slot and resource pairs use `defined_text` with `value`. Tooltip composition and payment rules are unchanged.
- In-game checks cover fractional precision and updates while paused in RU and EN, fresh logs, cancellation and completion of a mixed order. The [instructions](README_EN.md#trial-023) include a separate measurement of Stellaris private memory.
- All three 4K variants passed generation, byte comparisons and model checks. After expanding shared blocks, pricing and all 2,587 buttons matched 0.2.2. Total file size for the main trial fell by 18.09%. Standard SSM passed its checks. The external `RBG_SSM_4K.mod` points to `refinement_023/mod` with RB_ST and reserves. Saves and playsets were left unchanged.

## Trial version 0.2.2

- Under the [0.2.2 specification](TZ_RESERVE_UI_EN.md) both reserves now have a [shared icon](artwork/rbg_ssm_4k_reserve.png), names referencing the template number and a refund description. Added textures for 16 modifiers. Orders for 01 or 02 still reserve one unit. Editor summaries and gameplay costs are unchanged.
- In `game.log` the slot and balance now precede the owner name. Fixed substitution escaping. Generation and checks cover builds with and without reserves. The trial remains separate from 0.2.0 and 0.2.1.
- The external `RBG_SSM_4K.mod` now points to `refinement_022/mod` with RB_ST. Playsets and saves were left unchanged.
- [Investigated the order tooltip and log](RESEARCH_ORDER_LOG_EN.md). Verified 33 equipment groups and seven defense designs at Khamkad. Documented proposed draft variable checks and counter logging. The trial build is unchanged.
- [Reviewed memory optimization](RESEARCH_MEMORY_EN.md). Identified repeated pricing blocks and visibility conditions and assessed two ways to display shortages. The composition tooltip remains unchanged.

## Trial version 0.2.1

- The [in-game check](RESEARCH_TEMPLATE_LOCK_EN.md#conclusion) confirmed locking after purchase and visible reserves in tooltips. The player rejected fractional charges. Added the [icon concept](artwork/rbg_ssm_4k_reserve.png) and [revised draft 0.2.2 specification](TZ_RESERVE_UI_EN.md). The build and its external descriptor are unchanged.
- Built a separate 4K trial under the [approved specification](TZ_021_EN.md). The player-tested 0.2.0 remains in `RBG_SSM_4K/mod`.
- Added a dedicated window title, tab costs and whole days. Tooltips combine both parts of the draft. The construction list and queue use the full saved order with one final time rounding.
- Enabled 13 components with `on_finished` while retaining native requirements and skips. Each resource refusal shows its icon and the difference from current stock.
- With `rb_st_soviet_technology`, both rates use Soviet allocations. Each resource is maximized separately within available power. Added partial unlock tests and an independent slot-by-slot comparison.
- Slots 01 and 02 test an edit lock using refundable reserves and protection of the local quote on busy bases. Slots 03–10 remain controls. Separate builds omit reserves or references to RB_ST. Native charges and refunds require a [three-base game test](README_EN.md#trial-022).

## Plan after 0.2.0

- Added removal of the `finish_pending` restriction for 13 components to the [0.2.1 plan](PLAN_EN.md). Documented the direct Beastport and Voidworm lure installation results and planned paid-order checks. The 0.2.0 distribution remains unchanged.
- Updated the plan and drafted a [specification](TZ_REFINEMENTS_EN.md) for locking paid templates, showing resource shortages and pricing Soviet defenses. Calculated reference rates using technologies from `TEST-3.sav`. Script access to the pending order's template number still needs verification. Documentation only.
- [Investigated the ship designer lock and order cancellation](RESEARCH_TEMPLATE_LOCK_EN.md). Checked queues in ten saves and modeled a refundable reserve for two numbers. Proposed a separate in-game trial. The mod files and the 0.2.0 link remain unchanged.
- The [consolidated 0.2.1 specification](TZ_021_EN.md) covers the agreed changes and the reserve trial for 01 and 02. The Khamkad example now includes rates for the Soviet technology already researched in `TEST-1.sav`.


[Русский](CHANGELOG_RU.md) · [Instructions](README_EN.md) · [Vanilla objects](VANILLA_CHANGES_EN.md)

## Version 0.2.0

- The player confirmed that combined ordering and construction work in trial 0.1.9. Version 0.2.0 records that milestone. Only the version in `descriptor.mod` changed in the distribution. The other 37 files are byte-identical to the tested build.
- Updated the version check, instructions and list of vanilla objects. The external `RBG_SSM_4K.mod` now points to `RBG_SSM_4K/mod/` in place of the trial folder. Playsets and saves were left unchanged.
- Prepared a [draft specification for tab subtotals](TZ_TAB_TOTALS_EN.md). In 0.2.0 Equipment still shows its own subtotal, while Defenses and the queue show the full order.

## Version 0.1.9

- Implemented the [approved specification](TZ_PLATFORM_ORDER_EN.md) for a standard ion cannon rate based on empire research. The generator checks the mandatory weapon, six defensive and three auxiliary slots, power balance and per-resource maxima. Both rates refresh on load, first opening without a price, research and manual recalculation. Soviet designs use standard rates.
- Enabled one combined equipment and defense order in all ten templates. The editor and tooltip show base and adjusted totals, breakdowns by type and duration in days. Orders with defenses round the combined duration once. Queue speed accounts for division precision at high construction speeds.
- Added shortfall, design validity, reservation, capacity and ten-resource stock checks, delivery of chosen designs into the base fleet and logging of the result. Blocked mixed orders retain quantities for their tooltips. Completed equipment-only orders clear their quotes. Repeated completion events do not deliver additional units.
- Checked cost and duration for [template 01 at Khamkad](README_EN.md#in-game-checks) against `TEST-1.sav`. The model rejected the order with 14 dark matter and enabled it at 19. Synthetic checks covered 168 equipment items, 23 platforms, 4 cannons, rejection on mismatches and a single additional platform. Compared 38 clean build files and checked both localizations.
- Linked the 4K trial in `TMP/RBG_SSM/4k/order_019/mod/` via the external `RBG_SSM_4K.mod`. Preserved 0.1.8 under `TMP/RBG_SSM/4k/revision_0108_source/mod/`. Playsets and saves remained unchanged. Native charges, cancellation, duration and delivery still require in-game testing.

## Version 0.1.8

- Implemented the [specification](TZ_PLATFORM_TECH_PRICE_EN.md). Every defense platform design in all ten templates uses the standard rate based on the player's research. The generator compares eligible loadouts per resource, accounting for power, section conditions and unlocked parts.
- Added recalculation on single-player load, first opening without a price, relevant research and the Recalculate button on both tabs. The empire stores ten amounts. The service design warning moved to the header.
- The editor and tooltips show base and adjusted costs for missing platforms. Outstanding ion cannons trigger an incomplete price notice. Timing, capacity, equipment purchases and the defense purchase lock are unchanged.
- Updated both localizations, the glossary, build guide, vanilla inventory and 4K connection file. Clean build and synthetic tests passed, including 16 technology sets. In-game verification remains pending.

## Draft specification 0.1.8

- Clarified that the standard platform rate applies to every platform design, including Soviet designs. Added checks for mixed and Soviet-only templates.
- Drafted the [technology-based platform pricing specification](TZ_PLATFORM_TECH_PRICE_EN.md) covering independent maxima for unlocked components, empire-level storage, automatic updates and the Recalculate button. Added partial research examples. The distribution and connection are unchanged.

## Static platform prices

- Added [rounded prices](RESEARCH_PLATFORM_PRICES_EN.md#rounded-prices) and technology conditions for five resources. Zro and nanites use the platform level. The reactor and deflectors contribute separately to dark matter. Original maxima are preserved. Documentation only.
- Compiled a [level I–VII base price table](RESEARCH_PLATFORM_PRICES_EN.md) for one standard defense platform. Two methods checked each resource maximum subject to the power budget. Calculated living metal for galvanic empires separately. Research only. Mod code and connection were unchanged.

## Diagnostics 0.1.7

- Added button context and component condition checks to the manual save research. Neither exposed component counts to SSM. Mod code was unchanged.
- Traced [component counting on manual save](RESEARCH_MANUAL_DESIGN_EN.md#components-when-the-player-clicks-save) and compared the internal section breakdown with the data available to `on_ship_designed`. Independently checked component grouping on 13 designs from `TEST.sav`. Documentation only.
- Recorded the [first in-game result](RESEARCH_MANUAL_DESIGN_EN.md#first-test-result) on 0.1.6. Saving a new platform supplied the reference via `last_created_design`. The hull and marker were confirmed. An independent check with the literal reference showed errors for all four name lookups.
- Corrected indices in log strings. Added checks for substitutions and the 14th reference scenario. Diagnostic copy 0.1.7 passed synthetic checks. Restored the external 0.1.5 descriptor for the next launch. The distribution and playsets were unchanged.

## Diagnostics 0.1.6

- Prepared an isolated 4K copy under the [approved specification](TZ_MANUAL_DESIGN_EN.md). Added a load snapshot, manual save handler, console scan, reference checks and repeated hull and name probes. Switched the external descriptor to the experiment. Preserved the 0.1.5 distribution and playsets.
- Added build, connection restore and synthetic checks. The [test procedure and limitations](RESEARCH_MANUAL_DESIGN_EN.md) cover testing before construction and missing access to loadouts. Engine behavior awaits in-game verification.

## Draft specification 0.1.6

- Drafted the [manual design save test](TZ_MANUAL_DESIGN_EN.md) to check access to names and full loadouts, including repeated components, without creating a temporary platform. The 0.1.5 distribution is unchanged.
- [Direct modifier readings](RESEARCH_DEFENSE_COST_EN.md#reactor-test) gave zero reactor modifiers and 100 added shields on both samples. Checked the ruler trait and actual shield points at different stations. Ruled out counting tier III boosters from the exported bonus.
- [In-game reactor checks](RESEARCH_DEFENSE_COST_EN.md#reactor-test) confirmed main reactors and tier III boosters for both defense types. No units matched the expected bonuses. Prepared two commands for numeric readings with a shield control.
- Prepared and tested two [reactor console checks](RESEARCH_DEFENSE_COST_EN.md#reactor-test) in simulation for built platforms and cannons. The commands check the main reactor, tier III booster and total bonus. Mod files are unchanged.
- [Traced the path from the menu to payment](RESEARCH_DEFENSE_QUEUE_EN.md). The queue item records the price. No script access to a prepayment quote through the queue was found. Compared two saves covering 521 unique orders. The 0.1.5 distribution is unchanged.
- Both [in-game shield tests](RESEARCH_DEFENSE_COST_EN.md#in-game-result) completed without new errors. Built platforms and cannons showed a positive contribution. In the catalog, `check_modifier_value` yielded no numeric design reading for either type.
- Recorded a partial shield test. Prepared separate platform and cannon commands with completion markers and a sign check for catalog readings.
- After the game rejected an absolute path via `effect_file`, prepared and cross-checked two [console test](RESEARCH_DEFENSE_COST_EN.md#shield-test) variants in simulation. Both pass the text directly via `effect`.
- Prepared a [shield test](RESEARCH_DEFENSE_COST_EN.md#shield-test) for ships, linked designs and catalog entries. Calculated reference contributions for 13 saved designs and checked the diagnostic branches. The 0.1.5 distribution code is unchanged.
- [Investigated pre-order pricing](RESEARCH_DEFENSE_COST_EN.md). Traced the native menu call, reviewed script commands and compared individual resource amounts in two saves. The single-order example gives four totals without rounding each item. Marked the separate-order calculation in the draft as obsolete. Script access to the price remains unresolved.
- The player confirmed defense capacity. The [draft specification](TZ_DEFENSE_DAYS_EN.md) replaces progress with days. Checked queues and built defenses at two stations across saves. The 0.1.5 code is unchanged.

## Version 0.1.5

- Implemented the [defense calculation](TZ_DEFENSE_QUOTE_EN.md) for all ten templates. Capacity estimates for empty and occupied bases include level, installed modules and buildings, and owner modifiers, rounded up. A usage fraction mismatch triggers a warning. Hovering over totals shows inputs and separate station ship readings.
- The draft and saved tooltip show base days and speed-adjusted work for missing platforms and cannons. Stalled construction is handled. A change in speed, capacity or usage fraction invalidates the previous quote. Mixed tooltips show a current equipment subtotal separately.
- [Checked price access](DEFENSE_ORDERS_EN.md) for two platform designs and a cannon. No full pre-order design cost was found in available script commands. A warning is shown. Purchasing templates with defenses remains disabled.
- Updated the profile, generator, both localizations, glossary and test model. Checked 397 saved orders. Both variants passed synthetic tests and all 34 4K trial files matched the distribution. Connected 0.1.5 without editing playsets. Player verification remains pending.

## Version 0.1.4

- Fixed [name lookup and defense capacity](TZ_DEFENSE_LAYOUT_EN.md#corrections-in-014). When a matching sample is missing, the editor searches the owner's ships for the same design. Corrected 219 lookup conditions covering both catalogs, the draft and saved templates. Fixed the reselect check in all 73 composition rows.
- The limit estimate and usage comparison now read dynamic values through `add` after a numeric `base`. Empty bases and inconsistent usage fractions still show “Limit unknown”.
- Corrected the model for `NOT`, `NOR` and `NAND`. The checker rejects nonnumeric `base` values. Added checks for Hamkad, obsolete designs and capacity modifiers. Both failures were reproduced on the previous build.
- Both variants passed synthetic tests. The 4K launcher descriptor was updated without changing playsets. Names, local counts, the limit and fresh logs still need in-game verification.

## Version 0.1.3

- Implemented the [approved specification](TZ_DEFENSE_LAYOUT_EN.md). The owner's platform and ion cannon catalogs now sit at the top of Defenses. Edit the template composition in the middle and review targets, units at the selected base, additions and skip reasons below. The four scroll areas retain wheel factor 16.
- Rows and tooltips use `GetDesignName` on a matching unit in the empire. Losing that unit triggers another search. Without a sample, the label shows the type, number and “Name unavailable”. A lost design must be selected again.
- Guarded missing variables and target cleanup. The limit estimate uses modifiers on the starbase ship and its owner. Empty bases and estimates inconsistent with the game's usage fraction display “Limit unknown”.
- Defenses remain available for preview in all ten slots. Equipment-only orders retain their purchase rules. Both variants passed synthetic checks. Updated the 4K launcher descriptor without changing playsets. Names, scrolling and capacity still require in-game verification.

## Version 0.1.2

- Implemented the [approved specification](TZ_DEFENSE_EDITOR_EN.md). The Equipment and Defenses tabs share one draft, visibility checkbox, Save and Cancel for all ten slots. Both tabs share the four scroll areas.
- Added a catalog for up to 73 distinct designs, installed counts and target controls. References distinguish designs. Repeated selections increase a target and changing slots clears prior draft references. Defense quantities are independent of the 300 equipment positions.
- Saved template tooltips list outstanding platforms and cannons, targets, remaining quantities and changes in capacity usage. Added checks for stale data, lost designs, base level and capacity.
- Disabled purchase and price modifiers for templates containing defenses. Equipment costs have a separate label. Equipment-only purchase and installation remain available.
- Checked both builds, the Deneb example, slot independence and capacity boundaries. Updated documentation and the 4K launcher descriptor. Design names, persistence, local limits and scrolling require in-game checks.

## Version 0.1.1

- Implemented the [approved specification](TZ_ALL_SLOTS_EN.md) for purchases from all ten saved templates in Defenses. Each slot has six resource modifiers, an individual speed modifier and a summary for the selected base. Removed the restriction to 01 and the test payment hint.
- The generator uses one list of slots. Checked tooltip references and compared every quote block with the tested slot 01 implementation from 0.1.0. The installer, events, interface and icons remain unchanged.
- Updated both localizations, instructions, vanilla object list and generator checks.
- [Defense research](DEFENSE_ORDERS_EN.md) records selection by specific design and separate capacity accounting. Checked 397 queued orders and the defense composition at Deneb in the save. Access to prices before payment remains open.
- Total file size increased from 7,793,318 to 16,294,799 bytes. Text selection tables account for 7,910,097 additional bytes. Estimated assignments with fully expanded buttons and effects rose from 8,025,047 to 8,036,549. The player checks startup and memory use in game.
- The 4K trial matched the distribution. Both 4K and standard synthetic checks passed. Updated the 4K launcher descriptor to 0.1.1 without changing playsets.

## Version 0.1.0

- Prototyping is complete. The player confirmed that build 0.0.24 worked in Stellaris.
- Updated the version in the manifest, launcher entry, build check and documentation. All mod files except `descriptor.mod` remain unchanged.
- Clarified which frames come from Proper 4K UI and which icon SSM adds.

## Version 0.0.24

- Under the [approved specification](TZ_AUTO_DESIGNS_EN.md), opening the editor grants missing designs and checks all ten slots. Removed the Check designs button and green status. Missing and duplicate warnings remain.
- Reviewed grouping by hull, shared name formatting and icon frame selection in the [defense list investigation](RESEARCH_DEFENSE_LIST_EN.md).
- [Compared three grouping mechanisms](RESEARCH_GROUPING_EN.md). Tested shared hull identity and two targets at bases with different shipyard counts in the model. The class label change was canceled.
- Added frame 71 and two sprite overrides to the local build. The `station.py` generator constructs the artwork and appends it to the Proper 4K UI sheets.
- [The shared group was rejected](RESEARCH_GROUPING_EN.md#decision). Separate headers and design names remain.
- [Traced tooltip lines](RESEARCH_TOOLTIP_EN.md). Preserved five hull stats and purchase rejection reasons.
- Added a [trial summary for 01](TZ_AUTO_DESIGNS_EN.md#order-tooltip) with final cost, time to build and groups in saved order. Each group shows target and remaining quantities, local skips and the empire cap where applicable. Quote numbers are mirrored on the station ship for localization. Stale quotes prompt reopening the editor. Complete targets show zero remaining.
- Selected [concept 02, Station](artwork/rbg_ssm_4k_icon_concepts.png), for all ten slots. The specification defines the silhouette and checks at both sizes. The concept sheet stays in the documentation outside the distribution.
- Updated the launcher entry and documentation. Both SSM variants passed synthetic checks. All 31 files in the 4K build matched the trial. The icon and tooltip need in-game verification.

## Version 0.0.23

- The [template editor](TZ_WRAP_EN.md) is 576 pixels narrower at 1440 × 1944. Row heights, 112 × 112 icon fields and four scrollbars are unchanged.
- Long module and building names can wrap at word boundaries. Name fields are 450 pixels wide in the catalogs and composition and 698 in the estimate. Short names remain vertically centered.
- Repositioned columns and buttons. Layout checks cover dimensions and wrapping settings for all 231 name fields, header placement and access to controls.

## Version 0.0.22

- The [template editor](TZ_ICONS_EN.md) now measures 2016 × 1944 pixels. It opens at screen center and remains draggable by its header. Template selection and the design check share a row. The unsaved changes prompt is centered in the editor.
- Icon fields now measure 112 × 112 for Proper 4K UI's 104-pixel icons. Name fields span 738 pixels in the catalogs, 896 in the composition and 900 in the estimate. Each catalog fits four full rows, the composition fits five and the estimate fits four.
- Updated the generator, layout checks and local 4K descriptor. Checked both SSM variants and all 28 files of the 4K build. Retained 1,397 controls, wheel factor 16, game scripts and order rules. The player checks icon and name rendering in game.

## Version 0.0.21

- The [empire limit](TZ_EMPIRE_LIMIT_EN.md) counts the owner's installed and queued buildings in all ten templates. The editor explains skipped buildings and excludes them from cost, time and slots while retaining the target.
- Template 01 rejects stale quotes before purchase. At completion against the saved quote, a newly occupied limit allows the remaining groups to proceed. A newly available limit cannot add an unpaid building.
- Checked both SSM versions, regular queues, changes to the limit, 82 icon bindings and all 28 distributed 4K files. Updated the local 4K descriptor. Icon rendering remains a separate issue.

## Version 0.0.20

- Restored the hidden `alien_message` height and scrollbar in the [standalone window](TZ_WINDOW_EN.md), along with missing native diplomacy widgets. Preserved all four visible lists and wheel factor 16.
- Six preview conditions and one quote condition now check the required scope locally. Purchase rules are unchanged.
- Compared 43 bindings with the native layout. Checked conditions without a base, both versions of SSM and byte equality across all 28 files on rebuild. Updated the local 4K launcher entry. Opening and the post-fix game log need in-game verification.

## Version 0.0.19

- Corrected the hidden portrait type that caused a crash during [editor window](TZ_WINDOW_EN.md) creation. Restored the second portrait, empire flag and native auxiliary sprites. These widgets stay hidden.
- Added a session guard to 526 editor actions. Handlers skip calculations when the original base is missing. Opening the window had logged six invalid switches to `prev` and one to `owner`.
- Verified sprite types against Stellaris files, effects without a base, repeat builds and standard SSM. Updated the local 4K entry. Window dragging, four lists, wheel factor 16 and the 300-position limit remain in place. In-game testing is pending.

## Version 0.0.18

- Moved the [editor](TZ_WINDOW_EN.md) into a separate event window with a draggable header. The starbase view retains the Templates button.
- Restored backgrounds and scrollbars in both catalogs, the composition and the estimate. Raised the wheel factor from 8 to 16. Scroll ranges still use fixed row positions.
- Bound the editor to the original base until dismissal. Save and Cancel are native event options. Losing the base blocks saving. Removed the button for transferring the estimate to another base.
- Updated checks, instructions and the local 4K launcher entry. Verified 28 package files, both 4K layouts, the session model and standard SSM. Dragging, scrolling and dismissal need in-game checks.

## Version 0.0.17

- The [0.0.17 test build](TZ_CLOSED_PANEL_EN.md) removes permanent backgrounds from all four SSM lists. Visible rows receive input. Each 29-pixel scrollbar is outside its own clipping boundary.
- The editor keeps wheel factor 8. SSM thumb dragging is temporarily unavailable. The starbase retains both ESS grids.
- Checks covered bounds, closed state visibility, 300 positions and the standard SSM build. Only the window layout and version changed in the package. Updated the local 4K launcher entry. Wheel and click routing need in-game testing.

## Version 0.0.16

- [Specification 0.0.16](TZ_CAPACITY_EN.md) raises each of the ten templates from 100 to 300 positions. Updated both localised counters, add actions and order validation. The group count remains 77.
- The installation loop uses the exact shortfall as its explicit `while` count. Groups with zero shortfall are skipped.
- Raised the wheel factor from 2 to 8 in both catalogs, the composition and the estimate. Empty space may remain below the last row. Actual speed needs in-game testing.
- Checks covered 300 identical modules, rejection at 299 slots, mixed equipment, blocking position 301 and standard SSM. Updated the local 4K launcher entry.

## Version 0.0.15

- Reviewed the composition layout after a crash when opening a base. Moved four label columns into one nested window with no scrollbar of its own. The check now counts 848 elements in the outer list and 616 in the inner window, down from 1,463 in one group. Preserved all 77 groups and 100 positions. [Diagnosis and specification](TZ_GROUP_ROWS_EN.md)
- Enabled scrollbar auto-hide and set the wheel factor on four lists. The background receives input, decorative controls pass it through and the refresh button sits above the preview.
- Build checks cover dimensions, column placement, row positions, scroll settings and element counts. Only the starbase window and descriptor version changed in the package. Updated the local launcher entry. The crash, scroll range and input still require in-game checks.

## Version 0.0.14

- During 0.0.13 startup Stellaris stopped responding. Its private memory grew from 50,151 to 50,320 MiB in 15 seconds. The `error.log` contained 19,250 SSM messages about assigning another operation inside a `modifier`. The log does not establish the cause of memory growth.
- A shared calculation was called from 528 handlers. Bounded `while` loops replace nested row and design expansions. Row operations receive indices and codes through draft variables. Scripted effects and triggers now use `optimize_memory` for template sharing.
- Missing quantity and duration adjustments now use one operation per `modifier` block. Added checks for this restriction, expansion size and scanning all 77 groups at 100 positions.
- Updated the descriptor, registration and [instructions](README_EN.md#in-game-checks). With calls fully expanded and sharing ignored, assignment and comparison nodes in buttons and their effects fell from 437,763,376 to 12,367,723. Process memory after the fix needs an in-game measurement.

## Version 0.0.13

- Built [0.0.13](README_EN.md) for `RBG_ESS_4K` under the [approved specification](../RBG_SSM/TZ_CATALOG_EN.md). Updated the descriptor and local registration. The generator processes 251 definitions through the shared parser. Regular bases use 22 modules, 55 buildings and 82 vanilla icon variants.
- Four separate lists have vertical scrollbars. The catalog filters on `potential`. Group order, targets and visibility persist. The preview accounts for existing equipment, local skips, dependencies, limits and capacity. Required additions with one of 13 unverified `on_finished` effects are preview-only.
- Updated six-resource pricing and durations by work type, owner and station ship comparisons and stale order checks. Purchases now check the stock of each required resource. Design 01 tests absolute amounts and speed in the native queue. Designs 02–10 support previews with purchases temporarily disabled.
- Trial and distribution matched across 26 files. Checked localization, the ESS window, template controls and script execution in the model, including nebula conditions, empire limits, rare crystals, Zro and mixed bonuses. Rendering, payment, duration and installation effects still need in-game checks.

## Full catalog proposal

- Extended the [draft specification](../RBG_SSM/TZ_CATALOG_EN.md#cost-and-duration) with modifier readings, six-resource and duration calculations, transfer tests on design 01 and rollout to 02–10. Added two [reference calculations](../RBG_SSM/TZ_CATALOG_EN.md#reference-calculations). In-game transfer remains unverified.
- Prepared a [draft specification](../RBG_SSM/TZ_CATALOG_EN.md) for the full catalog, four scrollbars and a construction preview that skips locally ineligible designs. Filtering and payment rules for new designs await confirmation. Game files remain at 0.0.12.

## Version 0.0.12

- [Two saved orders](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#two-orders-in-version-0012) confirm costs of 50 and 200 alloys. Documented the daily progress check and localization issues. Code remained unchanged after this test.
- For saved template 01 the editor displays missing component costs and duration before bonuses. The Fleet Academy counts twice for this calculation only. Controls 02–10 retain their prior conditions and values.
- Added a dedicated cost category and two modifiers on the selected starbase. Opening the editor, refreshing station data, checking designs and saving replace the calculation. A changed amount of work blocks purchase of 01 until refreshed. Draft editing, fulfillment and regular platforms are unchanged.
- Updated the generator, checks, both localizations, instructions, list of vanilla objects and both 4K descriptors. Trial and live builds matched. The model checked the range from 0 to 101 and both two-base scenarios. The native queue still needs [in-game checks](README_EN.md#order-price-and-duration).

Approved the [specification for design 01](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md#cost-and-duration-test-0012) to test price and duration separately at two bases. Added a [Deneb and Acrux A scenario](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#passing-the-calculation-to-the-queue) based on `TEST.sav`. The notification proposal is on hold.

## Cost and duration research

Notification work is on hold. The [calculation for missing components](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#calculating-additions-from-the-save) was checked against prices and required progress for 72 regular orders in the save. The proposed test uses one template at two bases with different Shipyard counts. Version 0.0.11 retains the test values of 50 alloys and 180 base days per order.

## Notification proposal

Player feedback prompted a [review of notifications](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#completion-notification) for defense platforms. The [draft specification](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md#deferred-template-application-notification) proposes one message per successfully applied template. The distribution remains at 0.0.11.

## Version 0.0.11

The empty-row requirement and single-component limit blocked purchases at Acrux A in 0.0.10. The [approved specification](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md#multiple-components-at-one-starbase-0011) covers ten template numbers, one row per design, additions to reach target quantities and specific rejection reasons. The [research](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#slot-addressing) covers dismantling, slot index persistence and the distinction between regular and orbital Beastports.

The [Deneb test save](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#finding-the-first-free-slot) confirms three gaps in the module row and two in the building row. The [early version specification](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md#slot-selection) starts each row at the initial installed count plus one. It adds a warning before payment and a check for three hangar replacements in the Deneb model. Automatic gap detection is deferred.

- Both 4K descriptors now specify 0.0.11. The builder generates definitions 01–10. Grants skip existing designs and the visibility checkbox applies to each saved number. The new record format has no migration for older templates.
- The editor groups repeatable modules. The 100-position limit applies to the sum of quantities. The editor shows template ranges, Target / Built / Add and separate write ranges for the selected starbase. Saving skips capacity checks.
- Purchase and completion check demand, queue and capacity in each affected row, technology, Academy prerequisites and regular Beastports in the system. The interface labels the test cost of 50 alloys per order and the base duration of 180 days. Purchase checks defense capacity.
- Installation freezes quantities before the first write, follows group order, addresses slots 1–300 and verifies the result without retries. Rejections and shortfalls generate a player message and a log entry. Only the recognized service platform is removed.
- [Checks](../../Instruments/RBG_SSM/README_EN.md) covered both build variants. The model used data from `GAME.sav` and `TEST.sav` to check slots 151–153 at Acrux A and 148–151 at Deneb. [In-game checks](README_EN.md#in-game-checks) are pending.

## Version 0.0.10

- Restored [visibility and purchase conditions](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md#visibility-and-purchase) for the two regular designs from 0.0.9. The `potential_construction` block checks the base, the saved checkbox for the corresponding slot and exactly one owned design of the given hull. Grant and completion handlers are unchanged.
- Restored the loadout, empty row, beastport conflict and defense capacity checks through `possible_construction`. Updated the checkbox explanation and blocked purchase tooltips in both languages. The user closed custom renaming. Numbered names remain in place.
- Updated both descriptors, [affected objects](VANILLA_CHANGES_EN.md), [instructions](README_EN.md#in-game-checks) and [checks](../../Instruments/RBG_SSM/README_EN.md). Synthetic checks passed for both editions. All 18 distributed 4K files matched a clean build. The model using `GAME.sav` data verified the four checkbox combinations and retention of both designs.
- The player [confirmed in game](README_EN.md#build-results) that the checkbox shows and hides templates in the defense design list.
- Added [instructions](README_EN.md#purchase-and-completion) for checking both orders in sequence in Eriga. Clearing the checkbox during construction is now an optional check. No code changes.

## Version 0.0.9

- Under the [cleanup specification](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md#cleanup-009), groups and designs now use “Template 01” and “Template 02”. The editor shows the current record number for all ten templates. Removed the `[GetDate]` experiment, `rbg_ssm_4k_probe`, the global target `rbg_ssm_4k_player` and its handlers.
- Removed `graphical_culture` from 01 and the checkbox preset from 02. Saved choices still load. The checkbox does not filter the list yet. Its tooltip warns against purchase.
- Removed the mode report, its calls from three buttons and messages for successful grants and installations. Grant, duplicate and installation checks and error reports remain. Price, duration, order conditions and completion behavior are unchanged.
- Updated the [generator and checks](../../Instruments/RBG_SSM/README_EN.md), [instructions](README_EN.md#in-game-checks), [vanilla references](VANILLA_CHANGES_EN.md) and both descriptors. Both editor variants passed their checks. All 18 files in 4K matched a clean build. Two modeled clicks on `GAME.sav` data yielded 79 → 81 → 81 designs.
- The player confirmed [visibility at Deneb](README_EN.md#build-results). Each group shows one matching design priced at 50 alloys. The Russian labels “Шаблон 01” and “Шаблон 02” contain no diagnostic markers.
- The [renaming study](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#design-renaming-in-the-engine) traced designer input, SSM button execution, design name copying and the class label in the purchase list. It checked the limits of `create_ship_design` and `set_name`. The mod files are unchanged.

## Version 0.0.8

- Removed `is_special_buildable = yes` from 01 and 02. [Engine analysis and the 0.0.7 save](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#link-to-the-template) showed that a `default` empire excludes these designs before the construction location check. All other design settings, hulls, conditions, ESS 4K UI, grants and completion logic are unchanged.
- Updated both descriptors, the game log marker, [specification](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md#designs-for-a-regular-empire-008), [Deneb procedure](README_EN.md#in-game-checks), [vanilla references](VANILLA_CHANGES_EN.md) and [build checks](../../Instruments/RBG_SSM/README_EN.md). The check requires both presets to omit the flag.
- All 18 files matched a clean build. Two modeled clicks using `GAME.sav` data yielded 79 → 81 → 81 designs. With `TEST.sav` data the count stayed at 81 and existing designs were preserved.
- The player confirmed both designs at Deneb. H01 and H02 appear as group headers, with D01 and D02 in the class labels. D02 shows the text fragments `GetDate` and `event_target`. Purchase and completion remain untested.

## Version 0.0.7

- For the [graphical culture test](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md#graphical-culture-test-007), preset 01 now specifies `graphical_culture = "humanoid_01"`. Preset 02 omits the field. Normalizing the numbers revealed no other differences between the hulls, sections and preset definitions.
- Removed `potential_construction` and `possible_construction` from 02. Neither design has SSM conditions on display or purchase. Completion checks and grants remain unchanged. Removed the unused conditions and three tooltips. Updated the checkbox explanation, test log and both descriptors.
- Updated checks, [instructions](README_EN.md#in-game-checks) and [vanilla object list](VANILLA_CHANGES_EN.md). Two modeled clicks on data from `GAME.sav` produced no duplicate designs. All 18 files matched a clean build. List visibility and the field on the granted copies require in-game verification.

## Version 0.0.6

- For the [control test](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md#control-test-006), removed `potential_construction` and `possible_construction` from 01 only. Removed the previous 01 visibility trigger. The log identifies the control design. Both conditions for 02 and the completion handlers match 0.0.5.
- New 02 drafts start with visibility checked. Cancel creates no record, and a saved off setting takes precedence.
- Updated the descriptors, tests, [Deneb procedure](README_EN.md#in-game-checks) and [object list](VANILLA_CHANGES_EN.md). Checks using `TEST.sav` ran in memory. All 18 files matched a clean build.
- The [Deneb test](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#link-to-the-template) showed neither SSM entry despite the lack of conditions on 01 and the successful editor check for 02. Compared the saves and documented a [proposed follow-up test](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md#graphical-culture-test-007).

## Version 0.0.5

- The 0.0.4 launch log reported `Invalid macro entry` in `rbg_ssm_4k_report_visibility`. Escaped the station name lookup in visibility and order completion messages. The 4K checks now validate escaping.
- Updated both descriptors and documentation. Visibility and purchase rules remain unchanged. Restart the game to load the corrected messages.

## Version 0.0.4

- The Deneb screenshot in 0.0.3 showed 12 regular designs and one ion cannon. The log confirmed both SSM links. The screenshot does not reveal the saved checkbox states. In log messages, `0$SLOT$` produced `1$` and `2$`. Whether this substitution also affected hull matching remains a hypothesis.
- Each number now uses a separate `potential_construction` check with complete hull and checkbox keys. The station tier check uses `has_starbase_size`. The grant receives complete number labels. Purchase conditions and price are unchanged.
- Checking designs and saving, including saving while switching records, evaluate the same conditions at the selected base and write the results to `logs/game.log`. Updated the generator, checks, descriptors, [instructions](README_EN.md#in-game-checks) and [object list](VANILLA_CHANGES_EN.md).
- The model reproduced the Deneb design mix with two added SSM designs. Tests covered occupied rows, independent checkboxes, duplicates and visibility diagnostics. All 18 clean build files matched the distribution. Actual display in game needs another check.

## Version 0.0.3

- In 0.0.2 the game rejected both `create_ship_design` calls before either entry could appear in the menu. Check designs now passes the full key for each missing design and calls `add_global_ship_design` before creating the country's copy. Each number has separate grant and lookup messages in `logs/game.log`.
- Both hulls now require a reactor, sensors and a combat computer. The designs specify all three components. Removed `use_design_name = yes`. Base cost, duration and visibility rules are unchanged.
- Opening and saving compare the record number against constants. The scroll limit check compares a difference in positions against zero. This avoids all three reads of `rbg_ssm_slot` and `rbg_ssm_d_end` on the right side of comparisons reported by the log.
- Updated both descriptors, [instructions](README_EN.md), [object list](VANILLA_CHANGES_EN.md) and checks. The required components match vanilla. The model covers failed grants and retries. All 18 clean build files matched the distribution.
- The [2026-12-26 game session](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#link-to-the-template) confirmed both 01 and 02 grants. Updated the instructions with the observed log labels and clarified that this build has no template name input.

## Version 0.0.2

- Added two fixed single-section designs, link checks and a button to grant missing designs. Updated the descriptor and registration. Playsets remain unchanged.
- Removed the on-screen keyboard, key bindings and character storage from 4K. Native free-text input remains unresolved. Localization tests use distinct hull and design labels, the date and the first saved entry of record 02.
- Added independent visibility checkboxes for 01 and 02. Purchase conditions check base type, matching design, loadout, empty row, ESS capacity and platform space. Each order costs 50 alloys and takes 180 days before modifiers.
- Added the completion event, single delivery of a shipyard or crew quarters, logging and removal of the service instance.
- Moved size checks into the corresponding selection scope. Changed initial comparisons and calculation of the scroll boundary. Added backgrounds to both containers. Resolution of log messages requires confirmation on launch.
- Updated the tool, terminology glossary, [game tests](README_EN.md#in-game-checks) and [affected objects](VANILLA_CHANGES_EN.md). Synthetic checks passed.

## Draft specification for 0.0.2

Revised the [specification for 01 and 02](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md). Template management stays in SSM. The service design has fixed equipment and no player editing. The [research](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#name-before-construction) separates input in SSM, dynamic label display and purchase through Defenses. All three in-game checks are pending.

Updated the [test of templates 01 and 02](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md) for ESS 4K. The draft covers removing the on-screen keyboard, the visibility checkbox, purchasing through Defenses and testing delivery of one shipyard or one crew quarters building. Added checks based on the 0.0.1 game log. Only documentation changed during planning.

## Version 0.0.1

- Created a separate editor build for `Expanded Starbase Slots 4K` and added the `RBG_SSM_4K.mod` registration. Playsets remain unchanged.
- Added Templates above the module grid and a right-hand panel at 1.8 scale to the ESS 4K window. Retained the Bureau, technical upgrade guard, both grids and scroll areas. ESS 4K still supplies the construction side panel.
- Carried over six designs with game icons, name editing, ten records of 100 entries each, counts, ordering and RU and EN localization from SSM 0.0.2.
- Moved navigation requests into the previous, next and new template buttons. Reduced maximum call depth from five to four while retaining the unsaved draft prompt.
- Added `--4k` to the shared build and check tools. Checks cover ESS layout, Bureau bindings, call depth and navigation with clean and modified drafts. [In-game checks](README_EN.md#in-game-checks) are pending.
