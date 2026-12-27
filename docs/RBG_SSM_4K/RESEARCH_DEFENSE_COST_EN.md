# RBG_SSM_4K — defense design cost before ordering

## Contents

- [Editor conclusion](#editor-conclusion)
- [How the menu obtains the price](#how-the-menu-obtains-the-price)
- [What scripts can read](#what-scripts-can-read)
- [Queue comparison](#queue-comparison)
- [Four template totals](#four-template-totals)
- [Shield test](#shield-test)
- [In-game result](#in-game-result)
- [Reactor test](#reactor-test)

[Русский](RESEARCH_DEFENSE_COST_RU.md) · [Defenses in templates](DEFENSE_ORDERS_EN.md) · [Price acceptance criteria](TZ_DEFENSE_QUOTE_EN.md)

## Editor conclusion

The Stellaris 4.6.2 native menu calculates a selected design's cost at a particular starbase before a click. The design and construction context suffice, even for the first platform. The game script commands checked here expose no way to submit this pair to the engine and retrieve numeric resource amounts before payment. The investigation also covered whether the available design properties suffice to reconstruct those amounts.

Version 0.1.5 keeps purchases of templates with defenses disabled. The offline calculation below checks the formula. It is separate from the game. The investigation only read files. It did not launch the game, change saves or create test ships.

## How the menu obtains the price

In `interface/starbase_view.gui`, the `starbase_view_buildable_ship_list_entry` row contains a `cost` text field. Static analysis used the installed build with SHA-256 `051e30fd356609ce7ab3c9ec51d0a6a3227b46613c8e1664c0dbc4ad170f598a`. All addresses below are relative to the start of that image and specific to this build.

| Location | Observation |
|---|---|
| List entry | 0x174D300 constructs a buildable with table 0x2599030 and calls 0x174AC10. During row population 0x174AE36 calls the method at offset 0x48. |
| Tooltip | 0x174D400 passes the same kind of buildable to 0xC18750. The call at 0xC18A75 uses the same method. |
| Cost | The entry at 0x2599078 points to 0xC195B0. The handler selects the design and stage, resolves the owner and station modifiers. The path without a breakdown calls 0xC1EF00. The breakdown path goes through 0xC1E850 to the same calculation. |

This explains how the native row gets its cost without placing an order. Copying the `cost` field into the editor does not invoke this handler. The stat table at 0x25D3A88 associates `ship_cost` with `SHIP_STAT_COST`. There is no price query by that name among numeric triggers or modifiers.

## What scripts can read

Checked `logs/script_documentation/` against installed game files. The seven checks explicitly listing the `design` scope in `triggers.log` are `is_designable`, `has_role`, `is_ship_size`, `check_modifier_value`, `has_ship_owner_type`, `has_design_flag` and `is_space_fauna`. None queries the resource table. No price lookup surfaced among general scope commands either.

- **Modifiers.** In `triggers.log`, `check_modifier_value` lists designs. The mask at 0x1B24760 includes the design bit 0x2000, verified against `has_design_flag`. Both the numeric lookup at 0x1B246F0 and the modifier lookup for variables at 0x3E4EF0 use 0x42A4E0. In the range containing designs, comparisons at 0x42A691 and 0x42A699 handle 0x800 and 0x4000. For 0x2000 control goes to the shared pointer at 0x42A77E without reading the selected design. In `effects.log`, neither `export_modifier_to_variable` nor `export_trigger_value_to_variable` lists designs among its scopes.
- **Resource share.** `ship_size_cost_resource_percent` supports `ship` and `ship_growth_stage`. Handler 0x1BE6D30 selects the ship size table, sums its entries and returns one resource's share or zero for a zero total. In `common/script_values/05_script_values_grand_archive.txt`, `component_dynamic_cost` multiplies a supplied `$COST$` by this fraction. The share cannot provide an absolute design cost.
- **Part counts.** `scopes.log` lists links from a ship to its design and growth stage. No link from a design to each occupied slot was found. `has_component` checks presence on a ship or growth stage. Admiral Ushakov uses 20 each of `REACTOR_BOOSTER_3` and `AUTO_REPAIR` at 15 and 20 alloys. In a numerical example, replacing one booster with a repair system leaves both presence checks true but raises base cost by 5 alloys and discounted cost by 4.5. No in-game design was changed.
- **Interface and queue.** In `localizations.log`, `GetCost` belongs to leaders. `starbase_buildable_is_in_queue_before` compares queue order. `set_ship_construction_type` changes a starbase's construction type. `create_ship` creates a ship. In `common/on_actions/00_on_actions.txt`, `on_ship_order` covers a ship receiving an order and `on_ship_built` fires after construction. None provides an advance price quote. The save's `construction` field contains orders already placed.

## Queue comparison

Two snapshots of one campaign were examined. For each `buildable_defense_platform` order with `paying_country=0`, the `design` reference identified an entry in `ship_design`. The calculation independently summed costs for the hull, every section, all installed parts including repeats, and required components. It used game definitions, the campaign's `RB_ST` sections, conditions for conventional ships and constants local to the appropriate file. Each resource was checked against the order's `resources`.

| Save | Date | Bases | Designs | Orders matched |
|---|---|---:|---:|---:|
| `GAME.sav` | 2210.04.07 | 6 | 13 | 521 of 521 |
| `TEST.sav` | 2210.06.17 | 5 | 13 | 397 of 397 |

[Queue item comparison](RESEARCH_DEFENSE_QUEUE_EN.md) confirmed that all 397 orders in the later snapshot also appear in the earlier one. This yields 521 distinct orders. Each comparison covers 12 platform designs and one cannon design. In these snapshots a factor of 0.90 matched every platform resource, and 1 matched the cannon. The discount is consistent with `ship_military_station_small_cost_mult = -0.10` on `trait_ruler_fortifier_2` in `common/traits/00_admiral_traits.txt`. Other empires, stations and cost categories may have different factors.

| Alloys per unit | Hull | Sections | Slotted parts | Required parts | Base cost | Queued cost |
|---|---:|---:|---:|---:|---:|---:|
| Admiral Ushakov | 0 | 240 | 1,954 | 130 | 2,324 | 2,091.6 |
| Nikolai Basov | 1,000 | 500 | 3,975 | 231 | 5,706 | 5,706 |

## Four template totals

Deneb example from the [capacity calculation](DEFENSE_ORDERS_EN.md). The station already has 10 of 13 platforms and 8 of 10 cannons. Only 3 platforms and 2 cannons contribute to the four totals. In a mixed template the same rule limits equipment to applicable modules and buildings. The example models the proposed single order with the same prices and speeds. No such template order was placed in the game.

| Resource | Base cost | Adjusted cost |
|---|---:|---:|
| `alloys` | 18,384 | 17,686.8 |
| `exotic_gases` | 74.284 | 69.922 |
| `rare_crystals` | 76 | 74.2 |
| `sr_living_metal` | 25 | 23.5 |
| `sr_zro` | 25 | 23.5 |
| `volatile_motes` | 5.628 | 5.0652 |

**Base time** is 3 × 60 + 2 × 480 = 1,140 days. **Adjusted time** at the speed factors from the screenshot is 3 × 60 / 3,202.3 + 2 × 480 / 3,201 ≈ 0.35612 days. Rounding up once for the entire order gives 1 day. For Hamkad, 35 platforms and 6 cannons give 4,980 base days and about 1.55550 days with bonuses, or 2 days for one order. The previous 41 days applied to 41 individually rounded orders and do not apply to a unified template. Waiting for a busy queue is excluded.

## Shield test

**First stage.** In `TEST.sav` dated 2210.06.17, all 12 current platform designs have identical shields. The initial test therefore compares two defense types. The component contribution to `ship_shield_add` was calculated from the designs and definitions in `common/component_templates/00_utilities_shields.txt` and `common/scripted_variables/02_scripted_variables_component_cost.txt`. This is the additive contribution before multipliers. Actual shield points on an active ship may differ.

| Design | Parts | Expected contribution |
|---|---|---:|
| Each platform | 4 × `MEDIUM_SHIELD_5` at 780 each | 3,120 |
| Nikolai Basov | 4 × `LARGE_SHIELD_5` at 2,340 each | 9,360 |

**First attempt on December 26.** At 22:35:01, `error.log` recorded a failure in `virtualfilesystem_physfs.cpp:1275` while opening `rbg_ssm_4k_shields.txt` via `effect_file`. The game rejected the absolute path with `filename is illegal or insecure`. None of the commands in the file ran. This attempt provides no shield readings.

**Second run.** At 22:37:29 the `effect` command in `rbg_ssm_4k_console.txt` ran partially. The entries in `game.log` were `BEGIN`, `P_ship_pos`, `P_cat_miss`, `P_link_miss`, `P_no_zero` with prefix `rbg_ssm_4k_shields_`. A built platform showed a positive contribution. Neither the catalog nor a linked design matched 3,120. The catalog check for zero also failed. These results cannot distinguish another value from an unavailable reading.

The entries in `error.log` were `Unexpected token: mo`, an empty branch error and `Invalid modifier for check_modifier_value`. In the 1,840-character source line the first two letters of `modifier` in the first cannon check end at position 1,008. This is consistent with truncated input. Both the cannon results and the `END` marker are missing. A parse error on the incomplete line cannot establish a design result.

**Separate runs under the [0.1.5 specification](TZ_DEFENSE_QUOTE_EN.md).** In a paused single-player save copy, deselect all objects. Paste the contents of `rbg_ssm_4k_platform.txt` (959 characters) and `rbg_ssm_4k_cannon.txt` (923 characters) into the console separately. Each line is a complete command. These one-off test files remain outside the distribution.

- In `game.log` look for `start` and `end` markers for both `rbg_ssm_4k_P2_` and `rbg_ssm_4k_C2_`. Check errors at the same time.
- `ship` and `link` signal a positive contribution on a built ship and a design reached from a ship respectively. A `no_ship` or `no_link` label means the corresponding control failed.
- The `every_owned_design` checks test the expected contribution (`exact`), another positive value (`pos`), zero (`zero`) and a negative value (`neg`) in sequence. The `NA` marker indicates that none of the comparisons succeeded. Repeated identical log entries are unreliable as a design count.

Parsing and simulation covered all five outcomes and an absent ship. Even agreement for both contributions would establish access only to the shield stat.

## In-game result

Both commands completed on December 26, 2026 at game date 2210.06.17. No new errors appeared in `error.log` during the separate runs. The last parse error was from the previous long command at 22:37:29.

| Time | Object | Prefix in `game.log` | Markers in order |
|---|---|---|---|
| 22:39:20 | Platform | `rbg_ssm_4k_P2_` | `start`, `ship`, `no_link`, `NA`, `end` |
| 22:39:32 | Ion cannon | `rbg_ssm_4k_C2_` | `start`, `ship`, `no_link`, `NA`, `end` |

A built unit of each type passed the `ship_shield_add > 0` check. The command did not measure the exact value on the ship. Following the link from a ship to its design yielded no positive contribution. The `no_link` marker alone cannot establish that a link was lost.

For both catalog types, `check_modifier_value` in the `design` scope failed to confirm the expected value or any of the three comparisons with zero. The `NA` marker indicates an unavailable reading. Substituting zero in a calculation would be incorrect. This is consistent with the analysis of handler 0x42A4E0 above.

The result does not justify adding custom component modifiers for catalog pricing through this lookup. A built ship allows a stat check, but a new design may have no built units. This experiment did not measure cost directly.

Offline save comparisons reproduce prices for a snapshot. After a design or bonus change they cannot be used to charge resources. Templates with defenses remain preview-only until current costs are confirmed for every resource.

## Reactor test

Two separate `effect` lines in `TMP/RBG_SSM/` target `TEST.sav` on 2210.06.17. Pause a single-player copy, clear the selection and run each line separately. The commands check all built units of the corresponding type owned by the player via `any_owned_ship` and write only to `game.log`. Check `error.log` for the same time interval.

| File | Prefix | Required reactor | Tier III boosters | Expected match |
|---|---|---|---:|---|
| `rbg_ssm_4k_reactor_platform.txt` | `rbg_ssm_4k_R3P_` | `PLATFORM_ZERO_POINT_REACTOR` | 20 | `all_10` |
| `rbg_ssm_4k_reactor_cannon.txt` | `rbg_ssm_4k_R3C_` | `ION_CANNON_ZERO_POINT_REACTOR` | 10 | `all_5` |

Between `start` and `end` expect `core_ok` for the reactor, `boost_ok` for `REACTOR_BOOSTER_3` and the match marker in the table. The `has_component` checks are independent. The markers `core_miss` and `boost_miss` mean at least one mismatch for the respective component. An empty sample yields `empty`.

In `common/component_templates/00_utilities_aux.txt` each tier III booster contributes +0.50 to `ship_reactor_power_mult`. The `check_modifier_value` test compares the combined bonus against 10 or 5. A partial match produces `mult_mixed` and no matches produce `mult_miss`. Neither marker identifies the cause of a discrepancy. The test does not measure final output or query `design` scope.

Both lines passed parsing and seven synthetic scenarios each. A model using 13 designs and 3,021 units from the save returned the expected markers when adding the bonuses.

**Result on 26 December 2026, 2210.06.17.** At 23:10:38 for platforms and 23:10:47 for cannons the log showed `start`, `core_ok`, `boost_ok`, `mult_miss`, `end`. The last entry in `error.log` was at 22:37:29. All matched units had the expected reactor and tier III booster. No unit matched the expected bonus. The commands did not log the actual number. The `common` and `events` folders of the 25 enabled mods contained no tier III booster overrides or additional reactor power modifiers.

**Direct readings.** Separate commands `rbg_ssm_4k_reactor_read_platform.txt` and `rbg_ssm_4k_reactor_read_cannon.txt` in `TMP/RBG_SSM/` target the same campaign copy. Each selects one random built unit of its type via `random_owned_ship`. Between `start` and `end` with prefix `rbg_ssm_4k_R4P_` or `rbg_ssm_4k_R4C_`, check the design name, `mult` for `ship_reactor_power_mult`, `add` for `ship_reactor_power_add` and the control reading `shield` for `ship_shield_add`. If both the name and readings are absent, check whether a ship was selected.

The command skips ships with an existing `rbg_ssm_4k_r4` variable. After each `export_modifier_to_variable` it checks for the variable, logs the value and clears it using `clear_variable`. An absent variable produces `NA`. Parsing, supported scopes and cleanup branches were checked.

**Direct readings on 26 December 2026, 2210.06.17.** Both commands have start and end markers in `game.log`, and all three exports produced values. No new errors appeared in `error.log` during the runs. One ship of each type was sampled. Booster counts come from `TEST.sav`.

| Time | Design | Tier III boosters | `mult` | `add` | `shield` |
|---|---|---:|---:|---:|---:|
| 23:15:25 | Admiral Makarov | 20 | 0 | 0 | 100 |
| 23:15:39 | Nikolai Basov | 10 | 0 | 0 | 100 |

The player's ruler Ilya Barkalov has the Genius Armorer trait (`leader_trait_armorer`) in the save. Its `councilor_modifier` in `common/traits/00_admiral_traits.txt` grants exactly `ship_shield_add = 100`. This is a likely source of the reading. The contributions of 3,120 and 9,360 from shield generators are absent from it. The earlier positive shield check therefore cannot establish access to component totals.

The save provides an additional constraint. Admiral Makarov has `max_shield_hitpoints` of 14,582 or 9,827, and Nikolai Basov has 43,286 or 29,171. The lower values occur at the orbital ring of Vanguard. All 3,021 units across 13 designs fit `(2 × S + 100) × K`, where `S` is the contribution of four shield generators, the factor of two corresponds to ten `SHIELD_BOOSTER` units at +10% each, and `K` is fitted to the data at 2.30 or 1.55. This comparison covers one campaign. Reconstructing components from shield points requires independent information about external modifiers.

The reactor conclusion is specific to this method. A zero `ship_reactor_power_mult` at different tier III booster counts rules out recovering those counts by dividing this reading by 0.50. These readings do not establish total reactor output.
