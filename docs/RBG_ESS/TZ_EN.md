# Expanded Starbase Slots 0.0.2 — capacity by tier

## Contents

- [Capacity](#capacity)
- [Game definitions](#game-definitions)
- [Verification](#verification)

## Capacity

Version 0.0.2 for Stellaris `v4.6.*` changes only the base slot counts across 14 tiers of four installation types. Each pair gives module slots / building slots. Values are totals per tier before external game bonuses. Starbase tiers run from Outpost through Citadel.

| Installation | I | II | III | IV | V |
| --- | --- | --- | --- | --- | --- |
| Starbase | 0 / 5 | 50 / 10 | 100 / 20 | 150 / 30 | 200 / 40 |
| Orbital Ring | 50 / 10 | 110 / 20 | 170 / 40 | — | — |
| Deep Space Citadel | 0 / 5 | 0 / 10 | 0 / 20 | — | — |
| Waystation | 50 / 0 | 100 / 0 | 250 / 0 | — | — |

## Game definitions

- Define the 21 changed capacities in `common/scripted_variables/rbg_ess_capacity.txt`. Each variable name starts with `@rbg_ess_` and identifies the installation, tier and slot type, for example `@rbg_ess_waystation_3_modules`.
- Reference these variables in the `starbase_module_capacity_add` and `starbase_building_capacity_add` fields of the affected hulls in `common/ship_sizes`. For each changed `module_slots` or `building_slots` list in `common/starbase_levels`, generate the standard slot keys from `1` through the variable's value. Waystations use a shared pool of module slots.
- Preserve all other vanilla properties, including construction requirements, copy limits, costs and upgrade paths. Use the existing interface to display and scroll through the slots.

## Verification

1. Compare the base capacities of all 14 tiers with the table. For each of the 21 changed capacities, verify the variable reference and confirm that the slot list contains exactly the keys from 1 through its value in order.
2. Compare the definitions with the installed Stellaris v4.6.1 (25d2). Excluding capacity fields and slot lists, all other game data must match vanilla.
3. In game, check construction and upgrades, access to added slots on existing installations, and retention of installed modules after an upgrade. In particular, check the five building slots on an Outpost and scroll to the 250th slot on a tier III Waystation. Check the game log for errors related to the mod.
