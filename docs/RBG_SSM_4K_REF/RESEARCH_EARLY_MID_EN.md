# RBG_SSM_4K_REF — key early and midgame unlocks

## Contents

- [Scope](#scope)
- [Early platforms](#early-platforms)
- [Midgame platforms](#midgame-platforms)
- [Exact midgame lookup](#exact-midgame-lookup)
- [Effect of reducing the conditions](#effect-of-reducing-the-conditions)
- [Verification](#verification)

[Русский](RESEARCH_EARLY_MID_RU.md) · [Full early lookup](RESEARCH_EARLY_LOOKUP_EN.md) · [Late technologies](RESEARCH_KEY_TECHS_EN.md) · Stellaris 4.6.2

## Scope

The price is the maximum alloy cost of **one complete standard mechanical platform** before discounts, rounded up to a multiple of 50. The [nine starting technologies](../../Instruments/RBG_SSM/check_price.py#L134) are fixed. The stage depends on the `tier` field in `common/technology` for the 113 technologies in the model. It is independent of the campaign date.

The early set admits any tier I and II unlocks. The midgame set also admits tier III. Zero-weight technologies are included. Higher tiers and the special values `@fallentechtier` and `@guardiantechtier` are excluded. Gaps are allowed. For example, `tech_reactor_boosters_3` is tier I even though research normally requires tier III Antimatter Power. Early tests include direct grants of that booster.

| Permitted unlocks beyond the start | Optional unlocks | Can affect price | Minimal sets | Prices | Range |
|---|---:|---:|---:|---:|---:|
| I | 13 | 11 | 47 | 6 | 500–750 |
| I–II | 34 | 28 | 569 | 7 | 500–800 |
| I–III | 61 | 54 | 7,338 | 27 | 500–1,800 |

## Early platforms

The maximum gain from one unlock reaches 200. Carrier Operations, Improved Strike Craft, UV Lasers, Railguns, Plasma Throwers and Autocannons can each deliver that gain. Adding any one to the initial set moves the price from 500 to 650. With **Cold Fusion Power**, any of these six leaves only defense to check.

| First matching defense | Exact price |
|---|---:|
| Armor III or shields III | 800 |
| Armor II or shields II | 750 |
| Starting defenses only | 700 |

With Fusion Power and booster II, the same three prices are guaranteed for the first four technologies listed. Plasma Throwers and Autocannons may run short of power. For example, adding Fusion Power, booster II, shields III and Autocannons to the starting set gives 750. Substituting UV Lasers for Autocannons gives 800. Standard armor III allows 800 in both cases.

**Checks that can be skipped.** In the entire early range, `tech_amoeba_strike_craft_1`, `tech_crystal_armor_1`, `tech_missiles_2`, `tech_pd_tracking_2`, `tech_space_cloud_weapon_1` and `tech_space_whale_weapon_1` have no effect. This shortcut can fail at tier III. For example, the starting set with Ancient Pulse Armor, Autocannons and Fusion Power gives 950. Adding either `tech_missiles_2` or `tech_space_whale_weapon_1` raises the price to 1,000.

The [full table](RESEARCH_EARLY_LOOKUP_EN.md) also covers weak reactors and shields ahead of armor. Select one of 13 weapon columns and one of 37 equipment rows. Only Space Torpedoes and Null Void Beam ever need to swap priority. For instance, after adding Fusion Power and shields III to the starting set, torpedoes give 650, the beam gives 700 and both give 700. The beam takes priority in two rows.

## Midgame platforms

Access to Proton Launchers has the largest effect. With that technology either Space Torpedoes or Harbingers enables the section. Each gain comes from adding one technology and keeping all others fixed. The maxima below come from different sets and cannot be added.

| Maximum gain | Technologies |
|---:|---|
| 800 | `tech_energy_torpedoes_1`, `tech_torpedoes_1`, `tech_harbingers` |
| 750 | `tech_antimatter_power` |
| 500 | `tech_cold_fusion_power` |
| 450 | `tech_archaeoarmor` |
| 350 | `tech_kinetic_artillery_1`, `tech_strike_craft_3`, `tech_archaeo_strike_crafts`, `tech_reactor_boosters_3` |

**Short rule for the highest prices.** With usable Proton Launchers, Antimatter Power, booster III and Ancient Pulse Armor, the price is 1,800 if at least one of `tech_combat_computers_1`, `tech_combat_computers_2`, `tech_sensors_3` is present. Otherwise the price is 1,750. Without the core combination the maximum is 1,700 or less. This holds across tiers I–III independently of the next table's requirements.

## Exact midgame lookup

Each pair requires at least one unlock. If both are available the second takes priority.

- Reactor — `tech_cold_fusion_power` (CF) or `tech_antimatter_power` (AM).
- Booster — `tech_reactor_boosters_2` or `tech_reactor_boosters_3`.
- Armor — `tech_ship_armor_3` or `tech_ship_armor_4`.
- Computer — `tech_combat_computers_1` or `tech_combat_computers_2`.
- Sensors — `tech_sensors_2` or `tech_sensors_3`.

Select the first matching weapon group.

1. **P** — `tech_energy_torpedoes_1` together with either `tech_torpedoes_1` or `tech_harbingers`.
2. **H** — kinetic battery or strike craft from `tech_kinetic_artillery_1`, `tech_strike_craft_3`, `tech_archaeo_strike_crafts`.
3. **B** — any of `tech_strike_craft_1`, `tech_strike_craft_2`, `tech_lasers_3`, `tech_mass_drivers_3`, `tech_archaeo_mass_drivers`.

If no weapon group matches or a required pair is missing, the lookup does not apply. Within a group use the first matching defense. “Ancient” means `tech_archaeoarmor`, “field” means `tech_archaeoshield`. The number after the reactor is the booster tier.

For a pair of prices, use the right one if the adjacent condition holds and the left one otherwise. **C** means computer II, **S** means sensors III and **R** means `tech_regenerative_hull_tissue`. The symbol ∧ requires both terms and ∨ accepts either. Every amount covers the complete platform.

| Weapons | Defense | CF II | CF III | AM II | AM III |
|---|---|---:|---:|---:|---:|
| P | Ancient and IV | 1550 | 1650 | 1700 | 1800 |
| P | Ancient | 1450 | 1600 | 1650 | 1800 |
| P | IV | 1500 | 1500 | 1500/1550 C∧R | 1500/1550 C∨R |
| P | Field | 1400 | 1450 | 1450 | 1500 |
| P | III | 1400 | 1400 | 1400/1450 C∨R | 1450 |
| H | Ancient and IV | 1300 | 1300/1350 C∧R | 1350 | 1350 |
| H | Ancient | 1300 | 1300/1350 C∧R | 1350 | 1350 |
| H | IV | 1050/1100 C∧S∧R | 1050/1100 C∧S∧R | 1050/1100 C∨R | 1100 |
| H | Field | 1000/1050 C∧S | 1050 | 1050/1100 C | 1100 |
| H | III | 950/1000 R | 950/1000 (C∧S)∨R | 1000 | 1000 |
| B | Ancient and IV | 1150 | 1150/1200 C∧R | 1200 | 1200 |
| B | Ancient | 1150 | 1150/1200 C∧R | 1200 | 1200 |
| B | IV | 900/950 C∧S∧R | 900/950 C∧S∧R | 900/950 C∨R | 950 |
| B | Field | 900 | 900 | 900/950 C | 950 |
| B | III | 800/850 R | 800/850 (C∧S)∨R | 850 | 850 |

For example, group H with armor IV, Cold Fusion Power and booster II gives 1,050. Computer II, sensors III and Regenerative Hull Tissue together raise it to 1,100. With the same equipment, usable Proton Launchers take the price directly to 1,500.

## Effect of reducing the conditions

The [full table](RESEARCH_PLATFORM_ALLOYS_EN.md) contains 190,848 minimal sets for prices up to 1,550. Only 18,703 can be formed from technologies through tier III. The other 172,145 require at least one later or special unlock. A price up to 1,550 alone cannot justify using the early lookup.

Fixing the starting set and removing redundant conditions again leaves 72,482 sets in the same range, of which 7,310 use only tiers I–III. Further reductions can exploit guaranteed unlocks. For example, with armor IV, Antimatter Power, booster III, computer II, sensors III, Kinetic Battery and Space Torpedoes the price starts at 1,100. Even allowing all further technologies leaves 19 relevant groups and 349 minimal sets, including 130 up to 1,550. This example keeps all listed unlocks.

## Verification

- For each domain, remove inaccessible options from the [source table](RESEARCH_PLATFORM_ALLOYS_EN.md). Remove guaranteed unlocks from the remaining conditions, then discard sets where fewer requirements already yield the same or a higher price. A group of alternatives is available if at least one member is allowed. The maximum gain uses [minimal sets](RESEARCH_KEY_TECHS_EN.md#verifying-the-bounds).
- In tiers I–II, grouping interchangeable alternatives and excluding irrelevant technologies leaves 25 binary inputs. Comparing weapon conditions for all prices across 8,192 equipment combinations gave 37 distinct results. All 4,096 weapon combinations were checked for each. This covers all 33,554,432 input combinations. The independent [slot calculation](../../Instruments/RBG_SSM/check_price.py#L20) also confirmed 13,104 boundary sets.
- In the midgame table, 40 of 60 cells determine the price directly and 20 require refinement. Across all 480 combinations of cells and C, S, R flags, tests covered 1,120 minimal and 800 maximal sets including alternate access paths. Independent calculation confirmed both bounds. Additional unlocks within each region preserve the previous build. Equal bounds therefore guarantee a constant price throughout the region.
- This is a data analysis. Release files and the generator are unchanged. Set counts do not measure future script size or execution time in Stellaris.
