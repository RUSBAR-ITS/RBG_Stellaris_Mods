# PIF MZBS 2.0.1 — resource and specialized zone capacity

## Contents

- [Presets and active configuration](#presets-and-active-configuration)
- [Verification](#verification)
- [Stellaris v4.6.2 update](#stellaris-v462-update)

## Presets and active configuration

Approved specification for Stellaris `v4.6.1` and PIF `2.0.0`. Replace the 6, 12, 18, 24 and 48 building options under `_presets/04_resource_zone_capacity/` with the following set. The row counts refer to a lower CZRM card with four building slots per row.

| Preset directory | Buildings per zone | Rows of four |
|---|---:|---:|
| `004_buildings` | 4 | 1 |
| `008_buildings` | 8 | 2 |
| `020_buildings_default` | 20 | 5 |
| `040_buildings` | 40 | 10 |
| `060_buildings` | 60 | 15 |

Each option sets all 100 variables in `common/scripted_variables/000_piz_03_resource_zone_capacity_variables.txt` to the selected limit. Install the 20-building option in the MZBS root. The active configuration then provides 5 secondary zone slots, 24 buildings in the government zone, 12 in each main district secondary zone and 20 in each resource or specialized zone.

Update both `README_PRESETS` guides with the active values, available options and row counts, the copy example and the limits for specialized arkship zones and rural fortress zones. Update the MZBS version and both changelogs. This patch covers MZBS gameplay settings. A visual profile for 60 buildings requires 15 rows; the largest current CZRM profile accommodates 48 buildings.

## Verification

- Check the five directory names, the target file path, the 100 variable names and each value against the selected limit. Verify that the active file is byte-identical to `020_buildings_default`.
- Check active categories 01–03 against their respective defaults and verify the paths in both guides.
- In game, check access to the last slot with the selected limit and a matching UI capacity. For the default, check the 20th slot in a regular resource specialization and a specialized arkship zone.

## Stellaris v4.6.2 update

For MZBS 2.1.0 and PIF 2.1.0, add `zone_exotic_gases_volcanic` to all five resource capacity presets. Set the PIF variable to the chosen capacity of 4, 8, 20, 40 or 60. The zone uses `district_melting_exotic_gases` as its `swap_type`. Keep the existing 17 districts configured for additional secondary slots.

Prepare and verify the distribution directly in `PIF_MZBS/` with the standard 5/24/12/20 settings. Compare every active file with its `_default` preset and check all 137 capacity variables against PIF. The user playtests and publishes the standard configuration. Restore the personal 30/120/24/60 settings after the user confirms publication.
