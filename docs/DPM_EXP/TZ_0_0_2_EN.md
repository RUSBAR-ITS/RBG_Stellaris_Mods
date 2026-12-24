# DPM_EXP 0.0.2 — Design references and queue diagnostics

## Contents

- [Goal and observations](#goal-and-observations)
- [Label storage and controls](#label-storage-and-controls)
- [Row diagnostics](#row-diagnostics)
- [Delivery scope](#delivery-scope)
- [Prelaunch checks](#prelaunch-checks)
- [In-game test](#in-game-test)
- [Evaluation](#evaluation)

## Goal and observations

Approved specification. Stellaris 4.6.2 (`v4.6.*`). [Русская версия](TZ_0_0_2_RU.md) · [Specification 0.0.1](TZ_EN.md)

Test independently whether references to two distinct defense platform designs survive a reload and whether each UI row receives an object that can be matched to one of those references.

| Observation in 0.0.1 | Open question |
|---|---|
| In `TEST.sav` on the in-game date 2203.04.03, the player has 12 current designs. The global flags contain `dpm_exp_label_12`. The save lacks `dpm_exp_label_8`. Neither label was found on the designs. | Do two saved references retain the selected designs? One save snapshot cannot establish general engine flag behavior. |
| Defense Designs shows `A/?`. | The game used `BUILDABLE_SHIP_NAME`. The previous `This` check found no eligible design. The object type remains unknown. |
| Deneb shows upgrades without `U/`. The player manually queued 80 new platforms covering all 12 designs in Proteema's Black Hole. | What data do construction and upgrade rows receive? The orders are already in the save. The mod did not create them. |

## Label storage and controls

Keep **owned starbase → Defenses → Labels** available even with an empty queue and retain all five actions. Players manage labels without the console, typed IDs or debug mode. Labels belong to the empire's designs and apply at all its starbases.

For this single-player test, use `save_global_event_target_as` to try two named references to `design` objects, `dpm_exp_design_12` and `dpm_exp_design_8`. The engine documentation lists this type as supported for saving targets. Persistence and identity comparisons require in-game verification. Leave the flags from 0.0.1 unread and untouched, with no migration.

On each opening and after each label action, iterate over the player's `every_owned_design` filtered by `is_ship_size = military_station_small`. For each reference, check existence, type and identity via `is_same_value`. Display the design total and the number of matches for each label. Distinguish an empty reference, an existing reference with no current match and an invalid pair. If the engine has already removed a target, do not infer why it is absent.

| Action | Required behavior |
|---|---|
| Assign (12) and (8) | First select two distinct current designs as temporary targets. Exclude the first object by identity when selecting the second. Preserve the previous pair if there are too few designs or selection fails. Read back both references and compare them with the selected targets. |
| Check labels | Refresh the counts without writing, restoring or reselecting targets. Reopening the menu does the same. |
| Swap labels | Require exactly one match per reference and two different designs. Remember the original pair and verify that each reference now points to the other's previous target. Explain an invalid pair and leave both references unchanged. |
| Clear labels | Use `clear_global_event_target` to clear only this version's two references, including stale ones. Repeating the action is safe. |
| Close | Return to the starbase, keeping the references and clearing temporary menu counters. |

Report success only after verification. On mismatch show the actual counts and the reason for failure where known. Never match by name, save ID, row position or order count.

## Row diagnostics

Temporarily prepend a short key prefix and three independent results in the order `This`, `Root`, `From`. Preserve substitutions, formatting and line breaks in both languages.

| Prefix | Key | Use to test |
|---|---|---|
| `A/` | `BUILDABLE_SHIP_NAME` | Class in the design list |
| `B/` | `buildable_ship_full` | Combined title and name |
| `N/` | `BUILD_SHIP` | New order name |
| `U/` | `UPGRADING_BUILD_OBJECT` | Object being upgraded |
| `F/` | `BUILD_UPGRADE_FLEET` | Alternative upgrade text |
| `T/` | `UPGRADES_TO` | Separate upgrade heading |

Only `A/` in the list has been observed so far. In `starbase_view_build_queue_list_entry`, inspect the upper `title` and lower `name` fields separately. Record if a prefix appears only in a tooltip. Global keys can affect other windows.

- First identify the object in each position via `is_scope_type`. Distinguish design `D`, ship `S`, country `C`, starbase `B`, fleet `F`, another object `X` and missing context `?`. Keep the separators even when a substitution is blank.
- Compare only a defense platform design or a design reached via `ship → design` after checking availability. Distinguish an accessible design with no match (`D–` or `S–`) from an object that yielded no eligible design (`D?` or `S?`). For upgrades distinguish the platform's current design from the order's target design where this can be established.
- In the illustrative output `A/C.D(12).?`, `This` is a country, `Root` supplied the design labeled (12) and `From` is unavailable. A prefix alone, a blank substitution or an unevaluated expression leaves object access unconfirmed.
- Display a number only for an unambiguous target match. Indicate conflicting results. Never copy an empire count or one label into every row.

## Delivery scope

At implementation time update `DPM_EXP/mod/`, both descriptors to `0.0.2` with `supported_version="v4.6.*"`, the RU/EN instructions, changelog and inventory of affected vanilla objects. Preserve the `dpm_exp_` prefix, Expanded Starbase Slots 4K dependency, layout and Bureau access. Leave game files, Workshop, ESS, RB_ST, the playset and existing saves untouched.

Automatic orders, cancellation and reordering, design renaming or modification, arbitrary label editing and automatic reference restoration are outside this experiment.

## Prelaunch checks

1. Verify package contents, versions, encodings, matching RU/EN keys, six prefixes and original substitutions. Trace the button to all five actions.
2. Model 0, 1, 2 and 12 designs, an unrelated type, another empire's design, empty and stale targets, both labels on one target, swapping twice and clearing twice. Simulate a lost reference after writing and verify that the menu reports no success.
3. Check independence of the three diagnostic positions, blanks, conflicts and read-only checks. Confirm the mod leaves orders and old flags alone. The model cannot establish engine behavior.

## In-game test

1. The user opens a paused copy of `TEST.sav`. Expect `12 / 0 / 0` on first entry with no new references. Assign the pair once. Expect `12 / 1 / 1` and confirmation of distinct targets. Reopen the menu at a different starbase.
2. Capture the design list, the station queue in **Proteema's Black Hole** and the upgrade queue at **Deneb** separately. The first queue already contains all 12 designs. Check multiple names and repeats. Deneb may contain only part of the chosen pair. No extra orders are required.
3. Swap labels. Compare the same rows immediately and after reopening the window. Verify that the number, contents and sequence of orders stayed unchanged.
4. Save and reload a test copy. Check references and rows before reassigning. On a separate copy, resave one labeled design under its original name if identified. Record whether the match survived. Leave this test open if the name cannot be identified.
5. Clear labels and repeat the check. Expect zero label counts, unchanged names and queue, and visible test prefixes. Review the error log. The prefixes should disappear after disabling the mod and restarting.

## Evaluation

Evaluate pair storage, persistence across reloading and editing, the design list, construction and upgrades separately. For each display location record the field, prefix, three contexts, names and values before swapping, after swapping and after clearing.

A successful queue test requires two distinct numbers on different designs, consistent labels on repeats and the same orders reacting to swap and clear. If the menu shows no matches, number display remains unverified. Object types and prefix visibility can still be assessed independently. Record any unavailable context and discuss the next steps with the user.
