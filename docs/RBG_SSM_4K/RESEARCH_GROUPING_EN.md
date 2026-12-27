# SSM 4K — grouping orders under Templates

## Contents

- [Conclusion](#conclusion)
- [How the game selects a group](#how-the-game-selects-a-group)
- [Two orders on one hull](#two-orders-on-one-hull)
- [Two special groups](#two-special-groups)
- [Decision](#decision)

[Русский](RESEARCH_GROUPING_RU.md) · [Original screenshot analysis](RESEARCH_DEFENSE_LIST_EN.md) · [Specification 0.0.24](TZ_AUTO_DESIGNS_EN.md)

## Conclusion

The goal is one collapsible Templates group with independent visibility, quotes and purchases for each saved slot. None of the three native list mechanisms examined so far meets all these conditions without side effects. The shared group was rejected. This investigation is closed.

| Approach | Grouping | Limitation |
|---|---|---|
| Multiple designs of one regular hull | One arrow, title set through `_plural` | Shared hull conditions and speed modifier |
| Separate hulls with `is_civilian = yes` | One civilian group | Shared title with the shipyard |
| Separate space fauna hulls with a common `ship_category` | A group with a custom title | Fauna flag also affects events and icon selection |

The investigation covered the installed Stellaris 4.6.2 (9281), SSM 4K 0.0.23 and its synthetic model. Addresses are relative to the start of the executable image for this game build. Public definitions of the [platform](https://qunxing.huijiwiki.com/wiki/Data%3AShip_sizes/military_station_small.json) and [construction ship](https://qunxing.huijiwiki.com/wiki/Data%3AShip_sizes/constructor.json) provide a comparison with the game files. Grouping conclusions come from the local UI handler. No modified hulls were tested in game.

## How the game selects a group

1. While enumerating the owner's designs, `0x16C12C0` checks design availability via `0xF3C220`. For a regular design, `0xE4AB50` reads `potential_construction` from the hull. Localization alone cannot change the number of groups.
2. At `0x16BFD30` the game checks the civilian flag first. The branch at `0x16BFE20` handles fauna by category. For other designs `0x16BFEB5` compares the hull types themselves. Matching hulls share a heading, with each design retaining a separate row.
3. When creating the header, `0x16BF920` selects the view for that group. A regular heading uses the `_plural` form. The fauna collapse condition at `0x174C050` compares categories. The civilian one at `0x174BE20` checks the civilian flag.

Matching `class = shipclass_military_station`, `construction_type = starbase_defenses` and title text therefore leave our ten hulls in separate groups. The fields `ship_category` and `resources.category` serve different purposes.

## Two orders on one hull

The [SSM model](../../Instruments/RBG_SSM/check.py) used an empty citadel with available slots and no bonuses. Slot 01 requested one shipyard and slot 02 requested three. Both visibility boxes were checked. A shipyard costs 50 alloys and takes 180 days in `common/starbase_modules/00_starbase_modules.txt`.

| Slot | Alloys | Days | Required speed adjustment at base speed 1 |
|---|---:|---:|---:|
| 01 | 50 | 180 | 119 |
| 02 | 150 | 540 | 39 |

Both editor quotes were verified. For 01 the model also confirmed the actual adjustment of 119. For 02 the reference value of 39 comes from the same formula, `21600 / days − 1`. The current build still blocks purchases of 02.

**Identity check.** Initially 01 was visible and available, while 02 was visible and disabled. In a copy of the model we changed the second design to hull 01, keeping the rules of 0.0.23. Both entries failed visibility. The first slot had two matches and the second had none. In another copy we removed 02 and the manual check restored exactly one 02. The model tests SSM scripts without simulating list rendering.

**Which distinctions can be preserved?**

- **Granting designs.** In `common/specialist_subject_perks/00_specialist_subject_perks.txt` the `bulwark_3_battlewright` effect marks `last_created_design` using `set_design_flag` and locates the design using `has_design_flag`. This suggests a way to track slots in the owner's collection. It would require replacing the hull count checks.
- **Listing and purchasing.** The platform purchase path at `0xC19940` rechecks the design and uses `0xF3C2F0` → `0xE4AD40` for `possible_construction`. Access to the current row's design flag from both hull conditions remains unconfirmed. Examples of `allow_buildable_trigger` in `common/global_ship_designs` concern empires. They do not demonstrate independent checks of free slots and order contents at a particular base.
- **Price.** The platform calculation at `0xC195B0` takes the design into account. Sections can have their own costs, as with `ION_CANNON_CORE` in `common/section_templates/starbase.txt`. SSM currently sets the price through the hull category and leaves sections unpriced. Passing different amounts for two bases through section categories needs a trial. A fixed section cost ignores existing shipyards.
- **Duration.** The defense row at `0x174D300` uses platform handlers. The code at `0xC19710` reads class speed and the hull type adjustment. The path `0xC198D0` → `0xDF4590` accounts for work and class speed. SSM's [calculation](../../Instruments/RBG_SSM/economy.py) sets the local modifier `shipsize_rbg_ssm_template_01_build_speed_mult`. All designs of the same hull at one base share that modifier. It cannot hold both 119 and 39 at once.
- **Completion.** The [SSM event](../../RBG_SSM_4K/mod/events/rbg_ssm_4k_orders.txt) identifies the slot using `is_ship_size`. A dedicated component could mark a finished ship for `has_component`. That marker alone would leave listing, payment and duration unresolved before construction.

**Could different sections help?** The file `common/component_templates/000_documentation.txt` describes an additive `build_time`. The section parser (`0x734CBD` → `0x734CE5`) reads an integer. No active examples were found in the vanilla sections and components examined. Its effect on platform construction time still requires an in-game test.

Even if each design has its own fixed work amount, the ratio of their durations remains constant across bases when both designs share the speed adjustment at each base. In the model we set targets of two and three shipyards and varied only the number of existing shipyards.

| Existing shipyards | Target 2, alloys / days | Target 3, alloys / days | Duration ratio |
|---|---:|---:|---:|
| 0 | 100 / 360 | 150 / 540 | 2 ∶ 3 |
| 1 | 50 / 180 | 100 / 360 | 1 ∶ 2 |

The model computed all four quotes. Sharing a hull would require varying work or speed **per design at each base**. Fixed section adjustments combined with one hull speed adjustment cannot provide that behavior.

## Two special groups

**Civilian designs.** The `is_civilian` parser at `0xE46F45` and the check at `0x16BFD30` use the same flag. Hulls can remain separate. However, `0x174BCA0` fills the `starbase_view_buildable_ship_list_civilians` heading with the shared key `civilians_ship_headers`, which refers to `OUTLINER_CIVILIAN_FLEETS`. The active Russian translation is “Корабли поддержки”. Globally renaming the first key would also change the shipyard list. The effect of the flag on defense platforms has not been tested in game.

**Space fauna.** The branch at `0x174BED0` uses the category key, so a dedicated category could give separate hulls a custom heading. However, `is_space_fauna_ship` sets the same flag that the ship trigger `is_space_fauna` checks (`0xE481C9`, `0x1BE6180`). The construction hooks in `common/on_actions/00_on_actions.txt` include the following events.

- `grand_archive.1030` in `events/origin_events_grand_archive.txt` adds ship size to `cloned_space_fauna_size_value`. The corresponding subtraction event 1031 is bound to `on_ship_destroyed_victim`. SSM removes its service ship via `delete_ship`. Automatic compensation remains unconfirmed.
- `grand_archive.9970` in `events/grand_archive_events.txt` can set the first cloning flag for a qualifying origin. Resetting the counter would leave that effect in place.
- The design row at `0x174A630` also checks category rarity. A regular icon frame cannot be guaranteed for this design.

Events and conditions were verified statically. Their order relative to platform deletion has not been tested in a running game. The risk of altering empire progress makes this approach unsuitable for a visual change.

## Decision

Keep ten separate hull types with their own headings, visibility flags and quotes. Retain the current grouping in Defenses.

The shared hull experiment and single active template option were dropped. The checks above document the research results.
