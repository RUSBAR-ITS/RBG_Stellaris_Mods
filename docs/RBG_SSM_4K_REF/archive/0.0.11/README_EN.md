# RBG_SSM_4K_REF — template editor

## Contents

- [Purpose](#purpose)
- [Obsolete design name](#obsolete-design-name)
- [Design names before construction](#design-names-before-construction)
- [Defense design flag](#defense-design-flag)
- [Reading the results](#reading-the-results)
- [In-game check](#in-game-check)
- [Diagnostics](#diagnostics)
- [Documents](#documents)

[Русский](README_RU.md)

## Purpose

[REF 0.0.11](mod/descriptor.mod) contains four tests for Stellaris `v4.6.*`. They cover obsolete design names, design names before construction, the defense design flag and module visibility. [Release 0.4.0](../../../../RBG_SSM_4K/mod/descriptor.mod) remains a separate mod.

## Obsolete design name

Fully restart Stellaris with REF 0.0.11. Use separate single-player copies and keep the game paused. Helper fleets change the shared `last_created_fleet` reference even after cleanup. Preserve the original saves. See the [specification](../../TZ_STALE_DESIGN_EN.md) for the limits of the test.

**1. Distinct names.** Load `REF-COPY` and immediately run `event rbg_ssm_4k_ref.30`. Capture both rows. A should show Marshal Pokryshkin from the old reference and B should show Marshal Kuryshkin from the current catalog. Close the window. The command preserves the existing probe's references. This branch requires no design edits.

This save contains exactly one platform design with no built instances. Look for `control=unique_unbuilt` in the log when B is selected. With no candidate (`control_missing`) or multiple candidates (`control_ambiguous`), the window explains the problem without displaying any names. Keep a screenshot of that window. Do not run `.35` manually.

**2. No built instances.** Load `REF-COPY-2`. This is a separate branch with a different design. Run one command at a time and close each window before continuing.

| Step | Action | Check |
|---|---|---|
| 1 | `event rbg_ssm_4k_ref.31` | Expect Marshal Kryshkin in row A. If the name differs, stop and keep the log. |
| 2 | Change one component of that design in the designer and save under the same name. Do not build anything. | The equipment changes and the name stays the same. |
| 3 | `event rbg_ssm_4k_ref.32` | Take a screenshot. Close the window and save the game under a new name, `REF-STALE-EDIT`. |
| 4 | Load `REF-STALE-EDIT` and run `event rbg_ssm_4k_ref.32` again. | Take another screenshot. Do not restart with `.31`. |
| 5 | `event rbg_ssm_4k_ref.33` | No window opens. Look for `cleanup=done` after the test clears its targets and flag. |

Find `RBG_SSM_4K_REF stale` in `logs/game.log`. For each row, `RBG_SSM_4K_REF name` records the control, `live`, `persistent` and the deletion request. If cleanup is pending, compare `post_delete` with the window. Check `logs/error.log` as well. If a window fails to open, keep the log with the `stop` reason. Do not manually delete fleets.

Successful retrieval after editing and loading requires all three observations — `exists=1 owned=0`, `built=0` and the correct original name. With `owned=1` the original revision remains in the catalog. With `built=1` a built instance exists. With `exists=0` expect “Obsolete design”. The reference was lost and name retrieval was skipped. Compare save IDs within a single branch.

The model checked selection against `REF-COPY`, `REF-COPY-2` and `TEST-1`. **First scenario confirmed in REF 0.0.11.** After loading `REF-COPY`, command `.30` at 05:07:17 showed A “Маршал Покрышкин” (`exists=1 owned=0`, `built=1`) and B “Маршал Курышкин” (`exists=1 owned=1`, `built=0`). For both rows the `live`, `persistent` and `post_delete` values in `game.log` matched the screenshot. No REF errors appeared during `.30`.

**Second scenario, paused on 2210.06.21.** In `REF-COPY-2`, command `.31` read “Маршал Крышкин” at 05:08:27 (`exists=1 owned=1`, `built=0`). After the edit, `.32` read the same name at 05:10:22 (`exists=1 owned=0`, `built=0`). In `REF-STALE-EDIT`, `rbg_ssm_4k_ref_stale_original` points to the original revision `9411`. Its contents match the baseline. Revision `9728` replaced it in the catalog with two additional `AUTO_REPAIR` components. Neither revision has built instances, upgrade assignments or orders. The screenshot of the second `.32` after loading shows “Маршал Крышкин” again. The available `game.log` ends at 05:11:05 before loading, so it does not yet confirm the post-load `owned` and `built` values or completion of `.33`.

**Errors loading `REF-STALE-EDIT`.** The paused save contains two empty helper fleets, `2545` and `2546`, marked with `rbg_ssm_4k_ref_name_created_a` and `killed=yes`. Both `Invalid ship class: none` errors at 05:11:16 point to their `ship_class=none` fields on lines 4007741 and 4007872 of `gamestate`. At 05:11:18 the game reported setting a fleet named “Маршал Крышкин” to `MIA` because it was outside a system. The value of `last_created_fleet` changed from `16779588` to `2546`. Command `.33` only clears the test targets and flag. The editor needs a way to avoid saving helper fleets while paused.

## Design names before construction

The launcher entry is still **RBG_SSM_4K_REF - Design Flag and Module Tests**. Restart Stellaris completely with REF. Use a separate single-player copy with console access. This probe creates and removes empty fleets. Keep the copy separate from your ongoing campaign.

1. Load `REF-NAME-BEFORE` from **2205.12.02** and stay paused. Preserve the original save.
2. Run `event rbg_ssm_4k_ref.20` once, close the console and capture window **1/2**. Expect two different rows A and B. The game selects two of “Генерал Родимцев”, “Маршал Казаков” and “Маршал Чуйков”. Their order may vary.
3. Click **Show again** and capture window **2/2**. Compare A with A and B with B. Close the window and save separately as `REF-PAIR-PAUSE` while still paused.
4. If a window is missing, a name disappears, repeats or moves to the other row, a helper fleet becomes visible or another unexpected effect occurs, stay paused and keep `REF-PAIR-PAUSE` and the logs. Do not repeat the command or delete fleets manually.
5. If both rows display correctly, advance one game day to **2205.12.03**, pause and save separately as `REF-PAIR-DAY1`. Keep both screenshots for comparison with the log.

Find `RBG_SSM_4K_REF name begin version=0.0.11` in `logs/game.log`. For `row=A` and `row=B` compare `control` with `country`, and `live` and `persistent` with the matching on-screen name. If a reference still resolves after a deletion request, check `post_delete` separately for `slot=a` and `slot=b`. Expect a deletion result for A before `row=B`. Neither `display=first` nor `display=repeat` should create more fleets. Do not invoke `.21` or `.22` manually.

Compare both saves with the original. Check distinct IDs, names, markers and `killed=yes` for the A and B records while paused. Check the slots and `dead_fleet` after the date changes. Inspect `last_created_fleet` separately. A resolving reference alone cannot establish cleanup.

On `stop=` or `end=incomplete`, keep `game.log`, `error.log` and a separate save. [Assessing side effects](../../TZ_DESIGN_NAME_EN.md#interpreting-the-results) includes comparing `fleet`, `dead_fleet` and the shared `last_created_fleet` reference. Separate control saves include `REF-EDIT` with just one sample, “Маршал Покрышкин”, and `TEST-1` where `no_sample` is expected without a window or fleet creation.

**0.0.9 result while paused and one game day later.** A single run of `.20` on a copy of `REF-NAME-BEFORE` in Stellaris 4.6.2. Both fleet control names matched the country name. The player had no units built from either design revision.

| Row | Design ID | Name in both windows | Helper fleet ID |
|---|---:|---|---:|
| A | 50337435 | Маршал Чуйков | 16779179 |
| B | 50337433 | Маршал Казаков | 33556397 |

- **Copying confirmed.** The `live`, `persistent` and `post_delete` values in `game.log` matched the name in each row on both screenshots. The deletion request for A preceded the creation of B. No REF errors appeared in `error.log` for this run.
- **Repeat display confirmed while paused.** At 04:15:33 and 04:15:58 on the same date, 2205.12.02, windows 1/2 and 2/2 showed the same names in the same rows. The run created two fleets in total. Name access after the date change was untested.
- **Cleanup confirmed.** In `REF-PAIR-PAUSE`, the 1,975 original `fleet` records were unchanged. Exactly two new records had distinct markers and `killed=yes`. In `REF-PAIR-DAY1` dated 2205.12.03, both slots contained `none` and no probe markers remained. All three saves had an empty `dead_fleet` section and the same set of 291 player fleet IDs.
- **Absence of side effects unconfirmed.** The shared `last_created_fleet` reference changed from 33556416 to 33556397 and retained B's ID after cleanup. The player's design catalog and fleet templates matched across the three saves. As in the single-row run, 234 objects changed design IDs while paused and the corresponding definitions were identical. The `ships` and `ship_design` sections matched between the two paused test runs. The effect of loading the save was not measured separately.

**0.0.7 result while paused on 2205.12.02.** Row A showed “Маршал Чуйков” in windows 1/2 and 2/2. The `game.log` timestamps were 03:53:38 and 03:54:05. Window 2/2 requested the name from the same reference 27 seconds later. The probe created one fleet. The owner had no units built from design 50337435. The game selected a design for B but skipped creating a second fleet. Only row A was tested in that version.

The `REF-NAME-PAUSE` save contained one new `fleet` record with ID 16779179, the name “Маршал Чуйков”, the A flag and `killed=yes`. All 1,975 original fleet records and the `fleet_template` section were unchanged. The `dead_fleet` section was empty. The value of `last_created_fleet` changed from 33556416 to 16779179. Name retrieval is confirmed before the engine clears the record.

Compared with `REF-NAME-BEFORE`, 234 objects, including 28 player starbases, changed their `design` references. Every new design matched the previous definition exactly. The player's design catalog was unchanged. The comparison includes loading the game, so the cause of the ID changes remains unknown.

In 0.0.7, `$SLOT$` substitution inside `log` produced `slota$` and `rbg_ssm_4k_ref_name_fleeta$`. The empty `post_delete=<>` field coincided with `Unknown promotion` and `Unknown property` errors. Screenshots confirm the names shown in the windows. In 0.0.8 [event .20](mod/events/rbg_ssm_4k_ref_name.txt) uses complete target names in the log. In 0.0.9 both log entries showed the correct names.

**First 0.0.6 reading while paused on 2205.12.02.** In `REF-NAME-BEFORE`, “Маршал Чуйков” (50337435) has no built units. At 03:33:03, command `.20` selected two rows. For A, `game.log` recorded `control=<Человеческое Содружество>`, `live=<Маршал Чуйков>` and `persistent=<Маршал Чуйков>`. This confirms copying a design name before deletion.

After `delete_fleet`, the log showed `exists=1 stop=still_resolves` and `end=incomplete`. The [readiness check](mod/common/scripted_triggers/rbg_ssm_4k_ref_name.txt) stopped the run before creating fleet B or calling window `.21`. Both name readings preceded deletion. That run did not test repeat display via `GetName` after the deletion request. The startup entries in `error.log` separately reported missing pictures for `.21` and `.22`.

**Comparison with `REF-NAME-AFTER` on the same pause.** The `fleet` section gained three records alongside the 1,975 original ones. All three IDs (16779179, 33556397 and 33556398) retained the name “Маршал Чуйков”, the flag `rbg_ssm_4k_ref_name_created_a` and the property `killed=yes`. The `dead_fleet` section was empty in both saves. The available log shows one run, so the number of records per call remains unknown. The reference to a fleet marked as killed still resolved while paused.

All original fleets, including the player's 291 fleets, and the `country`, `ships`, `ship_design` and `fleet_template` sections were unchanged. The shared `last_created_fleet` reference changed from 33556416 to 33556398. Between saves, `random_count` rose from 295 to 301, `cheated_on_save` switched from `no` to `yes` and the `achievement` section disappeared. The comparison includes the console invocation. The two saves cannot isolate its effects on these fields from those of the mod.

**After unpausing.** Both `meta` and `gamestate` date `REF-NAME-DAY1` to 2205.12.04, two days after the run. By then all three IDs in `fleet` had the value `none`. No probe flags remained and `dead_fleet` was empty. The exact cleanup time is unknown. The set of all 1,975 fleet IDs, including the player's 291, matched `REF-NAME-BEFORE`. The `ship_design` section also matched. The previous fleet 33556416 still existed, but `last_created_fleet` still held 33556398, whose slot was already empty.

| Check | Result |
|---|---|
| Copying | Confirmed for A. The player had no units built from design 50337435. The run stopped before B. |
| Repeat display | Untested. Neither window was called. After cleanup neither fleet section retained a named record from this probe. |
| Absence of side effects | Unconfirmed. The temporary fleets disappeared, but the shared reference changed and had not reverted by 2205.12.04. |

## Defense design flag

Select **RBG_SSM_4K_REF - Design Flag and Module Tests** in the launcher. Restart Stellaris completely and load a **copy** of TEST-1 or TEST-2 in single player with console access. The probe writes a flag and references into the game state. Save results under separate names. No window opens.

| Command | Action |
|---|---|
| `event rbg_ssm_4k_ref.10` | While paused select the design of an existing platform and flag it once. Look for its name in the `sample` field of `logs/game.log`. |
| `event rbg_ssm_4k_ref.11` | Check the reference and flags, including after deletion. Repeat after each action. |
| `event rbg_ssm_4k_ref.12` | Stop the probe, remove its flag from all accessible designs owned by the player, including copies, and release the references. |

1. Run `.10`. Find `RBG_SSM_4K_REF probe begin source=start` in the log and open the named design in the designer. Check the initial values below. Repeating the command should produce `reason=active`.
2. Save as `REF-BASE`, reload it and run `.11`. Compare both the automatic `source=load` and manual `source=manual` checks with the baseline. If the flag or reference disappears on reload, record that and restart the probe on a clean copy for each case.
3. First replace one component under the same design name. After saving the design run `.11`, save the game as `REF-EDIT`, reload it and run `.11` again. If `source=designed` differs from the manual result, check again after one game day.
4. Return to `REF-BASE` before each subsequent case. Test cancel, rename, copy, and deletion followed by recreation under the same name separately. Take a reading immediately after deletion, before recreating the design. For automatic upgrades enable the setting before starting a separate run and wait for a component to actually change. For each case repeat the save and reload in step 3. [Full case requirements](../../TZ_DESIGN_FLAG_EN.md#in-game-procedure).
5. To finish, run `.12` twice, then `.11`. Expect `manual=inactive`. Keep `game.log`, `error.log` and the before and after saves. An obsolete record outside the catalog may retain its flag because ownership can no longer be verified. Continue the main campaign from the original save.

## Reading the results

Look in `logs/game.log` for blocks from `RBG_SSM_4K_REF probe begin` through `probe end`. The expected baseline is `exists=1 owned=1 original_mark=1 marked=1 other_marked=0`. The value of `total` depends on the number of defense platform designs in the catalog. It excludes ion cannons.

- `exists` reports whether the original object is accessible. `owned` reports whether it is in the player's current catalog. The combination `exists=1 owned=0` is possible.
- `original_mark` applies to the original. `marked` counts all flagged designs in the catalog. `other_marked` counts those distinct from the original. When the original is unavailable, `unknown` means comparison is impossible. The `flagged row` number is local to this scan.
- In a `designed` block, `context` lines refer to the immediately preceding `from` or `last` field. Run a manual check even if no event fired. Compare IDs in the saves to determine inheritance. An unchanged ID shows only whether the flag persisted on that object.
- `no_sample` means no built platform with a current design was found. For `existing_mark`, return to a clean copy. For `owner_or_state_mismatch` or `owner_mismatch`, check which empire you are playing.

**REF 0.0.5 baseline in Stellaris 4.6.2.** On `2210.06.21` all 12 platform designs shared one flag. It cannot identify an individual design. The reference to Marshal Pokryshkin matched exactly one design in each scan.

| Scan | ID in save | `exists` / `owned` | `original_mark` | `marked` / `total` | `other_marked` |
|---|---|---|---|---|---|
| Start on a copy of `TEST-1` | `83891952` | 1 / 1 | 1 | 12 / 12 | 11 |
| Manual check before reload | `83891952` | 1 / 1 | 1 | 12 / 12 | 11 |
| Reload of `REF-START` (`source=load`) | `83891952` | 1 / 1 | 1 | 12 / 12 | 11 |

`TEST-1` contained neither the earlier `rbg_ssm_4k_md_marked` flag nor the new `rbg_ssm_4k_ref_probe_mark` flag. In `REF-START` the new flag appears once in the top-level `flags` block. All 13 player defense design records, including the ion cannon, remained unchanged. After reload, `has_global_flag` returned `REF global=1`. The log contains no separate manual scan after reload. No REF errors appeared in `error.log`.

**Overwrite under the same name.** In `REF-EDIT`, Marshal Pokryshkin gained four `AUTO_REPAIR` components in slots `AUX_UTILITY_31` and `AUX_UTILITY_32` of both sections. One entry changed in the player's catalog. Positions below start at one in the saved list of all 109 designs.

| Scan | Catalog ID | Position | Original reference ID | `exists` / `owned` | `original_mark` | `marked` / `total` | `other_marked` |
|---|---|---|---|---|---|---|---|
| Before edit (`REF-START`) | `83891952` | 46 | `83891952` | 1 / 1 | 1 | 12 / 12 | 11 |
| After edit (`REF-EDIT`, event and manual scan) | `9411` | 109 | `83891952` | 1 / 0 | 1 | 12 / 12 | 12 |
| Reload of `REF-EDIT` and repeat manual scan | `9411` | 109 | `83891952` | 1 / 0 | 1 | 12 / 12 | 12 |

At `on_ship_designed`, `FROM` was absent. The player's catalog contained `last_created_design`, which differed from the original. Its saved ID was `9411`. All 341 built platforms of the previous revision retained `design=83891952` and `upgrade=4294967295` while paused. No REF errors appeared in `error.log`.

After reloading `REF-EDIT`, both scans (`source=load` and `source=manual`) confirmed that the original reference still resolved. None of the 12 current platform designs matched it. The IDs and positions in the table come from the saves. Reference survival after replacing all built platforms remains untested.

Neither the flag nor the position identifies the replacement. In this run the catalog difference identified the new ID and it matched `last_created_design`.

**Rename during the copy test.** After returning to `REF-START`, the player saved the design as Marshal Kuryshkin. In `REF-COPY` the new record differs from Marshal Pokryshkin only in its name. One ID left the catalog and one entered it. The original record remains in the save. All 341 platforms and the probe's original reference still point to it.

| Scan | Catalog ID | Original reference ID | `exists` / `owned` | `original_mark` | `marked` / `total` | `other_marked` |
|---|---|---|---|---|---|---|
| Before rename (`REF-START`) | `83891952` | `83891952` | 1 / 1 | 1 | 12 / 12 | 11 |
| After rename (`REF-COPY`, `source=designed`) | `9411` | `83891952` | 1 / 0 | 1 | 12 / 12 | 12 |

As in the equipment edit, `FROM` was absent and `last_created_design` pointed to the only new design. The independent `REF-EDIT` and `REF-COPY` branches assigned ID `9411` to different designs. Compare IDs within a single branch. The log contains no separate manual scan after the rename. Reloading `REF-COPY` remains untested. No REF errors appeared.

**Copy with changes to both name and equipment.** In `REF-COPY-2` the empire retained all 109 previous designs in the same order. Marshal Pokryshkin remained at position 46. Marshal Kryshkin appeared at position 110 with an extra `AUTO_REPAIR` in slot `AUX_UTILITY_31` in each of the two sections. In this branch `last_created_design=9411` points to the copy.

| Scan | Original ID in catalog | Copy ID in catalog | `exists` / `owned` | `original_mark` | `marked` / `total` | `other_marked` |
|---|---|---|---|---|---|---|
| Before copying (`REF-START`) | `83891952` | — | 1 / 1 | 1 | 12 / 12 | 11 |
| After copying (`REF-COPY-2`, event and manual scan) | `83891952` | `9411` | 1 / 1 | 1 | 13 / 13 | 12 |
| Reload of `REF-COPY-2` (automatic scan) | `83891952` | `9411` | 1 / 1 | 1 | 13 / 13 | 12 |

The original reference still points to `83891952`, as do 341 built platforms and 44 queued orders. No REF errors appeared. Copying added one ID and removed none. Changing only the equipment or only the name replaced one ID with another. All platform designs shared the flag in each of the three tests.

After reloading `REF-COPY-2`, the automatic scan again found 13 platform designs. Exactly one matched the original reference. The counts matched the manual scan before reload. The log contains no separate manual scan after reload.

**Original design deletion.** Compared with `REF-START` and `TEST-3`, only Marshal Pokryshkin left the player's collection in `REF-DELETE`. The collection gained no new IDs. Design record `83891952` remained unchanged. The same 341 built platforms still reference it. No orders for this design remain in the queues.

| Scan | Catalog ID | Original reference ID | `exists` / `owned` | `original_mark` | `marked` / `total` | `other_marked` |
|---|---|---|---|---|---|---|
| Before deletion (`REF-START`) | `83891952` | `83891952` | 1 / 1 | 1 | 12 / 12 | 11 |
| After deletion (`REF-DELETE`, manual scan) | — | `83891952` | 1 / 0 | 1 | 11 / 11 | 11 |
| Recreation (`REF-RECREATE`, save data) | `9728` | `83891952` | 1 / 0 | — | — / 12 | — |

The log records the manual scan `.11` and contains no separate entry from `on_ship_designed` for deletion. No REF errors appeared. The save's `last_created_design=9726` points to a `starbase_citadel` outside the player's collection. If the deletion goes unobserved until the next creation, losing one ID and gaining another cannot establish that the new design replaces the old one.

**Recreation under the same name.** Three records in `REF-RECREATE` carry the name Marshal Pokryshkin. Only `9728` belongs to the player's collection and it matches `last_created_design`. The original record `83891952` remains unchanged. Both the original reference and 341 built platforms still point to it. Another new record, `9727`, has different equipment and is absent from the collection.

From `REF-DELETE` to `REF-RECREATE`, the catalog gained one platform design, bringing the total to 12. Comparing only `REF-START` and `REF-RECREATE` shows one ID removed and one added, just as in the regular edit in `REF-EDIT`. That difference alone cannot justify transferring an index automatically.

The final row uses `gamestate` to establish that the old record exists outside the catalog. For recreation, `game.log` contains no new event scan or manual `.11` result. Dashes in flag fields indicate missing measurements. Whether `on_ship_designed` fired for this action remains open. Reloading `REF-DELETE` and `REF-RECREATE`, cancellation and auto-upgrade remain untested.

## In-game check

1. To test module visibility load a single-player game with REF. The [loop over four modules](mod/common/scripted_effects/rbg_ssm_4k_ref.txt) filters rows by vanilla `potential` on the player's regular starbase in the capital system. [Names and icons](mod/common/scripted_loc/rbg_ssm_4k_ref.txt) follow the rows.
2. While paused, run `event rbg_ssm_4k_ref.1` and close the console. No starbase selection is required. Verify **0.0.11** in the title. Opening and closing the window should leave the results of `.11` unchanged.
3. Compare the window to the columns below. Click **Full catalog**, then **Filter by visibility**. The button label shows the action that the next click will perform.

| Row | On opening and after switching back | Full catalog |
|---|---|---|
| 1 | Shipyard | Shipyard |
| 2 | Anchorage | Astro-Mining Bay |
| 3 | Solar Panel Network | Anchorage |
| 4 | Hidden, including its frame | Solar Panel Network |

Icons should move with the names while the window stays open. Switch to the full catalog, close the window and trigger the event again. It should open with the filtered list. Check the Close button, the close icon and Esc.

## Diagnostics

After restarting Stellaris with REF 0.0.11, check `logs/error.log` for mentions of `rbg_ssm_4k_ref`, `rbg_ssm_4k_ref_name`, `rbg_ssm_4k_ref_stale` and `rbg_ssm_4k_ref_probe`, including scope, missing reference, substitution and `Max effects post init recursive depth` errors.

Look for `RBG_SSM_4K_REF` in `logs/game.log`. Expect `mode=visible` on opening, followed by `mode=full` and `mode=visible` after the two clicks. Each mode entry precedes the numbers and names of the populated rows. Closing the window should log `closed`.

A missing or unsuitable base logs `no owned regular capital starbase`. If four system references with primary stars are unavailable, the log shows `missing module system or star`. The window should remain closable in both cases. If anything differs, keep a screenshot, `game.log` and `error.log` from that session.

## Documents

- [Consolidated SSM 4K editor refactor specification and mockups of both tabs](../../TZ_EDITOR_LAYOUT_EN.md)
- [Approved shared defense catalog and rebinding specification](../../TZ_DEFENSE_CATALOG_EN.md)
- [Draft manual defense design price specification](../../TZ_MANUAL_PRICE_EN.md)
- [Platform alloy price table](../../RESEARCH_PLATFORM_ALLOYS_EN.md) · [Specification](../../TZ_PLATFORM_ALLOYS_EN.md)
- [Updating defense prices after research](../../RESEARCH_DEFENSE_PRICES_EN.md)
- [Obsolete design name specification](../../TZ_STALE_DESIGN_EN.md)
- [Comparing design names and linking templates](../../RESEARCH_DESIGN_NAMES_EN.md)
- [Design name specification](../../TZ_DESIGN_NAME_EN.md)
- [Design flag specification](../../TZ_DESIGN_FLAG_EN.md)
- [Module visibility specification](../../TZ_VISIBLE_CATALOG_EN.md)
- [Two-row probe specification](../../TZ_TWO_ROWS_EN.md)
- [How the editor works and where it repeats controls](../../RESEARCH_EDITOR_EN.md)
- [Changelog](../../CHANGELOG_EN.md)
- [Vanilla files and functions](../../VANILLA_CHANGES_EN.md)
