# CCV special colonies and in-game settings

## Contents

- [Proposed district order](#proposed-district-order)
- [Habitat and arkship in the earlier layout](#habitat-and-arkship-in-the-earlier-layout)
- [How the BPV policy works](#how-the-bpv-policy-works)
- [In-game checks](#in-game-checks)

## Proposed district order

These proposals use the Stellaris 4.6.1 definitions. The first redesign stage covers ordinary colonies. [Specification](TZ_EN.md)

| Colony | Proposed district tabs after City Center and City Zones |
|---|---|
| Ecumenopolis | Arcology I, II, III in the order of `district_arcology_urban_1…3`. The three distinct districts have separate slots that accept the same `arcology` specialization set. |
| Intact ring world | Segment I, II, III for `district_rw_urban_1…3`. Their slots accept the `ring_world` set. The older generator, commercial, science and farming segments have `potential = { always = no }` in this version. |
| Hive world, machine world, resort world | Cluster I–III, Nexus I–III and Attraction District I–III respectively. In each family three distinct districts use the same slot type. The number comes from the base district and stays the same when its specialization changes. |
| Volcanic world | Use the individual district names for `district_geothermal`, `district_melting` and `district_polytechnic`. |
| Standard world of a Wilderness empire | `district_photosynthesis_fields`, `district_hollow_mountains` and `district_orchard_forests` take the generator, mining and agriculture positions respectively. |
| Shattered ring world | The ordinary generator, mining and agriculture districts accept the `shattered_ring_world` set. Their owner and colony conditions still apply. |
| Penal and thrall colonies | The main district becomes `district_prison` or `district_slave`. Use the host world's eligible districts for the district tabs. Apply the same rule when `district_mindlink` replaces the main district on an eligible capital. |
| Synaptic Lathe | The base game's main district has only a government slot. The two other districts, `district_cosmogenesis_world_science` and `district_cosmogenesis_world_logic`, use `slot_empty`, whose `potential` is always false. The proposed layout for this case has a center and two district tabs with construction controls. Decide whether to hide City Zones when the main district has no secondary slots at all. The base game's `district_crashed_slaver_ship` also has a government slot only. |

Sources in the game installation are `common/districts/00_special_districts.txt`, `00_urban_districts.txt`, `01_arcology_districts.txt`, `02_rural_districts.txt`, `04_ringworld_districts.txt`, `05_wilderness_districts.txt` and `common/zone_slots/00_zone_slots.txt`. The numbers and short labels are proposed by CCV. The sketch uses 6 and 8 building slots per row for the width comparison.

## Habitat and arkship in the earlier layout

This is the layout before the redesign. The positions refer to the former strip with separate city tabs. The district and specialization mappings are reference material for the special colony discussion.

On special colonies, each of the three district positions can hold a local equivalent. The label identifies the district that the tab opens. On a habitat, the three positions hold Reactor Districts (`district_hab_energy`), Astro-Mining Bays (`district_hab_mining`) and Research Districts (`district_hab_science`). The third district tab, fifth overall, is labelled Research. An ordinary planet uses that position for Agriculture.

| Position | Arkship tab | District and contents |
|---|---|---|
| 1 | City Center | Habitation Decks (`district_ark_city`), district controls and the government zone with its buildings |
| 2 | City Zones | Secondary zones of the Habitation Decks and their buildings |
| 3 | Reactor Arrays | `district_ark_generator` |
| 4 | Ordnance Engineering or Service Districts | `district_ark_military` or `district_ark_forever_cruise`, depending on the state of Forever Cruise |
| 5 | Arkship Decks | `district_ark_basic` |

For an empire with `origin_forever_cruise`, the fourth tab opens Service Districts until the empire gains the `forever_cruise_over` flag. After the cruise ends, and for empires with other origins, the same tab opens Ordnance Engineering. Both districts share one position in the strip.

## How the BPV policy works

The inspected installation is version 1.6.9, Workshop item `3824868657`, for `v4.6.*`. The empire-wide policy offers 2, 3 or 4 secondary zones in addition to the government zone with the shipped district layout. [BPV Reborn – All-in-One](https://steamcommunity.com/sharedfiles/filedetails/?id=3824868657)

| File inside BPV | Behaviour in the code |
|---|---|
| `common/policies/bpvr_city_zones_policy.txt` | Options 2 and 3 set distinct `policy_flags`. Option 4 has no restricting flag. |
| `common/inline_scripts/districts/bpvr_aio_zone_slots.txt` | The district declares a government slot and four secondary slots in advance. |
| `common/scripted_triggers/bpvr_city_zones_triggers.txt`, `common/zone_slots/bpvr_extra_zone_slots.txt` | Slots three and four have separate IDs. Their `potential` and `unlock` conditions use triggers to check the owner's policy. Other unlock conditions still apply, including capital requirements where present. |
| `common/zones/`, `common/defines/zz_bpv_zone_slots_override.txt` | Buildings per zone are configured separately. The zone count policy leaves that capacity unchanged. |
| `interface/zzzz_planet_view.gui`, `interface/zzzz_bpvr_giga_gui_birch_districts_uiod.gui` | Both files set `@ROW_FACTOR = 1`. The card and grid dimensions use this parameter. Switching between the single- and double-row layouts requires editing the GUI files. |

MZBS could use this approach to switch the number of available zones within a predefined maximum. The current arkship preset uses the same `slot_ark_city_02` for several positions. To gate positions separately, their conditions must distinguish them, for example through separate slot types for groups sharing a threshold. CCV could display the available zones in one scrollable layout. Changing the number of columns in the running game remains a separate technical question. [Current MZBS slot list](../../PIF_MZBS/common/inline_scripts/pif/districts/district_ark_city/zone_slots.txt)

## In-game checks

- In a copy of a save, occupy the fourth zone and build in it. Change the policy from 4 to 2 and back to 4. Check the zone, the building, its operation and what persists after saving and reloading. The policy code does not establish what happens to an occupied slot when the limit decreases.
- For CCV, verify that the stock controls operate on the selected district's buildings and construction. Separately test whether the open view can change the number of columns while keeping click targets aligned. The draft sketch demonstrates grid widths. In-game behaviour is still untested.
