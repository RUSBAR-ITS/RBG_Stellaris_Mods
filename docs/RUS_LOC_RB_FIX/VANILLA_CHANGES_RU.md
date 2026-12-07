# Russian Localization Fix RE RB — затронутые ванильные файлы

## Оглавление

- [Версия 0.0.2](#версия-002)
- [Версия 0.0.1](#версия-001)

## Версия 0.0.2

Ванильный `unchecked_defines/00_interface.txt` задаёт `NInterface.SHIP_NAME_SIZE_MAX = 26`. Патч задаёт значение 256 в [собственном файле настройки](../../RUS_LOC_RB_FIX/unchecked_defines/rus_loc_rb_fix_interface.txt). В сборке 4.6.1 этот порог используется при выдаче предупреждений в `namelist.cpp` и `randomnamedatabase.cpp`.

## Версия 0.0.1

В Stellaris 4.6.1 эти 28 ключей встречаются в 17 файлах. Пути в таблице отсчитываются от `localisation/russian/` установленной игры. Патч поставляет все изменения в [одном файле локализации](../../RUS_LOC_RB_FIX/localisation/replace/rus_loc_rb_fix_l_russian.yml).

| Ванильный файл | Ключи |
| --- | --- |
| `apocalypse_l_russian.yml` | `STARBASE_RETURN_CONTROL_IS_NOT_CONTROLLER` |
| `cosmic_storms_l_russian.yml` | `gateway_tech_storm_location_prediction` |
| `forceofwill_l_russian.yml` | `edict_relay_network_movement_hyper_relay_ideological_push_tt`, `meditation_death_cult_evt_tt` |
| `infernals_events_l_russian.yml` | `infernals.2535.contact` |
| `machine_age_l_russian.yml` | `nanite_interdictor_mixed_key`, `nanite_interdictor_carrier_key`, `nanite_interdictor_torpedo_key` |
| `main_1_l_russian.yml` | `PLANET_IS_COLONIZABLE_BY_TERRAFORMING` |
| `main_3_l_russian.yml` | `STARBASE_FAILED_POTENTIAL_CHECK`, `STARBASE_FAILED_FIT_CHECK` |
| `megacorp_l_russian.yml` | `pop_category_workers`, `pop_category_specialists`, `pop_category_rulers` |
| `nomads_1_l_russian.yml` | `concept_deep_sleep_cryo_pods_desc` |
| `paragon_2_l_russian.yml` | `mod_leader_officials_energy_produces_add` |
| `random_names/pop_faction_formats_l_russian.yml` | `format.pop_faction.interlink` |
| `strange_worlds_l_russian.yml` | `pm_catalytic_excrement_ct`, `pm_strange_sandstorm_ct` |
| `triggers_effects_l_russian.yml` | `count_owned_colony_all_trigger` |
| `unrest_l_russian.yml` | `unrest.4200.joiner_tooltip.nomadic` |
| `utopia_ascension_l_russian.yml` | `utopia.3345.desc.organic_hive_lithoid`, `utopia.3345.desc.organic_hive_non_lithoid` |
| `utopia_l_russian.yml` | `consecrated_worlds_counter`, `consecrated_worlds_entry`, `consecrate_target_living_sea_world` |
| `wilderness_l_russian.yml` | `wilderness_pre_sapient_defence_army_plural`, `mod_district_orchard_forests_uncapped_max` |
