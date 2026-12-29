# SSM 4K 0.4.0 — optimizing editor and order scripts

## Contents

- [Measurements for 0.3.6](#measurements-for-036)
- [Optimizing order tooltip localization](#optimizing-order-tooltip-localization)
- [Calculating selected components](#calculating-selected-components)
- [Unreachable row and component combinations](#unreachable-row-and-component-combinations)
- [Shared functions](#shared-functions)
- [Purchase checks](#purchase-checks)
- [Protecting every template](#protecting-every-template)
- [Tests](#tests)

**Approved for the 4K 0.4.0 trial build.** [Русский](TZ_OPTIMIZATION_RU.md) · [Baseline build](README_EN.md#stations-036) · [Earlier memory study](RESEARCH_MEMORY_EN.md)

## Measurements for 0.3.6

All three 0.3.6 variants were inspected on 27 December 2026. The main build with RB_ST and reserves totals 39,231,369 bytes. The table lists file sizes on disk. Stellaris memory use needs separate measurements.

| File relative to `mod/` | Lines | Bytes |
|---|---:|---:|
| `common/scripted_loc/rbg_ssm_editor.txt` | 232,685 | 23,615,679 |
| `common/scripted_effects/rbg_ssm_4k_platform.txt` | 30,335 | 2,849,836 |
| `interface/rbg_ssm_4k_editor.gui` | 26,233 | 808,590 |
| `localisation/…/rbg_ssm_values_l_….yml` per language | 18,328 | 2,494,586 |
| `common/scripted_triggers/rbg_ssm_4k_economy.txt` | 18,088 | 574,393 |
| `common/button_effects/rbg_ssm_editor.txt` | 17,376 | 839,171 |
| `common/scripted_effects/rbg_ssm_4k_economy.txt` | 12,379 | 924,095 |
| `common/scripted_effects/rbg_ssm_4k_defense.txt` | 12,182 | 766,302 |

The 0.3.0 release contains 124,182 lines in `scripted_loc`. In 0.3.6, selecting equipment for order tooltip rows alone takes 113,280 lines and 14,508,446 bytes. Every possible row lists every code in its catalogue. Ten templates per station type account for 10 × (77² + 63² + 18²) = 102,220 choices plus 1,580 length checks. These are branches in the file. Hovering over an order uses the tooltip for that order.

## Optimizing order tooltip localization

**Show equipment in catalogue order without row numbers in the tooltip. Build in saved template order.** This also applies to [mixed orders](../../Instruments/RBG_SSM/defense.py#L665). Keep the existing composition visibility rules, defense display, price and duration.

1. At build time, the [tooltip generator](../../Instruments/RBG_SSM/economy.py#L79) uses only the catalogue of the station type associated with each [record](../../Instruments/RBG_SSM/families.py#L9). Generate direct references to the quantity variable and row key for each component code. Remove the position-by-code table and the length check for each position.
2. In game, check the saved quantity on the template owner once per code. A positive value displays a single row with the total target, including repeated modules. Zero returns `BLANK_STRING` without a line break. This lookup is independent of the editor draft.
3. For each visible row, retain the existing group key, name variant selection and calculation of the amount to build at the selected station. Show zero remaining for installed components. Show zero and the reason for locally skipped components. A zero remaining amount must leave a positive target visible.
4. Do not use `rN` or `lastN` to select tooltip rows. Preserve both fields, editing order, prerequisite checks, the purchase block for insufficient slots and the [installation sequence](../../Instruments/RBG_SSM/orders.py#L466).

For example, check `rbg_ssm_s1_qty3 > 0` for the trade hub in starbase template 01. On success, display `rbg_ssm_4k_tip_01_group3`. The group already contains the name `$sm_trading_hub$`, target `[This.Owner.rbg_ssm_s1_qty3]` and remaining amount `[This.rbg_ssm_4k_tip_01_due3]`. The number 3 identifies the trade hub regardless of its template position.

No verified mechanism in Stellaris 4.6.2 builds a variable name or localization key from another variable's runtime value. Lines 18 and 38 of the game file `events/000_how_to_use_variables_in_script.txt` explain direct references. Line 78 describes displaying values in text. Use script parameters and `$key$` references only for names known in advance.

| Station type | Empire records | Selection checks per template | Per 10 templates |
|---|---|---:|---:|
| Starbase | `s1`–`s10` | 77 | 770 |
| Orbital ring | `s11`–`s20` | 63 | 630 |
| Deep space citadel | `s21`–`s30` | 18 | 180 |

The 0.3.6 catalogues yield 1,580 row selection checks in the file across all 30 templates. Name variant and skip reason checks are separate. Estimated text savings are about 14.1 MB.

## Calculating selected components

Keep targets and construction order in the empire template. Store `due` in the station quote only for selected modules and buildings. For example, `rbg_ssm_s21_qty5` sets the target for component 5 in the first deep space citadel template. The variable `rbg_ssm_4k_q21_due5` holds the remaining amount at this citadel. Another citadel in the same system has its own quote.

1. Preserve [active order protection](../../Instruments/RBG_SSM/reserve.py#L115). When recalculation is allowed, clear the previous data for this slot on the station and its ship, including components removed from the template. Leave other slots and stations untouched.
2. For each valid template, check `qty > 0` against its station type catalogue. For a zero target, skip counting installed copies, evaluating local conditions for that item, computing its shortfall and writing `due`. Keep template integrity checks, total slot occupancy, dependencies and conflicts with installed components.
3. For each selected code, compute the [remaining amount](../../Instruments/RBG_SSM/orders.py#L55) using installed counts and local restrictions. When preparing a quote, store the result on the station and copy it to its ship for tooltips. Record an explicit zero for both met targets and local skips. Retain the skip reason in the tooltip. Include only eligible additions in the [four totals](../../Instruments/RBG_SSM/economy.py#L21). Calculate base cost, adjusted cost, base time and adjusted time separately.
4. In `same_plan`, check that the order quote exists and compare its contents against the table before purchase and installation. Use the station as the source of truth. Check for `due` with `is_variable_set` before reading its value.

| Template target | Station `due` | Action |
|---|---|---|
| Zero | Absent | Skip the code |
| Positive | Absent | Quote is stale |
| Zero | Present, including zero | Quote is stale |
| Positive | Present, including zero | Compare with the current shortfall |

Block a mismatched purchase until recalculation. After payment, retain the existing stale order check and the exception for empire-unique buildings. Skip a paid unique building if its limit has since been reached. A newly freed limit must never grant an unpaid building. Before installation, freeze the verified amounts for selected items and apply them in template order. Avoid reading absent `due` fields during delivery and final checks. Defense calculation rules stay unchanged.

## Unreachable row and component combinations

At build time, derive bounds for each code from the [full station catalogues](../../Instruments/RBG_SSM/equipment.py#L107). Omit only cases beyond these bounds from `scripted_loc`. Keep interface rows, components and in-game eligibility rules intact. Add no runtime checks and do not tighten the bounds based on combinations of technologies, ethics or mutually exclusive components.

**Catalogue.** For [names and icons](../../Instruments/RBG_SSM/panel.py#L104), count module and building positions separately, starting at one. [Filtering](../../Instruments/RBG_SSM/orders.py#L384) preserves order and can only move an item upward. Keep rows from the first through the item's position in the full list. For shared items, use the highest position across all applicable station types.

| Component | Code | Catalogue rows in 0.3.6 | Rows retained |
|---|---:|---:|---:|
| Amoeba Flagella Hangars | 78 | 1–22 | 1 |
| Orbital Beastport | 83 | 1–22 | 1–6 |
| Orbital Shipyard | 92 | 1–22 | 1–15 |
| Orbital Embassy Complex | 100 | 1–55 | 1–32 |

**Template composition.** Players can reorder groups. For [names and icons](../../Instruments/RBG_SSM/panel.py#L142) and [requirement explanations](../../Instruments/RBG_SSM/panel.py#L213), retain all rows up to the largest group count among station types supporting the code. Repeated modules occupy one row. In 0.3.6 the limits are 77 groups per starbase, 63 per ring and 18 per deep space citadel. Exclude the 36 ring-only codes from rows 64–77. All 18 deep space citadel buildings also appear in the starbase catalogue, so retain rows 1–77 for them.

Using `common/scripted_loc/rbg_ssm_editor.txt` from 0.3.6, this removes 450 module catalogue cases (225 × 2), 666 building catalogue cases (333 × 2) and 1,512 template composition cases (36 × 14 × 3). The total is **2,628 checks or 331,692 bytes of text**. This estimates the reduction in file size with the existing line format. Measure RAM usage separately.

## Shared functions

Update the `Instruments/RBG_SSM` generator for `--4k --stations` trial builds targeting Stellaris `v4.6.*`. Keep release 0.3.0, regular SSM, platform and cannon pricing, interface layout and the empire template record format unchanged.

1. Extract 385 equipment and 219 defense [button actions](../../Instruments/RBG_SSM/build.py#L65) into seven effects with a row parameter. Use one move effect with a `-1` or `+1` offset for up and down. Preserve individual GUI bindings, `potential`, `allow`, tooltips, click-time checks, scopes, locks and total updates. Leave other buttons unchanged.
2. Share identical parts of the 30 quotes in the [order calculation](../../Instruments/RBG_SSM/economy.py#L168). Retain station type selection, reserve protection and the `rbg_ssm_4k_df_quote` call between clearing and populating data. Mirror the data to the ship according to the selected component rules.
3. Apply `optimize_memory` to new shared effects and triggers. Keep button effect call depth at or below four. Add no intermediate events, persistent variables or periodic recalculations.

## Purchase checks

In all three 0.3.6 variants, the [purchase conditions](../../Instruments/RBG_SSM/economy.py#L322) for the 30 orders match after substituting the record number and two-digit suffix. Both branches of each order contain identical [stockpile checks](../../Instruments/RBG_SSM/economy.py#L303). This gives 30 × 2 × 11 = 660 comparisons in the file. Only the selected branch runs for a purchase.

1. Keep all 30 service designs. Each calls one shared trigger `rbg_ssm_4k_purchase` with parameters `SLOT` and `ID`. For template 01, pass `1` and `01` for a starbase, `11` and `11` for a ring, and `21` and `21` for a deep space citadel. Check the station type before selecting the branch.
2. Retain the [common requirements](../../Instruments/RBG_SSM/orders.py#L309), including [record integrity](../../Instruments/RBG_SSM/orders.py#L87), dependencies, occupied slots and available space. For equipment alone, verify price and duration with current bonuses. For orders with defenses, including mixed orders, verify the defense quote is current and check designs and capacity. In both branches, retain `same_plan`, queue modifier checks, tooltip order and failure reasons. Remove a duplicate record check only if these conditions and messages are preserved.
3. Use a single block of 11 comparisons after the branch. For each positive amount, compare the owner's current stock with the station's final quote. Skip the comparison for absent or zero amounts. Keep an individual tooltip for each missing resource. Check stocks at purchase even after a recalculation. The native queue handles payment.

## Protecting every template

In the main 4K trial, extend the [refundable reserve](RESEARCH_TEMPLATE_LOCK_EN.md#conclusion) from [six records](TZ_RING_CITADEL_EN.md#L35) to all 30. For each empire, protect slots 01–10 independently for starbases, orbital rings and deep space citadels. All levels of the same station type share one set. Keep both `--no-reserve` variants free of service resources and locks.

1. Assign one resource per record, `rbg_ssm_4k_reserve_1` … `rbg_ssm_4k_reserve_30`. At [initial allocation](../../Instruments/RBG_SSM/reserve.py#L68), give each of the ten slots per type 1,000,000 units. Reopening the editor, recalculating and reloading a save must preserve outstanding reservations.
2. The native queue charges one unit of the corresponding reserve per order, regardless of its contents. The queue refunds it on cancellation. On [completion](../../Instruments/RBG_SSM/reserve.py#L124), SSM returns it to the payer, including when installation is rejected. Prevent duplicate refunds and credit to a new owner.
3. While any order for the record remains queued, block changes to equipment, defenses, order and visibility. Prevent saving, including from a draft opened before the purchase. Allow viewing, switching templates and ordering the same slot on another station of the same type. Recalculating on another station must preserve the first station's paid quote. Unlock the record when the last unit is returned. Keep other slots and station types independent.
4. Extend the [lock icon and labels](TZ_RESERVE_UI_EN.md#artwork-and-labels) to every slot in RU and EN. Retain the reserve in the native tooltip. Exclude it from the four SSM totals, resource shortages, trade and regular platform and cannon designs.

## Tests

- In all three builds, compare retained row and code combinations with the full catalogues. For each code, check the first and last eligible rows and the absence of cases above the upper bound. Keep both building catalogue rows for Crew Quarters, which is second on starbases and first on rings and deep space citadels. In template composition, retain the Orbital Shipyard (code 92) name, icon and explanation at row 63 and exclude them from row 64. Keep all three for Crew Quarters at row 77.
- In game, verify names and icons in both languages after filtering the catalogue and reordering groups. Check that requirement explanations match the selected components. The module list on a deep space citadel must stay empty.
- Test all four combinations of target and `due` presence, including zero remaining. Between quote and purchase, add or remove a row, build part of the target manually and change a local restriction. Verify cleanup on recalculation, independent stations in one system, protection of paid orders, both changes to a unique building limit and no reads of undefined variables.
- In `autosave_2210.07.01.sav`, the `s21` quote across three deep space citadels contained 678 `due` fields (3 × 2 × 113). Of these, 636 correspond to codes absent from the template and are zero. The same six sets should contain 42 fields (3 × 2 × 7) after optimization, including zeroes for selected components. Compare all four totals, purchased items and installation order with 0.3.6.

- For each template, compare the code and target pairs from saved rows with those selected by positive `qty` values. When the equipment list is visible, its group count must equal `n` and the target sum must equal `used`. Verify RU and EN for duplicates, empty lines and missing skip reasons. Reordering valid template groups must leave tooltip order unchanged and change installation order accordingly.
- Pre-implementation checks used saved data. In `TEST-1.sav`, both methods returned 37 groups totaling 172 units of equipment for `s1` and 35 totaling 143 for `s11`. In `autosave_2210.07.01.sav`, both returned 7 groups totaling 7 for `s21`. These measurements cover composition data. Verify in-game rendering after the build.

- Build [three variants](../../Instruments/RBG_SSM/README_EN.md#stations-040) in separate `TMP/RBG_SSM/4k/stations_040*` directories. Compare each to its 0.3.6 counterpart by size, branch count and call depth. Verify parsing, references and RU and EN keys. Compare commands and conditions after parameter substitution for all 604 actions. For all 30 orders, compare results under the new `due` storage rules.
- Cover all catalogues and template numbers, empty and full lists, reordering, repeated modules, installed and skipped items. For equipment, defense and mixed orders, compare purchase decisions and tooltips with 0.3.6 under stale quotes, invalid compositions and stock changes after quoting. Test a zero cost for one resource, exact stock and a shortage of each of the 11 resources. The shared trigger must contain 11 stockpile comparisons. Verify payment, installation and notification.
- Extend the [reserve test](../../Instruments/RBG_SSM/check_stations.py#L649) to all 30 records. Check initial stock, debit, locking, refund, icon and keys in both languages for each record. Test rejected installation, owner change and repeat events. Verify both variants without reserves have no service charge or lock.
- In game, order template 10 at two deep space citadels in the same system. Expect 999,998 units with both orders queued. Cancel one order, save and reload. At 999,999 the template must remain locked while citadel slot 09 and ring and starbase slots 10 remain editable. After the second order finishes, verify 1,000,000 units and restored editing. Repeat with the first order completed and the last one cancelled.
- In game, check composition and price tooltips on a starbase, an orbital ring and a deep space citadel, including two templates with the same components in different orders. Verify the actual sequence in the editor and during installation. Compare logs and private process memory with 0.3.6 using the same save and playset after the main menu stabilizes, after loading and after the same number of editor openings.
- After synthetic checks, connect the main 4K trial through the external `.mod` file. Keep playsets unchanged. The user performs in-game checks.
