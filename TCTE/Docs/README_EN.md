# Tass Cheat Tool Extender

## Contents

- [Purpose and requirements](#purpose-and-requirements)
- [Policy levels](#policy-levels)
- [Dyson Swarm and Arc Furnace capacity](#dyson-swarm-and-arc-furnace-capacity)
- [Construction Ship Speed](#construction-ship-speed)
- [Observation Insights](#observation-insights)
- [Observation events](#observation-events)
- [Resource grants](#resource-grants)
- [Advanced species modification](#advanced-species-modification)
- [Extra envoys](#extra-envoys)
- [Leader pool and capacity](#leader-pool-and-capacity)
- [Localization contents](#localization-contents)
- [Installation](#installation)
- [Validation](#validation)
- [In-game testing](#in-game-testing)
- [Source mod details](#source-mod-details)
- [Working materials](#working-materials)

## Purpose and requirements

**Tass Cheat Tool Extender**, ID **TCTE**, version **0.0.17**. The mod localizes Tass Cheat Tool into Russian, extends 94 Tass policies to ten levels, provides controls for construction ship speed, observation insights, event delays and event chances, adds independent leader pool and capacity controls, resource grants and cumulative envoy bonuses, and provides a species modification toggle with additional permission to remove beneficial traits.

The required dependency is **Tass Cheat Tool**, Workshop ID `682851228`, verified version `20261124`. The target Stellaris version is `v4.6.*`; the installed baseline was Corona Borealis `v4.6.0 (3d1a)`. Load TCTE after the base mod. Russian Localization Fix RE supplied preferred terminology and is not a mandatory dependency.

In 0.0.10, Force of Will eligibility reflects the updated ideology requirements in Stellaris 4.6.2. [Specification](TZ_FORCE_OF_WILL_EN.md)

## Policy levels

There are 98 policies with 1,235 options in 13 categories. The 94 Tass policies account for 1,214 options. Each has an Unmodified option and ten regular levels. Eighteen resource policies also have ten monthly levels. All 585 original Tass options are preserved. Construction Ship Speed provides six more options and the three observation policies provide five each.

Each additional level doubles the original Tass modifiers from the previous level on the same track. For example, energy production levels 6–10 provide +20000%, +40000%, +80000%, +160000% and +320000%. The new capacity bonuses under Construction item 07 follow their own scale.Monthly energy at level ten adds +2560000. Other effects and game limits influence the final values.

Regular and monthly tracks remain options of one policy: only one option is selected at a time. Their restrictions are preserved separately as in Tass. New negative modifiers are also doubled under the approved specification; extreme values need in-game verification.

TCTE overrides 94 base-mod files under `common/policies/`. Inventory: [Tass Cheat Tool changes](BASE_MOD_CHANGES_EN.md). Rules and acceptance criteria: [level specification](TZ_LEVELS_EN.md).

## Dyson Swarm and Arc Furnace capacity

Open **Construction → 07. Megastructure**. The same level still sets construction speed and simultaneous construction capacity using their previous values. The bonus in the table applies separately to each of the two limits.

| Level | I | II | III | IV | V | VI | VII | VIII | IX | X |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Added to each limit | +5 | +10 | +25 | +50 | +100 | +200 | +400 | +600 | +800 | +1000 |

With both structure technologies and Mega-Engineering, level X allows an empire to sustain up to 1,005 swarms and 1,005 furnaces. Arc Welders can sustain up to 1,006 furnaces. Changing the level replaces the previous bonuses. Unmodified removes the policy bonuses. Technology and placement requirements still apply. [Specification](TZ_MEGASTRUCTURE_LIMITS_EN.md)

## Construction Ship Speed

Open **Construction → 10. Construction Ship Speed**. The setting affects existing and newly built player construction ships, including both nomadic variants. Select Unmodified to remove only this bonus.

| Level | Sublight speed | Hyperlane preparation | Hyper Relay preparation |
| --- | ---: | ---: | ---: |
| Unmodified | 0% | 15 days | 10 days |
| I | +100% | 14 days | 9 days |
| II | +200% | 13 days | 8 days |
| III | +500% | 12 days | 5 days |
| IV | +1,000% | 10 days | 3 days |
| V | +5,000% | 5 days | 1 day |

Times are estimates for one crossing without other boosts. Drives, general Fleet policies and rounding can affect the results. Construction speed, travel speed inside hyperlanes, jump drive range and jump drive cooldown remain unchanged. [Specification and exact modifiers](TZ_CONSTRUCTOR_SPEED_EN.md)

## Observation Insights

Open **Technique → 06. Observation Insights**. You can choose a level in advance. Once the situation is active, enable the Tass **Speed Up Observation Insights** edict to receive the bonus. Disabling the edict preserves the selected level.

| Level | I | II | III | IV | V |
| --- | ---: | ---: | ---: | ---: | ---: |
| Monthly bonus | +5 | +10 | +20 | +50 | +100 |

The edict already grants +5. The policy adds 0, 5, 15, 45 or 95 points respectively once a month. Natural progress is separate. At 100 points the game completes the situation. Gaining the technology still depends on observation events. [Specification](TZ_OBSERVATION_INSIGHT_EN.md)

**Existing save.** Restart Stellaris completely after updating. If item 06 is missing after loading the save, close the policy window and run this console command to select level I.

```text
effect set_policy = { policy = tcte_observation_insight option = tcte_observation_insight_1 cooldown = no }
```

Reopen policies and choose the desired level. This command permits an immediate level change. Without the policy, the active edict continues to grant +5 per month.

## Observation events

In **Technique**, items 07 and 08 work independently of each other and of item 06. Choose levels in advance. Both settings apply only to human players while the game is waiting for an event to deliver a reward after the bar fills (`pending_insight_tech`). The Tass edict can be off during this stage.

| Level | 07. Observation Event Delay | 08. Observation Event Chance |
| --- | ---: | ---: |
| I | Unchanged | 0% extra chance |
| II | Up to 900 days | 10% |
| III | Up to 360 days | 25% |
| IV | Up to 180 days | 50% |
| V | Up to 30 days | 100% |

**07** caps the remaining cooldown separately for each eligible civilization observed by the player. Level IV cuts 450 days to 180 and leaves 60 days unchanged. Changing levels does not restore removed days. Once the cooldown expires, random events become possible again.

**08** gives the empire at most one extra attempt per month. The game picks one civilization at random from those without a cooldown, active chain or other standard block. The percentages apply to the extra attempt. Normal rolls continue. Even at level V, an event may have adverse outcomes or yield no research option.

**Existing save.** Restart Stellaris completely. If an item is missing, close the policy window and run only the command for the missing item in the console. The first line selects level I for 07 and the second selects level I for 08.

```text
effect set_policy = { policy = tcte_observation_event_delay option = tcte_observation_event_delay_1 cooldown = no }
effect set_policy = { policy = tcte_observation_event_chance option = tcte_observation_event_chance_1 cooldown = no }
```

Reopen policies and select levels. Each missing entry defaults to the level I behavior. There is no automatic initialization on load. [Specification and checks](TZ_OBSERVATION_EVENTS_EN.md)

## Resource grants

Path: planetary decision → main cheat menu → Add resources. Select one of six categories, then a resource and an amount. All 27 resources from the original menu are included. Each grant reopens the same resource's amount menu; Back returns one level.

| Resources | Six one-time grant amounts |
| --- | --- |
| Standard scale | 1000, 5000, 10000, 50000, 100000, 1000000 |
| Influence | 50, 100, 200, 300, 500, 1000 |
| Minor Artifacts | 100, 250, 500, 1000, 1500, 2000 |
| Astral Threads | 25, 50, 100, 200, 300, 500 |

Tass conditions for DLC, empire type, and special paths are preserved. Amounts specify one grant call; storage capacity is not increased. Full categories and acceptance criteria: [resource menu specification](TZ_RESOURCES_EN.md). Willpower appears under Special path resources and requires the Force of Will ascension perk.

## Advanced species modification

The main-menu cheat adds +100 trait points and +30 trait picks to each of `BIOLOGICAL`, `ROBOT`, and `MACHINE`. While `modifier_tass_extra_species_modding` is active, the entry becomes Remove Advanced Species Modification. Both actions return to the main menu. Removal withdraws the cheat bonuses while retaining species traits, technologies, and traditions.

For the player country, `can_remove_beneficial_genetic_traits` additionally succeeds when both Targeted Gene Expressions (`tech_gene_expressions`) and the modifier are present. Disabling the cheat withdraws this additional permission. Original tradition conditions and other restrictions of individual traits remain applicable. The technology is not granted automatically; the +100/+30 bonuses are available without it. [Specification and acceptance criteria](TZ_SPECIES_EN.md).

## Extra envoys

Path: planetary decision → main cheat menu → Extra Envoys. Grants are +5, +10, +25, +50, +100, and +500. They stack: +5 → +10 → +25 adds +40, and two +500 grants add +1000. After each grant the envoy menu reopens; Back returns to the main menu.

Grants use levels of a new repeatable technology, adding +5 capacity per level. It has zero normal research draw weight, is not a starting technology, and is granted without notifications. No separate country modifier is added. An existing +20 bonus in a save remains and does not block the new grants.

The game creates assignable envoys after capacity changes. Updates while paused, after a tick, and after loading a save require in-game testing. [Specification and acceptance criteria](TZ_ENVOYS_EN.md).

## Leader pool and capacity

On the capital planet, open the main cheat menu and select leader cheats. The first two options open [separate menus](TZ_LEADER_BONUSES_EN.md).

- **Leader Pool** changes the number of candidates per class. Each change, including a reset, refreshes the list once. Hire any candidates you want to keep before adjusting the pool.
- **Leader Capacity** changes how many leaders of each class you can employ without penalties. Candidates stay the same. Reducing capacity keeps hired leaders in service. The usual penalties apply above capacity.

Choose a positive or negative step of 5, 10, 25, 50, 100 or 500. The menu shows the updated TCTE bonus after each click. For example, +25, +10 and −5 yield +30. Steps below zero are disabled. Reset clears only the selected bonus. Back returns to leader cheats.

If the original Tass bonus is active, the menu shows it on a separate line. It still grants +20 pool size and +50 capacity. It survives a reset of both TCTE bonuses.

## Localization contents

| File under `localisation/replace/` | Entries |
| --- | ---: |
| `tcte_tass_l_russian.yml` | 53 |
| `tcte_tass_event_l_russian.yml` | 156 |
| `tcte_tass_names_l_russian.yml` | 19 |
| `tcte_tass_policy_l_russian.yml` | 1386 |
| `tcte_tass_replace_l_russian.yml` | 55 |
| `tcte_fixes_l_russian.yml` | 1 |
| `tcte_policy_levels_l_russian.yml` | 1258 |
| `tcte_resource_menu_l_russian.yml` | 232 |
| `tcte_species_modding_l_russian.yml` | 3 |
| `tcte_envoy_menu_l_russian.yml` | 18 |
| `tcte_constructor_speed_l_russian.yml` | 28 |
| `tcte_observation_insight_l_russian.yml` | 17 |
| `tcte_observation_events_l_russian.yml` | 34 |
| `tcte_leader_bonuses_l_russian.yml` | 27 |
| **Russian total** | **3287** |

TCTE 0.0.17 includes 3287 keys in fourteen Russian files and 1624 in nine English files. Each language adds 27 leader menu keys. The strings read the country variables `[Root.tcte_leader_pool_amount]` and `[Root.tcte_leader_capacity_amount]`. The original bonus values come from `modifier_tass_leader_cap`. The file `localisation/replace/tcte_megastructure_limits_l_english.yml` supplies the descriptions for Construction item 07 and levels 1–5. All 1,669 English keys from Tass 20261124 have Russian translations.

In 0.0.1 all 729 original values containing alphabetic text are translated; the Tass brand is retained. **704 descriptions** were authored: 13 categories, 94 policies, 585 options, 4 decisions, 7 edicts, and 1 colony deposit. Only `NAME_leader_tass` and the commented-out test edict's `edict_tass_edict_cheat_test_desc` intentionally remain empty.

Original keys, order, entry shells, control tokens, and numbers in nonempty originals are preserved. Files use UTF-8 BOM; the names file retains CRLF and the others use LF. New descriptions reuse existing localization references for names and terms. Code literals supply the numbers in the 0.0.1 descriptions.

Version 0.0.1 includes two reference fixes: `mod_fleet_command_limit_add` references `$MOD_COMMAND_LIMIT_ADD$`; the new `TASS_CHEAT_WORMHOLE` entry references `$BYPASS_TASS_CHEAT_WORMHOLE$`.

Version 0.0.2 fixes five precursor buttons that exposed Russian Localization Fix RE's grammatical metadata. They use the existing screen titles for the Vultaum Star Assembly, Yuht Empire, First League, Irassian Concordat, and Cybrex. References remain the mechanism for terminology reuse; translations are not copied into TCTE. See the exact replacements in [specification section 7](TZ_EN.md#7-localization-fixes).

In 0.0.3, the four authored planetary decision descriptions are shortened to one sentence of at most 12 words after reference expansion. Detailed tooltips are preserved. The Effects block in the decision list uses tooltips, so shortening `_desc` does not change that text.

TCTE supplies 56 shared modifier labels, including Willpower production and Hyper Relay preparation. [Shared key list](VANILLA_CHANGES_EN.md).

## Installation

The launcher descriptor `C:/Users/RUSBAR/Documents/Paradox Interactive/Stellaris/mod/TCTE.mod` points to `D:/Repos/RBG_Stellaris_Mods/TCTE`. The game loads this version directly from the repository.

For testing, the user adds **Tass Cheat Tool Extender** to the desired playset after **Tass Cheat Tool** and selects Russian as the game language. The agent did not modify playsets.

[TCTE_0.0.17.zip](../../TMP/TCTE/TCTE_0.0.17.zip) contains 146 runtime files. It includes the descriptor, 98 policies, 10 event files, 3 trigger files, 3 on-action files, 3 static modifier files, 3 scripted effect files, 1 button template, 1 technology file and 23 localization files. For manual transfer, extract it into a user mod directory and create an external `TCTE.mod` containing the manifest metadata and a `path` pointing to that directory. Documentation, the glossary, and temporary reports are excluded.

When updating manually from 0.0.6, remove the previous `common/scripted_triggers/05_scripted_triggers_traits.txt` from the user mod directory. Version 0.0.7 instead provides `common/scripted_triggers/tcte_species_traits_triggers.txt` with only the modified trigger.

## Validation

[Validation for 0.0.17](../../TMP/TCTE/leader_bonuses_validation_0.0.17.json) covered 122 scripts and 3024 modeled button scenarios. Both languages and all 146 archive files were checked. The user performs in-game testing.
[Validation for 0.0.16](../../TMP/TCTE/observation_events_validation_0.0.16.json) covered 117 scripts and 3,827 simulated scenarios including all 25 pairs of levels, missing policies and multiple targets. Both languages and the package were checked. In-game testing is up to the user.

[Validation for 0.0.15](../../TMP/TCTE/megastructure_limits_validation_0.0.15.json) confirmed the capacity bonuses on all ten active levels and no new effects on Unmodified. The policy file gained only the 20 capacity lines. All 95 other policies are byte-identical to 0.0.14.

[Validation for 0.0.14](../../TMP/TCTE/observation_insight_validation_0.0.14.json) covered 111 scripts, 96 modeled bonus scenarios, both languages and a release comparison with 0.0.13. All previous policies are byte-identical.

[Validation for 0.0.13](../../TMP/TCTE/constructor_localization_0.0.13.json) confirmed that all six keys reported in the log resolve in both languages. After restarting the game, check the new `error.log` and look for “10. Construction Ship Speed” in the Construction category of the current campaign.

[Validation for 0.0.12](../../TMP/TCTE/evasion_validation_0.0.12.json) covered all 95 policies without exclusions. The parser recognized 1,220 unique options. In-game verification by the user is pending. After launching, switch evasion levels in the Fleet category and review the latest `error.log`.

[Validation for 0.0.11](../../TMP/TCTE/constructor_speed_validation.json) covered six new scripts, 144 combinations of ship types and level transitions, localization references and archive contents. All 116 existing runtime files other than the updated descriptor matched the 0.0.10 archive.

Synthetic checks passed: exact key coverage and uniqueness; encoding, line endings, and syntax; preservation of original tokens, escaping, and numbers; 704 authored descriptions and two retained empty values; references without missing targets or cycles in both vanilla Russian and the preferred localization base; constant and terminology evidence; manifest and distribution contents.

The original 134 Tass Cheat Tool files were verified by SHA-256. Each new description has code ranges, effects, conditions, and reference sources recorded. Direct and nested localization for new descriptions needs no additional runtime scope. Original dynamic expressions remain unchanged.

Validation introduced in 0.0.2 recursively detects grammatical metadata exposed through static references. It reproduces five defective buttons in the 0.0.1 distribution and finds none in the current version. In 0.0.3, each decision description is also checked for length and a single sentence against both Russian baselines; the other 1663 values match 0.0.2.

Version 0.0.4 additionally validates all 94 overrides, 112 tracks, ordering of 1214 options, inherited conditions, and 1200 numeric components of new levels. Existing options were compared structurally and as original blocks; the six previous localization files match the 0.0.3 archive byte for byte. New RU/EN references were checked against English, vanilla Russian, and preferred Russian baselines; DLC titles retain their source localization spelling.

Version 0.0.5 checks 33 events, every transition, 156 grants, six amounts per resource, nine availability conditions, and 224 new keys per language. Recursive references were checked against both Russian baselines and English. All 102 previous runtime files other than the manifest match 0.0.4; only the version changed in the manifest. Preserved policies and previous translations are verified by fingerprints without changing their implementation.

Version 0.0.6 checks six bonuses, four button visibility states, eight enable/remove transitions, and 256 combinations of trait removal conditions. Comparison with the sources confirms preservation of the other 49 vanilla triggers, remaining main-menu options, and other Tass modifiers. All 106 previous runtime files except the manifest match 0.0.5. New references expand against English and both Russian baselines without grammatical metadata.

Version 0.0.7 replaces the full vanilla-file copy with a standalone override of one trigger; the other 49 definitions are omitted from TCTE. Confirmed byte-identical trigger content, preservation of 110 other runtime files, all 256 condition combinations, and absence of the old file from the archive. Filename order and a static loading model were checked; actual engine override behavior requires in-game verification. [0.0.7 report](../../TMP/TCTE/trigger_override_validation.json).

Version 0.0.8 checks six envoy grants, 176 sequences in an arithmetic model, reopening and Back, a technology without ownership restrictions or automatic grants, 18 new strings per language, and references against three baselines. Other main-menu blocks and 110 previous runtime files remain byte-identical. [Envoy validation](../../TMP/TCTE/envoy_menu_validation.json). The arithmetic model does not replace engine testing of technology stacking.

[0.0.9 validation](../../TMP/TCTE/compatibility_0.0.9.json).

Reports: [species modification](../../TMP/TCTE/species_modding_validation.json), [resource menu](../../TMP/TCTE/resource_menu_validation.json), [original localization](../../TMP/TCTE/validation_report.json), [levels and new localization](../../TMP/TCTE/level_validation_report.json), [precursor regression](../../TMP/TCTE/precursor_regression.json), [decision description changes](../../TMP/TCTE/decision_regression.json), [description evidence](../../TMP/TCTE/description_sources.json), [level evidence](../../TMP/TCTE/level_sources.json), [installation](../../TMP/TCTE/installation_report.json), [documentation](../../TMP/TCTE/documentation_validation.json). **Changes in versions 0.0.2–0.0.9 have not yet been confirmed in-game.** Restart the game after updating and perform the checks below.

## In-game testing

1. Check the startup message and precursor selection, the capital decision opening the main menu, navigation, and return buttons.
2. Review the 94 original policies in 13 categories: ten regular and, where present, ten monthly levels, descriptions, availability conditions, and tooltips. Check the first new and tenth levels, switching tracks, and returning to Unmodified without accumulating previous modifiers.
3. Check decisions, situation acceleration edicts, and a monthly tick; required buildings, traditions, and pauses should match the descriptions.
4. Check ships and leaders, the Shroud, attunement, and ascension paths; where content is available, check nomads, arkships, and waystations.
5. Check Outside Paradise, the portal name, and shared modifier labels, including fleet command limit.
6. Check colors, icons, names, line breaks, and readability at the chosen UI scale. Scenarios unavailable because of DLC or game state remain untested.

7. Open the resource menu and check categories, all six standard amounts and the smaller scales, repeated grants without leaving, every Back button, availability conditions, and behavior at full storage.

8. Check +100/+30 for all three archetypes, button changes on enabling and removing the modifier, an already-active modifier, and re-enabling. Using Quick Learners without a permitting tradition, test all four technology/cheat combinations; with the tradition, permission must remain without the cheat. Check existing species templates after disabling the bonuses.

9. In the envoy menu, test all six grants, +500 twice, +5/+10/+25, Back, and reopening without extra grants. Test assignment, pause/tick updates, save/load, envoy death and replacement, regular and gestalt empires, and the old +20 bonus. Check there are no notifications, normal research offers for the service technology, or changes to current research. [Full checklist](TZ_ENVOYS_EN.md#6-validation-and-acceptance).

10. Check Special path resources → Willpower before and after gaining Force of Will, repeat a grant and return to the category. Check Ambitions at levels 1 and 10 and switch back to Unmodified.

11. Test Construction item 10 on existing and newly built construction ships. Compare with science and military ships on the same route. Measure charge time between two linked Hyper Relays at level V. Switch to II and then Unmodified. Save and reload. [Full test plan](TZ_CONSTRUCTOR_SPEED_EN.md#verification)
12. Compare monthly insight progress with and without the edict. Check levels I–V, switching from V to II, completion near 100 points, an old save and the fresh `error.log`. [Full test plan](TZ_OBSERVATION_INSIGHT_EN.md#verification)
13. In an existing save, check both limits and the original construction effects when changing the level of item 07. [Test plan](TZ_MEGASTRUCTURE_LIMITS_EN.md#verification-and-release)
14. Check items 07 and 08 in Technique with a pending insight and after collecting the reward. Check an existing save, level changes and the latest log. [Test plan](TZ_OBSERVATION_EVENTS_EN.md#saves-and-checks)
15. Test both menus with and without the original Tass bonus. Compare candidates and capacity before and after +25, +10, −5, a reset and a save reload. [Test plan](TZ_LEADER_BONUSES_EN.md#verification-and-release)

Complete checklists are in the [localization specification](TZ_EN.md#11-in-game-testing), [level specification](TZ_LEVELS_EN.md#6-validation-and-acceptance), [resource specification](TZ_RESOURCES_EN.md#7-validation-and-acceptance), and [species modification specification](TZ_SPECIES_EN.md#5-validation-and-acceptance). GUI changes are outside this stage.

## Source mod details

- The crime policy title mentions both crime and deviancy, but its code defines only `planet_crime_mult`, without a separate `planet_crime_no_happiness_mult`. The added description follows that code; behavior was not changed.
- The original infrastructure tooltip associates five build queue slots with an arkship. The deposit's `planet_building_capacity_add = 5` is unconditional; only base ship speed is gated by a nomadic owner. The added deposit description follows the code, while the existing nonempty tooltip retains its source meaning as required by the specification.
- Some extreme levels set modifiers below −100%. Descriptions state modifier values without promising negative costs, immunity, or bypasses of engine limits.

Correcting existing effects or source tooltips requires a separate user decision. Level extension is implemented under its separately approved specification.

## Working materials

[Localization specification](TZ_EN.md), [level specification](TZ_LEVELS_EN.md), [resource specification](TZ_RESOURCES_EN.md), [species modification specification](TZ_SPECIES_EN.md), [envoy specification](TZ_ENVOYS_EN.md), [leader bonus specification](TZ_LEADER_BONUSES_EN.md), [Observation Insights specification](TZ_OBSERVATION_INSIGHT_EN.md), [observation events specification](TZ_OBSERVATION_EVENTS_EN.md), [Swarm and furnace capacity specification](TZ_MEGASTRUCTURE_LIMITS_EN.md), [changelog](CHANGELOG_EN.md), [shared game keys](VANILLA_CHANGES_EN.md), [base-mod changes](BASE_MOD_CHANGES_EN.md), [glossary](../../Glossary/tcte_terms.json).

The initial glossary added 55 terms. Version 0.0.5 adds Biomass and 12 sources. Version 0.0.6 adds the technology and three archetypes with eight sources, bringing the shared glossary to 66 unique terms at that stage. Version 0.0.8 adds Envoy and Envoy Capacity with eight sources, for 68 unique terms. One term may have multiple sources; one source line may support multiple different terms.

Version 0.0.11 adds Construction Ship, Hyperlane and Hyper Relay to `tcte_terms.json` with 11 sources. The English source reference for `MOD_SHIP_SPEED_MULT` was updated.

Version 0.0.15 adds six terms covering megastructure construction, Dyson Swarms, Arc Furnaces and their capacities. The entries reference 13 verified keys.

Version 0.0.16 adds Observation Post and Pre-FTL Civilizations with seven sources.

Temporary research, build, and validation scripts and the archive reside under `TMP/TCTE/`. They are not runtime mod content. [Русский](README_RU.md).
