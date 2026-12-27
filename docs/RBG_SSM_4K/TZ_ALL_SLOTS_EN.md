# RBG_SSM_4K 0.1.1 — orders for all ten templates

## Contents

- [Scope](#scope)
- [Purchase and installation](#purchase-and-installation)
- [Generator changes](#generator-changes)
- [Acceptance](#acceptance)

**Approved specification** · [Русский](TZ_ALL_SLOTS_RU.md) · [General specification](../RBG_SSM/TZ_EN.md) · [Next defense stage](DEFENSE_ORDERS_EN.md)

## Scope

Extend the complete order path for 01 in version 0.1.0 to 01–10 in SSM 4K for Stellaris `v4.6.*`. At a regular starbase players can save any of ten templates, list it under Defenses, see the quote, pay and receive the missing equipment. Keep 300 equipment positions per slot, independent visibility, headers, class labels and icon. Leave standard SSM, ESS and playsets unchanged.

Defense platforms and ion cannons in the same template belong to the [next stage](DEFENSE_ORDERS_EN.md). In 0.1.1 all slots share the same eligibility rules. Keep the guard on the 13 designs with unverified `on_finished` effects, including the beastport. Such a component blocks an order only when it actually requires installation. Enabling these designs requires a separate check of their effects.

## Purchase and installation

1. On editor opening, check designs once and refresh the saved slots at the original starbase. Include newly committed data on save, including save before switching slots. Selecting and discarding a draft leaves other records intact. Empty and unused slots must not create paid orders.
2. Check visibility, design uniqueness, outstanding work, prerequisites, queues, free slots, defense capacity and stock per slot. Preserve quotes during a resource shortage. Local exclusions and an occupied empire limit skip just the affected group. Keep grouping, order, appending after the occupied count and the gap warning.
3. Each design summary shows its own cost, time and saved groups. Keep data available after closing the editor. Hide stale numbers and suggest reopening the editor at this base. Omit this prompt when all targets are met.
4. Pass one cost and duration to the native queue for the chosen slot. Retain current discount and speed rules. On completion, resolve the slot by service hull, check the starbase and plan, install once and remove only the service ship. Editing another template cannot change the paid slot.

## Generator changes

- Remove the `pilot_slots = [1]` restriction from the [profile](../../Instruments/RBG_SSM/profile.json), [order generator](../../Instruments/RBG_SSM/orders.py), [economy](../../Instruments/RBG_SSM/economy.py) and [build](../../Instruments/RBG_SSM/build.py). Reuse the ten hulls, categories and common handlers. Remove `rbg_ssm_4k_pilot_only` and the text stating that 02–10 are unavailable.
- Separate data by base and slot. Use distinct record variables, quotes, tooltip copies, resource modifiers and speed modifiers. Clearing 01 must leave 10 intact. Check all tooltip references to `s1_` and `q1_`. Avoid duplicating large shared installation effects. Compare script size and load with 0.1.0.
- Keep the current paid plan checks. Editing the paid template itself and refreshing the same base requires a separate test under [section 8](../RBG_SSM/TZ_EN.md#8-order-tracking-and-fulfillment). Comparing against the last quote alone cannot guarantee preservation of the plan at payment. Do not introduce new refund or replacement rules in this version.

## Acceptance

- For each slot 01–10 simulate opening, saving, visibility, tooltip, eligibility, calculation, completion and rejection when the target is met. Check empty and hidden slots, duplicate designs, low stock, a local skip, the unverified effect guard and a stale quote.
- With 10 Shipyards, targets of 13, 11 and 14 in 01, 02 and 10 without bonuses yield 150, 50 and 200 alloys and 540, 180 and 720 days respectively. At a second base with 12 Shipyards, 02 needs no work and 01 and 10 need one and two Shipyards. Check fractional discounts, a second resource and independent quote clearing.
- Test disjoint orders on one base, a single slot at two bases and editing a different slot during construction. For overlapping targets check changed needs after the first order. Never silently install a different composition or charge twice.
- Run both SSM checks, compare the trial and working 4K builds and verify localization, changelogs and affected object lists in RU/EN. Update the `RBG_SSM_4K.mod` launcher entry after checks.
- In game on a save copy, check startup and memory, ten visible slots, hover after closing the editor, queue, payment, duration and results for 01, 02 and 10. Test cancellation, reloading during construction and a fresh `logs/error.log`.
