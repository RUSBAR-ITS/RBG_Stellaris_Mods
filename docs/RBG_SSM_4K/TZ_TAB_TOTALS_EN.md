# RBG_SSM_4K 0.2.1 — tab and order totals

## Contents

- [Scope](#scope)
- [Interface behavior](#interface-behavior)
- [Khamkad example](#khamkad-example)
- [Checks](#checks)

**Approved for the trial build** · [Русский](TZ_TAB_TOTALS_RU.md) · [Combined order](TZ_PLATFORM_ORDER_EN.md) · [Consolidated specification](TZ_021_EN.md)

## Scope

In 0.2.0 Equipment shows its own subtotal and Defenses shows the entire template. In 0.2.1 separate the displayed totals. Keep the existing design selection, eligibility, discount, charging and construction rules. [Owner technologies](TZ_REFINEMENTS_EN.md#defense-rate-selection) determine the defense rates.

## Interface behavior

- On Equipment show base and adjusted cost and time for missing eligible modules and buildings only.
- On Defenses show the same four figures for missing eligible platforms and ion cannons only. Keep the capacity counter separate.
- On both tabs the totals tooltip shows the base and adjusted cost and time of the full current draft at the selected starbase. Keep the bonus explanations and cost breakdown. Changing a quantity on one tab updates the combined total and leaves the other tab's figures unchanged.
- In Defense Designs the tooltip describes the saved template. The queue receives one order with the full adjusted price and duration. Draft edits leave the saved order unchanged until saved.
- Show each tab's time in whole days assuming an empty queue. Round up for display. For the combined duration add the fractional adjusted times and round up once. Add costs separately per resource, retaining fractional amounts.
- Show zero totals for an empty or fully satisfied part. If defense pricing is incomplete, keep a warning in the defense estimate and the combined tooltip. The order stays blocked and the known equipment cost remains visible.

## Khamkad example

Reference [template 01](TZ_PLATFORM_ORDER_EN.md#template-01-at-khamkad) in `TEST-1.sav` with the original bonuses and an empty queue. The first table retains the 0.2.0 ordinary rates for comparison and checks without Soviet technology.

| Display | Base days | Adjusted days | Base alloys | Adjusted alloys | Adjusted minor artifacts |
|---|---:|---:|---:|---:|---:|
| Equipment | 32 760 | 11 | 16 950 | 9 992.5 | 1 523.75 |
| Defenses | 3 300 | 2 | 73 900 | 68 610 | 12 464 |
| Combined tooltip | 36 060 | 12 | 90 850 | 78 602.5 | 13 987.75 |

Equipment takes about 10.23429 days and defenses about 1.03059 days. The combined duration before rounding is about 11.265 days. The queue receives 12 days. All dark matter in this example goes to equipment.

In `TEST-1.sav` the player has researched `rb_st_soviet_technology`. For 0.2.1 with the same 23 missing platforms and 4 cannons, bonuses and equipment, expect the following figures.

| Display | Base days | Adjusted days | Base alloys | Adjusted alloys | Adjusted minor artifacts |
|---|---:|---:|---:|---:|---:|
| Equipment | 32 760 | 11 | 16 950 | 9 992.5 | 1 523.75 |
| Defenses | 3 300 | 2 | 106 100 | 98 050 | 13 692 |
| Combined tooltip | 36 060 | 12 | 123 050 | 108 042.5 | 15 215.75 |

## Checks

- Check both localizations, field bindings, all 10 resources and all 10 template slots synthetically. Cover a mixed template, each part alone, no shortfall, skipped items, incomplete price, switching bases, editing and cancellation. Compare the charge and duration with 0.2.0 at identical rates and contents.
- In game the user checks the table, both tooltips, switching tabs and recalculation on pause. After saving, check one order, one charge, duration and delivery using the [test procedure](README_EN.md#in-game-checks).
