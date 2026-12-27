# RBG_SSM_4K — manual design save test

## Contents

- [Test procedure](#test-procedure)
- [Reading the log](#reading-the-log)
- [Data access](#data-access)
- [Preflight checks](#preflight-checks)
- [First test result](#first-test-result)
- [Components when the player clicks Save](#components-when-the-player-clicks-save)
- [Data available to the save handler](#data-available-to-the-save-handler)

[Русский](RESEARCH_MANUAL_DESIGN_RU.md) · [Approved specification](TZ_MANUAL_DESIGN_EN.md) · [Build and restore](../../Instruments/RBG_SSM/README_EN.md#manual-design-save-test)

## Test procedure

Diagnostic copies 0.1.6 and 0.1.7 for Stellaris 4.6.2 add flags and references to the game state. Use a copy of a single-player save and a separate name for the result. The regular 0.1.5 distribution stays in its original directory.

1. Fully restart the game with the diagnostic copy connected and load the test save. Stay paused. Loading captures the initial defense inventory. For a checkpoint before the first edit, run `event rbg_ssm_4k_md.3` in the console. No window will appear.
2. Manually save a new platform with a unique Russian name such as “Проба Альфа”. Put two weapon types in four identical slots in a 3 + 1 ratio. Close the designer and repeat the command while paused. Reopen the design, edit it, cancel and repeat the command. Advance one game day and repeat the command. The first result can be checked here.
3. For the full test, save “Проба Бета” with the same weapon types in a 1 + 3 ratio. Then edit the first platform under its original name, save a copy under a new name and delete the copy. Separately save an ion cannon and an unrelated control ship. Close the designer and repeat the command after each action. No construction is needed.
4. Save under a separate name and reload within the same session. Run the command again. Before restarting, check `logs/game.log` and `logs/error.log` for `rbg_ssm_4k_md`, the script filenames and localization messages. The save is an independent source for comparison.

## Reading the log

One scan runs between `begin` and `end`. The header includes the game date and owner name for comparison with name lookups. The sources are `load` for loading, `on_ship_designed` for an engine callback and `console` for a manual scan. If the callback is absent at save time, a difference between manual scans only confirms a catalog change.

| Entry | Meaning |
|---|---|
| `baseline`, `reload` | Initial snapshot or reload. Loading creates no new test samples |
| `from`, `last_created_design`, `direct` | Presence, type, ownership and matching of a direct reference against the inventory |
| `inventory`, `delta`, `expired` | Assigned slot, current count and catalog changes, rejection of a stale reference |
| `sample=event_delta`, `sample=console_delta` | One new reference during an event or manual scan. The source in `read` is 1 or 2 respectively |
| `slot`, `seq`, `hull`, `current` | Reusable storage slot, observation number, stored type (1 for platform, 2 for cannon) and freshly read type. Identity is checked against the reference with `is_same_value` |
| `prior_flag`, `flag`, `name` | Flag before capture and on reading, followed by name probes. Empty text, the empire name, an unresolved expression or a localization error cannot confirm the design name |
| `skip` | No new reference, multiple additions or removals, conflicting direct reference, invalid design or full inventory of 146 slots |

A save with an unchanged reference creates no new sample. Compare `direct` and `read` before and after the edit. A simultaneous removal and addition cannot establish version lineage. The flag only tests whether the marker persists.

## Data access

| Data | Designer and saved design |
|---|---|
| Name | In both versions of `interface/ship_designer.gui`, `rename_box` does not pass a string to script. The test compares `This.GetName` with `GetName`, `GetNamePersistent`, `GetDesignName`, `GetDesignNamePersistent` through the saved reference. There is no stored string. These lookups are unconfirmed for `design` and may produce log errors |
| Hull | `every_owned_design` and `is_ship_size` distinguish `military_station_small` and `ion_cannon`. The reference uses `save_global_event_target_as`, with numbers stored on the owner |
| Sections and positions | `save_button` exposes no section data to script. No transition from a design to its installed sections was found in `scopes.log` |
| Slots and repetitions | `component_slot_button` passes no occupied slot to script. In `triggers.log`, `has_component` supports only `ship` and `ship_growth_stage`. The transition to a growth stage starts from a ship. Even a successful presence test could not distinguish 3 + 1 from 1 + 3 |
| Required equipment | The available designer and design commands expose no enumeration of `required_component`. Without it, the reactor, sensors and combat computer of this specific design cannot be reconstructed |

A complete loadout requires access from `design` to section positions, every slot and component pair within each section and the list of required components. Diagnostics stop at the available fields. They create no ships and read no save files.

## Preflight checks

The shared parser read the added files. Checks covered event bindings, identifier uniqueness, command scopes against the game documentation and allowed operations. The model exercised creation, reordering, rescanning, replacement, deletion, ambiguity, conflicting references, owner change and overflow. A separate check with 12 platforms and one cannon from `TEST.sav` simulated reference loss on reload. The file contains two sections, 89 occupied slots and three required components for “Адмирал Ушаков”.

## First test result

In Stellaris 4.6.2 with diagnostics 0.1.6, the player manually created “Проба Альфа”. The player supplied the name. It did not appear in the log.

| Date | Observation |
|---|---|
| 2210.06.17 | Loading and the control command before saving showed 13 defense designs |
| 2210.06.17 | Saving fired `on_ship_designed`. The `FROM` scope was absent. `last_created_design` matched the owner's single new reference. The catalog grew to 14 designs with no removals. The hull was identified as `military_station_small` and the marker was read immediately after being set |
| 2210.06.19 | Manual scanning showed 14 designs with no changes. The reference and flag persisted. A separate command using `event_target:rbg_ssm_4k_md_ref_14` confirmed a match with the owner's marked platform and returned `seq=14 hull=1 source=1`. The number 14 identifies the observation within this test |

The initial name probe through the reference was corrupted by the expansion of `$I$` inside quotes. The `error.log` entry contained `ref14$` instead of `ref_14`. The repeat command used the literal reference with no parameters. At 06:07:39 the owner and numeric fields resolved, while `GetName`, `GetNamePersistent`, `GetDesignName` and `GetDesignNamePersistent` produced four empty strings in `game.log` and four `Unknown property` errors in `error.log`. The direct design scope also rejected `This.GetName`.

The event exposes the specific design before construction. The tested lookups did not yield its exact name. Sections, repeated components and required equipment remain inaccessible through the examined commands. This test did not establish behavior for overwriting, copying, deletion, another layout, the cannon, the control ship or reloading. Work stopped at diagnostics.

In 0.1.7 the generator binds indices before the engine loads the scripts. The new check reproduces the 0.1.6 failure and verifies expressions for all 146 slots, including the transition from 13 to 14 designs. Only the model was used to check 0.1.7. The 0.1.5 connection was restored after the test.

## Components when the player clicks Save

**The engine already counts repeated components during a manual save.** It can do this from the working design in the designer. The script event runs later. No transfer of the completed breakdown to that event was found.

This static analysis covers the same [Stellaris 4.6.2 build](RESEARCH_DEFENSE_COST_EN.md#how-the-menu-obtains-the-price). Addresses are relative to the image base. No telemetry records or network traffic were read. In-game observations are limited to the first test above.

| Step | Engine behavior |
|---|---|
| 1. Button click | In the handler at 0x11DA8E0 the call at 0x11DA950 passes the working design and stage index to 0x11D9DA0. It selects the specified stage or the first one if the index is invalid. This happens before save command validation. |
| 2. Required equipment | The engine fills in `ship_type`, `design_id` and the `required_components` array for the internal `custom_ship_design_created` record. The loop at 0x11D9FF3 reads the required components one by one. Whether `design_id` matches the persistent design ID is unconfirmed. |
| 3. Components in sections | The engine processes up to three existing sections as `section_1`, `section_2`, `section_3`. Within each section the loop at 0x11DA132 iterates over 32-byte slot records. The first occurrence initializes the count to 1 at 0x11DA21B and subsequent occurrences increment it at 0x11DA2EE. The result contains `component` and `number` pairs for each section separately. |
| 4. Destination of the breakdown | The call at 0x11DA5AA leads through 0x3CC990 to telemetry processing at 0x1CD3570 and 0x1CD36C0. The breakdown distinguishes 3 + 1 from 1 + 3 but the counts cannot recover individual positions. No resource cost or construction time was found in this record. Its creation alone does not confirm that the game accepted the design. |
| 5. Save | For a regular empire 0x11DAC16 calls 0x1ECF0A0 for the `create_or_update_ship_design` command. Copying via 0xF38320 and 0xF39DD0 retains stages, required components and individual slot records. Command validation at 0x1ECF870 precedes execution at 0x1ECF220. |

**Independent check.** Components were grouped by key within each section for 12 platforms and one cannon from `TEST.sav`. The counts summed to the number of occupied slots for each of the 13 designs. “Адмирал Ушаков” has 45 and 44 occupied slots in `west` and `east`. Each section contains 10 `REACTOR_BOOSTER_3` and 10 `AUTO_REPAIR`, giving 20 of each overall. “Николай Басов” has 57 occupied slots in its only section. Both designs have three required components in addition to those slots. This verifies grouping against the save file. It does not demonstrate mod access to the breakdown.

## Data available to the save handler

For a new record the path 0x1ECF402 → 0xF3D1D0 → 0xF3CE70 → 0x304A10 leads to a design copy at 0x304B28. When the last reference can be updated, 0x304BA8 writes the ID to the game state field at offset 0x768. The `last_created_design` scope reads that same field via 0x671C0F → 0x6785D0. The next design created can replace this shared reference. The event handler should therefore check it immediately against the owner's new entry. An overwrite under the original name has yet to be tested in game.

After registration 0x1ECF602 sets the country context. The `on_ship_designed` call at 0x1ECF733 is outside the component loops. This agrees with `common/on_actions/00_on_actions.txt:2682` and the absence of `FROM` in the “Проба Альфа” test. The path examined contains no per-component script call or slot array passed to the script.

| Path examined | Result |
|---|---|
| Button in the designer | Both the vanilla UI and Proper 4K UI use `buttonType` for `save_button` and `component_slot_button`. A separate [SSM button](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#input-in-the-ssm-editor) of type `effectButtonType` runs `execute_button_effect`. At 0x102AFD0 the initial context is the player country. Neither object selection via 0x95A790 nor window checks via 0x1029810 produce the working design scope 0x2000. No transfer of slot contents or the cost field was found here. This agrees with the example in `common/button_effects/example.txt`. |
| Conditions on the component | In `common/component_templates/000_documentation.txt` the `potential` condition governs availability in the component list. The condition in `triggered_ship_design_modifier` controls modifier application, as shown in `00_biogenesis_utilities.txt` around line 679. It does not signal a successful save. The `log` trigger writes to a log file. No effect call to store the count in a design variable was found within this condition. The [numeric design modifier test](RESEARCH_DEFENSE_COST_EN.md#in-game-result) also gave no reading. |
| `design` → `ship_growth_stage` | The check at 0x674638 requires a `ship` with mask 0x8. A design reference has mask 0x2000. This transition cannot reach a stage from that reference. |
| `has_component` | The mask 0x8000000008 at 0x1B663C0 allows a ship and its stage. The handler at 0x1B66080 calls 0xE90B90. The search stops at the first match and returns no count. This agrees with `scopes.log` and `triggers.log`. |
| Cost and time | The designer calls 0xC1EF00 at 0x11D8A77 for `ship_cost`. The tooltip uses 0xC1E850 and 0xC1EF00. The [starbase menu](RESEARCH_DEFENSE_COST_EN.md#how-the-menu-obtains-the-price) uses the same functions with the construction context. There is a separate `build_time` stat. No direct calls to those cost functions were found in the breakdown, save, validation or command execution routines. No resource totals or duration were found in the event arguments. |

Recording the loadout in SSM requires script access to the required components and slot records of the saved design. For counts alone the per-section breakdown and the list of required components would suffice if they could be linked to the successfully saved version. Final cost with bonuses also depends on the selected starbase at order time. Repeating the save with the current diagnostics can test the reference but cannot expose additional component data.
