# SSM 4K 0.2.2 — template reserve icon

## Contents

- [Decision](#decision)
- [Artwork and labels](#artwork-and-labels)
- [Verification](#verification)

**Approved for a trial build** · [Русский](TZ_RESERVE_UI_RU.md) · [0.2.1 findings](RESEARCH_TEMPLATE_LOCK_EN.md#conclusion)

## Decision

The player accepts a visible reserve in native order tooltips. Show an identifiable icon wherever the game already displays the reserve. Fractional charging was rejected. Do not duplicate it in SSM summaries, shortage lists or editor tabs.

Keep the [0.2.1 mechanics](TZ_021_EN.md#reserve-experiment). Slots 01 and 02 each have an independent balance of 1,000,000 units per empire. The queue charges one unit per entire order and refunds it on cancellation. SSM returns one unit to the payer on completion. Editing stays locked until the last order for that slot closes. Keep trading and economic display disabled. Slots 03–10 remain controls.

## Artwork and labels

The [transparent concept](artwork/rbg_ssm_4k_reserve.png) shows a closed golden padlock inside a turquoise station ring with three docking blocks. Both slots share one design without numbers. Preserve the station class icon and the native icons for other designs.

- Prepare color and grayscale versions at 34 × 34 and a large version at 58 × 58 following Proper 4K UI resource sizes. Support inline display. Use SSM textures and definitions with the names the game expects for each resource.
- Supply the 16 missing icons for automatically generated modifiers of both resources listed in `error.log`. Use the same artwork. Leave shared game files and Proper 4K UI untouched.
- Where the game requests a name, show “Order reserve · Template 01” or “Order reserve · Template 02” using the existing template name keys. Explain in the description that the reserve returns on completion or cancellation. Keep internal identifiers out of player-facing text.
- Fix the balance output in `game.log`. Write the slot and balance first, then the owner. Escape substitutions in scripted effects. Refund verification remains required.

## Verification

1. Check both languages, texture dimensions and transparency, icon references and paths from all 20 log messages. Check the build without reserves separately. Compare costs, durations and contents with 0.2.1.
2. Connect a separate 4K trial with RB_ST through the external `.mod`. Keep 0.2.0 and trial 0.2.1. Leave playsets and saves unchanged.
3. In game check available and unavailable 01 and 02 entries, price tooltips, queue and cancellation. Wherever a reserve appears, show one legible icon with quantity 1. Slot 03, a normal platform and an ion cannon must have no such icon. Check fresh logs.
4. Repeat the [three-base trial](RESEARCH_TEMPLATE_LOCK_EN.md#proposed-in-game-trial) allowing the new reserve icon. Two orders for 01 and one order for 02 should leave 999,998 and 999,999. After cancelling the first 01, the second keeps the lock until completion. Verify independence of 02 and exactly one refund per order.
