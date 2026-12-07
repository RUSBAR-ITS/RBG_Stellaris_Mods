# Russian Localization Fix RE RB — first release specification

## Contents

- [Purpose and packaging](#purpose-and-packaging)
- [Restore nine keys](#restore-nine-keys)
- [Translate sixteen entries](#translate-sixteen-entries)
- [Population living standards](#population-living-standards)
- [Acceptance and updates](#acceptance-and-updates)

## Purpose and packaging

**Approved.** First patch version `0.0.1`. The baseline is the installed Stellaris 4.6.1 (`25d2`) with Russian Localization Fix RE 4.6.1 (Workshop ID `681483874`).

The patch covers 28 Russian keys. The English–Russian comparison identified 9 missing keys and 16 entries containing English. The colony economy tooltip supplied 3 further reproducible labels. The 869 legacy sequential name keys have translated, current replacements.

- Display name **Russian Localization Fix RE RB**, repository mod folder `RUS_LOC_RB_FIX/`. Set `supported_version="v4.6.*"` in `descriptor.mod` and declare the exact dependency `Russian Localization Fix RE`. Load the base translation first and RB below it.
- Put all 28 keys in a dedicated `localisation/replace/rus_loc_rb_fix_l_russian.yml`, encoded as UTF-8 with BOM and headed `l_russian:`. The distribution consists of the descriptor and Russian localisation. English supplies the meaning for comparison. The old `RUS_FIX_FIX` fork is reference material.
- Prefer the translation author's terminology and grammatical forms. Retain working substitutions, icons, concept links, colours, line breaks and number formatting. The exception for population category lookups is specified below.

## Restore nine keys

All nine keys exist in vanilla Russian and disappear from the effective dictionary when the base translation is loaded. Eight can reuse an existing Russian value.

| Key | Russian localisation value |
| --- | --- |
| `STARBASE_RETURN_CONTROL_IS_NOT_CONTROLLER` | `$STARBASE_RETURN_CONTROL_IS_CONTROLLER$` |
| `gateway_tech_storm_location_prediction` | `$gateway_tech_storm_prediction$` |
| `mod_leader_officials_energy_produces_add` | `$mod_country_base_energy_produces_add$` |
| `format.pop_faction.interlink` | `$pft_interlink$` |
| `pm_catalytic_excrement_ct` | `$pm_catalytic_excrement_desc$` |
| `pm_strange_sandstorm_ct` | `$pm_strange_sandstorm_desc$` |
| `unrest.4200.joiner_tooltip.nomadic` | `Мир §Y[Target.GetName]§! вышел из-под нашей власти, став ['concept_subject', подданным] §Y[new_owner_empire.GetName&gen]§!.` |
| `wilderness_pre_sapient_defence_army_plural` | `$wilderness_pre_sapient_defense_army_plural$` |
| `mod_district_orchard_forests_uncapped_max` | `$mod_district_orchard_forests_max_add$` |

Despite the name `STARBASE_RETURN_CONTROL_IS_CONTROLLER`, its Russian value already states that we do not control the station. The nomadic revolt variant must explicitly identify the new subject relationship.

## Translate sixteen entries

For the first 11 entries use vanilla Russian and the author’s terminology. The final five also contain English in vanilla Russian and need the translations specified below.

| Key | Required result |
| --- | --- |
| `infernals.2535.contact` | Restore the vanilla Russian continuation including its leading comma. Read the assembled event sentence to check punctuation and avoid repeating the clause. |
| `nanite_interdictor_mixed_key` | Name the mixed nanite interdictor section «Налётчик». |
| `nanite_interdictor_carrier_key` | Name the carrier section «Носитель». |
| `nanite_interdictor_torpedo_key` | Name the torpedo section «Торпедоносец». |
| `STARBASE_FAILED_POTENTIAL_CHECK` | Use a Russian fallback for unmet starbase availability conditions. |
| `STARBASE_FAILED_FIT_CHECK` | Use a distinct Russian fallback for a failed starbase fit check. |
| `count_owned_colony_all_trigger` | Keep `$IS_ALL_NOT$` and verify that the Russian clause about owned colonies reads correctly in both forms. |
| `consecrated_worlds_counter` | Use the author's `$ap_consecrated_worlds$` («Священные миры»). Keep the current count `[This.num_consecrated_worlds]`, cap of 3, colour and line breaks. |
| `consecrated_worlds_entry` | Start the entry with «Система», retain the highlighted current name `[This.Solar_System.GetName]` and the final line break. |
| `PLANET_IS_COLONIZABLE_BY_TERRAFORMING` | Replace the heading `Habitable` with «Пригодная для жизни», matching `PLANET_IS_COLONIZABLE`. Retain the terraforming instruction. |
| `concept_deep_sleep_cryo_pods_desc` | Replace `Add` with «Добавляются» in the clearing effect. Preserve `['concept_deep_sleep_cryo_pods_renewed']`, costs, clearing time, modifiers and icons. |
| `consecrate_target_living_sea_world` | Use «Миры с особенностью „$living_sea$“», with the author's feature name «Мыслящее море». Preserve list indentation and highlighting. |
| `edict_relay_network_movement_hyper_relay_ideological_push_tt` | Place the source after the effect as `$IDEOLOGICAL_PUSH$ ($hyper_relay$)`. Preserve the original percentage substitution, formatting and colour. |
| `meditation_death_cult_evt_tt` | After `$meditation_evt_tt_prefix$`, display «Эффекты жертвенных указов» and the original event bonus `§G+10%§!`. |
| `utopia.3345.desc.organic_hive_lithoid` | Keep «физическая форма» for the lithoid hive. Translate `drone` as a hive unit, fitting the assembled sentence «лидера … погибшим». |
| `utopia.3345.desc.organic_hive_non_lithoid` | Keep «плоть» for the non-lithoid hive. Translate `drone` in the same grammatical construction. Read both variants with the three shared `utopia.3345.desc.organic_1`–`_3` fragments. |

## Population living standards

The economy tooltip displays literal `[pop_cat_worker.GetIcon]` and `[pop_cat_worker_rinfix.GetName]` expressions and their equivalents for the other two strata. They come through `WORKERS_rinfix`, `SPECIALISTS_rinfix` and `RULERS_rinfix`. Use the existing genitive localisation values via `$key$` in these three labels. The stratum label is text. The adjacent resource value has its own icon and amount.

| Key | Value | Expected Russian display |
| --- | --- | --- |
| `pop_category_workers` | `Уровень жизни $pop_cat_worker_plural_gen$` | Уровень жизни рабочих |
| `pop_category_specialists` | `Уровень жизни $pop_cat_specialist_plural_gen$` | Уровень жизни специалистов |
| `pop_category_rulers` | `Уровень жизни $pop_cat_ruler_rinfix$` | Уровень жизни элитариев |

The author defines the worker and specialist forms in `localisation/replace/main_rinfix_l_russian.yml` and «элитариев» in `localisation/replace/fake_pop_categories_rinfix_l_russian.yml`. The shared wrappers also serve other screens. The control key `pop_category_civilians` already displays «Уровень жизни граждан».

## Acceptance and updates

Run these checks after implementation.

1. Assemble the effective Russian dictionary with the parser in the installed load order. Check the exact set of 28 unique keys, the file encoding and the language header. All eight aliases in the first table must resolve, including nested references. Compare the dictionaries with RB enabled and disabled, allowing differences only for the listed keys.
2. Check dynamic names, values, colours and line breaks against English and the effective Russian translation. Read both assembled hive event descriptions and the nomadic revolt tooltip at its caller `forceofwill.7335.a.tt.nomadic`. Compare the three stratum labels with the table.
3. In game, the user opens the economy tooltip on a colony with workers, specialists and rulers. In production and upkeep, verify every represented stratum, the civilian line, resource icons and amounts. Use the same save and base translation version with RB disabled for the comparison.
4. Where the content is available, inspect the three nanite interdictor sections in the ship designer, the terraforming tooltip and the consecrated world counter. Record static coverage separately for cases unavailable in the test game.
5. Compare `error.log` and `setup.log` from the baseline and patched runs. Check for new file parsing, unresolved reference or formatting errors involving these 28 entries. Triage other base translation issues separately by reproducible UI location and key.

After a base translation update, compare each entry with RB disabled. Retire an override once the upstream fix has been verified. Record implementation changes and the actual vanilla files affected in the bilingual project documentation.
