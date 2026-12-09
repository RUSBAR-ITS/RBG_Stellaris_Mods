# Deep Space Citadel — modules and buildings

## Contents

- [Available modules](#available-modules)
- [Available buildings](#available-buildings)
- [Restrictions and verification](#restrictions-and-verification)
- [Sources](#sources)

[Four-installation overview](README_EN.md) · [Русский](DEEP_SPACE_CITADEL_CATALOG_RU.md)

Vanilla Stellaris **v4.6.1 (25d2)**. Vanilla slot pairs are given as modules / buildings. Tiers I–III provide 0/1, 0/2 and 0/4.

Each row is one ID when its owner, DLC, technology and location requirements are met. The maximum counts copies of that ID. A dash means no construction-script conflict with another object was identified. Conflicts through a required shipyard or opposing owner checks are labeled separately.

## Available modules

All three tiers have zero module slots.

| No. | Module ID | English / Russian name | Maximum / scope | Main effects | Mutual exclusions |
| --- | --- | --- | --- | --- | --- |

## Available buildings

| No. | Building ID | English / Russian name | Maximum / scope | Main effects | Mutual exclusions |
| --- | --- | --- | --- | --- | --- |
| 1 | `crew_quarters` | Crew Quarters / Жилой отсек | 1 / installation | −25% upkeep for ships docked at the station | — |
| 2 | `listening_post` | Listening Post / Станция слежения | 1 / installation | +2 sensor range, +4 hyperlane detection range | station — `dark_matter_listening_post` (Станция слежения на тёмной материи) |
| 3 | `target_uplink_computer` | Target Uplink Computer / Компьютер для связи с целью | 1 / installation | +50% weapon range for the station and its platforms | — |
| 4 | `defense_grid` | Defense-Grid Supercomputer / Суперкомпьютер оборонной сети | 1 / installation | +8 defense platform capacity | — |
| 5 | `deep_space_black_site` | Deep Space Black Site / Секретный объект в дальнем космосе | 1 / installation | +1 monthly unity, +2 stability and +25% governing ethics attraction on system colonies | — |
| 6 | `salvager_workshop` | Salvage Works / Мастерские утилизаторов | 1 / installation | +5 monthly alloys, −20% docked upkeep, +30% hull and armor repair | — |
| 7 | `yuht_detection_array` | Yuht Astronomical Interferometer / Астрономический интерферометр юутов | 1 / installation | +7 sensor range and +14 hyperlane detection range, rising to +10 and +20 with Archaeo-Engineers | — |
| 8 | `archaeo_overcharger` | Ancient Shield Overcharger / Древний усилитель щита | 1 / installation | Boosts station and platform shields and shield hardening. Platforms also gain shield regeneration | — |
| 9 | `dark_matter_listening_post` | Dark Matter Listening Post / Станция слежения на тёмной материи | 1 / installation | Fallen empires only. +6 cloaking detection, +2 sensor range, +4 hyperlane detection range | station — `listening_post` (Станция слежения) |
| 10 | `dimensional_shrine` | Dimensional Shrine / Межпространственное святилище | 1 / installation | Produces unity in a system with an eligible dimensional feature | — |
| 11 | `reloading_bay` | Reloading Bay / Станция перезарядки | 1 / installation | +25% station fire rate and +2 defense platform capacity | — |
| 12 | `storm_attraction_computer` | Storm Attraction Array / Система притяжения бури | 1 / installation | Generates a cosmic storm attraction field with +0.8 field strength | system — `storm_repelling_computer` (Батарея отражения бурь), `building_storm_repellent_center` (Центр отражения бурь), `building_advanced_storm_repellent_center` (Улучшенный центр отражения бурь) |
| 13 | `storm_repelling_computer` | Storm Repulsion Array / Батарея отражения бурь | 1 / installation | Generates a cosmic storm repulsion field with +0.8 field strength | system — `storm_attraction_computer` (Система притяжения бури), `building_storm_attraction_center` (Центр притяжения бурь), `building_advanced_storm_attraction_center` (Улучшенный центр притяжения бурь) |
| 14 | `hyperlane_detailer` | Hyperlane Detailer / Проектировщик гиперкоридоров | 1 / installation | +10% ship speed in the system, rising to +15% with Archaeo-Engineers | — |
| 15 | `pyroclastic_resonator` | Pyroclastic Resonator / Пирокластический резонатор | 1 / installation | +10 monthly energy plus 5 per molten world in the system | — |
| 16 | `aura_emitter` | Psionic Projector / Псионический излучатель | 1 / installation | Creates a system psionic aura when auras can manifest | — |
| 17 | `immigration_bureau` | Immigration Bureau / Иммиграционное бюро | 1 / installation | Attracts pops from known neighbors to your colonies and strengthens border ideology. +10% empire size from pops | — |
| 18 | `ideology_beacon` | Ideological Beacon / Идеологический маяк | 1 / installation | Projects ideology, +25% ideological push and +1 monthly unity | — |

## Restrictions and verification

- The installation uses its own size chain, `starbase_deep_space_citadel_1` through `starbase_deep_space_citadel_3`. Buildings for regular Citadel-tier starbases have separate eligibility checks.
- Both storm arrays check the whole system, including other bases, colonies and queued construction. The Immigration Bureau is available to a qualifying owner on a border with a known neighbor. The Dark Matter Listening Post is restricted to fallen empires.

## Sources

Paths relative to the game installation.

- `common/component_templates/00_starbase_building_auras.txt`
- `common/scripted_triggers/00_scripted_triggers.txt`
- `common/scripted_triggers/05_scripted_triggers_biogenesis.txt`
- `common/scripted_triggers/10_scripted_triggers_forceofwill.txt`
- `common/starbase_buildings/00_starbase_buildings.txt`
- `common/starbase_levels/04_space_citadel_levels.txt`
- `common/starbase_modules/00_example.txt`

Names use English `sm_<id>` keys matched to Russian strings in project priority order. Names refer to the construction list. A lure before species contact and a completed Ideological Beacon can display different names.
