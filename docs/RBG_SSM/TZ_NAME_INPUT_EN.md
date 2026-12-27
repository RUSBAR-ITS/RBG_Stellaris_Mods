# RBG_SSM 0.0.1 — template name input

## Contents

- [Goal and scope](#goal-and-scope)
- [Direct input](#direct-input)
- [Renaming through the native dialog](#renaming-through-the-native-dialog)
- [Checks before launch](#checks-before-launch)
- [In-game test](#in-game-test)
- [Interpreting results](#interpreting-results)

**Approved specification** · [Русский](TZ_NAME_INPUT_RU.md) · [Section 7 of the main specification](TZ_EN.md#naming-and-renaming)

## Goal and scope

Determine how a player can enter, save and change a custom template name in Stellaris 4.6.2 (9281). The experiment needs one template without components. Keep its draft and saved name separate. The saved name starts empty.

Place the first experimental build in `RBG_SSM/mod/`. Use version `0.0.1`, `supported_version="v4.6.*"`, the `rbg_ssm_` prefix and RU and EN localization. Prepare a short guide, a changelog and a list of affected vanilla objects in both languages. Register the mod via the external `RBG_SSM.mod` only when requested by the user. The user manages the playset.

Run the experiment on a copy of a single-player campaign. A free player-only edict called “RBG SSM — Name Test” opens the test window. The edict becomes available again after one game day and creates no leaders on its own. Reopening the window displays the current state. No console commands or manual IDs are required.

The full editor, ten templates, purchase menu, construction and on-screen keyboard are outside this experiment. Leave existing game windows and the player's ships, leaders and starbases unchanged. Do not edit save files manually.

## Direct input

First investigate opening the native rename dialog for the selected template and retrieving the result. Reference controls are `rename_dialog` in `interface/rename_dialog.gui` and `rename_box` in `interface/ship_designer.gui`. No documented way to pass arbitrary input text to a script has been found so far.

If the native dialog cannot be invoked, test an `editBoxType` field in a custom event window using `custom_gui`. Test focus, typing and editing, confirmation and script access to the value separately. To demonstrate transfer, display the player's input in a separate, newly opened window. Text in the field and a successful button click establish only that the corresponding controls work.

If the value cannot be accessed, identify the step where the test stopped. A predefined string or a stored numeric marker does not demonstrate that the script read the text. The second experiment must be accessible independently of the first result.

## Renaming through the native dialog

Test native input on a dedicated leader to investigate name transfer. Whether leaders are suitable for storing all ten names remains open.

| Action | Expected result |
|---|---|
| Prepare test | On an explicit command, create one visible test leader for the draft and one hidden leader for the saved name. Repeating the action creates no duplicates. |
| Rename | Open the leader list via `open_leader_tab`. The player clicks the visible test leader's name and types into the native dialog. |
| Reopen test | Show “Draft” and “Saved” separately using `GetName`. Clearly indicate that no name has been saved before the first save. |
| Save | Transfer the visible leader's name to the hidden one using `set_name` with an event target. Read both names again. |
| Cancel | Restore the draft from the saved name or use the initial test name before the first save. Leave the saved value unchanged. |
| End test | Remove only the leaders and data created for this test. Verify a clean restart with no saved name. |

Use separate object references and leader flags for the two roles. Before changing or removing an object, check that the target exists and has the correct owner and role flag. If a reference is missing or the data do not match, report which role is unavailable. Never select a substitute by name or list position. Do not assign test leaders to posts. Check the impact of the visible leader on leader capacity, upkeep and notifications separately.

Reference mechanisms include `create_leader` with `hide_leader`, `save_global_event_target_as` for the single-player test and name transfer in `common/scripted_effects/nomads_effects.txt`. Script access to the hidden leader, name transfer between leaders and persistence of references across reloads need verification.

## Checks before launch

- Check the descriptor, encoding, file structure, prefixes, references between the edict, events and interface, and matching RU and EN localization keys.
- Compare effects and scopes with the installed game's script documentation. Check separate references and guards for leader operations, including cleanup.
- Verify that opening the window leaves the saved name intact, committing a name requires an explicit action and the test replaces no vanilla windows. Report file checks and in-game observations separately.

## In-game test

The user tests both methods on a copy of a campaign. Follow the same sequence for each available method. Change at least one digit in the examples to check that the actual input is transferred.

1. Enter a name and cancel before saving for the first time. The saved name should remain empty.
2. Enter “Северный рубеж Ёж 7”. Test spaces, letter case, the Cyrillic letter “Ё”, deletion and retyping. Save, close the window and read the name again.
3. Change the draft to “Deneb 02”. In the leader test, confirm the rename in the native dialog and reopen the test. The “Saved” line should still show the previous Russian name until the player clicks Save.
4. Click Cancel in the test window. Verify that the Russian name is restored. Rename again and save the shorter name. Check for trailing characters from the longer name.
5. Save and reload the campaign, then reopen the test. Check the saved name. For the second test, also rename the visible leader and verify that the saved name stays unchanged.
6. End the test. Verify that the test leaders are gone, compare leader capacity and upkeep with their initial values and check the original object names. Reopen the test and verify that the old name is absent. Record any related errors in `error.log`.

## Interpreting results

| Observation | Conclusion |
|---|---|
| Text is visible only in the field | Typing works. Script access remains unresolved. |
| The entered text appears in a separate window | Text transfer is confirmed for the tested method. |
| The saved name follows changes to the draft | The result depends on the source. Independent storage remains unproven. |
| Renaming, cancellation, independence from the draft and reloading all pass | The method qualifies for further testing in the editor. |

Report direct input and name transfer separately. Prefer direct input if both methods work. Display in the purchase menu and isolation between empires will be tested later.
