# RB_ST_EXP 0.0.4 — Corvette sections, ship designer and base settings

## Contents

- [Objective](#objective)
- [Auxiliary slots across all Soviet sections](#auxiliary-slots-across-all-soviet-sections)
- [Edict and sections](#edict-and-sections)
- [Ship designer interface](#ship-designer-interface)
- [Base settings](#base-settings)
- [Power and spare slots](#power-and-spare-slots)
- [Verification](#verification)

## Objective

Approved specification for Stellaris 4.6.2 (`v4.6.*`). [Русская версия](TZ_CORVETTE_SECTIONS_RU.md)

Test Soviet corvette designs with a standard reactor while keeping the original `corvette` ship size and both standard sections. In RB_ST_EXP 0.0.4 both Soviet variants start with **10 small defensive slots and 80 auxiliary slots each**. Port the horizontally scrolling ship designer and the fleet, upgrade time and vivarium settings from RB_ST. These apply as soon as the mod loads. The edict unlocks only the additional sections.

## Auxiliary slots across all Soviet sections

When moving to vanilla hulls, add 20 auxiliary slots to each Soviet section variant that currently has 60. There are 22 such variants in the [RB_ST 1.0.4 section templates](../../Instruments/RB_ST_EXP_Sections/sources/RB_ST_1.0.4/common/section_templates/). The [hull profile](../../Instruments/RB_ST_Hulls/profile.json) defines slot placement. Sections with no auxiliary slots keep their layout, including the colossus. Defensive slot counts and upper mounts remain unchanged.

| Type | Auxiliary slot placement | Old → new A per section | Total A in a Soviet design |
|---|---|---:|---:|
| Corvette, frigate | Single section | 60 → 80 | 80 |
| Destroyer, cruiser, battleship, titan | Stern only | 60 → 80 | 80 |
| Juggernaut, ion cannon | Single section | 60 → 80 | 80 |
| Defense platform | Each of the two sides | 60 → 80 | 160 |
| Deep space citadel I, II or III | Core of the current stage | 60 → 80 | 80 |
| Colossus | Lower grid retains only 15 L | 0 → 0 | 0 |

The table defines the rule for all classes. Version 0.0.4 adds the two corvette sections. Account for the other classes when calculating the scroll range. For example, the juggernaut will have 35 L and 80 A, occupying 115 positions in 23 columns of five slots each.

## Edict and sections

In RB_ST_EXP, replace the six diagnostic sections from 0.0.3 with two Soviet sections. Keep the [one-time edict](../../RB_ST_EXP/mod/common/edicts/rb_st_exp_edicts.txt) that grants the player the [internal technology](../../RB_ST_EXP/mod/common/technology/rb_st_exp_technology.txt) `rb_st_exp_soviet_technology`. Both new sections require this technology in `prerequisites`. The two standard sections remain available throughout the campaign. Enacting the edict permanently expands the selection to four.

| Source key in `common/section_templates/corvette.txt` | English localisation | Upper slots |
|---|---|---|
| `CORVETTE_MID_S3` | `§RSoviet $CORVETTE_MID_S3$§!` | 3 S |
| `CORVETTE_MID_S2PD1` | `§RSoviet $CORVETTE_MID_S2PD1$§!` | 1 P and 2 S |

Colour each Soviet section name red in full. Use `Советский` in Russian with the same references to the game’s section names. Update the edict and technology descriptions to explain permanent access. Keep the original model, `mid` position, mounts and cost of each section. Set AI weight to zero as in EXP +.

Use standard reactors, boosters and all other standard equipment. Preserve the original ship size, section and component definitions. Exclude the focus and event handlers for custom Soviet hulls, the citadel branch, its `rb_st_citadels.gfx` icon and PIF buildings. Leave the main RB_ST code, installed game files and saved games unchanged.

## Ship designer interface

Include a separate copy of [`interface/ship_designer.gui` from RB_ST](../../RB_ST/mod/interface/ship_designer.gui) in RB_ST_EXP. This is the only interface file the mod overrides at load time. Set both RB_ST_EXP descriptors to version `0.0.4`, `supported_version="v4.6.*"` and a single dependency on `UI Overhaul Dynamic`. Preserve the RB_ST_EXP name and local path. Test with UI Overhaul Dynamic followed by RB_ST_EXP, with the main RB_ST mod disabled.

Keep the spacing of 16 between sections, the three window widths, the section selector and independent horizontal scrolling with clipping for each section. Use `right_horizontal_slider_thick` from UI Overhaul Dynamic and the game's `GFX_invisible`. Name the background `rb_st_exp_section_scroll_background`. Keep both `weapon_slots` and `utility_slots` as direct children of `section_instance_entry`. Leave other windows and scrollbars unchanged.

Extend the lower grid range of a standard section from 19 to **25 columns**. Set `max_slots_horizontal = 25` only on `section_instance_entry/utility_slots`. Preserve `min_component_slots` at 5 × 5 and the original upper grid settings. At five rows, this range accommodates 125 positions per section. The corvette uses 18 columns for 90 positions. The section itself defines the actual slot count.

Following the [RB_ST calculation](../RB_ST/VANILLA_CHANGES_EN.md#ship-designer-interface), move the left boundary `(25 − 5) / 2 = 10` cell pitches to the left of the five-column reference. Keep `y = -21`.

| Cell pitch | X in RB_ST, 19 columns | X in RB_ST_EXP, 25 columns |
|---:|---:|---:|
| 44 | -308 | -440 |
| 49 | -343 | -490 |
| 56 | -392 | -560 |

## Base settings

Port the values from the RB_ST files into separate RB_ST_EXP files under `common/`. They apply to all empires before and after the edict. The caps limit the final values without granting additional capacity.

| Setting | Stellaris 4.6.2 | RB_ST_EXP | File |
|---|---:|---:|---|
| `NGameplay.COMMAND_LIMIT_MAX` | 1 000 | 8 000 | `defines/rb_st_exp_fleet_limits.txt` |
| `NGameplay.NAVAL_CAPACITY_MAX` | 9 999 | 80 000 | `defines/rb_st_exp_fleet_limits.txt` |
| `NEconomy.FLEET_UPGRADE_TIME_COST_MULT` | 0.50 | 0.01 | `defines/rb_st_exp_fleet_upgrade_time.txt` |
| `NGameplay.MAX_VIVARIUM_CAPACITY` | 1 000 | 100 000 | `defines/rb_st_exp_vivarium.txt` |
| `@max_vivarium_capacity` | 1 000 | 100 000 | `scripted_variables/000_rb_st_exp_vivarium.txt` |

The values 8,000 and 80,000 come from the [current RB_ST settings](../../RB_ST/mod/common/defines/rb_st_fleet_limits.txt). The entry for version 1.0.2 lists the earlier values of 5,000 and 40,000. Preserve the [upgrade time multiplier](../../RB_ST/mod/common/defines/rb_st_fleet_upgrade_time.txt), both [vivarium caps](../RB_ST/TZ_VIVARIUM_EN.md) and the standard capacity calculation with the Grand Archive contributing 250 slots.

## Power and spare slots

The seven corvette designs in the [Russian fleet tables](../game_docs/FLEET_TYPES_RU.md) have 34–39 of 60 auxiliary slots free with five reactor boosters fitted. The same loadouts will leave 54–59 of 80 slots free, or 44–49 of 80 with 15 boosters. These figures exclude later additions discussed in chat.

According to `common/scripted_variables/02_scripted_variables_component_cost.txt` and `common/component_templates/00_utilities_aux.txt`, the first reactor supplies 75 power and the first booster adds 20%. Assuming additive bonuses and no other modifiers, five boosters yield 150 power. Under the same assumptions the [double-output RB_ST reactor](../RB_ST/TZ_SOVIET_HULLS_EN.md#equipment) yields 300 with five boosters. A standard reactor reaches 300 with 15 boosters. This is a comparison point. The actual number of boosters depends on the power draw of the design.

## Verification

1. Before launch, check both descriptors, Russian and English localisation keys and references, access conditions and removal of the previous diagnostic variants. Check that both new sections have `small_utility_slots = 10` and `aux_utility_slots = 80`. Verify that the package adds no ship sizes or components. Update both language versions of the changelog and vanilla object inventory.
2. Compare the layout with RB_ST and check the scrollbar and grid bindings. At cell pitches of 44, 49 and 56, verify offsets and calculated widths for 4, 25, 90, 115 and 125 positions. Expect 5, 5, 18, 23 and 25 columns respectively. Check large layouts by calculation without adding new game objects.
3. Compare all five settings with the RB_ST code. Verify that the variable loads before `07_scripted_variables_grand_archive.txt`. For vivarium capacities of 250, 1,500, 100,000 and 100,001 before the cap, expect 250, 1,500, 100,000 and 100,000.
4. In game, the player checks the section picker before the edict, afterwards and after reloading. Verify that both new names are red, the original names retain their appearance and `error.log` contains no errors related to the mod.
5. Check standard corvette slots, both scroll limits on each Soviet section, the section selector and independent scrolling of adjacent sections. Test the wheel, buttons and dragging the thumb separately. Among the 90 lower positions, fit components in the first and last slots of each type, including the 80th auxiliary slot. Save and reopen the design to confirm the components persist.
6. Record the reactor tier, booster tier and count, spare power and remaining auxiliary slots. Compare five boosters with the number needed for the chosen loadout. Verify that the design can be built as a standard corvette.
7. With sufficient bonuses, check that the old fleet and vivarium caps can be exceeded. Compare the time for an identical upgrade with the base game. Confirm that enacting the edict leaves these settings unchanged.
