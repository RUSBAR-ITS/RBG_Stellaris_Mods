# RB_ST_EXP 0.0.9 — All Soviet sections

## Contents

- [Transfer](#transfer)
- [Checks](#checks)

## Transfer

Approved addendum to the [section specification](TZ_CORVETTE_SECTIONS_EN.md) for Stellaris 4.6.2 (`v4.6.*`). [Русская версия](TZ_ALL_SECTIONS_RU.md)

Transfer all 43 [RB_ST sections](../../Instruments/RB_ST_EXP_Sections/sources/RB_ST_1.0.4/common/section_templates/) to vanilla hulls. Retain both corvette sections and add 41. The inventory includes 2 corvette, 1 frigate, 6 destroyer, 9 cruiser, 10 battleship, 3 titan, 1 juggernaut, 6 defense platform, 1 ion cannon, 1 colossus and 1 section for each of the three deep space citadel stages. Only transfer the sections for the standard citadel hulls.

Preserve the original positions, models, mounts, costs, defensive slots and technology requirements. Require the existing edict technology `rb_st_exp_soviet_technology` on every variant and set AI weight to zero. Retain both platform sides. Change all 22 variants with 60 A to 80 A. Keep the rest, including the colossus, free of A slots. Keep vanilla sections available and preserve standard reactors, the [11 × 11 grid](TZ_SECTION_GRID_11_EN.md) and settings. Do not add hull copies, components, events or dependencies. Leave the main RB_ST mod and game files untouched.

Create a section generator with a profile and rules in `Instruments/RB_ST_EXP_Sections/` using the shared parser. Prefix keys with `RB_ST_EXP_`. In both languages color the full name red and reference the original key. Match the Russian adjective for Soviet to the gender and number of each name. Update the edict and technology descriptions, both descriptors, the changelog and the affected objects list.

## Checks

Before launch verify 43 unique keys, 13 types, positions, all 170 upper slots, lower grids, costs and localization. For the four variants with extra prerequisites, check the original condition in conjunction with the new technology. Check repeatable builds and unchanged interface and settings.

In the game, use available hulls to check the list before and after the edict, mixed vanilla and Soviet designs, both platform sides, the colossus, the juggernaut and citadels. Save and reopen designs and inspect `error.log`. To check the edict gate use a game without granting all technologies first.
