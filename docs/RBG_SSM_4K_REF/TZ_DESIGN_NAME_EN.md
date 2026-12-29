# RBG_SSM_4K_REF 0.0.9 — design names before building platforms

## Contents

- [Goal](#goal)
- [Evidence](#evidence)
- [Procedure](#procedure)
- [Cleanup and isolation](#cleanup-and-isolation)
- [In-game checks](#in-game-checks)
- [Interpreting the results](#interpreting-the-results)

[Русский](TZ_DESIGN_NAME_RU.md) · **Approved specification** · Stellaris `v4.6.*`, target build 4.6.2 · [Instructions](archive/0.0.11/README_EN.md#design-names-before-construction)

## Goal

Determine whether a player opening the catalog for the first time can distinguish two of their defense platform designs before building either one. The player never has to enter names or manage helper objects.

Assess three results independently. Can the game copy a design name, display it again after deleting the fleet, and complete the operation without side effects? The test covers one window session. Storage across sessions, string comparison, index reassignment after upgrades, ion cannons and integration with the production editor are outside this test.

## Evidence

- [SSM 0.4.0](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_defense.txt#L391) uses `GetDesignName` on a built unit. [Reading directly from design](../RBG_SSM_4K/RESEARCH_MANUAL_DESIGN_EN.md#first-test-result) returned empty strings and `Unknown property` errors.
- Vanilla `common/scripted_effects/nomads_effects.txt`, lines 5271 and 5290, uses `set_name` to copy another fleet's name by reference before assigning an owner. In build 4.6.2 the name source handler at `0x1886B75` calls `0x42E2A0`. The `design` branch with mask `0x2000` reads field `+0x38`, also used by the purchase row at `0xC18540`. Addresses are relative to the image base. Copying from a design needs in-game verification.
- In `logs/script_documentation/localizations.log`, `Fleet` supports `GetName` and `GetNamePersistent` (lines 158–167). `Dead Fleet` lists `GetName` (448–451). It is unknown whether `delete_fleet` leaves such a record accessible to localization through an event target. According to `effects.log`, an ordinary variable holds a number and `save_event_target_as` saves a reference within an event chain. A reference alone does not demonstrate that text was captured.

## Procedure

1. The only player command is `event rbg_ssm_4k_ref.20`. The hidden event must recheck single-player mode and human country control even when invoked from the console. Use the dedicated prefix `rbg_ssm_4k_ref_name_` and event-chain-local references.
2. In `every_owned_design`, select up to two distinct designs A and B with `has_ship_owner_type = country` and `is_ship_size = military_station_small`. Exclude any design matching an owned ship's `design` through `is_same_value`. An obsolete revision with the same name does not disqualify a design. If none qualify, log `no_sample` and exit without creating a fleet. With one match, test A alone.
3. Create a separate empty fleet for each sample in turn. Capture its own reference inside `create_fleet`. First copy the country's name by reference as a control, then apply `set_name` with the selected design reference. The `design` object supplies the name. Never feed a name from the save or a built unit into the substitution.
4. Log the control name, `GetName` and `GetNamePersistent` before requesting deletion. In 0.0.9 process A and B in sequence on the same pause. Validate A and request its deletion before creating B. If the engine has already removed A, skip the redundant request. Up to two records may await cleanup per run. Log `post_delete` separately for each reference that still resolves after the request. Keep the references for A and B distinct.
5. After processing both requests or the only available row, open standard event window `.21`. Display A and B together using `GetName` on the saved fleet references. For a single sample, render only the populated row. The repeat option invokes a new event `.22` in the same chain, renders the text again from those references and ends the probe on close. Do not repeat selection, creation or copying. Unchanged text in the first window alone is insufficient.

After deletion, record `exists` and the localization result separately. Only the diagnostic text may try `GetName` for a previously created and deleted sample. Never apply effects to a deleted object, request its `GetNamePersistent` or read an unpopulated row. Distinguish empty text, literal references and localization errors.

## Cleanup and isolation

- Do not assign an owner, commander or location, create ships or fleet templates, or modify designs, existing fleets or player objects. Only the fleet reference captured inside the current `create_fleet` is eligible for deletion. Never select a deletion target by name, fleet list or the shared `last_created_fleet` scope.
- Before `delete_fleet`, verify the origin and type of the reference and the absence of ships, an owner and a commander. Keep `kill_leader = no` and `destroy_template = no`. Attempt cleanup even on copy failure. Accept a reference that still resolves only after requesting deletion of the verified target for that row. On missing capture confirmation or an unsafe target, stop and log the reason. If B was selected, both rows must pass before display. A request marker alone cannot establish removal. Check `killed=yes` in the save.
- No permanent handlers, polling or global test references. Preserve `.1` and `.10`–`.14`, the separate REF installation and production SSM 0.4.0. Updating REF's version, instructions, localization, changelog and vanilla references belongs to implementation after approval.

## In-game checks

Before launch, check parsing, event references, both localizations, isolation and cleanup paths. Model 0, 1 and 2 qualifying designs, a match only on an obsolete revision, creation failure, copying failure, a vanished object, an unrelated target and repeated rendering without fleet creation.

The player uses a separate save copy and keeps the game paused until both windows close. The names and IDs below are independent reference data. Traversal order is unspecified.

| Save copy | Expected from the original save |
|---|---|
| `2205.12.02` | Three of 12 designs have no units. Expect two distinct entries from “Генерал Родимцев” (50337431), “Маршал Казаков” (50337433) and “Маршал Чуйков” (50337435). |
| `REF-EDIT` | Only “Маршал Покрышкин” (9411) qualifies. Obsolete revision 83891952 has 330 platforms in the player's fleets and 11 records with `killed=yes`. Exclude all old units. Preserve the flag probe state. |
| `TEST-1` | All 12 platform designs have units. Expect `no_sample`. |

1. In 0.0.9 load the separate `REF-NAME-BEFORE` copy dated 2205.12.02. Run `.20` once while paused. Capture the first window, request a repeat and capture the second window. Close the window and save as `REF-PAIR-PAUSE`. Verify that A retains its name after processing B and both rows match across windows.
2. If the run fails, helper fleets appear or unexpected effects occur, stop and keep the logs. Otherwise advance one game day without repeating the command and save as `REF-PAIR-DAY1`. Compare the actual dates and each record before and after unpausing. Also model B failing while A awaits cleanup.
3. In `game.log`, use the prefix `RBG_SSM_4K_REF name`. Log each run's start and end, date, position in the scan, A/B, absence of built units, control result, names before deletion and the outcome of creation, deletion and repeat display. Compare against the screen, `error.log` and `gamestate`. Compare `fleet`, `dead_fleet`, `fleet_template`, `ships`, `last_created_fleet`, designs, names and references. Keep changes while paused separate from those after advancing time.

## Interpreting the results

| Check | Criterion |
|---|---|
| Copying | With a successful control, each fleet receives the exact name of its design. A failed control leaves the design source test inconclusive. |
| Repeat display | Both names remain distinct and match their respective rows across two separately rendered windows after the deletion requests. Success establishes access only within the event chain. |
| Side effects | No visible fleets, changes to unrelated objects, errors or remaining live fleets. Report any change to the shared reference and the lifetime and count of `dead_fleet` records after repetition. Accumulating records or a changed shared reference preclude claiming the game state is unaffected. |

Report each check as confirmed, unconfirmed or untested, with observations. If copying works but repeat display fails, the catalog naming problem remains open. A negative result is acceptable. Permanent helper fleets are outside this test.
