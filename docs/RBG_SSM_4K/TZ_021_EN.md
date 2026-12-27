# RBG_SSM_4K 0.2.1 — consolidated specification

## Contents

- [Trial scope](#trial-scope)
- [Editor and order](#editor-and-order)
- [Reserve experiment](#reserve-experiment)
- [Checks and release](#checks-and-release)

**Approved for the trial build** · [Русский](TZ_021_RU.md) · [Plan](PLAN_EN.md)

## Trial scope

Prepare a separate 0.2.1 trial for Stellaris `v4.6.*` and Proper 4K UI. Include all the changes below for slots 01–10. Enable experimental refundable reserve locking only for 01 and 02. Keep the verified 0.2.0 in `RBG_SSM_4K/mod`. Place the trial in `TMP/RBG_SSM/4k`. When linking, change only the external `RBG_SSM_4K.mod`. Leave saves and playsets untouched.

## Editor and order

- Use the existing `rbg_ssm_heading` key for the Russian and English “Template editor” titles in the separate window. Prevent the “Incoming Transmission” override in this window only. Preserve dragging, closing, station name and regular event windows.
- Apply the [tab totals specification](TZ_TAB_TOTALS_EN.md). Each tab shows its own base and adjusted costs and times. Editor tooltips show the draft total. Use the full saved order in the build menu and queue. Count only eligible additions. Sum fractional adjusted times and round up once to whole days for the combined duration.
- Remove the `finish_pending` restriction for all 13 components in the [list and test results](PLAN_EN.md#scope-and-effect-checks). Retain eligibility, compatibility, queue, capacity and stock checks and skips, including already claimed empire-unique buildings. Leave `on_finished` effects to the engine and prevent duplicate calls.
- Apply the [shortage and rate specification](TZ_REFINEMENTS_EN.md). In the rejection tooltip show only each missing resource's icon and shortage for the entire discounted order. Omit price and stock columns.
- With `rb_st_soviet_technology` researched, use Soviet rates for all designs. Platform defenses use 4 / 4 / 12 and cannon defenses 4 / 4 / 7. Count auxiliaries 20 / 20 / 5 / 5 / 20 / 5 once per design in specification order. Maximize each resource independently. Without the technology preserve ordinary rates, including games without `RB_ST`. Deliver the selected designs.

## Reserve experiment

Test the [tracking method](RESEARCH_TEMPLATE_LOCK_EN.md#tracking-with-a-refundable-reserve) in the native queue. Apply the [locking requirements](TZ_REFINEMENTS_EN.md#template-lock) to slots 01 and 02 across all bases of an empire. Slots 03–10 are controls and remain editable.

1. Use a separate technical resource for each of the two slots. Issue a fixed balance sufficient for concurrent orders once per empire. Never replenish on load or recalculation. Exclude trade, production and display in the regular interface. Log initial and current balances and the slot number for diagnostics.
2. The native queue should charge exactly one technical unit on purchase without affecting ordinary costs, time or contents. The game refunds manual cancellations. On completion SSM returns one unit to the payer exactly once, including rejected installation. Check payer identity on ownership changes.
3. While below the initial balance, allow viewing, navigation and purchasing at other bases. Block all edits and overwrites including saving an older open draft. Recheck before writing. Preserve paid order data during viewing, tab changes and recalculation. Unlock after the last order.
4. Do not lock all numbers based on aggregate base occupancy. If the experiment fails, record the cause and keep the other changes independently buildable without reserves. Extend locking to 03–10 only after in-game confirmation.

## Checks and release

- Synthetically check clean generation, layout and both languages, 13 components, 10 slots and 10 gameplay resources, both pricing models, rounding, partial unlocks, empty and mixed orders, shortages, locking and duplicate delivery. Verify that 03–10 have no experimental charges.
- In game the player checks [both Khamkad calculations](TZ_TAB_TOTALS_EN.md#khamkad-example), a regular event window, changing bases, refresh while paused, one payment and one delivery on a copy of a campaign. Check Beastport and the Voidworm lure through a paid template.
- For the reserve follow the [three-base trial](RESEARCH_TEMPLATE_LOCK_EN.md#proposed-in-game-trial) including waiting, cancellation, completion, reload and base loss. Check logs and saves. An extra charge, visible technical resource, incorrect delivery or persistent lock prevents release with reserves until resolved.
- Update Russian and English documentation, changelog and affected vanilla objects. Distinguish the trial from the accepted distribution.
