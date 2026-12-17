# RB_ST_EXP 0.0.1 — Corvette section availability test

## Contents

- [Objective](#objective)
- [Section references in the game](#section-references-in-the-game)
- [Edict and sections](#edict-and-sections)
- [Checks](#checks)
- [Interpreting the results](#interpreting-the-results)

## Objective

Test whether a country flag can reversibly control section availability in the ship designer in Stellaris 4.6.2 (`v4.6.*`) while retaining the vanilla `corvette` ship size. [Русская версия](TZ_RU.md)

The standalone mod and its folder are both named `RB_ST_EXP`. The package lives in `RB_ST_EXP/mod/`. It has its own descriptor and Russian and English localisation. During implementation, prepare the external launcher descriptor `RB_ST_EXP.mod`, a bilingual changelog and a bilingual list of affected game objects. The user manages the playset.

Keep the original sections, ship sizes, components, interface, predefined designs, events and the main RB_ST mod intact. The experiment excludes replacing vanilla sections, expanding slot counts, fixing cloaking generators and migrating saves.

## Section references in the game

The audit covered the 43 vanilla keys that RB_ST uses as the basis for its sections. Outside section definitions, the installed scripts contain 105 `template` assignments for 30 keys in 65 predefined designs across 14 files under `common/global_ship_designs/`. The scripts examined contain no direct references to the remaining 13 keys. Counts exclude comments and localisation strings.

| Section in `common/section_templates/corvette.txt` | Predefined designs | Decision |
| --- | ---: | --- |
| `CORVETTE_MID_S3`, Interceptor | 9 | Preserve the original key and slot layout. |
| `CORVETTE_MID_S2PD1`, Picket Ship | 0 | Keep available for comparison. |
| `CORVETTE_MID_M1S1` | 6 | Belongs to `frigate`. Exclude from this test. |

The audit found no direct event conditions on these 43 keys. Events depend on them indirectly when spawning ships by design name. For example, `events/anomaly_events_1.txt:2957` creates `NAME_Dagger` and `events/colony_events_3.txt:7788` creates `NAME_B_World_Corvette`. Both use the Interceptor in `common/global_ship_designs/event_ship_designs_general.txt:136` and `common/global_ship_designs/event_ship_designs_distant_stars.txt:1541`, respectively. The script search does not cover internal engine logic.

The 484 vanilla section definitions include 27 technology-based `prerequisites` blocks. None uses top-level `potential` or `potential_country`. The [CWTools schema](https://raw.githubusercontent.com/cwtools/cwtools-stellaris-config/master/config/common/section_templates.cwt) also omits these conditions for sections. Engine support remains an open question.

## Edict and sections

Add a free, indefinite, player-only edict `rb_st_exp_test_sections` named “RB_ST_EXP — Corvette section test”. It starts unchecked and stays listed when active. Checking the box sets the country flag `rb_st_exp_sections`. Unchecking it clears the flag. Leave `rb_st_soviet_tech` untouched because it controls vanilla hull availability in RB_ST.

Add four distinctly named sections for `corvette` in the `mid` slot. Each uses the vanilla Interceptor model, slots and cost. Set AI selection weight to zero. Place each section in a separate file prefixed with `rb_st_exp_` so log entries can identify the condition at fault.

| Label | Key | Flag check |
| --- | --- | --- |
| EXP 0 · Control | `RB_ST_EXP_CORVETTE_CONTROL` | Always available. |
| EXP A · potential | `RB_ST_EXP_CORVETTE_POTENTIAL` | `has_country_flag` directly inside `potential`. |
| EXP B · potential_country | `RB_ST_EXP_CORVETTE_COUNTRY` | `has_country_flag` directly inside `potential_country`, as on ship sizes. |
| EXP C · from | `RB_ST_EXP_CORVETTE_FROM` | `has_country_flag` in the `from` scope inside `potential`, as on components. |

## Checks

Before launch, verify descriptors, prefixes, key uniqueness, balanced braces, localisation parity, each section's ship size, position and slot layout, and matching flag setters and removers. Confirm the package contains no vanilla overrides.

The user starts a separate test campaign with standard corvettes and only RB_ST_EXP enabled. At each step, reopen the designer and the section picker for a new corvette. Make a separate test save to verify the player country's flag in `gamestate`. Record which labels are visible and any errors in `logs/error.log`.

| Step | Flag | Both vanilla sections and EXP 0 | Each working variant A, B or C |
| --- | --- | --- | --- |
| Initially off | Absent | Visible | Hidden |
| Enabled | Present | Visible | Visible |
| Disabled again | Absent | Visible | Hidden |

While the edict is enabled, try selecting an available variant and saving a design. After disabling it, check whether that design can still be opened. Assess the saved design and the new corvette section list separately. If the list fails to refresh, retry after a day passes and after reloading the test save, recording when the change took effect.

## Interpreting the results

A condition passes if the control works, the variant follows all three steps without a reload, the design can be saved and the variant produces no related errors. Record parser rejection, permanent visibility and permanent absence separately. A missing control or incorrect flag state makes the test inconclusive.

If none passes, the result only rules out the approaches tested. Discuss any other solution and integration into RB_ST separately.
