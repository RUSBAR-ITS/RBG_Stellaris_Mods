# RBG_SSM_4K — selecting defense designs

## Contents

- [Reasons for the change](#reasons-for-the-change)
- [List layout](#list-layout)
- [Names and calculations](#names-and-calculations)
- [Checks](#checks)
- [Corrections in 0.1.4](#corrections-in-014)

**Approved 0.1.3 specification** · [Русский](TZ_DEFENSE_LAYOUT_RU.md) · [0.1.2 specification](TZ_DEFENSE_EDITOR_EN.md)

## Reasons for the change

At Hamkad in 0.1.2 both top lists are empty, catalog names are blank and the composition shows the country name. The `logs/error.log` file records `Unknown property` for `GetName`, errors reading modifiers in `starbase`, attempts to read absent `have` values and clearing undefined references. According to `logs/script_documentation/localizations.log` a ship supports `GetDesignName`. In `TEST.sav` dated 2210.06.17 Hamkad has only the station itself. The empire has built units for all 12 platform designs and 1 cannon design.

## List layout

In SSM 4K for `v4.6.*`, align Defenses with the Equipment tab. Keep the window size, four scroll areas, wheel factor 16 and shared controls.

- Place the owner's design catalogs at the top. Show platforms on the left and ion cannons on the right. Each row shows a type icon, capacity per unit, design name and a plus button. Include designs with no units on this base.
- Show template composition in the middle with type, name, target quantity, minus, plus and remove controls. Selecting a design again increases the existing target.
- At the bottom, list each selected design with name, target, local count, shortfall and reason for skipping it. Below the table show the capacity change and a preview warning. Keep a limit of 73 distinct designs per template independent of the 300 equipment positions.

## Names and calculations

Keep the `design` reference. To display a name in the catalog, composition, calculation and tooltip, find an owned unit matching the design via `is_same_value`. Use the ship's `GetDesignName` after validating the reference. Repeat the search on refresh if the unit disappears. When no unit exists anywhere, show the type, number and “Name unavailable”. The number is only a label. If the design itself is missing, request reselection. Never create or rename ships.

Count units only in the selected base's fleet. Avoid reading unset variables and only clear existing targets. Eliminate direct `modifier:` reads in starbase scope. Test a projected limit using the station ship and owner. Explicitly mark an unknown limit when no reliable value is available. Show capacity before and after using weights 1 and 8. Keep the 0.1.2 preview rules for all 10 slots. Equipment-only purchases remain available. Defense payment and fulfillment remain disabled.

## Checks

Test geometry and load for the four lists, both languages, designs sharing a name, no existing unit, lost designs, canceling, saving, switching slots and disabled defense purchases. Model designs and ships separately. Check both SSM builds and compare the 4K trial to the distribution. Update the 4K launcher descriptor without changing the playset.

In game, check names and scrolling at Hamkad with zero local units. At Deneb compare the [example](TZ_DEFENSE_EDITOR_EN.md) with targets 13 and 10, shortfalls 3 and 2 and usage 154 → 173. Compare the projected limit with the native UI, hover with the editor closed, reload and test deleted and upgraded designs. Check the fresh log for the reported errors.

## Corrections in 0.1.4

In 0.1.3 both catalogs populated at Hamkad but names were missing. The Stellaris 4.6.2 log for December 26 recorded 84 parse failures for `value:rbg_ssm_4k_df_capacity_add`, 42 for `trigger:used_defense_platform_capacity_percent` and 126 warnings about a zero base.

Restore the approved sample lookup and design availability behavior. Use `NAND` to negate a conjunction. In this build `NOT` and `NOR` share a check (RVA `0x1AFC550`) while `NAND` uses `0x1AFCB70`. When the design reference exists but the sample is absent or has changed designs, search again. Count exact design references in the selected station's fleet only. Both formulas must start with `base = 0` and read the dynamic value via `add` before multiplication.

Correct the test model and reproduce the failures on 0.1.3. Check both variants, same-name designs, stale references, missing samples, 12 platform designs and 1 cannon design. At Hamkad use targets of 3, 4, 6 and 4 platforms and 4 cannons and expect 0 → 49 slots. At Deneb check the 154 → 173 example. Compare the trial and distribution and update the 4K launcher descriptor. Verify names, local counts, the limit at an occupied base and the fresh log in game. The limit stays unknown at an empty base. Defense price, duration and purchase remain outside this correction.
