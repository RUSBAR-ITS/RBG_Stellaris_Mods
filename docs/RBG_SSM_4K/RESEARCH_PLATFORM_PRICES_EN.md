# RBG_SSM_4K — static prices for standard defense platforms

## Contents

- [Rounded prices](#rounded-prices)
- [Cost by level](#cost-by-level)
- [Component levels](#component-levels)
- [Calculation checks](#calculation-checks)

[Русский](RESEARCH_PLATFORM_PRICES_RU.md) · [Individual design cost](RESEARCH_DEFENSE_COST_EN.md)

## Rounded prices

> Historical table for comparison. The [dynamic pricing proposal](TZ_PLATFORM_TECH_PRICE_EN.md) considers only unlocked components. The first relevant technology no longer activates a full level rate in that proposal.

Proposed base prices for one standard platform before discounts. The next section retains the original maxima. The table excludes galvanic equipment and Soviet sections.

| Resource | I | II | III | IV | V | VI | VII |
|---|---:|---:|---:|---:|---:|---:|---:|
| Alloys | 500 | 750 | 800 | 1,800 | 2,300 | 2,450 | 3,100 |
| Exotic gases | 0 | 0 | 5 | 15 | 20 | 20 | 20 |
| Volatile motes | 0 | 0 | 0 | 5 | 10 | 10 | 10 |
| Rare crystals | 0 | 0 | 5 | 10 | 15 | 15 | 15 |
| Minerals | 0 | 0 | 0 | 100 | 100 | 100 | 100 |
| Minor artifacts\* | 0 | 0 | 0 | 520 | 520 | 520 | 520 |
| Dark matter\* | 0 | 0 | 0 | 0 | 0 | 7 | 7 |
| Zro\* | 0 | 0 | 0 | 0 | 0 | 2 | 11 |
| Nanites\* | 0 | 0 | 0 | 0 | 0 | 10 | 14 |
| Living metal\* | 0 | 0 | 0 | 0 | 0 | 2 | 2 |

Alloys round up to a multiple of 50. Gases, motes and crystals round up to a multiple of 5. Exact multiples stay unchanged. Minerals cost 100 starting at level IV. Living metal provisionally retains the original value of 2 from level VI.

The five resources marked with an asterisk require completed research. Without a qualifying technology the charge is zero. The checks below use technologies unlocking components for this type of platform. They cover 22 technologies and 29 component variants in the standard platform catalog.

| Resource | Component level | Applicable technologies |
|---|---|---|
| Minor artifacts | IV | `tech_archaeo_lasers`, `tech_archaeo_mass_drivers`, `tech_archaeo_missiles`, `tech_archaeo_point_defence`, `tech_archaeo_strike_crafts`, `tech_archaeoarmor`, `tech_archaeoshield` |
| Dark matter | VI | `tech_dark_matter_power_core`, `tech_dark_matter_deflector` |
| Zro | VI | `tech_shield_hardeners_2` |
| Zro | VII | `tech_covenant_composer`, `tech_covenant_eater`, `tech_covenant_whisperers`, `tech_psionic_bombers`, `tech_psionic_disruptor`, `tech_psionic_lightning`, `tech_psionic_shield`, `tech_zro_launcher` |
| Nanites | VI | `tech_nanite_autocannon`, `tech_nanite_repair_system` |
| Nanites | VII | `tech_nanite_repair_system_synth_queen` |
| Living metal | VI | `tech_armor_hardeners_2` |

For Zro and nanites, any researched technology for the corresponding resource enables the full amount in the platform level column once. For example, unlocking only the level VI nanite autocannon triggers 14 nanites at VII. Additional nanite technologies do not increase this amount. The same rule applies to the Zro amounts of 2 and 11. The working assumption for minor artifacts is a full charge of 520 with any one of the seven listed technologies. Access to archaeostudies alone does not enable the charge.

For dark matter the table shows the maximum. Starting at VI, `tech_dark_matter_power_core` adds 4 and `tech_dark_matter_deflector` adds 3. The four cases are 0 for neither, 4 for the reactor alone, 3 for the deflectors alone and 7 for both. Living metal requires the armor hardening technology listed above. Resource extraction alone does not enable any charge.

A zero rate at a lower level stays zero regardless of research. All amounts are per platform. Multiply the applicable rates by the number of platforms still to build. This table does not change mod code.

## Cost by level

The calculation covers one mechanical `military_station_small` platform in the installed Stellaris 4.6.2 build. Each cell gives the highest base cost in one resource across the designs at that level. Different designs can yield the maxima in different columns. Charging the entire row would make players pay for components they might lack. The game does not currently use this pricing scheme.

| Level | Alloys | Exotic gases | Volatile motes | Rare crystals | Minor artifacts | Minerals |
|---|---:|---:|---:|---:|---:|---:|
| I | 476 | 0 | 0 | 0 | 0 | 0 |
| II | 707 | 0 | 0 | 0 | 0 | 0 |
| III | 784 | 2 | 0 | 5 | 0 | 0 |
| IV | 1,762 | 11.88 | 4.69 | 8.126 | 520 | 80 |
| V | 2,260 | 17.91 | 7.04 | 10.59 | 520 | 80 |
| VI | 2,430 | 18.578 | 7.04 | 10.59 | 520 | 80 |
| VII | 3,098 | 18.578 | 7.04 | 12.94 | 520 | 80 |

| Level | Dark matter | Zro | Nanites | Living metal | Living metal for a galvanic empire |
|---|---:|---:|---:|---:|---:|
| I | 0 | 0 | 0 | 0 | 150 |
| II | 0 | 0 | 0 | 0 | 228 |
| III | 0 | 0 | 0 | 0 | 348 |
| IV | 0 | 0 | 0 | 0 | 528 |
| V | 0 | 0 | 0 | 0 | 1,464 |
| VI | 7 | 2 | 9.04 | 2 | 1,466 |
| VII | 7 | 10.474 | 13.04 | 2 | 1,466 |

The last column replaces the previous column when `is_galvanic_empire = yes`. Those empires have five more armor variants and the `LM_ACCELERATOR`. At level V, for example, six plates at 133 and two weapons at 333 require 1,464 living metal.

## Component levels

The standard pool contains 162 component variants counting sizes separately. Each level retains earlier options. For I–V the highest mandatory technology `tier` in the prerequisite chain plus one determines the level. Forks follow the conventional mechanical ship branch. The model includes potential technology unlocks, including rewards and DLC. The player's actual research and the simultaneous availability of every event in one campaign were not verified.

| Level | Cumulative options | Examples of new options |
|---|---:|---|
| I | 16 | Armor I, shields I, lasers I, scout wing |
| II | 32 | Armor II, shields II, torpedoes I, basic strike craft |
| III | 65 | Armor III, shields III, plasma I, reactive armor |
| IV | 105 | Plasma II, ancient pulse armor, proton launchers, advanced reactor booster |
| V | 135 | Plasma III, neutronium armor, hyper shields, neutron launchers |
| VI | 147 | Dragonscale armor, dark matter deflectors and reactor, nanite autocannon, hardeners II |
| VII | 162 | Psionic shield, Zro launchers, special crisis and patron components |

Plasma I requires lasers II and its own technology `tech_plasma_1` is tier 2. The booster `tech_reactor_boosters_3` is tier 1 but requires tier 3 `tech_antimatter_power`. They therefore appear at levels III and IV respectively. Archaeotech components enter at level IV based on their own research.

Levels VI–VII provisionally split tier 5 technologies. Standard progressions enter at VI. Medium dragonscale armor and dark matter deflectors provide 975 protection each compared with 780 at V. A medium psionic shield gives 1,200. VII includes `MEDIUM_PSI_SHIELD`, `PSIONIC_*` weapons, patron marks, `AUTO_REPAIR_3`, `*_ED_WEAPON`, `LARGE_SCOURGE_MISSILE_1` and `SWARM_STRIKE_CRAFT`. This is a pricing classification. It does not require a separate technology tier 6.

## Calculation checks

- In `common/ship_sizes/00_ship_sizes.txt` the hull has no base cost. In `common/section_templates/other.txt` each section costs 120 alloys. A platform has two sections selected from 4S, 4P, 2M, 2G, 1L and 1H, six medium defense slots, two auxiliary slots, a reactor, sensors and a combat computer. There are 15 section pairs before unlocking torpedoes and 21 afterwards, allowing repeats.
- Construction costs come from `common/component_templates` and values from `common/scripted_variables`. Weapon power was checked against `weapon_components.csv`. The calculation includes reactor boosters and requires a nonnegative power balance. It excludes external empire and base modifiers, upkeep, biological ships, ion cannons and `RB_ST` sections.
- At level IV, eight ancient defensive web slingers at 50 each and six ancient pulse armor plates at 20 each total 520 minor artifacts. The level VII maximum of 3,098 alloys comes from sections costing 240, four Zro launchers at 500 each, six plates at 103 each, two hardeners at 30 each, a reactor costing 152, sensors costing 8 and a computer costing 20.
- Independently checked the 70 standard maxima and 7 additional living metal cases. For each resource the first calculation discarded options dominated in both cost and remaining power. The second considered ordered section pairs, reactors and pairs of auxiliary components, maximizing cost for each power budget. The results agreed. Empty slots did not increase the maxima. Costs and power were recomputed for 44 examples from their exported component counts.
- Checks used game data files. Component availability and power balance still need verification in game, especially the gas maxima at levels V and VI with just 4 power to spare. Discounts and additional power sources can change the practical estimates.
