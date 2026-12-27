# SSM 4K — memory use in trial 0.2.2

## Contents

- [Directive coverage](#directive-coverage)
- [Repeated calculations](#repeated-calculations)
- [Resource shortage display](#resource-shortage-display)
- [Starbase data](#starbase-data)
- [Verification](#verification)

[Русский](RESEARCH_MEMORY_RU.md) · [Order log](RESEARCH_ORDER_LOG_EN.md)

## Directive coverage

The review on 27 December 2026 covered the connected `refinement_022/mod` with RB_ST and the reserve on Stellaris 4.6.2. The sizes below refer to file text. Measuring private process memory requires an in-game comparison.

The game's `common/scripted_effects/99_advanced_documentation.txt` describes `optimize_memory` for sharing repeated effect and trigger templates. It can reduce the precision of call locations in the error log. In the installed game's `common` directory, examples appeared only in `scripted_effects` and `scripted_triggers`.

The shared parser confirmed the directive on all 83 effects and 261 of 262 triggers. The [generator](../../Instruments/RBG_SSM/build.py#L373) inserts it into multiline 4K definitions. The one-line `rbg_ssm_catalog` occurs only in its own definition in this build. The button file references the session check 4,372 times and the defense draft effect 893 times. Both are marked. There is no evidence for inserting the directive inside buttons, text tables or numeric formulas.

## Repeated calculations

**Defense pricing is the first candidate for sharing.** The review compared complete command sequences in [option preparation](../../Instruments/RBG_SSM/platform_price.py#L54) and [selection by cost and power draw](../../Instruments/RBG_SSM/platform_price.py#L101). Preparation ends before the first `min_draw` reset. Each selection block starts with that reset and ends before the next reset or the start of `bound0` calculation.

| Build | Total blocks | Distinct | Repeated groups | Occurrences of those groups | Duplicate bytes before call overhead |
|---|---:|---:|---:|---:|---:|
| 4K with RB_ST, with or without reserve | 357 | 87 | 57 | 327 | 608,056 |
| 4K without RB_ST or reserve | 112 | 46 | 16 | 82 | 86,271 |

Each repeated block could become one parameterless scripted effect with `optimize_memory`. Preserve every call at its original position, in the same order and country scope. Share standard and Soviet branches only where the bodies are byte-identical. Allowing for names and calls, the expected reduction in the connected build is about 595,000 bytes. Check call depth and equivalence after expansion.

Editor visibility is a second candidate. The 2,587 buttons contain 574 distinct `potential` lines. Start with identical long conditions used by multiple controls in one row. Shared triggers must preserve `from`, session, tab and lock checks. Leave unique handlers alone.

## Resource shortage display

[Formatting shortages](../../Instruments/RBG_SSM/orders.py#L328) accounts for 4,277,810 of the 17,418,552 bytes in `common/scripted_loc/rbg_ssm_editor.txt`. Ten templates and ten resources use 1,500 definitions with 27,100 arithmetic checks. The template composition tooltip stays unchanged.

1. **Test direct display first.** The game's `common/scripted_loc/00_scripted_loc.txt` uses `defined_text` with a `value` field and parameters in `GetMinerVar1`. The game calls `[root.GetMinerVar1]` in `localisation/english/infernals_l_english.yml`. SSM would need 100 definitions based on the existing `rbg_ssm_4k_missing`, about 14,000 bytes. Test the starbase context, updates after stock changes while paused and five decimal places. The vanilla example leaves precision unconfirmed.
2. **If direct display rounds**, retain digit formatting. Return a blank string once at the start of digit selection when that position should be hidden. The game's `common/scripted_loc/000_example.txt` documents first-match selection with `random = no` and equal weights. For 1,300 positions one check would replace ten identical checks. This would remove about 1.24 MB of text. An offline model using hundred-thousandths returned identical strings for 366 values including 0, 0.00001, 4.75 and 100003.00005. These alternatives are mutually exclusive.

## Starbase data

After the editor closed, neither `TEST-1.sav` nor `TEST-2.sav` retained draft, catalog, price calculation or delivery variables with the checked prefixes `rbg_ssm_d_`, `rbg_ssm_4k_df_d_`, `rbg_ssm_4k_df_view_`, `rbg_ssm_4k_df_cat_`, `rbg_ssm_4k_pc_`, `rbg_ssm_4k_pcbase_` and `rbg_ssm_4k_job_`.

In `TEST-2.sav`, Khamkad has 273 numeric 4K variables on the starbase and 223 matching copies on its ship. The tooltip uses ship data. No direct reads of 58 defense copies were found in the text tables or localization. Before reducing [copying](../../Instruments/RBG_SSM/defense.py#L348), check indirect references and separate ship requirements from editor requirements. Preserve the starbase quote and paid order data.

## Verification

Compare the original and trial builds using the same save and playset. Measure Stellaris private memory after stabilization at the main menu, after loading and after identical sequences of opening the editor. Check all ten templates, both defense prices, RU and EN shortage text, locked orders, cancellation and completion. Inspect the logs. The investigation left the build and connection unchanged.
