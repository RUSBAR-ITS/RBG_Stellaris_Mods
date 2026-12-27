# RBG_SSM_4K 0.1.6 — defense construction time in days

## Contents

- [Display](#display)
- [Calculation](#calculation)
- [Design price](#design-price)
- [Checks](#checks)

**Unapproved draft** · [Русский](TZ_DEFENSE_DAYS_RU.md) · [Previous calculation](TZ_DEFENSE_QUOTE_EN.md)

> The early proposal for separate orders is retained below. It is obsolete for a single template order. The [updated example](RESEARCH_DEFENSE_COST_EN.md#four-template-totals) sums four independent totals for eligible items, covering base and adjusted cost per resource and base and adjusted time. Bonuses apply per item and time rounds up once at the end. The result is 2 days at Hamkad and 1 day at Deneb. Do not use the 41 and 5 day estimates below for development.

## Display

Show “Base time: … days” and “Estimated time: … days” in the editor and saved tooltip for all ten templates. Use the `DAYS` key. Remove progress, speeds, fractional modifiers and debug readings from totals and tooltips. Keep usage before and after, capacity and discrepancy warnings in the capacity row. Break the tooltip down by type, missing count and days per unit, and explain the empty queue assumption. The player confirmed capacity in 0.1.5.

Display defense price and purchase status separately from duration. Keep a separate equipment quote for mixed templates.

## Calculation

Estimate sequential individual native orders from the time the selected station queue becomes available, assuming unchanged bonuses. Exclude waiting for existing orders and state that in the tooltip. The remaining duration of unrelated orders is unavailable to the script. Timing a future single-order purchase needs separate verification.

For each eligible target count missing units by design reference. Sum their base days. For the estimate apply the current class, hull and station modifiers from 0.1.5. For positive speed round the duration of **one** order up to at least one day. Multiply by quantity, then sum both types. When a required type stalls, keep base days and indicate that the estimate is unavailable. No missing units means zero days. Recheck freshness on design, station or speed changes.

## Design price

Building prices use known resource lists and category modifiers. Designs sharing a hull differ in sections, components and their multiplicities. In `TEST.sav` one Marshal Chuikov platform cost 1,981.8 alloys and one Marshal Kazakov cost 2,161.8. Other resources differ too. Pre-payment price access remains [unconfirmed](DEFENSE_ORDERS_EN.md). Do not present a hull price or a quote sampled from another queue as the design price. Defense purchasing stays disabled. A new pricing mechanism needs a separate decision.

## Checks

- Between the 2210.05.01 and 2210.06.01 autosaves, built units at station 293 increased from 68 to 98. The queue lost 22 platforms and 8 cannons. Station 298 completed 16 platforms in 16 days between 2210.06.01 and `TEST.sav` dated 2210.06.17.
- The Hamkad screenshot shows 83 slots out of 230. For 35 platforms and 6 cannons at rates 3202.3 and 3201 expect 4,980 base days and 41 estimated days. At Deneb, 3 missing platforms and 2 cannons at these rates require 1,140 and 5 days.
- Check both localizations, draft and saved tooltip, zero target, different speeds, integral and fractional days, no bonuses, one stalled type, ineligible design skips, queue and mixed template. Check both variants and compare the trial 4K build with the distribution. Update the 4K descriptor without changing playsets. The player verifies rendering and a fractional order longer than one day in game.
