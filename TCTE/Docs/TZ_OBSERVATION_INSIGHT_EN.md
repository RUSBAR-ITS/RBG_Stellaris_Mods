# TCTE — Observation Insights policy specification

## Contents

- [Policy and edict](#policy-and-edict)
- [Acceleration levels](#acceleration-levels)
- [Monthly progress](#monthly-progress)
- [Saved games and release](#saved-games-and-release)
- [Verification](#verification)

## Policy and edict

Approved by the user on 2026-12-15. Implemented in TCTE 0.0.14 based on TCTE 0.0.13, Tass Cheat Tool `20261124` and Stellaris `v4.6.*`. [Русский](TZ_OBSERVATION_INSIGHT_RU.md)

Add **06. Observation Insights** (`tcte_observation_insight`) after Domestication in **Technique** (`tass_cheat_technique`). Human players can select a level in advance, even when the edict is disabled or the situation is absent. The policy is unavailable to AI empires.

The existing TASS edict `tass_edict_cheat_situation_observation_insight` switches acceleration on and off. Keep its availability conditions. Disabling the edict preserves the selected level. Explain where to change the level and give the default bonus in the edict description. Show the total monthly bonus with the edict active in each policy option. Use `$situation_observation_insight$` for the situation name.

## Acceleration levels

Provide exactly five options from `tcte_observation_insight_1` to `tcte_observation_insight_5`. Level I is the default. The table lists monthly progress points excluding natural observation progress.

| Level | TASS edict | TCTE addition | Total with edict active |
| --- | ---: | ---: | ---: |
| I | +5 | 0 | +5 |
| II | +5 | +5 | +10 |
| III | +5 | +15 | +20 |
| IV | +5 | +45 | +50 |
| V | +5 | +95 | +100 |

With the edict disabled the bonus is zero at every level. Selecting a level or enabling the edict grants no immediate progress.

## Monthly progress

The TASS event `tass_cheat_hide.3` continues to grant 5 points. Register a separate hidden country event `tcte_observation_insight.1` with `on_monthly_pulse_country`. For human players with the edict active at levels II–V, apply the selected addition once per month to each active `situation_observation_insight` they own. Levels do not stack. TCTE adds nothing at level I or when the policy is absent.

Preserve natural progress and vanilla completion of the single stage at 100 points through `fircon.11`. The game handles the pending insight and all conditions for gaining a technology. TCTE scripts must not create situations, grant technologies directly or carry over excess progress. Leave ascension situations with their +25 bonus, all other situations and all other edicts unchanged.

## Saved games and release

In an existing save without the new policy, the active edict still grants +5. Do not initialize the policy automatically on load. Document how to select level I manually in the README for saves where the policy is missing from the menu.

Use separate files for the policy, event and monthly event registration. Preserve Stellaris and TASS scripts. Provide Russian and English localization. Update the TCTE version and both languages of the README, changelog and lists of affected TASS and Stellaris features. Include only the runtime mod files and descriptor in the release archive.

## Verification

Item 1 is complete. The [report](../../TMP/TCTE/observation_insight_validation_0.0.14.json) covers script parsing and 96 modeled scenarios. Items 2 and 3 require in-game verification by the user.

1. Statically verify the five options, category, default, monthly registration and additions against the original TASS +5. Check human and AI conditions, both edict states, missing policy, matching and unrelated situations. Check file structure, names and tooltips in both languages including `_name` keys, versions and archive contents.
2. In a new game, check item 06 and default level I. With observation in progress, compare a month with the edict disabled and enabled at each level. Account for natural progress separately. At level V and near 100, check that vanilla completion runs once and the insight becomes pending.
3. In game, test V → II, disable and re-enable the edict, then save and reload to verify the selection persists. In an older game without the policy, check the original +5 and manual initialization. Check that other situations receive no extra progress and inspect the fresh `error.log`.
