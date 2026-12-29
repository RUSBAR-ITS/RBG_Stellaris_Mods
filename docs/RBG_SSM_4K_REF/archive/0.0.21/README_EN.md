# REF 0.0.21 — design order and names, catalog and shared card

## Contents

- [Startup](#startup)
- [In-game check](#in-game-check)
  - [Design order .105](#design-order-105)
  - [Design names .103](#design-names-103)
  - [Catalog .104](#catalog-104)
  - [Shared card .101 and .102](#shared-card-101-and-102)
- [How the test works](#how-the-test-works)
- [Results](#results)

[Русский](README_RU.md) · [Specification, check 1](../../TZ_EDITOR_PROBE_EN.md#check-1-shared-record) · [Specification, checks 3 and 4](../../TZ_EDITOR_PROBE_EN.md#amendment-for-104) · [Specification, check 2](../../TZ_EDITOR_PROBE_EN.md#check-2-names-in-the-editor)

[Consolidated specification approved on 29 December 2026](../../TZ_EDITOR_LAYOUT_EN.md) · [Test bench results](../../TZ_EDITOR_LAYOUT_EN.md#test-bench-results) · [Approved decisions](../../TZ_EDITOR_LAYOUT_EN.md#approved-decisions)

## Startup

The standalone experiments are complete. The instructions below serve to reproduce the [results](#results). There is no need to rerun `.101`–`.105`. Command `.109` clears all test data, including the saved layout and the reference design.

Restart Stellaris with **RBG_SSM_4K_REF - Editor Tests** and [Expanded Starbase Slots 4K](../../../../RBG_ESS_4K/mod/descriptor.mod) with its dependencies. Load a copy of a single-player save and pause. Enter one command at a time. Close the console to use the window and close the window before the next command.

## In-game check

### Design order .105

[Check 5](../../TZ_EDITOR_PROBE_EN.md#check-5-defense-ordering) compares each column with the corresponding category in the defense purchase window. The test does not build platforms or cannons or modify designs.

1. Pause and capture the names in the defense purchase list at a starbase offering both types. Use existing designs for the first comparison.
2. While still paused, enter `event rbg_ssm_4k_ref.105`. Compare counts and types. K is the position before splitting by type. The number after # is the position in that column. Each page shows six rows per column and numbering continues across pages.
3. The first platform is selected initially. If there are no platforms, the first cannon is selected. Choose Show name and then Back. Select another row to inspect its name. Compare identical sets only. Compare positions within each type. Such a window cannot establish the overall order. Stop at the first mismatch and record the pair.
4. For a controlled comparison create a platform, a cannon and a platform in that order with names in reverse alphabetical order. Reopen the purchase list and `.105` after copying, editing, deleting or reloading. Compare the new positions with the log.
5. With 31 designs check the “Showing 30 of 31” warning. Compare K=30 in the columns and K=31 using the separate button below them. If fewer designs exist, mark the in-game cutoff as untested.

Search `game.log` for `RBG_SSM_4K_REF probe12 05 .105`. Rows are logged in descending K after the cutoff. In these lines `kind=1` means platform, `kind=2` means cannon and `P` is the position in the column. The first hidden design has `P=0`. Only names requested for inspection are logged.

### Design names .103

1. While paused, enter `event rbg_ssm_4k_ref.103`. Two distinct defense designs are needed. Two defense platforms are enough, even if unbuilt. If there are too few, the window reports the count. You can copy a design under another name and reopen the window.
2. Hover over A and B. Open the price in the order A → B → A, selecting Back each time. Compare the name in the row, tooltip and title. Expect 111 for A and 222 for B. These are test values in alloys. The agreed check ends here. Steps 3–5 describe additional test scenarios.
3. Select Change design A or Change design B to cycle. With two designs the first button swaps them. Select Remember revision A once. Simulate loss of reference B. The row should retain its type, status, target of 3 and template count of 2. Its name should disappear and its price should be inaccessible. The player's design stays intact.
4. Close the window. Edit one component of A in the designer under the same name, leaving B unchanged. Reopen `.103` and compare Saved A to the current designs. Expect the original name and an obsolete marker. If the original revision remains in the collection, the message reports no replacement. Actual reference loss has a separate warning.
5. To check the temporary fleets, make separate save copies after closing while paused and one game day later. Load each and check the previous revision, `logs/game.log` under `RBG_SSM_4K_REF probe12 02` and `logs/error.log`. Record temporary `killed=yes` entries, live fleets and load errors separately.

### Catalog .104

Enter `event rbg_ssm_4k_ref.104`. Step 1 is sufficient for a first run.

1. For a starbase expect 22 modules starting with code 55 and 55 buildings starting with 38. Heights H are 2688 and 6552. Inspect names and icons. Click the first module. Expect C=55 and `starbase_hangar_bay` at the bottom. Click the first building and compare its code with the label. Catalog fills stay at 1.
2. Scroll the four areas independently. Both lower lists contain six reference rows. Reach C=11 in buildings and collapse the last section. Expect H=5320 on the right and no change in the other three lists. Collapse all seven sections on the right. At H=392 only seven headers remain. The scrollbar may stay visible. Expand the last section and reach C=11 again. The fill count should remain unchanged.
3. The upper left button cycles through starbase, ring and deep space citadel. Expect 18 and 45 items on the ring. Collapse the first building section with C=38, then click C=27. Enable “Trim ends” and click again. The first header disappears. For C=27 expect Y=3 and P=2, then Y=2 and P=1 in the log.
4. On the ring use the C=27 button to omit the first half, then the second, then restore both. Either missing half hides and disables the row and leaves the neighbors in place. On the deep space citadel verify an empty module column and 18 buildings without filtering.
5. Return to the starbase and turn off the filter. Normal voidlure construction requires the station owner to have encountered the species. At game start, event `grand_archive.1000` temporarily sets `force_voidlure_without_communication` and can place a Tiyanki voidlure before the encounter. In that case the game uses the generic name and icon. On the test bench, the 70–74 button manually switches all five voidlures between generic and species-specific displays. In the utility section, check that each voidlure keeps its own code and position even when the names match. Compare names, icons, tooltips and codes. Repeat the voidlure check in the other language. Trimming the starbase module list should leave C=52 and C=50 as the first and last items.
6. Close and reopen. Expect the original unfiltered starbase with all sections expanded. Look for `RBG_SSM_4K_REF probe12 03` and `RBG_SSM_4K_REF probe12 04` in `logs/game.log`. Check `logs/error.log` for `rbg_ssm_4k_ref`. For discrepancies record the step, screenshot and logs from the same session.

### Shared card .101 and .102

1. For a clean start run `event rbg_ssm_4k_ref.109`. Reset removes the trial layout. Closing the window normally keeps the last accepted record.
2. Run `event rbg_ssm_4k_ref.101`. Click “+ Shipyard” twice and “+ Fleet Academy” once. Expect two groups in that order and **200 alloys and 720 days** before discounts.
3. Click “Swap groups” and “Save”. Expect rejection. The academy stays first and the two shipyards stay in the second group. Restore the original order, save and close the window.
4. Run `event rbg_ssm_4k_ref.102`. Expect two groups, **200 alloys and 720 days**. Close the report and continue in the same session.
5. Open `.101`, remove the academy with the right-hand “−” button, save and close. Expect one group, **100 alloys and 360 days** in `.102`.
6. Run `.109` twice, closing the window each time. Expect a missing record message in `.102`.

If a result differs, specify the step and include a screenshot. Look for `RBG_SSM_4K_REF probe12 01` in `logs/game.log` and entries containing `rbg_ssm_4k_ref` in `logs/error.log`. Use logs from the same session.

## How the test works

- The [design traversal](mod/common/scripted_effects/rbg_ssm_4k_ref_probe12_order.txt) counts all matching revisions, splits the first 30 and retains up to 31 local references in the `.105` → `.110` → `.111` chain. Each column lists designs by descending original K. Paging reads the resulting positions from country variables. On a name request a second traversal checks the selected revision with `is_same_value`. A mismatch prompts the user to reopen the list. Only a match calls the `.103` helper for one temporary empty fleet and requests immediate deletion. Closing clears `ord_` and the selected reference while preserving the trial layout and remembered revision.

- The [catalog window](mod/interface/rbg_ssm_4k_ref_probe12_catalog.gui) and [procedures](mod/common/scripted_effects/rbg_ssm_4k_ref_probe12_catalog.txt) use country variables. The [REF tool](../../../../Instruments/RBG_SSM/ref_ui/README_EN.md) prepares dictionaries and repeated bindings.

- The [shipyard](mod/common/inline_scripts/rbg_ssm_4k_ref/equipment/c1.txt) and [academy](mod/common/inline_scripts/rbg_ssm_4k_ref/equipment/c4.txt) each have one card. The game passes the fields through the `READ` parameter. Logic, bindings and interface files for this card test are handwritten.
- [Selection](mod/common/scripted_effects/rbg_ssm_4k_ref_probe12_cards.txt) maps a number to a card and rejects unknown codes. The [draft](mod/common/scripted_effects/rbg_ssm_4k_ref_probe12_draft.txt) tracks group order and quantities. Only a successful save replaces position and quantity pairs.
- The [trigger](mod/common/scripted_triggers/rbg_ssm_4k_ref_probe12_cards.txt) reads card fields independently. It validates saved pairs, order, prerequisites and positive contributions to cost and time. After approval the [event](mod/events/rbg_ssm_4k_ref_probe12_cards.txt) calculates report totals separately.
- For the layout, `s1_n`, `s1_pos1`, `s1_qty1` and, for the second group, `s1_pos4`, `s1_qty4` persist under the `rbg_ssm_4k_ref_probe12_` prefix. The specification defines the prefix. The window title shows the build number.
- The [name test events](mod/events/rbg_ssm_4k_ref_probe12_names.txt) keep empty fleets in event-local targets. The [effect](mod/common/scripted_effects/rbg_ssm_4k_ref_probe12_names.txt) requests deletion immediately after copying the name. Only the country-specific `old_design`, `old_set` and `old_kind` persist for this test. The price views leave resources and construction queues untouched.

## Results

**0.0.21. Platform reversal confirmed in game.** On 2026-12-29, paused on 2210.06.17, the player confirmed that `.105` worked. In `game.log` between 06:55:02 and 06:55:29, entries marked `RBG_SSM_4K_REF probe12 05 .105` confirmed all 13 references (`match=1`). As expected, platforms K=13…2 occupied positions 1…12. Name inspections showed Marshal Govorov (1), Marshal Pokryshkin (2), Admiral Gorshkov (6) and Nikolay Basov (the only cannon, K=1). The log recorded four returns and a close. One cannon cannot establish order among multiple cannons. Only the model covered the 30-of-31 cutoff.

**0.0.21. Column reversal verified in the model.** With the input from the 0.0.20 log, the model showed platforms K=13…8 on the first page and K=7…2 on the second. Cannon K=1 remained first in its column. With unchanged traversal, Marshal Govorov and Marshal Pokryshkin should appear first and Marshal Chuykov last among the platforms. Checks covered selection, position in the name view and log, return, closing and separate access to K=31. Expanded `.105` contains 7,713 nodes and a single traversal with no fleet creation.

**0.0.20. Purchase order mismatch.** On 2026-12-29, paused on 2210.06.17, the player reported that platforms in `.105` appeared in reverse purchase order, as in the previous implementation. The expected order was the same. In `game.log` from 06:35:31 to 06:36:21, `RBG_SSM_4K_REF probe12 05 .105` reported 13 designs, all with `match=1`. The sole ion cannon, Nikolay Basov, had K=1. Of the 12 platforms, Marshal Chuykov was first (K=2), Marshal Pokryshkin next to last (K=12) and Marshal Govorov last (K=13). The log records test traversal. The player supplied the comparison with the purchase window.

SSM 4K 0.4.0 numbered [platforms](../../../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_defense.txt#L153) and [cannons](../../../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_defense.txt#L1623) in two separate `every_owned_design` traversals. The `.105` test uses a single traversal. Forward platform order does not meet the editor requirement. The purchase window shows platforms and ion cannons in separate categories. Only positions within a category can be compared. A single cannon cannot establish traversal direction for that category. The purchase window does not show a combined order for selecting the first 30 designs. Stability after changes and the 30-of-31 cutoff remain unverified in game. These results led to the decision to reverse each column after the shared cutoff.

**0.0.20. Order verified in the model.** Positions matched the filtered input sequence in 15 fixtures ranging from 0 to 75 designs. Checks covered both sides of the cutoff, returning from name inspection, closing and resetting twice. Seven rejection cases covered changed and removed revisions, missing references and name retrieval failures. Expanded `.105` contains 6,263 nodes, one traversal and no fleet creation. Maximum effect depth is four.

**0.0.19. Fix verified in the model.** On first opening `.103` in 0.0.18 at 06:06:40, the game logged three `Trying to remove undefined event target` messages in `error.log` for `nm_row_a0`, `nm_row_b0` and `nm_row_old0`. The test attempted to clear references before creating them. Each removal now checks for an existing reference. The model reproduced the previous failure and passed two resets for all 16 combinations of the four references after the fix. On the next run, check `error.log` after opening and closing the window. The name check need not be repeated.

**0.0.18. Names confirmed in the price view in game.** In Stellaris 4.6.2, paused on 2210.06.17, `.103` found 13 designs. The title matched the description on both player screenshots from 2026-12-29. A #1 was the ion cannon Nikolay Basov at 111 alloys. B #2 was the defense platform Marshal Chuikov at 222 alloys. From 06:06:55 to 06:07:13, `game.log` shows A, back, B, back and A again with a transition to `.107`. The player reported no discrepancies. The screenshots show the price views. List tooltips are outside the captured views.

**0.0.18 model.** A model executed parsed scripts for 0, 1, 2, 3, 4, 12 and 31 designs. Checks covered A → B → A, position selection, retaining the reference, the old revision at the end of the collection and outside it, reference loss and reset. In four cases where a temporary fleet was unavailable or unsafe the model prevented reuse of the previous row name. Reference loss, revision changes and temporary fleet cleanup in saves were outside this in-game run.

**0.0.17. Partly confirmed in game.** In 0.0.16 the game reported `Invalid macro entry` in four shared card effects. The updated verifier rejects unescaped lookups in all five affected log lines. With two shipyards and one academy the model reported 200 alloys and 720 days, rejected the reversed order and read the saved record again. Removing the academy left 100 alloys and 360 days.

In Stellaris 4.6.2 on 29 December 2026, `.101` opened an empty draft after reset `.109`. The player screenshots show the academy button disabled both in the empty draft and after adding the academy. Between 05:28:03 and 05:28:04, `game.log` recorded 50 alloys and 180 days, 100 and 360, then 200 and 720. The final `C1=2 C4=1 alloys=200 days=720` matched the second screenshot. The four macro errors did not recur in `error.log`. Quoted parameters in `read` lines are still shifted, for example `C1$ keyshipyard$` instead of `C=1 key=shipyard`. The `edit` lines are correct.

At 05:30:15 `game.log` recorded `.101 swap first=4 second=1`, followed by `.101 save rejected first=4 second=1` at 05:30:39. The screenshot after rejection shows the draft still listing one academy before two shipyards, with 200 alloys and 720 days. The warning asks the player to put the shipyard first.

After the shipyards returned to the first position, the log recorded `.101 saved groups=2 C1=2 C4=1` at 05:32:18 and `.101 closed` at 05:32:21. At 05:32:33 the check read both cards again and accepted the layout (`.102 accepted groups=2 alloys=200 days=720`). The screenshot matched the log. This confirms reading the saved record after closing the editor in the same game session.

At 05:46:00 the editor restored both groups (`.101 open saved`). After the academy was removed, the log recorded `.101 saved groups=1 C1=2 C4=0` at 05:46:05 and `.102 accepted groups=1 alloys=100 days=360` at 05:46:15. The [single-group condition](mod/common/scripted_triggers/rbg_ssm_4k_ref_probe12_cards.txt) requires both academy variables, `s1_pos4` and `s1_qty4`, to be absent. This confirms cleanup. The separate game reload check was skipped.

**0.0.16. Partly confirmed in game.** Checked 91 vanilla DDS files (58 × 58) and the corresponding Proper 4K UI files (104 × 104) for 118 variants. All textures fit the 112 × 112 fields. The model checked six fixtures, 113 codes, selection, column heights, folding, the C=27 gap, closing and reset.

The player screenshot shows icons in both columns. The C=67 tooltip matches the row label. On 29 December 2026 at 04:00:26, `game.log` recorded `family=0 cut=0 fills=1 modules=22 buildings=55`. At 04:01:04, folding and reopening Defense changed the total height of the module rows from 2688 to 1120 and back to 2688. The fill count stayed at 1. The window closed at 04:01:58.

After reopening `.104` at 04:17:19, the player confirmed selection by icon and by name. From 04:17:22 to 04:18:03 the log recorded nine clicks on five modules and four buildings. For all nine entries, the column, position Y, catalog index P, code C and key matched the order in `profile.json` and the catalog data. The log does not distinguish the click targets within a row. This run did not cover the C=38 icon.

On 29 December 2026 from 04:25:32 to 04:26:41, all eight orbital ring clicks matched the catalog layout. Folding Enclaves on the right and Defense on the left kept the fill count unchanged (`fills=2`). Filtering out the first and last items moved C=27 (`disruption_field`) from `Y=3 P=2` to `Y=2 P=1` and C=42 (`offspring_outlook`) from `Y=7 P=4` to `Y=6 P=3`. Both keys stayed the same. The module count fell from 18 to 16 and the building count from 45 to 43. The catalog was filled once more (`fills=3`).

On the same ring, the incomplete C=27 row was tested from 04:29:45 to 04:29:47. The log confirmed the sequence `gap=1`, `gap=2`, `gap=0`. The building list height and fill count stayed unchanged (`height=5152 fills=3`). The player reported no visible issues. No row clicks were logged during this interval. The model checked that the incomplete row rejected selection and the restored row accepted it.

On the deep space citadel on 29 December 2026 from 04:31:53 to 04:33:13, the left column stayed empty across all six fills (`modules=0`, `height=0`). The right column had 18 buildings without filtering (H=2352) and 16 with the first and last items excluded (H=2072). Folding and reopening all five filtered sections changed the list height from 2072 to 280 and back without a refill (`fills=4`). After filtering was turned off, positions Y and P and the keys for C=7, C=66 and C=48 matched the catalog.

The player observed the voidlure display change. At 04:40:27 and 04:40:28 the log recorded `variant=1` and `variant=0`. After returning to the species-specific display, the 04:42:08 selection matched the catalog (`Y=62 P=29 C=70 key=voidlure_crystalline_entity`). No clicks were logged in generic mode. This test does not check automatic variant selection based on species encounters.

At 04:49:23 the beacon selection matched the catalog (`Y=7 P=18 C=34 key=ideology_beacon`). The player confirmed that the empire had no ideology at the time of the test. The Russian row showed only “Beacon”. The Russian vanilla string `sm_ideology_beacon_built` uses `owner.Ideology.GetName&gen`. For construction, the game checks `owner = { exists = ideology }` in `possible`. The `.104` test bench displays the component even without an ideology. This run confirms C=34 selection. The user removed the separate test of the beacon label with an active ideology from the plan. The vanilla substitution remains in place.

**Independent scrolling confirmed in game.** The player confirmed that the module and building columns, template composition and preview scroll independently.

**0.0.15. Partly confirmed in game.** The screenshots from 29 December 2026 show names, codes and sections in both columns in `.104`. At 03:39:15, `logs/game.log` recorded `family=0 cut=0 fills=1 modules=22 buildings=55`. After folding all sections, the window showed H=224 and H=392 with one fill. The 94-pixel icon fields were empty. Scrollbars remained visible for content shorter than 448, which is acceptable with fixed container heights. The same log showed `columnm$ height=` in place of the height.

**0.0.14. In-game discrepancy.** On 29 December 2026, opening `.104` in a paused single-player session showed the expected counts of 22 and 55 and heights of 2688 and 6552. Both user screenshots showed overlapping upper rows with missing labels and icons. Both lower lists displayed correctly. The following excerpts come from `logs/error.log` for that session.

```text
[03:26:36][persistent.cpp:41]: Error: "Malformed token: y, near line: 98
Malformed token: x, near line: 98
" in file: "interface/rbg_ssm_4k_ref_probe12_catalog.gui" near line: 98
[03:29:22][game_text.cpp:1315]: Unknown property `get_head_m1` in text: get_head_m1]
```

**0.0.13.** Local checks covered parsing, two localizations, button bindings, graphics references and a maximum of four nested effect calls. A model of the parsed scripts checked 763 transitions across 296 states. Checks included rejection without overwriting, closing, reopening, removal of the academy pair and repeated reset. Changing 100 to 101 on an in-memory copy produced a total of 201 for both the draft and the report. Both readers received the new field and the trigger rejected zero.
