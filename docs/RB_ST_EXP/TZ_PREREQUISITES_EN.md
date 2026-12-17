# RB_ST_EXP 0.0.2 — Hiding sections after a technology grant

## Contents

- [Objective](#objective)
- [One-time edict](#one-time-edict)
- [Sections and expected results](#sections-and-expected-results)
- [Checks](#checks)

## Objective

Test whether granting a single technology in Stellaris 4.6.2 (`v4.6.*`) can both unlock a new section and remove a previously available section from the picker on the same `corvette` hull. [Русская версия](TZ_PREREQUISITES_RU.md)

In the [first experiment](TZ_EN.md), the engine rejected `potential` and `potential_country` at section level. A vanilla section in `common/section_templates/other.txt`, lines 286–298, uses nested `OR` and `AND` inside `prerequisites`. Support for negation needs a separate test.

Test removal on copies of the Interceptor. Keep both stock sections available for comparison. Replacing the original definitions and testing the associated events require a separate decision after a successful experiment. Leave the main RB_ST mod, playset and saves untouched.

## One-time edict

Replace the 0.0.1 toggle with the free, one-time edict `rb_st_exp_test_sections` named “RB_ST_EXP — Test section prerequisites”. Only human players without `rb_st_exp_soviet_technology` can see the edict. Its description must warn that the choice is permanent in this campaign.

On activation, grant the country the technology with `give_technology`. The edict should disappear after the grant. Exclude the technology from starting grants and ordinary research. It provides no bonuses and serves only to test section availability. Remove the old `rb_st_exp_sections` flag and cancellation effects. Repeat the experiment by loading the pre-edict save.

## Sections and expected results

Keep EXP 0 and remove the old A, B and C probes. Place each new check in a separate `rb_st_exp_*.txt` file. All five test sections use the Interceptor's `mid` position, model, slots and cost, with an AI selection weight of 0. All section keys start with `RB_ST_EXP_CORVETTE_`.

In the table, T stands for `rb_st_exp_soviet_technology`, C for `tech_corvettes` and B for `tech_battleships`. Use the full technology identifiers in game files. Choose an empire that has researched corvettes and has yet to research battleships. This makes the results of `NOR` and `NAND` depend only on T.

| Label | Contents of `prerequisites` | Before the edict | After the edict |
| --- | --- | --- | --- |
| EXP 0 | No requirement | Visible | Visible |
| EXP + | T | Hidden | Visible |
| EXP NOT | `NOT = { T }` | Visible | Hidden |
| EXP NOR | `NOR = { T B }` | Visible | Hidden |
| EXP NAND | `NAND = { T C }` | Visible | Hidden |

B and C are test inputs only. For a standard empire, C is a starting technology and B requires cruisers (`common/technology/00_eng_tech.txt`, lines 23–33 and 177–183). Having battleship technology during the experiment would invalidate the EXP NOR result.

## Checks

Before launch, verify version 0.0.2 in both descriptors, the launcher path, file syntax, key uniqueness, English and Russian localisation, section layout, the exact table conditions and the single technology grant. Confirm removal of the old checks and flag and the absence of vanilla overrides. Update the changelog and affected objects list in both languages.

The user runs a separate new campaign with standard corvettes and only RB_ST_EXP enabled.

1. While paused, open the section picker for a new corvette. Record the visible labels. Save before activating the edict.
2. Close the designer, activate the edict and check that it disappears. Reopen the section picker for a new corvette. Record the labels and save to a different file.
3. Confirm that EXP + can be selected and saved in a design. If the list has not refreshed, check after a day and after loading the second save. Record when any change occurs.
4. Compare the player country's technologies in both saves, including C and B. Check `logs/error.log` for each section file.

An operator passes if its section is visible before T and disappears after the grant, both EXP 0 and EXP + behave correctly and the engine reports no parsing errors for that condition. Record refresh delays separately. A parser error rules out the tested form even if the visible result matches expectations. If a control or grant fails, visibility alone is inconclusive. Success on the copies would justify a test on the original vanilla sections.
