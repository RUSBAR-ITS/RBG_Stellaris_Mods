# RB_ST 1.0.4 — Vivarium capacity limit

## Contents

- [Scope](#scope)
- [Checks](#checks)

## Scope

For Stellaris 4.6.2 (`v4.6.*`), raise the Vivarium capacity limit from 1,000 to 100,000 for all empires whether the “Switch to a Planned Economy” edict is active or inactive. [Русская версия](TZ_VIVARIUM_RU.md)

| Setting | Value | File under RB_ST/mod/common |
|---|---:|---|
| `NGameplay.MAX_VIVARIUM_CAPACITY` | 100000 | `defines/rb_st_vivarium.txt` |
| `@max_vivarium_capacity` | 100000 | `scripted_variables/000_rb_st_vivarium.txt` |

Keep the standard `get_vivarium_capacity` calculation and the Grand Archive's contribution of 250 capacity. Actual capacity still depends on structures and modifiers. Leave TCTE, fleet limits and installed game files unchanged.

Update both RB_ST descriptors to 1.0.4, the changelog and the list of affected game files in Russian and English.

## Checks

- Verify both values, the variable file's ordering before `07_scripted_variables_grand_archive.txt`, both descriptor versions and the original Grand Archive contribution. Test calculated capacities of 250, 1,500, 100,000 and 100,001. Expect 250, 1,500, 100,000 and 100,000 respectively.
- After restarting the game, check capacity above 1,000, available slots and the 100,000 limit with sufficient bonuses. Compare capacity before and after toggling the edict. Check the error log.
