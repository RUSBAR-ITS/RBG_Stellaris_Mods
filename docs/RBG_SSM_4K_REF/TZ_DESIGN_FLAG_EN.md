# RBG_SSM_4K_REF 0.0.5 — defense design flag inheritance

## Contents

- [Goal and scope](#goal-and-scope)
- [Probe controls](#probe-controls)
- [Observation log](#observation-log)
- [In-game procedure](#in-game-procedure)
- [Interpreting results](#interpreting-results)
- [Acceptance](#acceptance)

[Русский](TZ_DESIGN_FLAG_RU.md) · **Approved specification** · Stellaris `v4.6.*`, target build 4.6.2 · [Instructions](archive/0.0.11/README_EN.md#defense-design-flag)

## Goal and scope

Determine whether a single `design_flag` can identify the current revision of a selected defense platform after a design edit. The main risk is associating a template with an unrelated revision, a copy or a newly created design with the same name.

In `2205.12.02.sav`, 140 Marshal Govorov platforms have `design=67115400` and `upgrade=50337414`. Only the second ID appears in the player's collection. Check whether the original reference resolves and whether the design belongs to the current catalog separately. The [0.1.6 test](../RBG_SSM_4K/RESEARCH_MANUAL_DESIGN_EN.md#first-test-result) confirmed that a new design can receive a flag. Inheritance during an update remains open.

Limit the work to single-player REF diagnostics without a new window. Preserve the module test at `event rbg_ssm_4k_ref.1` and keep its cleanup separate. Leave release 0.4.0, templates, calculations and construction unchanged. Exclude a numeric ID registry and automatic reassignment from this experiment.

## Probe controls

Use hidden events and the `rbg_ssm_4k_ref_probe_` prefix for probe data. The player runs the commands as their own empire. Exclude AI, multiplayer and access to another owner's probe data.

| Command | Action |
|---|---|
| `event rbg_ssm_4k_ref.10` | Select one current design, save its original reference and set the flag once. Immediately run the baseline check. |
| `event rbg_ssm_4k_ref.11` | Check again while paused, preserving the reference and flags. Must work after deletion of the original. |
| `event rbg_ssm_4k_ref.12` | End the run. Remove only the probe flag from accessible player designs, including copies, and from the accessible original when ownership is confirmed. Clear only the probe's references, flags and variables. Repeating this command must be safe. |

At startup find a built player platform whose `design` matches one design in the empire's `every_owned_design` through `is_same_value`. Require `has_ship_owner_type = country` and `is_ship_size = military_station_small`. Log the name via the instance's `GetDesignName` so the player can locate the design in the designer. Exclude names, the sample instance and list positions from subsequent matching.

If a run is active, a probe flag already exists or no suitable sample exists, report the reason and leave state unchanged. On success save the owner and original design as global targets `rbg_ssm_4k_ref_probe_owner` and `rbg_ssm_4k_ref_probe_original`. Set `rbg_ssm_4k_ref_probe_mark` only on the original. Keep the run active even if the design reference is lost.

**Set the flag only once per run, at startup.** Reuse the reference checks from [diagnostic 0.1.7](../../Instruments/RBG_SSM/manual_design.py#L129). Exclude its automatic marking of candidates. During observation never transfer or restore a flag, replace the original reference or clear it when the design leaves the catalog.

## Observation log

While active, check at startup, on command, on the owner's `on_ship_designed` and after `on_single_player_save_game_load`. No polling is needed. Always run a manual check after each action because an event may be absent or may fire before the changes settle.

Each observation in `logs/game.log` includes the prefix `RBG_SSM_4K_REF probe`, the date, the source (`start`, `manual`, `designed`, `load`) and the following fields.

| Field | Meaning |
|---|---|
| `exists`, `owned` | The original reference resolves. The original belongs to the owner's current catalog. Record the two values independently. |
| `original_mark` | Flag on the original object when readable. Report `unknown` if the reference is lost. |
| `total`, `marked`, `other_marked` | Current platform design count, flagged count among them and flagged count excluding the original. If the original is unavailable, report `unknown` for the comparison. |
| `from`, `last` | For `designed`, capture availability and scope type of `FROM` and `last_created_design` before iterating. For each design check ownership, equality with the original and the flag. |

For each flagged design log its position in this scan and whether it matches the original. Guard all reads of references. Event targets from the hook and iteration order provide supporting observations only. They cannot establish succession on their own. Log rejected starts, inactive checks, owner changes and termination separately.

## In-game procedure

The player uses a separate copy of TEST-1 or TEST-2. The probe writes references and a flag into the game state. Preserve the original saves.

1. While paused run `.10` and locate the reported design in the designer. Expect `exists=1`, `owned=1`, `original_mark=1`, `marked=1`, `other_marked=0`. Verify that a second start leaves the selection intact.
2. Save a baseline as `REF-BASE`. Reload it and run `.11`. Compare the result with the initial observation. If the reference or flag is already lost, record a persistence failure. Recreate the baseline without reloading for subsequent cases.
3. Start each table row from the same baseline conditions. After the action run `.11`, save a separate result, reload it and run `.11` again. If the event and manual results differ, check again after one game day. Never run `.10` over a result.

| Case | Action and control |
|---|---|
| Cancel | Change a component and cancel the edit. Check that the baseline is intact. |
| Overwrite | Replace one component and save under the original name. Check for an object change and count flag holders. |
| Rename | Change only the name. If the game creates a copy, record the actual operation and leave renaming unverified. |
| Copy | Save a separate design under a new name while keeping the original. Change one component if required to allow saving. Check both designs for the flag. |
| Automatic upgrade | Prepare a separate baseline with automatic upgrades enabled and a component with an available next tier. Apply the flag after setup. Wait for the component to change automatically. Unlocking the technology alone is insufficient. |
| Delete and recreate | Delete the original, run a check and save the deleted state. Then create a design of the same hull and name and repeat the check. Confirm that the probe did not bind the new object itself. |

If the game blocks an action or the outcome cannot be identified, record the reason and mark the case unverified. End the run with `.12`, repeat the command and check that observation has stopped. Keep test saves separate from normal play.

## Interpreting results

For each branch compare the log with saves from before and after the action. In `gamestate` inspect the original's `saved_event_target`, the player's `ship_design_collection` and the `ship_design` records. Confirm actual changes to IDs and equipment. The game script need not print internal IDs. Record any change of ID in the original reference itself separately.

| Observation | Conclusion |
|---|---|
| ID unchanged, flag retained | The flag persisted in place. Transfer to a different object remains untested. |
| A confirmed replacement has a new ID and only the successor in the catalog carries the flag | Inheritance observed in this case. Report the old record's state separately. |
| A confirmed successor has no flag | The flag cannot track this replacement. |
| Both original and copy are flagged or an unrelated project received the flag | Automatic selection by flag alone is unsafe. |
| Original deleted and a new same-name record has no flag | The association ended. A matching name cannot restore it. |

Leave the conclusion open for multiple candidates, missing baseline evidence or an unconfirmed replacement. Assess manual edits, automatic upgrades, copying, deletion and reloading separately. A successful result in one branch does not establish behavior in the others.

## Acceptance

- Before launch check syntax, references, single-player scope, the single flag assignment site, read-only observation of the designs, isolation from `.1` and a maximum of four nested scripted effect calls. Check log field expansion.
- Model the original reference, an old object outside the catalog, a missing reference, replacement with and without a flag, duplicates, an owner change, repeated startup and cleanup. The model checks probe logic. The game determines inheritance.
- At implementation time update the REF version, description, instructions, changelog and list of affected vanilla functions in both languages. Keep the separate REF launcher entry. The player selects the playset.
- After the run review `game.log` and `error.log`, report REF errors and present a table by branch with IDs before and after, reference and flag states, match counts and reload results. A negative inheritance result is acceptable. The project storage decision remains separate.
