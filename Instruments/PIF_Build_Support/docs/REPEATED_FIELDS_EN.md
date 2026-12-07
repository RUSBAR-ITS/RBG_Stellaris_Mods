# Repeated fields in Stellaris v4.6.1

## Contents

- [Results](#results)
- [Engine analysis](#engine-analysis)
- [In-game controls](#in-game-controls)

## Results

Across the five PIF layers the builder reduces 424 groups of numeric or boolean assignments within individual blocks. Each group produces one field and one PIF setting. The counts include each use of an expanded vanilla inline script.

| Field and context | Cases | Result |
|---|---:|---|
| Numeric `mult` in a zone's `triggered_district_planet_modifier` | 215 | The last value sets the multiplier for the block. The last value in every pair is `0.2`. |
| `job_fe_archivist_add` in a zone's `triggered_district_planet_modifier` | 192 | All three contributions add together. An argument of 20 gives 60 before multipliers and district level. |
| `job_fe_archivist_add` in a building's `triggered_planet_modifier` | 16 | All three contributions add together before applying the block multiplier. |
| `auto_generate_description` at the top level of a job | 1 | The last flag sets the description mode. Both occurrences in `polytechnic_mentor` are `no`. |

In 111 further zone blocks an owner-scoped script value precedes `mult = 0.2`. There are 69 uses of `owner.value:hab_void_dweller_virtual_jobs` and 42 of `owner.value:hab_void_dweller_jobs`. The builder retains the expression and the following assignment in source order. The report counts these groups as `preserved_script_mult`.

Examples under the installed game's `common` directory include `inline_scripts/jobs/zone_researchers_add.txt` (lines 109–110, 162–163 and 478–480), `inline_scripts/jobs/researchers_add.txt` (49–51) and `pop_jobs/02_specialist_jobs.txt` (3746 and 3791).

Six other pairs occur in separate blocks with the same vanilla path. The original references `@special_district_jobs` and `@base_district_jobs` distinguish the two blocks in `district_resort`. For the remaining five pairs the builder appends the block's occurrence number to the variable name. A dependent mod can override each position independently.

| Object | Field | `_1` | `_2` |
|---|---|---:|---:|
| `building_augmentation_bazaars_branch` | `energy` | 5 | 3 |
| `building_augmentation_bazaars` | `energy` | 5 | 3 |
| `district_hab_energy` | `planet_housing_add` | 300 | 300 |
| `building_disinformation_center` | `planet_politicians_trade_produces_add` | 0.2 | 0.2 |
| `crisis_purge` | `factor` | 200 | 9999 |

## Engine analysis

The installed Windows build is `Corona Borealis v4.6.1 (25d2)`. Its `stellaris.exe` SHA-256 is `9b78ebc26d2a11e08a9d19bd158cae23e3b01797eb96505c775311f375948c8f`. Static inspection of the field readers and modifier application gives the results above. Addresses below are relative to this executable's image base (RVA).

- The numeric `mult` handler (`0x860411`) passes the same multiplier object for each occurrence. The number reader (`0x1D67A00`) writes an integer or decimal into the same destination. Reading `0.2` replaces the preceding value.
- In the value handler (`0x3E1C50`), a successful numeric read returns immediately after writing the numeric field. A previously parsed expression survives. At evaluation time (`0x3E4E90`), an existing expression selects the scoped evaluation path. Replacing the mixed pair with a single `0.2` would remove the owner lookup.
- The registered modifier reader (`0x2D3CD0`) appends an identifier and a value to a list. Block application (`0x2C93B0`) visits the list entries. When an identifier already exists in the accumulator, its next contribution is added, including when scaled (`0x2C8F30`, `0x2C9170`). The game's `script_documentation/modifiers.log` registers `job_fe_archivist_add` as a colony modifier.
- The `auto_generate_description` handler (`0x4A1BBB`) reads a boolean, clears the job's dedicated bit and writes the flag it has just read. Reversing `yes, no` to `no, yes` therefore changes the result.

## In-game controls

Run `python -B Instruments/PIF_Build_Support/tests/make_duplicate_probe.py` from the repository root. It prints a directory under `TMP/PIF_Build_Support/` containing four test mods and their `pif_probe_*.mod` launcher files. Copy the launcher files to the Stellaris user data directory's `mod` folder. Enable one variant per run and load the same original regular-empire save each time. Choose a colony with an active `zone_urban`, an operational `building_research_lab_1` and an available `clerk` job.

| Variant | Numeric `mult` values | Archivist contributions | `clerk` description flag |
|---|---|---|---|
| A | 2, 3 | 10, 20, 40 | yes, no |
| control_a | 3 | 70 | no |
| B | 3, 2 | 40, 20, 10 | no, yes |
| control_b | 2 | 70 | yes |

1. Select the colony. Use the following console command to record the initial modifier in the user data directory's `logs/game.log`.

   ```text
   effect export_modifier_to_variable = { modifier = job_fe_archivist_add variable = pif_probe_value } log = "PIF probe [This.pif_probe_value]"
   ```

2. Enter `effect set_planet_flag = pif_probe_mult`. Advance the same number of days to allow recalculation, then take another reading. The expected increase per district level with one such specialization is 300 in A and 200 in B. Compare changes from the initial reading.
3. Reload the original save before each further test. Repeat separately for the `pif_probe_zone_jobs` and `pif_probe_building_jobs` flags. Expect 70 per district level with one such specialization or 70 per active tier-one lab. Confirm that the corresponding control produces a nonzero change before comparing readings.
4. Compare the output description for the same `clerk` job in the UI. A should match control_a and B should match control_b. Confirm that the two control variants produce visibly different descriptions.

5. For the mixed multiplier, repeat the measurement with `pif_probe_scoped_mult`. A assigns `owner.value:hab_void_dweller_jobs` followed by `0.2`. B uses the reverse order. Control_a contains only the expression and control_b only `0.2`. Compare both readings to both controls. For a regular empire without the Void Dwellers bonus, the control increases are 100 and 20 per district level with one such specialization.

The user performs the in-game check. No in-game readings have been recorded yet.
