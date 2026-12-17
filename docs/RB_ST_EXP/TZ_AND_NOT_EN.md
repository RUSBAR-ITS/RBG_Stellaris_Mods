# RB_ST_EXP 0.0.3 — Testing NOT inside AND

## Contents

- [Objective](#objective)
- [Section conditions](#section-conditions)
- [Verification](#verification)

## Objective

Test in Stellaris 4.6.2 (`v4.6.*`) whether a standard corvette section can be visible while the empire has corvette technology and lacks the Soviet technology. Granting the latter should remove the section from the picker for new designs. [Русская версия](TZ_AND_NOT_RU.md)

In [experiment 0.0.2](TZ_PREREQUISITES_EN.md) the game read `NOT` directly inside `prerequisites` as a technology name. This time place `NOT` inside `AND`. Test two positions for `AND` itself — directly in the section requirements and nested inside `OR`. The second follows the structure of the vanilla example in `common/section_templates/other.txt`, lines 286–298. That example contains another `OR` inside `AND`. It does not establish support for `NOT`.

## Section conditions

Keep the one-time edict `rb_st_exp_test_sections`, test technology, EXP 0 and EXP + from version 0.0.2. Remove the top-level EXP NOT, EXP NOR and EXP NAND tests. Add two pairs of sections. Each pair tests one structure with and without a nested `NOT`.

In the table, C represents `tech_corvettes`, T represents `rb_st_exp_soviet_technology` and B represents `tech_battleships`. Use full keys in game files. Select a standard empire with C and without B. With B absent, the outer `OR` lets us test its nested `AND` under the same conditions as the first pair.

| Label | Contents of `prerequisites` | Before the edict | After the edict |
| --- | --- | --- | --- |
| EXP 0 | No requirement | Visible | Visible |
| EXP + | T | Hidden | Visible |
| EXP AND | `AND = { C T }` | Hidden | Visible |
| EXP AND NOT | `AND = { C NOT = { T } }` | Visible | Hidden |
| EXP OR AND | `OR = { B AND = { C T } }` | Hidden | Visible |
| EXP OR AND NOT | `OR = { B AND = { C NOT = { T } } }` | Visible | Hidden |

Use separate `rb_st_exp_*.txt` files and keys prefixed with `RB_ST_EXP_CORVETTE_`. Keep all settings of EXP 0 on all six sections except for their keys and requirements. Both original sections remain available. Leave the main RB_ST mod, game files, playset and saves untouched.

## Verification

Before launch, verify both descriptor versions and the launcher path. Check file parsing, key uniqueness, RU and EN localisation, section parity with EXP 0, expression nesting against the table and removal of the old tests. Update the bilingual changelog and affected objects list.

In a separate new campaign with only RB_ST_EXP enabled, the user compares the section list for a new corvette before and after the edict. Reopen the designer each time and make separate saves. Verify that the player has C, lacks B and gains T. If the list does not refresh, retry after a day and after loading the second save. Check `logs/error.log` for each file separately.

Evaluate the pairs independently. With EXP 0 and EXP + working, the positive variant must appear and its counterpart with `NOT` must disappear. Confirmation requires both transitions and no parsing errors for that pair. If the engine rejects `AND` itself, that pair cannot establish how it handles the nested `NOT`. If it accepts the control and reports `NOT` as an unknown technology, that form of negation fails.
