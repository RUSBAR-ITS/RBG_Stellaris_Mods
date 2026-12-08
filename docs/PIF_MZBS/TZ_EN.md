# Adapting PIF MZBS to Stellaris 4.6.1

## Contents

- [Scope and version](#scope-and-version)
- [Secondary zone count](#secondary-zone-count)
- [Building capacity](#building-capacity)
- [Deliverables and verification](#deliverables-and-verification)

## Scope and version

Adapt the four existing PIF MZBS preset categories to Stellaris `v4.6.1` (25d2) and PIF `2.0.0`. Players continue to select one preset per category by copying its `common` folder. MZBS loads after PIF in the playset.

Release MZBS `2.0.0`. The major version increase reflects the switch to the PIF `2.0.0` framework. Set `version="2.0.0"` and `supported_version="v4.6.1"` in the MZBS descriptor. Use the same mod and game versions in both guides and record the framework migration in the MZBS `2.0.0` changelog entry. Keep the existing Workshop item ID `3737495945`. [MZBS descriptor](../../PIF_MZBS/descriptor.mod)

## Secondary zone count

Keep the existing 16 districts and add `district_ark_city` to all five presets (3, 5, 10, 20 and 30 secondary zones). For a preset value of N, write one `slot_city_government`, one `slot_ark_city_01` and N−1 copies of `slot_ark_city_02`, in that order, to `common/inline_scripts/pif/districts/district_ark_city/zone_slots.txt`. Count the government slot separately. The active default gives the district one government zone and five secondary zones. [PIF arkship district slots](../../PIF/common/inline_scripts/pif/districts/district_ark_city/zone_slots.txt)

The `district_ark_generator`, `district_ark_basic`, `district_ark_military` and `district_ark_forever_cruise` districts each retain one specialization slot. The building preset sets the capacity of the chosen specialization. Districts used for `swap_type` and the choice between a regular resource slot and its `*_urban` counterpart retain their vanilla definitions.

## Building capacity

Keep the three existing `000_piz_*` filenames and the existing 108 settings. Add 28 `max_buildings` variables already provided by PIF 2.0.0 to every preset in the relevant category. Assign each zone to exactly one category regardless of where the zone is available. [PIF zone variables](../../PIF/common/scripted_variables/pif_zones_variables.txt)

| Category | Zones to add | Total zones | Building count presets | Default |
|---|---|---:|---|---:|
| Government | The arkship uses the existing `zone_default` override | 1 | 12, 24, 48, 96, 120 | 24 |
| Main district secondary zones | 9 new arkship zones whose `zone_sets` include `ark_urban` or `ark_forever_cruise_city` | 35 | 6, 12, 18, 24 | 12 |
| Resource and specialized zones | The other 17 arkship zones, plus `zone_rural_fortress` and `zone_rural_fortress_wilderness` | 100 | 6, 12, 18, 24, 48 | 24 |

For example, `zone_ark_forever_cruise_city_crew` takes the urban limit and `zone_ark_forever_cruise_crew` takes the specialized limit. A preset sets the maximum number of buildings. The game determines eligible buildings and unlock conditions. The 12 zones outside the previous MZBS presets retain their PIF values.

## Deliverables and verification

Update the active `common` folder, the applicable variants in `_presets` and both guides. The guides must refer to the current defaults file, `pif_zones_variables.txt`. Preserve the release history and record the port in the bilingual changelog. List affected vanilla files and objects in separate Russian and English documents.

1. Check the script paths and slot lists for all 17 districts in all five presets against PIF. Check slot order and counts on the arkship and verify the original slot types on the existing districts.
2. For every capacity preset, verify zone counts and membership against the table, variable availability, the corresponding zone's `max_buildings` reference and the selected preset value. Verify that categories write distinct files and that the active files match the four default presets.
3. The user tests a fresh arkship colony in game with PIF followed by MZBS. Select a specialization in the urban district's fifth secondary slot. In a game with the Forever Cruise origin, check the two crew zones for limits of 12 and 24. Check an existing urban district and the resource slot selected for an empire satisfying `is_megacity_architects_empire`. Review the game log for errors involving the affected districts, zones and variables after launch.
