# RBG_SSM_4K_REF — key technologies for platform pricing

## Contents

- [Four unlocks in TEST.sav](#four-unlocks-in-testsav)
- [Reachable prices](#reachable-prices)
- [When a direct lookup is exact](#when-a-direct-lookup-is-exact)
- [Technology impact across the table](#technology-impact-across-the-table)
- [Verifying the bounds](#verifying-the-bounds)

[Русский](RESEARCH_KEY_TECHS_RU.md) · [Source table](RESEARCH_PLATFORM_ALLOYS_EN.md) · Stellaris 4.6.2

The [early and midgame study](RESEARCH_EARLY_MID_EN.md) checks incomplete research chains, [all combinations through tier II](RESEARCH_EARLY_LOOKUP_EN.md) and conditions for selecting a price with tier III available.

The [decision tree study](RESEARCH_PRICE_TREE_EN.md) compares alloy steps of 50 and 100, minimum query counts and the complexity of other resources.

## Four unlocks in TEST.sav

The price is the maximum alloy cost of one standard mechanical platform before discounts, rounded up to a multiple of 50. The [TEST.sav snapshot dated 2210.06.17](../../Instruments/RBG_SSM/tests/fixtures/platform_4_6_2.json) has 81 of the 113 technologies. Keeping those unlocks, **any further research** produces one of eight prices in this model. Only Zro Launchers, Dark Matter Power, Artificial Dragonscales and Psionic Shields matter. The other 28 unlocks can occur in any combination.

| Dark Matter Power | Additional defenses | Without Zro Launchers | With Zro Launchers |
|---|---|---:|---:|
| No | None | 2,300 | 2,950 |
| No | Psionic Shields | 2,300 | 3,000 |
| No | Dragonscales | 2,400 | 3,050 |
| Yes | None | 2,350 | 3,000 |
| Yes | Psionic Shields | 2,400 | 3,100 |
| Yes | Dragonscales | 2,450 | 3,100 |

With both defenses, use the Dragonscales row. Psionic Shields alone leave the price at 2,300. With Zro Launchers and Dark Matter Power, they raise it from 3,000 to 3,100. Testing single unlocks misses this dependency.

Removing one known technology at a time identifies six that affect the result. Removing `tech_torpedoes_1` gives 1,650, removing `tech_energy_torpedoes_2` gives 1,850, removing either `tech_archaeoarmor` or `tech_zero_point_power` gives 2,200 and removing either `tech_reactor_boosters_3` or `tech_combat_computers_3` gives 2,250. Each test keeps all other unlocks, including later tiers.

## Reachable prices

For any empire, determine which weapons it can use. The game file `common/section_templates/other.txt` gives `MISSILE_MILITARY_STATION_SECTION` two access paths.

- Space Torpedoes (`tech_torpedoes_1`).
- Harbingers (`tech_harbingers`) and at least one of `tech_swarmer_missiles_1`, `tech_energy_torpedoes_1`, `tech_zro_launcher`.

A direct grant of Neutron Launchers alone leaves the section locked. The first three rows require section access. Use the first matching row. The ceiling is achievable with the remaining technologies available. The actual price depends on power and defenses.

| Weapons | Technologies within a row are alternatives | Platform price ceiling |
|---|---|---:|
| Zro Launchers | `tech_zro_launcher` | 3,100 |
| Neutron Launchers | `tech_energy_torpedoes_2` | 2,450 |
| Proton Launchers | `tech_energy_torpedoes_1` | 2,000 |
| Heavy weapons or strike craft at 333 each | `tech_kinetic_artillery_2`, `tech_nanite_autocannon`, `tech_extradimensional_weapon_1`, `tech_psionic_bombers`, `tech_strike_craft_skrand` | 1,800 |
| Heavy weapons or strike craft at 220 each | `tech_lasers_5`, `tech_mass_drivers_5`, `tech_plasma_3`, `tech_autocannons_3`, `tech_kinetic_artillery_1`, `tech_strike_craft_3`, `tech_archaeo_strike_crafts` | 1,550 |

If no row matches, 1,550 remains a safe upper bound. Two sections can fit four Zro Launchers at 500 each, four Neutron Launchers at 333, four Proton Launchers at 220 or two heavy guns at 333. Slot counts explain the different ceilings even for weapons of equal cost. Adding Zro Launchers to the starting set leaves the price at 500, Space Torpedoes alone gives 600 and both give 1,450.

**A short exact rule.** With torpedo section access, Dark Matter Power, Artificial Dragonscales and either `tech_armor_hardeners_2` or `tech_shield_hardeners_2`, the first three rows yield exactly 3,100, 2,450 and 2,000 respectively. For these three outcomes even the minimal set reaches the ceiling. This condition is sufficient. Other combinations may reach the same prices.

## When a direct lookup is exact

A broader range of unlocks allows an exact lookup in a table of 40 cells. All of the following must hold.

- One of the five weapon rows above matches.
- The empire has `tech_reactor_boosters_3`, at least one of `tech_armor_hardeners_2` or `tech_shield_hardeners_2`, and at least one of `tech_combat_computers_3`, `tech_combat_computers_autonomous`, `tech_precognition_interface`.
- The empire has Zero Point Power (`tech_zero_point_power`) or Dark Matter Power (`tech_dark_matter_power_core`). If it has both, use the latter.
- The empire has Artificial Dragonscales (`tech_dragon_armor`), Ancient Pulse Armor (`tech_archaeoarmor`) or `tech_ship_armor_5` together with either `tech_sensors_3` or `tech_sensors_4`. Psionic Shields (`tech_psionic_shield`) alone cannot guarantee the result.

Within the reactor group, use the **first available column from the left**. ZP and DM stand for zero point and dark matter. The figures include hull, equipment and rounding.

| Weapons | ZP scales | ZP psi | ZP ancient | ZP armor V | DM scales | DM psi | DM ancient | DM armor V |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Zro | 3,050 | 3,000 | 2,950 | 2,850 | 3,100 | 3,100 | 3,000 | 2,900 |
| Neutron | 2,400 | 2,300 | 2,300 | 2,200 | 2,450 | 2,400 | 2,350 | 2,250 |
| Proton | 1,950 | 1,900 | 1,850 | 1,750 | 2,000 | 1,950 | 1,900 | 1,800 |
| At 333 | 1,750 | 1,700 | 1,650 | 1,550 | 1,800 | 1,750 | 1,700 | 1,600 |
| At 220 | 1,500 | 1,500 | 1,400 | 1,300 | 1,550 | 1,550 | 1,450 | 1,350 |

Outside these conditions the lookup may fail. For example, the minimal set with Zero Point Power, Psionic Shields, usable Neutron Launchers, the same booster, computer and hardener, and no other defenses gives 2,150. Adding Ancient Pulse Armor gives 2,300. Mixing defenses with different power demands can help when energy is tight.

Of 316 test scenarios, 28 met the lookup conditions and all matched. The test suite includes direct grants and extreme cases. Their frequency in real campaigns is unknown.

## Technology impact across the table

The metric is the **largest increase in the entire platform price from one unlock** with a reactor already available. Direct grants are allowed and previous tiers are never assumed. This is a possible maximum. Typical research gains depend on prior unlocks. The list uses 500 alloys, the starting set price, as an analytical threshold only.

| Maximum gain | Technologies |
|---:|---|
| 1,950 | `tech_dark_matter_power_core` |
| 1,900 | `tech_torpedoes_1`, `tech_harbingers`, `tech_zro_launcher` |
| 1,600 | `tech_zero_point_power` |
| 1,300 | `tech_antimatter_power` |
| 1,250 | `tech_energy_torpedoes_1`, `tech_swarmer_missiles_1` |
| 1,200 | `tech_reactor_boosters_3` |
| 1,100 | `tech_energy_torpedoes_2` |
| 1,000 | `tech_cold_fusion_power`, `tech_reactor_boosters_2` |
| 650 | `tech_dragon_armor`, `tech_psionic_shield`, `tech_reactor_boosters_1` |
| 550 | `tech_archaeoarmor`, `tech_fusion_power` and the five weapon technologies at 333 each from the fourth row |

A gain of 500 or more is possible for 22 technologies. Another 51 give between 100 and 450. The basic reactor `tech_fission_power` counts separately for availability. Five unlocks have no effect on this platform's alloy price in 4.6.2 — `tech_amoeba_strike_craft_1`, `tech_asteroidal_carapace`, `tech_crystal_armor_1`, `tech_crystal_armor_2`, `tech_space_cloud_weapon_1`.

The remaining 34 unlocks give at most 50 individually and 100 together. At least one of them occurs in 170,347 of the 211,532 minimal sets. Computers and sensors alone occur in 141,783 sets and together can change the price by at most 50. These counts describe sets before compression. They do not measure script bytes or execution time.

Keeping just the 22 technologies and the basic reactor can underprice the platform by 850. To simplify the decision exactly, identify groups of unlocks whose lower and upper prices coincide. All other checks can be skipped there. When the bounds differ, identify which unlock changes the result.

Low prices account for most conditions. Rates up to and including 1,550 account for 190,848 of 211,532 minimal sets (90.22%). The busiest row is 850 with 16,259 sets. The branch above 2,450 contains only 3,269 sets. Simplifying expensive cases alone would leave most of the table intact.

The [starting set](../../Instruments/RBG_SSM/check_price.py#L134) was also tested with 104 individual grants. The largest jump from 500 to 1,050 comes from Dragonscales, Kinetic Artillery, Extradimensional Weaponry and the two strike craft technologies at 333 each. The Nanite Autocannon yields 900 for the platform at the same weapon price. It requires 146 power compared with 91 for Kinetic Artillery. Grouping these technologies solely by weapon price would therefore fail at the start.

## Verifying the bounds

- Unlocking a technology preserves all previously feasible builds. For fixed key unlocks, compare the minimum set with the set containing every other permitted unlock. Check every alternative access path and every way to rule out a higher row. For the snapshot all 16 combinations of the four technologies produced identical prices at both bounds. All 113 single changes were checked separately.
- The matrix used 224 lower and 72 upper bounds on grouped unlocks. The [independent slot calculation](../../Instruments/RBG_SSM/check_price.py#L20) agreed with the table on 1,596 expanded lower-bound combinations and all 72 upper bounds. Tests included unlocked launchers with no section to fit them.
- To measure the gain, remove the tested unlock or group from each minimal set. A larger set with the same final price could only have had an equal or higher price before the unlock than the remainder of the minimal set. The maximum difference is therefore attained at a minimum. For reactor tests both states include the weakest reactor. Use one representative per group of interchangeable technologies.
- Checks apply to the model in the [approved specification](TZ_PLATFORM_ALLOYS_EN.md). In-game timings were not measured. The release and generator are unchanged.
