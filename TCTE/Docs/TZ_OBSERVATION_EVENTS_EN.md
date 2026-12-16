# TCTE — Observation event delay and chance

## Contents

- [Two policies](#two-policies)
- [Levels](#levels)
- [Monthly processing](#monthly-processing)
- [Saves and checks](#saves-and-checks)

## Two policies

Approved on 2026-12-16. Implemented in TCTE 0.0.16 based on 0.0.15 for Stellaris `v4.6.*`. [Русский](TZ_OBSERVATION_EVENTS_RU.md)

Add two independent policies for human players under **Technique** (`tass_cheat_technique`) after [06. Observation Insights](TZ_OBSERVATION_INSIGHT_EN.md).

- **07. Observation Event Delay** (`tcte_observation_event_delay`) caps the remaining cooldown for each observed civilization.
- **08. Observation Event Chance** (`tcte_observation_event_chance`) gives the empire one extra chance per month to trigger an event when a target qualifies.

Players can select levels in advance. Both policies apply while the player has `pending_insight_tech`, regardless of the level of policy 06 or the state of the TASS edict. Keep policy 06 and the edict unchanged.

## Levels

Choose each column independently. Both default to I.

| Level | 07. Remaining cooldown cap | 08. Monthly chance of an extra attempt |
| --- | ---: | ---: |
| I | Unchanged | 0% |
| II | 900 days | 10% |
| III | 360 days | 25% |
| IV | 180 days | 50% |
| V | 30 days | 100% |

The cap applies only to the mandatory cooldown. Event selection remains random once it expires. Level V of policy 08 guarantees an extra attempt when an eligible target exists. An event may yield no technology.

## Monthly processing

Register a separate TCTE event on `on_monthly_pulse_country`. Check only civilizations observed by this player's stations. Preserve the restrictions of `preftl.50`, including safeguards for active chains and situations. Skip ineligible targets.

1. **07**. In `pre_ftl_tech_progress_situation`, use `timed_flag_days_left` to check the remaining duration of `had_recent_observation_event`. Shorten it only if it exceeds the chosen cap. Never create a missing timer, extend a shorter cooldown or restart the countdown every month. Lowering the policy level or receiving a reward does not restore time already removed.
2. **08**. After checking cooldowns, pick one eligible civilization at random among those with no block. Use the selected probability to invoke the standard `preftl.50` event on its situation. Preserve the game's normal monthly rolls. The limit of one extra attempt applies across the empire. Leave technology awards and pending flag removal to the game.

Keep Stellaris and TASS files, global settings and the standard event pool unchanged. Acceleration can also trigger adverse observation events.

## Saves and checks

Treat each missing policy as level I independently. Document manual initialization for older saves without a load handler. At release, update both localizations, README files, changelogs, lists of affected functions and the TCTE version.

- Verify all 25 pairs of levels, each missing policy, AI empires, no pending insight, foreign stations, busy targets, absent timers and values on both sides of the cap in synthetic tests. Check the single extra attempt with multiple targets.
- In game, check new and existing campaigns, independent switching, persistence, normal countdown and reward delivery. With 07 IV and 08 I, remaining durations of 450, 510 and 690 days should drop to 180 when eligible targets are processed. With 07 I and 08 V, wait for the normal cooldown to expire. Verify that acceleration stops after the research option is awarded and inspect the latest `error.log`.

[Synthetic checks](../../TMP/TCTE/observation_events_validation_0.0.16.json) are complete. The README includes [existing save initialization](README_EN.md#observation-events). In-game testing is pending.
