# RBG_SSM_4K_REF — exact prices for tiers I and II

## Contents

- [Scope](#scope)
- [Weapon column](#weapon-column)
- [Defense and equipment row](#defense-and-equipment-row)
- [Platform price](#platform-price)

[Русский](RESEARCH_EARLY_LOOKUP_RU.md) · [Research findings](RESEARCH_EARLY_MID_EN.md) · Stellaris 4.6.2

## Scope

For one standard mechanical platform with [nine starting technologies](../../Instruments/RBG_SSM/check_price.py#L134) and any tier I and II unlocks in the alloy catalog. Higher and special tiers are excluded. Direct grants and gaps are allowed. The numbers identifying rows and columns serve only to read these tables. All prices are in alloys before discounts.

First select the column by available weapons. Then find the row number from defenses, reactor and auxiliary systems. Their intersection in the last table gives the final price. For example, the initial set uses column 13 and row 1, giving 500. Adding Space Torpedoes alone changes the column to 8 and gives 600.

## Weapon column

Read down to the first match. Any one unlock within a row suffices. For price rows 15 and 20 only, if both 8 and 9 match, give 9 priority over 8. Keep all other priorities.

| Column | First available technology |
| --- | --- |
| 1 | `tech_strike_craft_1` |
| 2 | `tech_strike_craft_2` |
| 3 | `tech_lasers_3`, `tech_mass_drivers_3` |
| 4 | `tech_plasma_1` |
| 5 | `tech_autocannons_1` |
| 6 | `tech_swarmer_missiles_1` |
| 7 | `tech_disruptors_1` |
| 8 | `tech_torpedoes_1` |
| 9 | `null_void_beam` |
| 10 | `tech_lasers_2`, `tech_mass_drivers_2` |
| 11 | `tech_missiles_3` |
| 12 | `tech_mining_drone_weapon_1` |
| 13 | Otherwise |

## Defense and equipment row

Choose the first matching defense entry.

1. `tech_ship_armor_3`.
2. `tech_ship_armor_2` and `tech_shields_3`.
3. `tech_shields_2` and `tech_shields_3`.
4. `tech_shields_3`.
5. `tech_ship_armor_2`.
6. `tech_shields_2`.
7. Otherwise.

Use reactor 3 for `tech_cold_fusion_power`, otherwise 2 for `tech_fusion_power`, otherwise 1. Choose the first matching group from the left.

- A — `tech_reactor_boosters_3`.
- B — `tech_reactor_boosters_2`.
- C — `tech_auxiliary_fire_control`.
- D — any of `tech_armor_hardeners_1`, `tech_shield_hardeners_1`, `tech_shield_rechargers_1`.
- E — otherwise.

For four numbers, read them in order for neither unlock, only `tech_sensors_2`, only `tech_combat_computers_1`, or both. A single number applies to all four cases.

| Defense | Reactor | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3 | 36/37/37/37 | 36 | 36 | 36 | 36 |
| 1 | 2 | 36 | 35/35/36/36 | 35/35/36/36 | 35/35/36/36 | 29/29/30/35 |
| 1 | 1 | 35/35/36/36 | 29/29/30/35 | 29/29/30/35 | 29/29/30/33 | 18 |
| 2 | 3 | 36/37/37/37 | 36 | 36 | 36 | 36 |
| 2 | 2 | 36 | 33/33/34/36 | 19/19/19/21 | 19/19/19/21 | 19/19/19/21 |
| 2 | 1 | 31/31/32/34 | 18 | 14/14/14/17 | 14/14/14/17 | 14/14/14/17 |
| 3 | 3 | 36/37/37/37 | 36 | 36 | 36 | 36 |
| 3 | 2 | 36 | 27/27/28/34 | 15/15/15/20 | 15/15/15/20 | 15/15/15/20 |
| 3 | 1 | 22/22/23/26 | 14 | 8/9/9/10 | 8/9/9/10 | 8/9/9/10 |
| 4 | 3 | 36/37/37/37 | 36 | 36 | 36 | 36 |
| 4 | 2 | 36 | 24/24/25/34 | 15/15/15/20 | 15/15/15/20 | 15/15/15/20 |
| 4 | 1 | 22/22/23/26 | 14 | 8/9/9/10 | 8/9/9/10 | 8/9/9/10 |
| 5 | 3 | 17 | 17 | 17 | 17 | 12/16/16/16 |
| 5 | 2 | 16/16/17/17 | 11/11/12/16 | 11/11/12/16 | 11/11/12/16 | 7 |
| 5 | 1 | 11/11/12/16 | 7 | 7 | 7 | 6/6/6/7 |
| 6 | 3 | 17 | 17 | 14/17/17/17 | 14/17/17/17 | 12/16/16/16 |
| 6 | 2 | 16/16/17/17 | 11/11/12/16 | 7 | 7 | 7 |
| 6 | 1 | 11/11/12/13 | 7 | 4/4/6/6 | 4/4/6/6 | 4/4/6/6 |
| 7 | 3 | 6/6/7/7 | 6 | 6 | 6 | 6 |
| 7 | 2 | 6 | 5/5/6/6 | 5/5/6/6 | 5/5/6/6 | 1/2/2/3 |
| 7 | 1 | 5/5/6/6 | 1/2/2/3 | 1/2/2/3 | 1/2/2/3 | 1 |

## Platform price

| Row | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 650 | 650 | 650 | 650 | 650 | 600 | 600 | 600 | 550 | 550 | 550 | 550 | 500 |
| 2 | 700 | 700 | 700 | 700 | 700 | 600 | 600 | 600 | 600 | 600 | 550 | 550 | 500 |
| 3 | 700 | 700 | 700 | 700 | 700 | 600 | 600 | 600 | 600 | 600 | 600 | 550 | 500 |
| 4 | 700 | 700 | 700 | 700 | 700 | 650 | 650 | 600 | 600 | 600 | 600 | 550 | 550 |
| 5 | 700 | 700 | 700 | 700 | 700 | 650 | 650 | 650 | 600 | 600 | 600 | 550 | 500 |
| 6 | 700 | 700 | 700 | 700 | 700 | 650 | 650 | 650 | 600 | 600 | 600 | 550 | 550 |
| 7 | 700 | 700 | 700 | 700 | 700 | 650 | 650 | 650 | 600 | 600 | 600 | 600 | 550 |
| 8 | 750 | 700 | 700 | 700 | 700 | 650 | 650 | 650 | 650 | 600 | 600 | 600 | 550 |
| 9 | 750 | 700 | 700 | 700 | 700 | 700 | 650 | 650 | 650 | 600 | 600 | 600 | 550 |
| 10 | 750 | 700 | 700 | 700 | 700 | 700 | 650 | 650 | 650 | 600 | 600 | 600 | 600 |
| 11 | 750 | 750 | 750 | 750 | 750 | 650 | 650 | 650 | 650 | 650 | 600 | 600 | 550 |
| 12 | 750 | 750 | 750 | 750 | 750 | 650 | 650 | 650 | 650 | 650 | 650 | 600 | 550 |
| 13 | 750 | 750 | 750 | 750 | 750 | 700 | 700 | 650 | 650 | 650 | 650 | 600 | 550 |
| 14 | 750 | 750 | 750 | 750 | 750 | 700 | 700 | 650 | 650 | 650 | 650 | 600 | 600 |
| 15 | 750 | 750 | 750 | 750 | 750 | 700 | 700 | 650 | 700 | 650 | 650 | 650 | 600 |
| 16 | 750 | 750 | 750 | 750 | 750 | 700 | 700 | 700 | 650 | 650 | 650 | 600 | 550 |
| 17 | 750 | 750 | 750 | 750 | 750 | 700 | 700 | 700 | 650 | 650 | 650 | 600 | 600 |
| 18 | 750 | 750 | 750 | 750 | 750 | 700 | 700 | 700 | 650 | 650 | 650 | 650 | 600 |
| 19 | 750 | 750 | 750 | 750 | 750 | 700 | 700 | 700 | 700 | 650 | 650 | 650 | 600 |
| 20 | 750 | 750 | 750 | 750 | 750 | 750 | 700 | 650 | 700 | 650 | 650 | 650 | 600 |
| 21 | 750 | 750 | 750 | 750 | 750 | 750 | 700 | 700 | 700 | 650 | 650 | 650 | 600 |
| 22 | 800 | 800 | 750 | 750 | 750 | 750 | 700 | 700 | 700 | 700 | 700 | 650 | 600 |
| 23 | 800 | 800 | 750 | 750 | 750 | 750 | 700 | 700 | 700 | 700 | 700 | 650 | 650 |
| 24 | 800 | 800 | 800 | 750 | 750 | 750 | 750 | 700 | 700 | 700 | 700 | 650 | 600 |
| 25 | 800 | 800 | 800 | 750 | 750 | 750 | 750 | 700 | 700 | 700 | 700 | 650 | 650 |
| 26 | 800 | 800 | 800 | 800 | 750 | 750 | 700 | 700 | 700 | 700 | 700 | 650 | 650 |
| 27 | 800 | 800 | 800 | 800 | 750 | 750 | 750 | 700 | 700 | 700 | 700 | 650 | 600 |
| 28 | 800 | 800 | 800 | 800 | 750 | 750 | 750 | 700 | 700 | 700 | 700 | 650 | 650 |
| 29 | 800 | 800 | 800 | 800 | 800 | 700 | 700 | 700 | 700 | 700 | 650 | 650 | 600 |
| 30 | 800 | 800 | 800 | 800 | 800 | 700 | 700 | 700 | 700 | 700 | 700 | 650 | 600 |
| 31 | 800 | 800 | 800 | 800 | 800 | 750 | 700 | 700 | 700 | 700 | 700 | 650 | 600 |
| 32 | 800 | 800 | 800 | 800 | 800 | 750 | 700 | 700 | 700 | 700 | 700 | 650 | 650 |
| 33 | 800 | 800 | 800 | 800 | 800 | 750 | 750 | 700 | 700 | 700 | 700 | 650 | 600 |
| 34 | 800 | 800 | 800 | 800 | 800 | 750 | 750 | 700 | 700 | 700 | 700 | 650 | 650 |
| 35 | 800 | 800 | 800 | 800 | 800 | 750 | 750 | 750 | 700 | 700 | 700 | 650 | 600 |
| 36 | 800 | 800 | 800 | 800 | 800 | 750 | 750 | 750 | 700 | 700 | 700 | 650 | 650 |
| 37 | 800 | 800 | 800 | 800 | 800 | 750 | 750 | 750 | 700 | 700 | 700 | 700 | 650 |
