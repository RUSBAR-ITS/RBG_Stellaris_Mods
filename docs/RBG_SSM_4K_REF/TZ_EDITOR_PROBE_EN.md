# REF 0.0.21 test bench specification

## Contents

- [Scope](#scope)
- [Controls and data](#controls-and-data)
- [Check 1. Shared record](#check-1-shared-record)
- [Check 2. Names in the editor](#check-2-names-in-the-editor)
- [Check 3. Row context](#check-3-row-context)
  - [Amendment for .104](#amendment-for-104)
- [Check 4. Scrolling and sections](#check-4-scrolling-and-sections)
- [Check 5. Defense ordering](#check-5-defense-ordering)
- [Validation and results](#validation-and-results)

[Русский](TZ_EDITOR_PROBE_RU.md) · [Consolidated specification](TZ_EDITOR_LAYOUT_EN.md) · **Test bench specification approved** · Stellaris `v4.6.*`, snapshot 4.6.2

## Scope

**Test bench status.** [REF 0.0.21](archive/0.0.21/README_EN.md) includes checks 1–5 and reset via `.109`. The agreed amendments for `.104` and `.105` are in place. The standalone experiments are complete. The original scenarios follow. The [results log](archive/0.0.21/README_EN.md#results) records actual in-game coverage, model results and skipped steps.

The consolidated specification approved on 29 December 2026 incorporates the [test bench results](TZ_EDITOR_LAYOUT_EN.md#test-bench-results). This document covers the test bench only. The completed editor has [separate checks](TZ_PROCESSES_EN.md#editor-checks).

- Build a standalone REF 0.0.21 in `RBG_SSM_4K_REF/mod/` with a dependency on [Expanded Starbase Slots 4K](../../RBG_ESS_4K/mod/descriptor.mod). Update only the `RBG_SSM_4K_REF.mod` connection, retaining its path. The user manages the playset. The [0.0.11 archive](archive/0.0.11/README_EN.md) supplies previous observations. Keep the archive disconnected and exclude its events.
- Console entry in a single-player test game under human control. Separate window files, Russian and English localization, custom identifiers prefixed with `rbg_ssm_4k_ref_`. Keep the station window, SSM 4K 0.4.0, ESS, game files and previous probe data unchanged.
- Two working records, a display catalog and one test composition suffice. Sample values in the price window test its binding to a design. Exclude price editing, shared registry, rebinding, order fulfillment, spending and construction. Vanilla data may supply only dictionaries and catalogs under the [generation rules](TZ_GENERATION_EN.md). Author logic, layout, button bindings and checks separately.

## Controls and data

The table shows the full command plan. Follow the [0.0.21 instructions](archive/0.0.21/README_EN.md#in-game-check) for the current build. Run one at a time on a save copy, closing the previous window. Each command reports a result or refusal reason on screen and in `game.log`.

| Command | Purpose |
|---|---|
| `event rbg_ssm_4k_ref.101` | Open a test composition with a shipyard and an academy. |
| `event rbg_ssm_4k_ref.102` | With the editor closed check the saved composition and condition access to records. |
| `event rbg_ssm_4k_ref.103` | Choose two designs and check names in `custom_gui`. Reopen to inspect the remembered revision. |
| `event rbg_ssm_4k_ref.104` | Open the full catalog with station family and filter controls. Test folding in the same window. |
| `event rbg_ssm_4k_ref.105` | Display defense design order and the selection boundary. |
| `event rbg_ssm_4k_ref.109` | Clear only the data of the 0.0.21 tests. Repeated reset is safe. |

Use the dedicated prefix `rbg_ssm_4k_ref_probe12_`, omitted below. Only `s1_n`, `s1_pos{C}` and `s1_qty{C}` pairs, the reference `old_design@country`, its assignment marker `old_set` and design kind `old_kind` persist on the country between openings. They allow reload checks. Closing releases window scratch data, row references and modes. Reset also removes the test record and reference. Handle context loss and reentry without inheriting another row’s data. Never clear by the general REF prefix.

## Check 1. Shared record

For `.101` and `.102` use one [record per C](RESEARCH_STORAGE_EN.md#shipped-data) under `common/inline_scripts/rbg_ssm_4k_ref/`. Records contain literal data and references only. Pass the same record to two predetermined readers. The first uses fields in a row selection effect. The second reads them in a `scripted_trigger` without changing state. The caller reports the check result. Reading the first reader’s output cannot demonstrate the second path.

| C | Key | Alloys | Days | Probe rule |
|---:|---|---:|---:|---|
| 1 | `shipyard` | 50 | 180 | Repeatable |
| 4 | `fleet_academy` | 100 | 360 | One, after C=1 |

1. Use fixed conditions for a base with no installed shipyard and an available academy. The probe supplies the conditions and leaves the real station unchanged. Use one selector between literal records for numeric C and reject an unknown code. Compare key, cost, days and dependency across readers. Change one record field in a test copy and check that both readers see the change with unchanged logic files.
2. In `.101` add two shipyards and an academy. Expect two groups with `d_gear1=1`, `d_qty1=2`, `d_gear2=4`, `d_qty2=1`. Swap groups. Save refusal preserves both draft and prior data. Restore order and save. Expect `s1_n=2`, `s1_pos1=1`, `s1_qty1=2`, `s1_pos4=2`, `s1_qty4=1`.
3. Run `.102` before and after saving and loading the game. Expect the same eligibility and base totals of 200 alloys and 720 days before discounts. The condition does not use `d_` or `pass_`. Reopen `.101`, remove the academy and save. Both C=4 fields disappear. `.102` yields 100 alloys and 360 days. After reset it reports a missing record.
4. Separately test range selection for 113 codes in the numeric model. The two-record test only verifies argument passing and reading. If a reader requires duplicate records, document the precise limitation before scaling up.

## Check 2. Names in the editor

The [0.0.11 result](archive/0.0.11/README_EN.md#L42) confirms display in a regular event. This check requires visible rows in an open `custom_gui`.

1. On a save copy with two distinct designs select current A and B by traversal position in `.103` and remember the exact reference to A. Provide positions, kind and name inspection for selection. Match both labels, tooltips and the separate test price window title in turn. After returning check A→B→A on the same pause. If candidates are insufficient show the count and reason.
2. Close the window. Change one component of A in the designer under its previous name, leaving B intact. Reopen `.103` without overwriting the reference. Compare the old revision with the entire current collection through `is_same_value`. Display its old name if available and mark it stale. Check after loading. If the revision remained the same record that replacement did not occur.
3. A separate button simulates reference loss in one test row without deleting any player design. Retain kind, marker, sample goal and use count. Prevent displaying a different name or acting on a different design. Distinguish simulation from actual reference loss.
4. When using `set_name` and `GetName` handle only empty helper fleets created by this probe. Verify ownership and emptiness before requesting deletion in the same call. Never store a fleet reference in a global target. After closing while paused and again one game day later check loading of save copies and errors. Record temporary `killed=yes` separately from load errors and surviving live fleets.

## Check 3. Row context

In `.104` test all 113 codes from the [reference catalog](CATALOG_462_EN.md#equipment-groups). Starbase, orbital ring and deep space citadel controls choose prepared sets before technology filtering. The save need not contain all three families. Use vanilla name and icon keys with reproducible variant selection. This checks C binding and geometry. Full `potential` evaluation is outside the probe.

| Family | Column | Components | Sections | First C | Last C | List height |
|---|---|---:|---:|---:|---:|---:|
| Starbase | Modules | 22 | 4 | 55 | 3 | 2688 |
| Starbase | Buildings | 55 | 7 | 38 | 11 | 6552 |
| Ring | Modules | 18 | 3 | 80 | 95 | 2184 |
| Ring | Buildings | 45 | 7 | 38 | 41 | 5432 |
| Deep space citadel | Modules | 0 | 0 | — | — | 0 |
| Deep space citadel | Buildings | 18 | 6 | 48 | 44 | 2352 |

**The player country provides the context.** The [layout rules](RESEARCH_COUNTRY_LABELS_EN.md) apply at every galaxy size.

- In this test `cat_m_g{P}` and `cat_b_g{P}` store the negative category number. Increment `ui_fills` when loading a fixture. Store heights in `ui_m_height` and `ui_b_height`. A family change clears folds and a filter change preserves them.
- The data fixes section and component order by Russian names for both languages. Each position P maps to one C in `cat_m{P}` or `cat_b{P}`. Headers consume no P. Compare visible code, label, icon, tooltip and click result. Clicking displays the selected key and C and logs them.
- In filtered mode hide the first and last C in each nonempty column. For instance, the first and last base module codes become 52 and 50. The single item of the first ring building section disappears with its header. Restore the full list and repeat after closing.

### Amendment for .104

**Approved.** Replace star bindings and the disconnected-reference case in check 3 with the [country variable layout](RESEARCH_COUNTRY_LABELS_EN.md). Keep the table, filtering and check 4 in the same window. The change covers only `.104` and cleanup of its data. Apply the [generation rules](TZ_GENERATION_EN.md#repetitive-code) to repetitive button and localization bindings. Write layouts and shared procedures by hand.

1. Populate `cat_m{P}`, `cat_b{P}` and the layout `ui_m{Y}`, `ui_b{Y}` on the player country. Both halves of a component hold the same C. Name and icon read the odd cell. On click verify both halves and membership of C in the column catalog. Log column, Y, P, C and key. Do not check galaxy system count.
2. In the ring building column collapse the first section containing C=38. The next row C=27 starts at Y=3. Enable the filter removing the two end items. Once the first header disappears C=27 starts at Y=2. Both times the name and icon read `ui_b3`, and the tooltip and click resolve C=27.
3. Remove each half of the test row in turn. Hide the row and prevent its action while preserving its neighbors. Restore the layout and check the original C returns. Check for stale cells after family change, close and reset.
4. Check both `ui_variant{C}` values for C=70…74 in both languages. Record name legibility and correct icon selection separately. Keep `sm_ideology_beacon_built` for C=34. Acceptance excludes a separate substitution test with an active ideology.

## Check 4. Scrolling and sections

Use [design dimensions](TZ_EDITOR_LAYOUT_EN.md#layout-dimensions) in the same `.104` window. The two upper columns each have width 688 and scrolling height 448. A component takes 112 units and a header 56. The height H occupied by rows and headers is `112 × rows + 56 × headers`. The container height is fixed. The native scrollbar may stay visible and space may remain after the last row. Acceptance does not require the scrollbar to hide or its range to change. Use six numbered sample rows each for composition and preview so all four areas can scroll.

1. On the full base set scroll the columns and lower lists to different positions. Reach the final building by wheel and scrollbar. Collapse the last section of 11 buildings. Its header remains in the list. H changes from 6552 to 5320.
2. Fold all seven building sections. Seven headers remain in the list at H=392. Expand the last section and check access to C=11. The matching module section, composition and preview stay in place.
3. Each fold changes only its column and category flag. The fill count and P→C bindings stay unchanged. Repeat in filtered mode and with the empty deep space citadel module column. Verify that hidden rows cannot be selected.

## Check 5. Defense ordering

In `.105` read `every_owned_design` in original order, filtering for `military_station_small` and `ion_cannon`. Count all matches, then split the first 30 into two columns retaining the global position K. Under the approved 0.0.21 amendment, reverse each column independently after the shared cutoff. Retain the original K and revision reference. Number positions from one at the top after reversal and use the same position in the list, name view and log. The control K=31 stays outside both columns at position 0. Match temporary references to their original revisions. Display total and shown counts, kind, K and column position. For comparison with purchase allow inspecting the selected design name, including control position 31 outside the catalog. Avoid creating a fleet for each design during traversal.

1. At a station offering both kinds, create a platform, a cannon and a platform while paused with names in reverse alphabetical order. Compare [purchase screen](TZ_DEFENSE_CATALOG_EN.md#checks) and log order. Compare identical sets of available designs only. Compare positions within each category. When there are multiple pages, verify that the entire column is reversed. The separate categories do not establish global order.
2. Repeat after copying, editing, deleting and loading. Record the first mismatch. Preserve traversal order without sorting by name or ID.
3. With 31 current designs verify the “30 of 31” warning, last shown and first hidden designs and the retained hidden reference. Separately model mixed sets of lengths 0, 1, 29, 30 and 31. With fewer than 31 designs mark the in-game boundary untested.

## Validation and results

- Before game handoff check parsing, localization parity, keys and sprites, references, unique bindings, order, closing and reset. Verify at most four nested scripted effects from each command and button including parameter-selected handlers. Measure expanded size and check that the full catalog is not replicated per row. Keep working files under `TMP/RBG_SSM_4K_REF/`.
- For each run log the marker `RBG_SSM_4K_REF probe12`, check number, mode, action, relevant codes or counts and refusal reason in `game.log`. User observations are needed for visible text, correct icons and actual scrolling. The user runs in-game checks after receiving the build instructions.
- For each check record version, conditions, expectation, observation, log or screenshot reference and outcome of confirmed, mismatch or untested. On mismatch isolate the stage and continue independent checks. Decide adoption in the editor from the results. Probe events, data and windows stay in the test bench.
