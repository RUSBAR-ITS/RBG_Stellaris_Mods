# RBG_SSM_4K_REF — changelog

## Contents

- [0.0.43 — ordering and installing a template](#0043--ordering-and-installing-a-template)
- [0.0.42 — construction template icon](#0042--construction-template-icon)
- [0.0.41 — template registration in the defense list](#0041--template-registration-in-the-defense-list)
- [0.0.40 — templates in the construction menu](#0040--templates-in-the-construction-menu)
- [0.0.39 — saved template quotes](#0039--saved-template-quotes)
- [0.0.38 — free defense slots](#0038--free-defense-slots)
- [0.0.37 — icons named by resource key](#0037--icons-named-by-resource-key)
- [0.0.36 — defense icon frame selection](#0036--defense-icon-frame-selection)
- [0.0.35 — defense icons and shared reserve textures](#0035--defense-icons-and-shared-reserve-textures)
- [Draft editor icon specification](#draft-editor-icon-specification)
- [0.0.34 — station and template revision checks](#0034--station-and-template-revision-checks)
- [0.0.33 — defense design price editor](#0033--defense-design-price-editor)
- [0.0.32 — station hull capacity](#0032--station-hull-capacity)
- [0.0.31 — platform cap and design selection checks](#0031--platform-cap-and-design-selection-checks)
- [0.0.30 — Defense tab](#0030--defense-tab)
- [0.0.29 — shared defense design registry](#0029--shared-defense-design-registry)
- [0.0.28 — equipment editor and skip reasons](#0028--equipment-editor-and-skip-reasons)
- [0.0.27 — station availability in the status line](#0027--station-availability-in-the-status-line)
- [0.0.26 — editor crash and window dragging](#0026--editor-crash-and-window-dragging)
- [0.0.25 — editor launch and equipment calculations](#0025--editor-launch-and-equipment-calculations)
- [0.0.24 — memory optimization during loading](#0024--memory-optimization-during-loading)
- [0.0.23 — station equipment editor](#0023--station-equipment-editor)
- [0.0.22 — dictionaries and equipment calculation](#0022--dictionaries-and-equipment-calculation)
- [Editor specification approval](#editor-specification-approval)
- [0.0.21 — reversed defense columns](#0021--reversed-defense-columns)
- [0.0.20 — defense design order](#0020--defense-design-order)
- [0.0.19 — design reference cleanup](#0019--design-reference-cleanup)
- [0.0.18 — defense design names](#0018--defense-design-names)
- [0.0.17 — shared card logs](#0017--shared-card-logs)
- [0.0.16 — icon fields](#0016--icon-fields)
- [0.0.15 — catalog rows](#0015--catalog-rows)
- [0.0.14 — equipment catalog](#0014--equipment-catalog)
- [Names and icons using country variables](#names-and-icons-using-country-variables)
- [Code generation scope](#code-generation-scope)
- [Row generator proposal](#row-generator-proposal)
- [0.0.13 — shared card](#0013--shared-card)
- [0.0.12 — withdrawn build](#0012--withdrawn-build)
- [Consolidated specification additions](#consolidated-specification-additions)
- [Test mod archive](#test-mod-archive)
- [0.0.11 — control design selection](#0011--control-design-selection)
- [0.0.10 — obsolete design name](#0010--obsolete-design-name)
- [0.0.9 — two names on the same pause](#009--two-names-on-the-same-pause)
- [0.0.8 — corrected name logging](#008--corrected-name-logging)
- [0.0.7 — name while paused after the deletion request](#007--name-while-paused-after-the-deletion-request)
- [0.0.6 — design names before construction](#006--design-names-before-construction)
- [0.0.5 — defense design flag](#005--defense-design-flag)
- [Specification draft](#specification-draft)
- [0.0.4 — call depth on opening](#004--call-depth-on-opening)
- [0.0.3 — module visibility](#003--module-visibility)
- [0.0.2 — primary star system lookup](#002--primary-star-system-lookup)
- [0.0.1 — two rows](#001--two-rows)
- [Editor research](#editor-research)

[Русский](CHANGELOG_RU.md)

## 0.0.43 — ordering and installing a template

- Enabled purchases in Defense Designs for all 30 slots. The gate checks the station, template revision, designs, outstanding quantities, totals, duration, modifiers, one free slot and stockpiles of 11 resources. Tooltips warn about shortages and replacement of installed equipment when rows contain gaps.
- The native queue handles payment and cancellation. Refresh retains a quote when the payer binding, duration, outstanding reservation and station queue signal agree. The queue check uses the current defense limit with active modifiers.
- Completion validates the paid plan and group order. Modules and buildings use separate slot counters. Platforms and ion cannons use exact design references. Counts are verified before notification. An empire-unique building is skipped if the limit has been reached.
- Completion removes the service ship and returns one reservation unit to the identified payer. A missing binding is logged. Added delivery, rejection and duplicate event checks.

## 0.0.42 — construction template icon

- All 30 template hulls in Defense Designs select frame 71. The REF package lacked the sheets containing that frame. Added the two SSM 4K sheets with the white Station icon and [bindings for both sizes](../../RBG_SSM_4K_REF/mod/interface/zz_rbg_ssm_4k_ref_ship_classes.gfx).
- The test checks frame indices for every template, sheet dimensions and pixel data. Frames 1–70 match Proper 4K UI. The editor still uses frames 27 and 26 for platforms and ion cannons.

## 0.0.41 — template registration in the defense list

- Fixed service design names. In 0.0.40 substituting a number inside quotes made the game request `rbg_ssm_4k_ref_design01$`. Registration now receives complete hull and design keys, such as `rbg_ssm_4k_ref_design_01` for the first starbase slot.
- Moved subtraction of installed equipment outside `modifier`, where the engine kept only the last operation. The menu now checks `tech_titans` on the station owner.
- Duration correction uses `check_variable_arithmetic` without the temporary `work_required` and `work_covered` variables. Added tests for names, scopes, outstanding quantities and rounding.

## 0.0.40 — templates in the construction menu

- Save and switch checks that `focus` exists. Refresh and registry reads verify the station before accessing `owner`. This guards the path that produced repeated errors without a station.
- The defense design list displays templates with a saved visibility check. Opening or refreshing registers missing service designs for the selected family only. Editing these designs in the ship designer is disabled. Duplicate designs hide the affected slot.
- For valid quotes the station stores a payer reference, nonzero cost modifiers and a time adjustment. The tooltip shows outstanding work, resources and time or the reason a template is unavailable. Obsolete amounts are cleared and busy reserves protected. Purchasing is disabled.
- Extended the generator and tests for visibility, repeated registration, cleanup, pricing and calls without a station.

## 0.0.39 — saved template quotes

- Opening the editor, refreshing or saving [recalculates ten slots of the station family](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_records.txt). The pass includes hidden and defense-only templates. A busy reserve protects the previous quote. An empty record clears it.
- [Defense pricing](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_saved_defense.txt) checks exact revisions against the owner's full collection. Equipment and defense share a combined price and one rounded duration. Platforms and cannons keep separate factors. Draft edits enter the quote only after saving.
- [Read-only checks](../../RBG_SSM_4K_REF/mod/common/scripted_triggers/rbg_ssm_4k_ref_quote_bindings.txt) compare the revision, designs, installed units, requirements, capacity and economic factors. Invalid records, missing prices for required units, insufficient space and empty work lists prevent an order. Publishing in the construction menu and charging resources remain outside this release.

## 0.0.38 — free defense slots

- In 0.0.37 all 30 reserves registered after restoring filenames based on resource keys. The log from 29 December 2026 at 21:51 contained none of the 60 missing icon messages.
- The preview now counts occupied slots in the [station fleet](../../RBG_SSM_4K_REF/mod/common/script_values/rbg_ssm_4k_ref_defense.txt). This includes every platform and ion cannon, including older revisions and designs outside the template. Each row still counts only its exact revision toward the target.
- The [capacity check](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_defense_bill.txt) distinguishes insufficient space from a difference in the native reading. The defense totals tooltip shows occupied, free and required slots. A dash appears when the free count cannot be verified. A discrepancy does not affect equipment calculations if no additional defenses are needed.
- Added messages in both languages for insufficient space and inconsistent readings. Neither warning prevents saving a template. Payment and order fulfillment rules are unchanged.

## 0.0.37 — icons named by resource key

- In 0.0.36 Stellaris reported missing color and grayscale icons for all 30 reserves. The [generator](../../Instruments/RBG_SSM/ref_ui/editor_ui.py) again uses two shared source images to produce `R.dds` and `R_grey.dds` for each key `R`. All 60 files match version 0.0.34. The previous shared pair was removed from the package.
- Updated 180 resource references in the [sprite file](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_reserve.gfx). Kept the 240 references to six shared modifier icons and the defense pictograms confirmed in game in 0.0.36.
- The [icon test](../../Instruments/RBG_SSM/ref_ui/tests/test_ui.py) now compares each pair with the source images. Resource loading in 0.0.37 still needs verification in fresh game logs.

## 0.0.36 — defense icon frame selection

- The Hamkad screenshot from 0.0.35 showed the science ship symbol in both columns and the composition. It matches the first frame of the sheet. The [bindings](../../Instruments/RBG_SSM/ref_ui/defense_bindings.py) now use one 70-frame text sprite. Both localizations select the frame in the inline token, using `|27` for platforms and `|26` for ion cannons. The [tests](../../Instruments/RBG_SSM/ref_ui/tests/test_ui.py) verify the sheet, frame count and full tokens in both languages.
- The 0.0.35 logs from 29 December 2026 show all 30 reserves registered at 21:10:06. The game reported missing normal and gray icons for each `rbg_ssm_4k_ref_reserve_N` with N from 1 to 30 (`strategic_resource.cpp:512` and `strategic_resource.cpp:537`), totaling 60 messages. No REF modifier icon errors were logged. Under the [acceptance criteria](TZ_EDITOR_ICONS_EN.md#in-game-acceptance), resource icon loading requires a separate decision. Reserve files are unchanged.

## 0.0.35 — defense icons and shared reserve textures

- Following the [approved specification](TZ_EDITOR_ICONS_EN.md), the defense catalog and template composition use native `GFX_ship_class_medium` frames. The platform shield uses frame 27 and the ion cannon uses frame 26. Both fields retain their sizes and bindings.
- Eight files replace 300 in the two reserve directories. All 30 reserves share color and grayscale icons. For production, upkeep and cost the [exporter](../../Instruments/RBG_SSM/ref_ui/export_reserve_modifiers.ps1) adds an operation symbol and a plus sign or green graph to the lock. Logistics and the general multiplier share the same pairs as energy credits.
- The [generator](../../Instruments/RBG_SSM/ref_ui/editor_ui.py) retains 180 resource sprite names and registers 240 modifier names. The [tests](../../Instruments/RBG_SSM/ref_ui/tests/test_ui.py) check name mappings, directory contents and frame selection in every row. Game scripts, localization and economic behavior are unchanged. Engine loading still needs in-game verification.

## Draft editor icon specification

- The [draft specification](TZ_EDITOR_ICONS_EN.md) covers native defense icons and eight shared reserve textures. It identifies both design frames, maps 420 sprite names and describes a single launch log check. Build 0.0.34 remains unchanged.

## 0.0.34 — station and template revision checks

- The 0.0.33 log at 15:01:51 on 29 December 2026 recorded one read of a missing planet target and 29 reads of missing revision fields. The [session check](../../RBG_SSM_4K_REF/mod/common/scripted_triggers/rbg_ssm_4k_ref_session.txt) now compares planets only for an orbital ring with both references available. Losing either reference blocks edits.
- The [generator](../../Instruments/RBG_SSM/ref_ui/editor_ui.py) selects the current template by `ui_id` in `same_revision` and checks the station family and slot. It reads the stored revision only when present. The initial revision before the first save is zero.
- The English and Russian Edit price tooltips explain how to add component and section base amounts for one unit. Updated the [glossary](../../Glossary/rbg_ssm_terms.json), checks, documentation and both descriptors.

## 0.0.33 — defense design price editor

- Following the capacity check in 0.0.32, the session log starting at 14:39 on 29 December 2026 showed no REF errors. The temporary caption cleanup warning was removed from the test instructions based on the user's in-game results. Caption handling is unchanged.
- Added a separate [price window](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_manual_price.gui). Catalog and composition buttons open the same revision by key `H`. All ten amounts remain visible. Obsolete rows disable price editing. A busy revision allows inspection only.
- Restoring the original amounts clears the edit flag. Price edits share the template save and cancel actions. The preview includes outstanding quantities, discounts and speed by defense type. Both tabs show the combined total in their tooltips and mark partial totals when a required price is missing.
- Updated bindings, both languages, glossary, checks and both descriptors. Order placement and resource deductions remain outside this release.

## 0.0.32 — station hull capacity

- In 0.0.31 the editor showed 58 for Hamkad while the station displayed a cap of 230. In the session starting at 14:29 on 29 December 2026, `error.log` recorded a compilation failure for `rbg_ssm_4k_ref_defense_level`. The level cards passed four extra fields. The hull contribution stayed at zero.
- The [dictionary](../../Instruments/RBG_SSM/ref_ui/dictionary.py) keeps all level fields. The [reader](../../RBG_SSM_4K_REF/mod/common/inline_scripts/rbg_ssm_4k_ref_readers/rbg_ssm_4k_ref_defense_level.txt) passes only `HULL` and `CAPACITY` to the effect. The formula and modifiers are unchanged.
- Added a check for the argument set of all 11 calls after expansion and the Hamkad case from the [0.4.0 test](../../Instruments/RBG_SSM/check.py#L2067). A base of 15, a flat bonus of 5 and a factor of 11.5 give 230. Without the hull, rounding 57.5 up gave 58.

## 0.0.31 — platform cap and design selection checks

- The bottom totals row on Defense displays the selected station’s defense platform cap even with an empty template. The [calculation](../../RBG_SSM_4K_REF/mod/common/script_values/rbg_ssm_4k_ref_defense.txt) reads the hull value from the level dictionary, reuses the installed equipment bonus and applies owner modifiers. Planned construction and occupied slots do not change the overall cap.
- In the 0.0.30 session starting at 14:08 on 29 December 2026, `error.log` recorded 30 attempts to resolve dynamic catalog references without a scope and 27 reads of missing variables. Opening checks the station reference and catalog cleanup checks the country scope. Revision matching, row count comparison and design selection check for `work_r`, `work_arms`, `work_final` and `ui_expected` before comparison.
- Updated bindings for 11 levels, Russian and English text and tests for conditions before assignments and for the cap calculation. A fresh in-game log after restart is required to confirm whether these messages recur.

## 0.0.30 — Defense tab

- The [editor](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_editor.gui) now includes the Defense tab. Two columns list platforms and ion cannons, reversing each category separately. A warning appears above the combined limit of 30 designs. Both tabs share the draft and the same four scrolling areas.
- Click a design to add it or increase its target. In the composition panel, reduce quantities, remove a row or select a replacement for an obsolete revision. Replacement checks the category, orders and duplicates across all affected templates. Saving commits the change.
- The [preview](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_defense.txt) counts installed units of the same revision. It shows reasons for skipped or blocked work, totals by category and required slots. The price window, costs, time, free defense slots and ordering remain pending.
- Refreshing equipment preserves defense counts. Design fields use the `ui_project` prefix to avoid the `ui_m` module cleanup mask.
- Added [tab bindings](../../Instruments/RBG_SSM/ref_ui/defense_bindings.py), text in both languages, glossary sources and command and layout checks. Shared scripts use `optimize_memory`.

## 0.0.29 — shared defense design registry

- Both save actions use a shared [write plan](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_registry.txt). It matches revisions against the full collection, counts references across 30 templates and rechecks reserves before writing. A refusal preserves the slot, draft and prior calculations. The status line explains the reason.
- The registry stores a revision reference, type and ten price components. Each template stores ordered registry positions and individual targets. Rebinding reuses the existing revision’s position and price or assigns a released position with a new price. Each affected template revision advances once.
- Added [registry bindings](../../Instruments/RBG_SSM/ref_ui/registry_bindings.py) and checks for shared writes, the 30-design limit and refusals. The call depth check follows actual dispatch operations. Shared procedures use `optimize_memory`.
- The Defense tab remains disabled. Tests supply defense rows, prices and pending replacements directly in the draft.

## 0.0.28 — equipment editor and skip reasons

Approved the [specification addendum](TZ_EDITOR_UI_EN.md) covering seven requests. The [layout](EDITOR_UI_PROPOSAL_EN.svg) and [tooltip examples](EDITOR_UI_DETAILS_EN.svg) record option A.

- Catalog labels start 18 units after the icon field. Building rows and the visibility option have separate checkboxes. The red remove cross sits in line with the arrows.
- An unavailable addition disables the row controls and quantity increase. Tooltips distinguish template, station, planetary and system conflicts, prerequisites and limits. Selected buildings can still be removed from a full template.
- Preview has five columns with fixed headers. Each state explains why work was skipped or blocked. A symbol and light purple text identify warnings. The footer counts skipped items and lists their names and reasons in template order on hover.
- Aligned the totals, action area and status line. Cancel and Save both measure 580 × 58 with a gap of 4.
- The generator adds a single `feedback` pass over the current preview and a warning icon. Added catalog, skip and layout checks and updated the glossary. Record format and order calculations stay unchanged.

## 0.0.27 — station availability in the status line

- In 0.0.26 the status line reported a lost station while editing at Khamkad. Quantity changes and recalculation still worked. The log from that session contains no errors with the `rbg_ssm_4k_ref_` prefix.
- The [interface generator](../../Instruments/RBG_SSM/ref_ui/editor_ui.py) now selects the lost station message and outpost mode in `potential`. This uses the same `session` check as editing. Three mutually exclusive variants occupy the same space in the [window](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_editor.gui). Text and tooltips no longer resolve the station in `defined_text`. Save restrictions still take priority at an outpost.
- Added checks for line visibility, message priority and tooltip bindings in both languages. Updated both descriptors. Edit and save conditions are unchanged.

## 0.0.26 — editor crash and window dragging

- The 4.6.2 dump from 29 December 2026 at 09:19:31 recorded a read access violation. Its stack matched the [26 December crash](../RBG_SSM_4K/TZ_GROUP_ROWS_EN.md). The count of 1309 matched the estimate for the composition list. All 1024 available entries matched the type order in the 0.0.25 layout. This points to a group overflow. The exact engine limit is unknown.
- In the [editor window](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_editor.gui), row numbers, icons and names for all 77 rows now live in `rbg_ssm_4k_ref_composition_labels` without independent scrolling or clipping. The list and its labels have estimated loads of 848 and 462. All 770 composition buttons retain their coordinates and handlers. The dynamic caption passes mouse input to the movable window.
- The 0.0.25 log no longer reported reader argument or modifier icon errors. There were still 60 reports of missing standard and grayscale reserve icons. The generator writes individual files named after each resource and registers the text icon variants.
- Extended [interface checks](../../Instruments/RBG_SSM/ref_ui/tests/test_ui.py) to cover group size, label layer membership, caption mouse transparency and matching files to resource keys. Updated both descriptors.

## 0.0.25 — editor launch and equipment calculations

- As specified in the [amendment](TZ_EDITOR_FIXES_EN.md), direct window targets bind the original station, country and ring planet. A dynamic caption displays the station name. A lost binding blocks edits.
- Each of the 113 cards feeds one of nine [reader scripts](../../RBG_SSM_4K_REF/mod/common/inline_scripts/rbg_ssm_4k_ref_readers/). Separate selectors take an index alone or a column and index. Components without dependencies check for the composition count. An absent required count invalidates the calculation, while an explicit zero is valid.
- Registered 60 regular and grayscale reserve icons backed by two shared textures and added 240 modifier icon files. Reserve amounts are unchanged.
- Extended [checks](../../Instruments/RBG_SSM/ref_ui/README_EN.md) for station entry, cleanup, target loss, arguments and resources. All 136 effects and 438 triggers start with `optimize_memory`. Updated both descriptors.

## 0.0.24 — memory optimization during loading

- Enabled `optimize_memory` template sharing for 135 scripted effects and 81 additional triggers. All 135 effects and 437 triggers in REF now start with this directive.
- Updated the [binding generators and package check](../../Instruments/RBG_SSM/ref_ui/README_EN.md). The check requires exactly one leading directive per definition. Removing the newly inserted directives reproduces the 0.0.23 scripts byte for byte.
- Updated both descriptors. The user confirmed lower memory use during loading. Both attempts to open the editor at Khamkad produced empty lists.
- The 4.6.2 log contained 31 compiler diagnostics, a station reference error, a missing count read and 300 reserve icon messages. Prepared a [specification amendment](TZ_EDITOR_FIXES_EN.md).

## 0.0.23 — station equipment editor

- Added Templates and Refresh to the [station window](../../RBG_SSM_4K_REF/mod/interface/zz_rbg_ssm_4k_ref_starbase_view.gui). Implemented station resolution, ownership checks, one-time reserve issuance, ten-slot refresh and separate last selections per family.
- Connected the [editor](../../RBG_SSM_4K_REF/mod/interface/rbg_ssm_4k_ref_editor.gui), localization and catalog. Implemented target changes, building toggles, removal and reordering, shortfall preview, refusal reasons and totals with rounded combined duration.
- Implemented normal and navigation saves, discard, stay and the visibility flag. Added revision and reserve guards and record shape checks. This covers equipment. Defense and the queue remain disconnected.
- Added [bindings and checks](../../Instruments/RBG_SSM/ref_ui/README_EN.md). Updated both descriptors. Station entry and rendering await in-game verification.

## 0.0.22 — dictionaries and equipment calculation

- Archived [test bench 0.0.21](archive/0.0.21/README_EN.md) together with instructions and results. Legacy tools read the archive without writing. Updated the REF name and version in both descriptors. Retained the Expanded Starbase Slots 4K dependency.
- Added [editor tools](../../Instruments/RBG_SSM/ref_ui/README_EN.md), 4.6.2 rules and fixtures. The 189 data files cover 113 components, 118 variants, 60 technologies, 11 levels and two defense kinds. Five binding files build separately.
- Added visibility, compatibility and construction conditions, technology cache, population, folding and paired cell checks. Each lure selects its variant from the encounter with that species.
- Implemented loading equipment from 30 slots, draft validation and reverse indexing. The calculation covers installed equipment, local skips, ESS space, category discounts, time by slot kind and defense capacity bonuses. The purchase check for outstanding equipment is read-only.
- Added selection of the first 30 matching designs with per-kind reversal, revision matching across the full collection and temporary reference cleanup.
- Added dictionary, call expansion and model checks. Game windows, joint save, defense calculation and queue integration remain pending. This build has not been tested in Stellaris.

## Editor specification approval

On 29 December 2026 the user approved the [consolidated specification](TZ_EDITOR_LAYOUT_EN.md) in full. Related documents record the [decisions on storage, references, dictionaries, procedures and windows](TZ_EDITOR_LAYOUT_EN.md#approved-decisions). Updated tables of contents, links and explanations in the studies and test bench documentation. This documentation-only change keeps the test bench at 0.0.21.

## 0.0.21 — reversed defense columns

- In `.105` the first 30 designs retain their original K and revision references. Platforms and cannons now appear in reverse order within their respective columns, including across page boundaries. K=31 remains separately accessible.
- The window selects the first platform or, if none are present, the first cannon. The name view and log report the position in the reversed column.
- Updated [checks](../../Instruments/RBG_SSM/ref_ui/verify.py), documentation, titles and both descriptors. Model checks passed. [The player confirmed](archive/0.0.21/README_EN.md#results) platform reversal in `.105` with 12 platforms and one cannon.
- Documentation only. The [consolidated draft](TZ_EDITOR_LAYOUT_EN.md#test-bench-results) separates results for `.101`–`.105` from editor acceptance checks and [decisions for review](TZ_EDITOR_LAYOUT_EN.md#approved-decisions). Clarified selection and reversal of designs, validation beyond the catalog limit, price retention, row bindings and scrolling, label and construction conditions, card access and version updates. Updated references to results in the studies, bench specification and startup guide.

## 0.0.20 — defense design order

- Added the [order check](archive/0.0.21/README_EN.md#design-order-105) via `.105`. It counts matching designs, splits the first 30 by type and shows original ordinals and column positions in two columns of six rows. An overflow control selects K=31 separately.
- Events `.110` and `.111` display the list and the selected revision's name. Returning preserves page and selection. Traversal creates no fleets. The test verifies the revision before reading the name. The shared name helper logs `probe12 name` and the order check logs `probe12 05 .105`.
- Extended reset `.109`, binding and localization checks and the selection model. Updated titles, documentation and both descriptors, keeping the connection path.
- The [in-game results](archive/0.0.21/README_EN.md#results) record reverse purchase order for the 12 platforms. Ion cannons appear in a separate category. The single cannon in this save leaves the order within that category undetermined. Selection code remains unchanged pending agreement.

## 0.0.19 — design reference cleanup

- Screenshots and logs for 0.0.18 [confirmed](archive/0.0.21/README_EN.md#results) A → B → A and test prices of 111 and 222. On opening `.103` the game logged three attempts to remove undefined references.
- Added `exists` checks before clearing row references on open, selection, simulated loss, close and reset. Reset `.109` also checks for the saved reference. Updated the reset model, window titles, descriptors and documentation. In-game confirmation of the fix awaits the next run.

## 0.0.18 — defense design names

- Added `.103` to select two current designs by position. Internal events `.106`, `.107` and `.108` show the list with tooltips and a separate test price view. Actual prices are outside this test.
- Added a write-once reference to revision A, simulated reference loss for B and protection against actions on another row. Temporary fleets stay local to the event chain. The deletion request follows checks for the marker, an empty fleet and the absence of an owner and leader.
- Extended reset `.109` and clarified its message. Updated both localizations, descriptors, instructions, vanilla reference list and interface checks. Verified parsing, 743 keys per language, a maximum depth of four effects, selection, lost references and cleanup in the model. In-game verification is pending.

## 0.0.17 — shared card logs

- Confirmed the draft reopened with its saved contents in the same session and both academy fields were cleared on removal. For the remaining two shipyards `.102` reported one group, 100 alloys and 360 days.
- Confirmed in game that `.101` saved two shipyards and one academy and `.102` independently read the record after the editor closed. Both reported 200 alloys and 720 days.
- Confirmed in game that placing the academy before the shipyards prevented saving. The draft retained its order, quantities and totals.
- Recorded the first three `.101` clicks in game. Totals matched the calculation and the four macro errors cleared. Separate `read` messages showed shifted parameters.

- Escaped lookups in five log messages across four effects for `.101` and `.102`. Draft edits now log both quantities and totals. Editing and saving rules are unchanged.
- Extended the `log` check to all scripted effects in the test bench. The model checked rejection after swapping, saving and reading the record, removing the academy and repeated resets.
- Updated version numbers in the windows, both descriptors and instructions. Corrected the outdated version in the `.102` report title.

## 0.0.16 — icon fields

- The player confirmed independent scrolling in all four `.104` areas. At their request, the separate test of the beacon name with an active ideology was removed. The vanilla substitution remains in place.
- Clarified when the game can place a voidlure before a species encounter. The player confirmed C=34 selection in an empire without an ideology.
- Explained the purpose of the 70–74 button and recorded the voidlure display changes and C=70 selection.
- Verified the empty module column, filtering, section folding and three building selections on the deep space citadel.
- Recorded the results of removing each half of the C=27 row in turn and restoring it on the ring. List height and fill count stayed unchanged.
- Checked eight orbital ring clicks. The log confirmed that C=27 and C=42 retained their keys when filtering moved the rows.
- Recorded the in-game results for icons, selection by icon and by name, and section folding. Checked nine clicks against the catalog. Corrected the expected C=55 key to `starbase_hangar_bay` in the instructions.
- Widened 156 icon fields across both columns in `.104` from 94 to 112 pixels to fit the 104 × 104 textures in Proper 4K UI. Icons use `font_text_16` as in SSM 4K. Captions now span 532 pixels. Row dimensions, heading positions and actions are unchanged.
- For `.104`, moved column substitution outside quoted `log` strings and passed position Y through a temporary variable. Folding logs the numeric category code. Updated the version and launcher descriptor.
- [Verification](../../Instruments/RBG_SSM/ref_ui/README_EN.md#verification) checks DDS headers against field sizes and validates height and selection messages. Clarified H in the [test procedure](archive/0.0.21/README_EN.md#catalog-104) and related documents. The scrollbar may remain visible after folding. This clarification leaves the code and version unchanged.

## 0.0.15 — catalog rows

- Following the [0.0.14 test](archive/0.0.21/README_EN.md#results), corrected coordinate order for 444 controls in the two upper lists in `.104`. Closed the color tags on row numbers in the lower lists.
- Fixed generator references to 305 text rules per language. Names, icons and headings now use the full names of their rules.
- Escaped `game.log` lookups in catalog effects and checked that `work_group` exists before comparison. Updated the version and launcher descriptor.
- Added checks for coordinate order, full references, escaping, and folding and expanding both columns with a gap at C=27.

## 0.0.14 — equipment catalog

- Implemented [checks 3 and 4](TZ_EDITOR_PROBE_EN.md#amendment-for-104) in `.104`. The separate window has four scroll areas, three station families, filtering of end items, independent folding, voidlure variants and a missing-half control for C=27. The window displays the selected component code and key. Positions and actions go to `game.log`.
- Added [tooling](../../Instruments/RBG_SSM/ref_ui/README_EN.md) for fixture catalogs, bindings, localization and sprite references. Layout and shared procedures stay in the mod. Verification reads the shipped files.
- Preserved `.101` and `.102`. Reset `.109` also clears catalog data. Updated the version and external descriptor. The [instructions](archive/0.0.21/README_EN.md) distinguish model results from expected in-game behavior.

## Names and icons using country variables

Adopted the [country variable layout](RESEARCH_COUNTRY_LABELS_EN.md) for equipment. The consolidated draft records the shared odd cell for the name and icon. The [amendment for `.104`](TZ_EDITOR_PROBE_EN.md#amendment-for-104) was approved for 0.0.14. Version 0.0.13 code is unchanged.

The [study](RESEARCH_COUNTRY_LABELS_EN.md) and draft specification describe equipment layout without technical system or star references. Checked 113 components, 118 variants and 6,012 in-memory layouts. Flagged ideology substitution in the name of C=34 for verification. Version 0.0.13 code and the approved test plan remain unchanged. Stellaris was not run.

## Code generation scope

The [draft specification](TZ_GENERATION_EN.md#repetitive-code) and [consolidated document](TZ_EDITOR_LAYOUT_EN.md) now specify handwritten interface layouts. Dedicated tools for repeated code with varying parameters replace the planned row generator as the need arises. The tool publication rule remains in effect. Test bench 0.0.13 code is unchanged.

## Row generator proposal

Extended the publication rule to [all additional REF generators and processors](TZ_GENERATION_EN.md#ref-tools). The draft now specifies where tool sources, individual run outputs and in-game files belong.

The initial draft proposed separating dictionary preparation from game data and repeated row assembly from interface rules. It covered binding checks and publication of source, rules, templates and instructions in the SSM tools. Only documentation changed. The test bench remained at 0.0.13.

## 0.0.13 — shared card

- After clearing the package, rebuilt only [check 1](TZ_EDITOR_PROBE_EN.md#check-1-shared-record) by hand. Lists and further tests are deferred by user decision. Updated the REF descriptor and connection to 0.0.13.
- Added two cards, shared numeric selection, the `.101` draft window, independent record validation and the `.102` report, and `.109` reset for this test. The window and its option use separate files. Added Russian and English text.
- The [guide](archive/0.0.21/README_EN.md) records synthetic checks and the in-game procedure. Stellaris results are pending.

## 0.0.12 — withdrawn build

The initial build covered five checks. Programmatically duplicating handlers and UI elements violated the agreed generation boundary. All 33 files were removed at the user's request. Results from that build do not count toward the new version.

## Consolidated specification additions

- Prepared a [separate 0.0.12 test bench specification](TZ_EDITOR_PROBE_EN.md) covering five checks. Defined commands, reference sets, reset behavior and mismatch criteria. Separated model checks from in-game observations. Distribution and connection were unchanged when drafting the specification.
- Checked bench reference values against the [4.6.2 tables](CATALOG_462_EN.md). For each localization the model covered six columns and 594 folding combinations across both filter modes. Tested 20 sets for defense design selection. The maximum among 15 local `REF-*`, `TEST-1` and `TEST-2` test saves was 14 defense designs. The player country collection in `REF-COPY-2` contains 13 platforms and one ion cannon. These counts come from save data. Purchase screen order and the 30 of 31 boundary remain unverified in game.

- Reviewed Stellaris 4.6.2, SSM 4K 0.4.0 and the archived probe. The [storage study](RESEARCH_STORAGE_EN.md) compares access paths and checks order for 322 modeled compositions. The [draft layout](TZ_DATA_EN.md) proposes storing position and target by C and details transfer and scratch cleanup. The [process specification](TZ_PROCESSES_EN.md) records the agreed ESS 4K dependency and four in-game checks. The consolidated specification is pending approval. Distribution and tools are unchanged.

- Corrected [equipment ordering](TZ_EDITOR_LAYOUT_EN.md#list-order). The catalog fixes object sequences in advance using Russian names. Both localizations share section order, component codes and button bindings. Removed language detection and selection between two orders from the draft. Updated the [reference sequences](CATALOG_462_EN.md#equipment-groups) and [English mockup](EQUIPMENT_SECTIONS_EN.svg).
- Recorded the agreed collapsible section layout. Updated the [Russian mockup](EQUIPMENT_SECTIONS_RU.svg) and checks for section state.
- Revised [equipment catalog sections](TZ_EDITOR_LAYOUT_EN.md#list-order). Added a [two-column mockup](EQUIPMENT_SECTIONS_EN.svg) and [module and building counts by section and station family](CATALOG_462_EN.md#equipment-groups). Documented separate headers and proposed collapse behavior, session state and scroll checks. Documentation only.
- Limited [generation](TZ_GENERATION_EN.md) to internal dictionaries and catalogs. Separated development of windows, handlers, calculations and orders.
- Documented [list order](TZ_EDITOR_LAYOUT_EN.md#list-order), the distinction between code and position, [seven group labels](CATALOG_462_EN.md#equipment-groups), RU and EN indices and name variant checks. Specified oldest-first purchase order for defense and an in-game check of iteration order. The consolidated specification remains under discussion. Documentation only.
- Marked the [consolidated specification](TZ_EDITOR_LAYOUT_EN.md) as unapproved. Updated references from manual pricing and the defense catalog. Preserved layout and prior decisions.
- Added the [variable dictionary](TZ_DATA_EN.md), [data generation and runtime rules](TZ_GENERATION_EN.md) and [editor and order procedures](TZ_PROCESSES_EN.md). Distinguished proposed physical storage from agreed behavior.
- Prepared the [reference catalog](CATALOG_462_EN.md) with 113 codes and a reverse index of 60 technologies from Stellaris 4.6.2. Documentation only. No changes to game files or generator and no new release.

## Test mod archive

Moved test mod 0.0.11 and both guides to the [experiment archive](archive/0.0.11/README_EN.md). Cleared `RBG_SSM_4K_REF/` and redirected historical links to the archive. The working SSM 4K build and the external REF descriptor remain unchanged. The descriptor points to `RBG_SSM_4K_REF/mod/`, which is currently absent.

## 0.0.11 — control design selection

- The 0.0.10 load log reported `exists=1 owned=0` for A. At 04:58:13 command `.30` stopped with `stop=invalid_control` before creating any fleets. The `REF-COPY` file contains `last_created_design=9411`, but B failed the owner type and ship size check at runtime. The log did not capture the actual runtime ID.
- Under the [approved amendment](TZ_STALE_DESIGN_EN.md#old-and-new-revisions), [command .30](archive/0.0.11/mod/events/rbg_ssm_4k_ref_stale.txt) selects the only current platform design without built instances for B. Window `.35` explains missing and ambiguous controls. Neither failure creates any fleets. Updated both localizations, descriptors, the log version, [instructions](archive/0.0.11/README_EN.md#obsolete-design-name) and [function list](VANILLA_CHANGES_EN.md#references-in-0011).
- The parser processed 17 files and expanded 71 calls in the test events without warnings. Checked 29 keys per language. The model passed 960 combinations of catalog order, built instances and last target. It selected design `9411` on `REF-COPY` data. Also checked `REF-COPY-2` and `TEST-1`. In the [in-game check](archive/0.0.11/README_EN.md#obsolete-design-name), `.30` displayed both expected names. Obsolete revision A was missing from the catalog and still had built instances.
- Confirmed that `REF-STALE-EDIT` retains the reference to unbuilt revision `9411` after `9728` replaced it in the catalog. Both `.32` screenshots show the original name “Маршал Крышкин”. Loading the paused save exposed errors involving two helper fleets saved with `killed=yes`.

## 0.0.10 — obsolete design name

- Implemented the [specification](TZ_STALE_DESIGN_EN.md) in [separate events](archive/0.0.11/mod/events/rbg_ssm_4k_ref_stale.txt). Command `.30` checks two revisions in `REF-COPY`. Commands `.31`–`.33` record an unbuilt revision, check it before and after loading and clear the second test. A lost reference displays “Obsolete design”.
- Selected `REF-COPY-2` with no pending orders for the sample. All three candidates in `REF-NAME-BEFORE` have upgrade orders. Updated both localizations, the `.20` log version, both REF descriptors, [instructions](archive/0.0.11/README_EN.md#obsolete-design-name) and [function list](VANILLA_CHANGES_EN.md#references-in-0010).
- The parser processed 17 files and expanded 71 calls in the new events without warnings. Checked 27 keys per language. A model using the expanded scripts covered selection against three saves, a lost reference, a same-name replacement, repeated start and cleanup, owner mismatch and six fleet creation and cleanup failures. Both scenarios await in-game verification.

## 0.0.9 — two names on the same pause

- Under the [updated specification](TZ_DESIGN_NAME_EN.md#procedure), event `.20` proceeds to B after requesting deletion of a verified A even when A still resolves. If two designs were selected, both must pass the checks before `.21` and `.22`. A single design still produces one row.
- Kept the deletion safeguards and separate log targets. Updated both REF descriptors, the version in both localizations and the [instructions](archive/0.0.11/README_EN.md#design-names-before-construction). The set of vanilla functions is unchanged.
- The parser processed 14 files and expanded 19 calls without warnings. The model covered 36 combinations of order, cleanup and repeat display plus 7 failures of B while A awaited cleanup. Using data from `REF-NAME-BEFORE`, `REF-EDIT` and `TEST-1` the model selected two, one and zero rows respectively.
- During the [in-game check](archive/0.0.11/README_EN.md#design-names-before-construction), both rows kept their names and order on repeat display 25 seconds later. Both `post_delete` values were correct. By 2205.12.03 the engine had cleared both records, but `last_created_fleet` retained the ID of the second fleet.
- The [design name study](RESEARCH_DESIGN_NAMES_EN.md) covers numeric variables, references and text substitutions. The saves show why matching names cannot establish an upgrade. Updated README links. Mod code is unchanged.

## 0.0.8 — corrected name logging

- [Event .20](archive/0.0.11/mod/events/rbg_ssm_4k_ref_name.txt) now uses the same literal A and B references for `post_delete` as the localization. A pending cleanup marker enables the corresponding log entry. Selection, deletion and both windows remain unchanged. Updated REF versions in both descriptors, both localizations and the instructions.
- Checked raw log strings before parameter expansion and modeled 11 outcomes per row. The logging fix was verified in-game in 0.0.9.

## 0.0.7 — name while paused after the deletion request

- Fixed partial display under the [design name specification](TZ_DESIGN_NAME_EN.md). If A still resolves after the guarded deletion request, `.20` skips creating B. Windows `.21` and `.22` request the name of A through the same reference. The log now records the version and `post_delete` reading. Unsafe targets still stop the run.
- Assigned a [vanilla picture](VANILLA_CHANGES_EN.md#references-in-007) to both windows. Updated both REF descriptors, the version number in both localizations and the [instructions](archive/0.0.11/README_EN.md#design-names-before-construction).
- Parsed 14 files and checked 25 keys per language. Model checks covered 121 scenarios and selection using data from `REF-NAME-BEFORE`, `REF-EDIT` and `TEST-1`. Name resolution after the deletion request and both windows require in-game verification.
- During the in-game run, both windows showed “Маршал Чуйков” 27 seconds apart on the same pause. The `REF-NAME-PAUSE` save held one new A record with `killed=yes`. Substituting the target name in the log failed. Recorded [comparison results](archive/0.0.11/README_EN.md#design-names-before-construction) separately from model tests.

## 0.0.6 — design names before construction

- Implemented the [approved specification](TZ_DESIGN_NAME_EN.md). The command `event rbg_ssm_4k_ref.20` selects up to two designs without built units and tests copying their names by reference through an empty fleet. The log records names before deletion and cleanup progress. Windows `.21` and `.22` request the names after deletion in the same event chain.
- Deletion is restricted to the probe's own marked empty fleet with no owner or leader. The probe stops on uncertainty. Updated both descriptors, both localizations, [instructions](archive/0.0.11/README_EN.md#design-names-before-construction) and [vanilla references](VANILLA_CHANGES_EN.md#references-in-006). Existing commands and the main mod are unchanged.
- The parser read 14 files and each localization contains 25 keys. The new chain expanded 19 calls without warnings. The model covered 96 selection and repeat display cases, 5 control cases and 20 failure or early deletion cases. Data from `2205.12.02`, `REF-EDIT` and `TEST-1` selected two, one and zero rows respectively.
- The first in-game run from `REF-NAME-BEFORE` read “Маршал Чуйков” without a built unit. Reference A still resolved immediately after the deletion request. The guard stopped the probe before processing B or opening the windows. Recorded the results and the separate missing-picture entries for both windows. The probe code is unchanged.
- Recorded the comparison with `REF-NAME-AFTER` in the [instructions](archive/0.0.11/README_EN.md#design-names-before-construction). While paused, three A records with `killed=yes` remained in `fleet` and `dead_fleet` was empty. Documented changes to the shared reference and save fields after the console test. Original fleets, ships, designs and fleet templates were unchanged.
- Compared the three saves. By 2205.12.04 in `REF-NAME-DAY1` the engine had freed all three slots. The `dead_fleet` archive was empty and `last_created_fleet` still held ID 33556398. Recorded each test outcome in the instructions.

## 0.0.5 — defense design flag

- Implemented the [approved specification](TZ_DESIGN_FLAG_EN.md). Commands `.10`, `.11` and `.12` start, check and stop observation of one design. Design save and game load handlers log results. Only startup sets the flag. Observation continues even when the original reference is lost.
- Updated both descriptors, the launcher name, the version in both window localizations, instructions and [vanilla references](VANILLA_CHANGES_EN.md#references-in-005). Kept `.1` and isolated the state of the two tests.
- Checked parsing, references, substitutions and call depth. The new probe reaches one scripted effect call and the module test reaches four. A model executing the parsed scripts passed 108 state combinations and 66 event contexts. Checked owner and game mode restrictions, repeated starts and cleanup.
- Sample selection was modeled using data from 12 built platform designs in each of TEST-1 and TEST-2 and 9 current and 10 obsolete designs from `2205.12.02.sav`. The source files were read only.
- Recorded the [in-game baseline](archive/0.0.11/README_EN.md#reading-the-results). All 12 platform designs reported the flag before and after reloading `REF-START`. The `has_global_flag` check confirmed a global flag. One design matched the original reference.
- Recorded the overwrite of Marshal Pokryshkin in `REF-EDIT`. The catalog ID changed from `83891952` to `9411`. The original reference kept the previous ID. The event and the manual scan produced the same results.
- After reloading `REF-EDIT`, automatic and manual scans confirmed that the original reference still resolved and matched none of the 12 current platform designs.
- Comparing `REF-COPY` with `REF-START` confirmed a rename with a new ID. Equipment stayed the same. The catalog still held 12 platform designs.
- In `REF-COPY-2`, changing the name and equipment together created a copy. The catalog now holds 13 platform designs including the original `83891952` and the copy `9411`. The event and manual scan both confirmed `owned=1`.
- Recorded the `REF-COPY-2` reload. The automatic scan matched one of 13 designs to the original reference. The log contains no separate manual scan after reload.
- In `REF-DELETE`, deleting Marshal Pokryshkin left 11 platform designs. The original reference still resolved outside the catalog. The log shows a manual scan and no separate `on_ship_designed` entry for deletion.
- In `REF-RECREATE`, the platform with the same name received ID `9728`. The original reference stayed on `83891952`. Without the post-deletion snapshot the catalog changes look like a regular edit. The log contains no new scan after recreation.

## Specification draft

- Approved the [shared defense catalog specification](TZ_DEFENSE_CATALOG_EN.md). On overflow the catalog displays the first 30 eligible designs in iteration order. A separate model covered 188 catalog cases and 512 rebinding cases before implementation, including rejection and cancellation. The model does not exercise the Stellaris scripts or interface.
- Updated the [defense catalog specification](TZ_DEFENSE_CATALOG_EN.md#saving-and-cancelling) to reuse an existing replacement index, apply rebinding on Save and discard it on Cancel. Added test cases for both registry updates and a lock appearing before save.
- Prepared the [shared defense catalog draft](TZ_DEFENSE_CATALOG_EN.md) with a combined limit of 30 designs, an overflow warning and global rebinding. Documented the template count in each row, active order locks and rejection of duplicate replacements without adding quantities. Only documentation changed.
- Prepared the [0.0.6 draft](TZ_DESIGN_NAME_EN.md) for testing design names before building platforms. Selected saves for two, one and zero rows. Copying a name, displaying it again after deleting the empty fleet and observing side effects are separate checks. REF stays at 0.0.5 until implementation.
- Prepared the [0.0.5 draft](TZ_DESIGN_FLAG_EN.md) to test defense design flag inheritance. Deferred the [scrolling draft](TZ_SCROLL_CATALOG_EN.md) without assigning a version. This step changed only the documentation for REF 0.0.4.

## 0.0.4 — call depth on opening

- The [event](archive/0.0.11/mod/events/rbg_ssm_4k_ref.txt) now calls `rbg_ssm_4k_ref_open` and `rbg_ssm_4k_ref_fill` in sequence. Removed the nested fill call from [window setup](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref.txt). Operation order and visibility rules are unchanged. Updated both REF descriptors and both localized titles.
- Checked the call chains from the event and buttons. Eight paths previously reached five calls on opening. The new maximum is four. Switching modes still reaches four calls and closing reaches three. The simulation passed 16 condition combinations, 80 toggles and 16 reopens. Checked both localizations and the launcher descriptor.
- An [in-game check](archive/0.0.11/README_EN.md#diagnostics) is pending after restarting Stellaris.

## 0.0.3 — module visibility

- Run `event rbg_ssm_4k_ref.1` to open the [visibility test](TZ_VISIBLE_CATALOG_EN.md). The launcher entry is now **RBG_SSM_4K_REF - Module Visibility Test**. Both REF descriptors have the updated name and version.
- One loop visits four modules and evaluates `potential` for the player's regular starbase in the capital system. The button switches between the full and filtered lists. Skipped entries consume no rows. Empty rows and their frames stay hidden.
- Added Astro-Mining Bay and Solar Panel Network. All rows share the name and icon functions. Updated both localizations and the term sources in the SSM glossary.
- The log lists the mode, populated row names and reasons for missing references or an unsuitable base. Closing clears temporary references and the mode flag.
- Checked parsing, textures, localization and the launcher descriptor. The simulation matched vanilla `potential` across 16 combinations and covered 80 toggles, 16 reopens, a missing base, lost references and cleanup.
- The player confirmed the list worked. The 2026-12-28 `game.log` recorded `visible → full → visible` and closure. Astro-Mining Bay appeared second in the full catalog. After filtering again, Anchorage and Solar Panel Network returned to rows 2 and 3. The log contained no separate entry for row 1 on that last switch.
- During loading, `error.log` recorded `CRITICAL: Max effects post init recursive depth of 5 reached`. The `open → fill → clear → clear_rows → release` chain reaches five calls. In simulation, calling `open` and `fill` sequentially from the event reduced the depth to four. The 0.0.3 code remains unchanged.

## 0.0.2 — primary star system lookup

- The 0.0.1 game log recorded two swaps. Both rows showed fallback question marks in the screenshot. The cause of the failed direct localization comparison remains unconfirmed.
- The two row references now point to primary stars. Both functions compare the star's system with two module references to choose the name and icon. The title shows the version. Three lookup failures have distinct labels.
- The log separates the order read from the actual references and the localization result. The order entry no longer interpolates parameters that left stray characters in the log.
- Checked the files and both languages. The model exercised 33 swaps, cleanup, reopening and three diagnostic labels.
- In Stellaris 4.6.2 the player swapped the rows twice while paused, keeping the window open. The Shipyard and Anchorage names and icons moved together and returned to their original order. The order and names in `game.log` matched the screenshots in all three states. No REF entries appeared in `error.log` during this check.

## 0.0.1 — two rows

- Added a [standalone probe](archive/0.0.11/README_EN.md) with a separate `RBG_SSM_4K_REF.mod` launcher entry. Event `rbg_ssm_4k_ref.1` opens a window with Shipyard and Anchorage.
- Two shared functions select a name and icon by row reference. A button swaps the bindings. The script logs the comparison results and window closure and clears all four probe references on closing.
- Checked parsing, both languages, sprite references and the launcher path. A model ran 33 swaps and checked cleanup and reopening. Live updates and all ways of closing the window still need in-game verification.

## Editor research

- Clarified the `RBG_SSM_4K_REF/` implementation directory and preparation for replacing the 0.0.11 experiments in the [consolidated specification](TZ_EDITOR_LAYOUT_EN.md#refactor-scope). Corrected both window paths and prefixes in the [price window specification](TZ_MANUAL_PRICE_EN.md#window-files). The REF and SSM 4K game files remain unchanged.
- Recorded the agreed [slot switching behavior](TZ_EDITOR_LAYOUT_EN.md#template-selection) in the [consolidated editor specification](TZ_EDITOR_LAYOUT_EN.md#refactor-scope). Combined the catalog rules and added filtering and total cost checks. Clarified both save paths, cancellation and the source of construction menu prices in the [manual price specification](TZ_MANUAL_PRICE_EN.md#draft-and-saving). Linked the specification set from the README. Only documentation changed.
- Recorded the agreed [status bar priorities](TZ_EDITOR_LAYOUT_EN.md#status-bar). Clarified the [template switching proposal](TZ_EDITOR_LAYOUT_EN.md#template-selection) for shared price edits and rebindings. Added test scenarios for switching between 10 and 01 and for a save blocked by an order. Only documentation changed.
- Recorded the agreed [shared price lock for active orders](TZ_EDITOR_LAYOUT_EN.md#active-orders) in the editor and price window drafts. Proposed [status bar](TZ_EDITOR_LAYOUT_EN.md#status-bar) message priorities and a check for simultaneous issues across both tabs. Only documentation changed.
- Recorded the agreed [registry cleanup rules](TZ_EDITOR_LAYOUT_EN.md#data-storage). The editor and [price window](TZ_MANUAL_PRICE_EN.md#design-row-button) drafts propose locking shared prices during [active orders](TZ_EDITOR_LAYOUT_EN.md#active-orders). Checked the reserve and order handlers for all 30 templates and the revision check before installation in the main 0.4.0 build. Only documentation changed.
- Updated the [catalog specification](TZ_DEFENSE_CATALOG_EN.md#catalog-and-registry) and the [storage](TZ_EDITOR_LAYOUT_EN.md#data-storage) and [price](TZ_MANUAL_PRICE_EN.md#draft-and-saving) drafts. A priced design without template references occupies one of the 30 shared registry slots. Withdrew the separate template proposal. Documented entry reuse and full registry checks. Only documentation changed.
- The [storage](TZ_EDITOR_LAYOUT_EN.md#data-storage) and [manual price](TZ_MANUAL_PRICE_EN.md#draft-and-saving) drafts propose an additional defense template 0 for prices outside the 30 player templates. Documented transfers on Save and checks for a full registry. Only documentation changed.
- Recorded the agreed [totals and zero-price rules](TZ_EDITOR_LAYOUT_EN.md#tab-and-order-totals). Updated the manual price draft. Proposed [data storage](TZ_EDITOR_LAYOUT_EN.md#data-storage) with one price per design revision and revision checks for affected templates. Only documentation changed.
- Recorded the agreed [preview](TZ_EDITOR_LAYOUT_EN.md#preview), including the order block for outdated revisions. Updated row statuses and equipment totals in the full mockups. The [totals proposal](TZ_EDITOR_LAYOUT_EN.md#tab-and-order-totals) covers manual prices, grouping by defense type and resource, and missing prices. Grouped calculations matched per-row results in 310 arithmetic examples. Only documentation changed. In-game deductions remain untested.
- Recorded the agreed [template rows](TZ_EDITOR_LAYOUT_EN.md#template-rows) and aligned the quantity controls in both full mockups. Added a [preview proposal](TZ_EDITOR_LAYOUT_EN.md#preview) illustrating a skipped row, an unmet requirement and an outdated revision. Only documentation changed.
- Added a [template row proposal and mockup](TZ_EDITOR_LAYOUT_EN.md#template-rows) for discussion. It shows shared quantity and removal controls, equipment arrows and rebinding with and without the previous name. Only documentation changed.
- Recorded approval of the [editor layout and station button placement](TZ_EDITOR_LAYOUT_EN.md#mockups). Listed outstanding questions about editor behavior and order calculations separately. Only documentation changed.
- Restored separate scrollbars for template contents and preview in the [mockups of both tabs](TZ_EDITOR_LAYOUT_EN.md#mockups). Added checks for independent scrolling and automatic hiding to the draft specification. Only documentation changed.
- The [draft specification and mockups](TZ_EDITOR_LAYOUT_EN.md#refreshing-at-the-station) propose a shared calculation when opening the editor or clicking Refresh on the station. Removed Recalculate from the editor mockups. Only documentation changed.
- Added [mockups of both tabs and a draft specification for the shared window](TZ_EDITOR_LAYOUT_EN.md). The drawings show cyclic navigation through ten templates without a New button, a shared status bar and the layout dimensions. Only documentation changed.
- Added an Edit Price button to each defense design row in the [draft specification](TZ_MANUAL_PRICE_EN.md#design-row-button). Added a check for opening the same draft from the catalog and the template contents. Only documentation changed.
- The [draft specification](TZ_MANUAL_PRICE_EN.md#window-files) now calls for a separate `.gui` file per independent window and a check that the shared draft survives returning from the price window. Only documentation changed.
- Drafted the [price panel specification](TZ_MANUAL_PRICE_EN.md) with ten resources, shared buttons and per-unit rounding up. Clarified the earlier fractional cost experiment and added a README link. Only documentation changed.
- Checked [manual design price entry](RESEARCH_DEFENSE_PRICES_EN.md#manual-design-prices) in the model. Compared 11 amounts against two queued designs and documented the in-game discount and precision check. Only documentation changed.
- The [price update study](RESEARCH_PRICE_CACHE_EN.md) compares five cache variants at a 50-alloy step. Tests covered 9,984 unlocks, reloading and batch grants. Added a link from the decision tree study. Only documentation changed.
- Added the [decision tree analysis](RESEARCH_PRICE_TREE_EN.md) and a link from the key technology study. Compared alloy steps of 50 and 100 across 302 distinct sets and checked query lower bounds and 1,190 minimal sets for the other nine resources. Only documentation changed.
- The [early and midgame study](RESEARCH_EARLY_MID_EN.md) identifies key unlocks and conditions for exact pricing. Added a [complete tier I–II lookup](RESEARCH_EARLY_LOOKUP_EN.md) and a conditional tier I–III lookup. Independent checks covered 13,104 and 1,920 boundary sets respectively. Linked both from the key technology study. Only documentation changed.
- The [key technology analysis](RESEARCH_KEY_TECHS_EN.md) identifies weapon price ceilings, conditions for an exact 40-cell lookup and four relevant future unlocks in `TEST.sav`. Linked it from the alloy table report. Only documentation changed.
- Added the [trial table generator](../../Instruments/RBG_SSM/platform_alloys.py), [checker](../../Instruments/RBG_SSM/check_platform_alloys.py), [instructions](../../Instruments/RBG_SSM/README_EN.md#ref-alloy-table) and [report](RESEARCH_PLATFORM_ALLOYS_EN.md) under the [approved specification](TZ_PLATFORM_ALLOYS_EN.md). Computed 55 standard platform alloy prices. Verified 211,532 minimal requirement sets and 316 scenarios. A second build matched byte for byte. Updated README and pricing study links. Trial scripts remain under `TMP/RBG_SSM_4K_REF/alloys/`. Release files, versions and launcher configuration remain unchanged.
- Drafted the [platform alloy price table specification](TZ_PLATFORM_ALLOYS_EN.md). For four technologies, two compound conditions and a base rate reproduced all 16 results from the 0.4.0 scripts and the independent slot calculation. The full catalog remains unverified. Only documentation changed.
- [Evaluated selective defense pricing](RESEARCH_DEFENSE_PRICES_EN.md) with the 0.4.0 scripts. Model results matched for 232 single unlocks and 96 batches. Two saves were checked separately. Only documentation changed.

Created the [workspace](archive/0.0.11/README_EN.md). The [editor analysis](RESEARCH_EDITOR_EN.md) documents the window structure, handlers, repeated rows and model results for three station types. The 0.4.0 files, generator and launcher entry are unchanged. No REF version has been released.
