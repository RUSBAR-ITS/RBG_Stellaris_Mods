# RBG_SSM_4K_REF — visual editor analysis for 0.4.0

## Contents

- [Main finding](#main-finding)
- [Window layout](#window-layout)
- [How one window works](#how-one-window-works)
- [Sources of size](#sources-of-size)
- [What can be shared](#what-can-be-shared)
- [Checks and limits](#checks-and-limits)

[Русский](RESEARCH_EDITOR_RU.md)

## Main finding

The [0.4.0 window](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui#L30) declares 2,589 `effectButtonType` controls. Four lists account for 2,532 of them (97.8%). Together they have space for 17 complete rows at the initial scroll position. Each potential position in the long lists has dedicated fields and visibility conditions. Both tabs use the same areas of the window, with separate sets of rows.

The [generator](../../Instruments/RBG_SSM/build.py#L177) emits even text labels as `effectButtonType`. Within the panel, 893 controls perform actions, 612 provide tooltips only and 1,084 have empty effects. Writing this layout by hand would retain all 2,589 controls. Savings depend on which fields, rows or handlers can be reused.

This study covers the [working release](../../RBG_SSM_4K/mod/descriptor.mod). The proposed alternatives have not been implemented.

## Window layout

The panel measures 1,440 × 1,944. Positions are relative to its top left. The tab columns show row positions multiplied by controls per row. These counts describe the layout for both tabs before visibility checks.

| Area | X, Y | Size | Full rows | Equipment | Defense | Total |
|---|---|---|---:|---:|---:|---:|
| [Modules or platforms](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui#L301) | 22, 203 | 684 × 468 | 4 | 22 × 3 | 73 × 3 | 285 |
| [Buildings or ion cannons](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui#L3396) | 727, 203 | 684 × 468 | 4 | 55 × 4 | 73 × 3 | 439 |
| [Template contents](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui#L8006) | 22, 797 | 1,397 × 585 | 5 | 77 × 11 | 73 × 7 | 1,358 |
| [Preview](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui#L21347) | 22, 1,440 | 1,397 × 245 | 4 | 77 × 3 | 73 × 3 | 450 |
| All lists | | | 17 | 1,364 | 1,168 | 2,532 |

Catalog and selection rows have a pitch of 117. Preview rows use about 61. Scrolling can leave some rows partially visible. Another 57 controls belong directly to the panel, including headings, navigation, tab switches, pending edit confirmation, totals and the checkbox for showing a template in the build menu. Native Cancel and Save options occupy a [separate container](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui#L26217) outside the `effectButtonType` count.

**Catalogs.** Before technology filters, the module and building limits are 22 and 55 for a starbase, 18 and 45 for a ring, and 0 and 18 for a deep space citadel. The citadel intentionally leaves the left side empty. Each building has two mutually exclusive checkbox states at one position. The 73 positions on each side of the defense tab represent layout capacity. The actual list depends on the empire’s designs.

**Selection.** One module type occupies one row even with multiple copies. An [equipment row](../../Instruments/RBG_SSM/panel.py#L136) reserves a background, number, icon, name, slot or range, minus, quantity, plus, two arrows and remove. Unique buildings hide the three quantity controls. A [defense row](../../Instruments/RBG_SSM/defense.py#L471) has a background, type, design name, minus, quantity, plus and remove.

**Totals.** The area below the preview shows base and adjusted cost and time for the current tab. The order covers both tabs. Sharing visual fields should preserve build order, calculations and template contents.

## How one window works

1. [Three entry buttons](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt#L1) select a starbase, ring or deep space citadel. They belong to the [station window](../../RBG_SSM_4K/mod/interface/zz_rbg_ssm_4k_starbase_view.gui#L262), bringing the SSM count to 2,592. All three paths open the same [country event](../../RBG_SSM_4K/mod/events/rbg_ssm_4k_editor.txt#L5) with `rbg_ssm_panel`.
2. [Startup](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_editor.txt#L18) prepares the reserve, loads the draft for the station family and restores the template number. Slots 01–10 map to storage ranges 1–10, 11–20 and 21–30. All 30 templates share one layout. [Preview](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_plan.txt#L1825) records the station and, for a ring, the planet.
3. [Tab buttons](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt#L67) switch the `rbg_ssm_4k_df_tab` flag. On each control, `potential` governs visibility, `allow` permits clicks and `effect` performs an action or supplies a tooltip. Recalculate updates defense rates and the quote for the selected station.
4. For example, the [first row plus button](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt#L9470) checks the session, remaining room, component availability, addition rules and write access. It calls a [shared function](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_buttons.txt#L22) with `ROW = 1`. The function checks the lock, reads the code from `d_r1`, appends it to the draft and updates the quote. The next row has a different index and corresponding conditions.
5. Navigating away from a modified draft offers save, discard and stay. [Save](../../RBG_SSM_4K/mod/events/rbg_ssm_4k_editor.txt#L21) rechecks the session, edit and write permissions and equipment validity, then commits the template and updates the quote. Cancel ends the session without committing.

## Sources of size

| 0.4.0 file | Lines | Repeated content |
|---|---:|---|
| [Layout](../../RBG_SSM_4K/mod/interface/rbg_ssm_4k_editor.gui) | 26,233 | Coordinates, styling and handler references per position |
| [Handlers](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt) | 17,376 | Visibility and availability conditions, tooltips and calls with row numbers |
| [Text selection](../../RBG_SSM_4K/mod/common/scripted_loc/rbg_ssm_editor.txt) | 129,417 | Order tooltips `rbg_ssm_4k_tip_*` account for 85,140. Another 25,977 cover 77 sets of three definitions for equipment icons, names and details |

Localization line counts include the separator up to the next `defined_text` block. Reducing the editor layout alone leaves the order tooltips untouched.

[Earlier research](../RBG_SSM_4K/RESEARCH_BUTTONS_EN.md) identified 774 duplicate definitions that could share references when all conditions and effects match. This separate option would reduce the number of handlers from 2,592 to 1,818 while retaining the entire layout.

**The selection list is the densest.** It has 612 direct controls. A nested equipment label layer adds 308, and a defense control layer adds 438. They scroll together. The [project check](../../Instruments/RBG_SSM/check.py#L105) counts one unit per control, another if `buttonText` is present and one per directly nested container. The left and right catalogs score 570 and 823. The selection scores 995 (612 + 381 + 2), its two layers 616 and 803, and the preview 900.

The `< 1024` threshold is a project precaution following a [crash investigation](../RBG_SSM_4K/TZ_GROUP_ROWS_EN.md#L15). The precise engine limit is unconfirmed. Flattening the selection layers would exceed the check. Shared handlers leave the score of 995 unchanged.

## What can be shared

Comparing [equipment](../../Instruments/RBG_SSM/panel.py#L194) and [defense](../../Instruments/RBG_SSM/defense.py#L514) in the preview revealed 219 control pairs with identical geometry and styling. The comparison excluded the identifier, action binding and text key. Three columns match in each of the first 73 rows. Only equipment uses rows 74–77.

| Column | X and width | Difference |
|---|---|---|
| Name | 11 and 698 | Component or ship design, each with a distinct tooltip |
| Target / Have / Remaining | 716 and 288 | Two sets of values, both controls ignore mouse input and have empty effects |
| Skip reason | 1,015 and 340 | Equipment has a detailed tooltip, defense has a status only |

**First experiment.** Test a shared field for the first row’s counts. [Equipment](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt#L15860) uses `d_total1 / d_have1 / d_due1`. [Defense](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt#L14546) uses `d_goal1 / 4k_df_view_have1 / 4k_df_view_due1`. The common `rbg_ssm_` prefix is omitted. The visibility check must use the active list length (`d_n` or `d_arms`). Text should read only the corresponding draft. Simply deleting either binding would lose the other tab’s values.

If no extra controls are required, sharing the count column across 73 pairs would reduce the preview from 450 to 377 controls, the container score from 900 to 754 and the panel from 2,589 to 2,516. Sharing all three columns could theoretically leave 231 preview controls and 2,370 in the panel. Both options require comparing the additional localization and checking tab switches. The largest list, template contents, would remain unchanged.

To substantially reduce the selection list, a separate investigation could test whether a visible row can receive a different index during scrolling and pass it to the action. The current implementation fixes the index at generation time. Runtime rebinding in the game remains unverified.

## Checks and limits

The project parser read the layout. For each station, the [station model](../../Instruments/RBG_SSM/check_stations.py) opened an empty template, added one component (`shipyard`, `orbital_ring_habitation` or `listening_post`), then one platform and one cannon design. The scenarios covered returning to equipment, requesting a new template with pending edits, staying and cancelling.

In each cell, the first number counts controls passing `potential`. The second counts those that fit vertically at the initial scroll position. The model used a test set of technologies and designs. Actual counts depend on the campaign.

| Station | Empty template | One component | Defense | Return | Confirmation |
|---|---:|---:|---:|---:|---:|
| Citadel level starbase | 96 / 51 | 110 / 65 | 55 / 55 | 110 / 65 | 6 / 6 |
| Orbital ring III | 87 / 51 | 101 / 65 | 55 / 55 | 101 / 65 | 6 / 6 |
| Deep space citadel III | 36 / 36 | 47 / 47 | 55 / 55 | 47 / 47 | 6 / 6 |

On each station, switching tabs hid the first row of the other tab. Checks also covered geometry, 219 field pairs and the empty effects on both count fields in all 73 pairs.

Stellaris was not launched. These figures describe file structure and visibility conditions. Memory use, opening time and rendering require separate in-game measurements. A future experiment should cover distinct counts per tab, an empty tab alongside a populated one, final rows 73–77, scrolling in both directions, tooltips and log checks for missing variable reads.
