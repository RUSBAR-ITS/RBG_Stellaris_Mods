# SSM 4K 0.2.2 — order tooltip and log

## Contents

- [Order at Khamkad](#order-at-khamkad)
- [Draft validation](#draft-validation)
- [Delivery counters](#delivery-counters)
- [Composition in the build menu](#composition-in-the-build-menu)
- [In-game checks](#in-game-checks)

[Русский](RESEARCH_ORDER_LOG_RU.md) · [Trial build](TZ_RESERVE_UI_EN.md) · [Tooltip research](RESEARCH_TOOLTIP_EN.md)

## Order at Khamkad

The investigation on 27 December 2026 covered Stellaris 4.6.2 logs and three snapshots of one campaign running the 4K 0.2.2 trial with RB_ST. This note records observations and proposals. The build is unchanged.

| Check | Result |
|---|---|
| Template 01 in `TEST-1.sav`, 2210.06.17 | The template has 37 equipment groups. Khamkad's quote covers 33 groups, 150 modules and 18 buildings. The seven designs require 41 platforms and 7 ion cannons, using 97 of 230 slots. |
| Delivery in `game.log`, 10:05:44, 2210.06.30 | All seven rows are present. The numbers after `expected=` and `actual=` are blank. The reserve refund entry shows a balance of 1,000,000. |
| Autosave on 2210.07.01 and `TEST-2.sav` on 2210.07.02 | Equipment counts by type on starbase 315 match the quote. Fleet 2541 contains 10, 7, 7, 6, 7, 6 and 5 units by design ID in template order. The fifth design is the ion cannon. The starbase ship itself was excluded. |

Separately, 156 messages from `starbase_level_type.cpp` cover module indices 6–149 and building indices 6–17. All ordered items are present at the starbase. This investigation leaves the expanded slots unchanged.

## Draft validation

At 09:59:26 `error.log` points to `rbg_ssm_previous` in `common/button_effects/rbg_ssm_editor.txt`, line 16. The call goes through `rbg_ssm_4k_df_draft` to line 5274 in `common/scripted_effects/rbg_ssm_4k_defense.txt`. The capacity comparison reads an unset `rbg_ssm_4k_df_d_used` on its right-hand side.

The [calculation](../../Instruments/RBG_SSM/defense.py#L255) reads occupancy from the fleet before comparing it. Draft variables on the starbase are cleared before calculation and after copying the results to the owner. Both test saves have one template. Previous only allows navigation from slots above 01. The game may evaluate the button conditions while drawing the UI or on hover before running the assignments. The log cannot distinguish these cases. The saved `s1` quote holds a valid zero occupancy.

**Proposal.** Check that occupancy and capacity exist before reading them and that the calculated difference exists before comparing it. The installed `logs/script_documentation/triggers.log` documents `is_variable_set` for this purpose, as does the [community trigger reference](https://github.com/OldEnt/stellaris-triggers-modifiers-effects-list/blob/master/4.3.1_game_triggers.log). Pass the check only with all three readings present, a difference strictly between −0.5 and +0.5 and occupancy at or below capacity. Incomplete readings must block purchases. Zero occupancy is valid.

An offline comparison returned identical results for 19,390 complete inputs. It covered five capacities (0, 1, 8, 230, 552), occupancy from 0 through 553 and seven differences (0, ±0.49999, ±0.5, ±0.50001). The model rejected all seven combinations with one or more missing readings. Engine evaluation still needs testing.

## Delivery counters

The [defense delivery effect](../../Instruments/RBG_SSM/defense.py#L644) stores two numbers on the starbase and logs them through `[This.rbg_ssm_4k_job_expected]` and `[This.rbg_ssm_4k_job_actual]`. At 10:05:44 `game_text.cpp` reports `Unknown property` for both names. In `localizations.log` the starbase and ship share a text context. The summary already copies readings from the starbase to the ship. The post-build check compares the fleet count directly with the owner's target independently of these two substitutions.

**Proposal.** Copy only the diagnostic readings to temporary variables on the owner, log inside `owner` and immediately clear those variables. In that context the [reserve log](../../Instruments/RBG_SSM/reserve.py#L19) printed both a number and the empire name successfully. Keep the actual count check and the stop on mismatch. Cover all 73 possible rows.

Two messages containing `$SLOT$` in the log text rendered as `order1$` and `slot1$`. Pass the slot as a separate number before formatting the line. The [generator checks](../../Instruments/RBG_SSM/check.py#L543) currently expect the literal parameter in the reserve refund log. A format change should check the slot binding and temporary variable cleanup.

## Composition in the build menu

All ten hulls attach the summary through `possible_construction`. For a mixed order the [trigger generator](../../Instruments/RBG_SSM/economy.py#L248) specifies the same summary for either outcome. In Stellaris 4.6.2 a successful check branches from `0xE4AECC` to `0xE4AF83`, skipping the condition text. Addresses are relative to the game image base. A failed check here allows the engine to build that text. Other reasons for unavailability may be handled separately.

The vanilla and Proper 4K UI versions of `starbase_view_buildable_ship_list_entry` have no separate SSM composition field. Access to the selected starbase from the economic category name in the price breakdown is unconfirmed. Changing the shared hull name would affect other UI surfaces. Keep the native row and use the editor to review the composition of an available order. A separate hover area would require its own binding to the starbase and template slot.

## In-game checks

After approval and implementation, test the following on a copy of the campaign.

1. Open 01 on an empty starbase, hover over the disabled Previous arrow, create 02, return to 01 and cancel changes. Repeat at a base with defenses. Check occupancy, capacity and the absence of `df_d_used` errors in the fresh log.
2. Compare the same template tooltip at one starbase with sufficient resources and then with a shortage. Keep the composition unchanged. Check availability and the editor summary.
3. Test mixed delivery and another order with defenses partially built. Compare each expected and actual pair against the final count for its design. Check slots 01 and 02, the reserve refund and the absence of blank fields, stray dollar signs and `Unknown property` errors.
