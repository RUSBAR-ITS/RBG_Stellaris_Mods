# SSM 4K 0.2.3 — logging and memory optimization

## Contents

- [Scope](#scope)
- [Draft and logs](#draft-and-logs)
- [Shared definitions](#shared-definitions)
- [Resource shortage display](#resource-shortage-display)
- [Checks and connection](#checks-and-connection)

**Approved** · [Русский](TZ_023_RU.md) · [Log analysis](RESEARCH_ORDER_LOG_EN.md) · [Memory review](RESEARCH_MEMORY_EN.md)

## Scope

Prepare a separate 0.2.3 trial based on [0.2.2](TZ_RESERVE_UI_EN.md) for Stellaris `v4.6.*`. Preserve ten templates, standard and Soviet design rates, tab subtotals, the combined order and reserves for 01 and 02 only.

Leave the composition tooltip unchanged. Preserve expanded slots, data copied to the starbase ship, layout, icons, payment, delivery and cancellation rules. Retain 0.2.0 and the previous trial builds.

## Draft and logs

1. In the defense calculation, check for occupancy and capacity before reading them and for the difference before comparing it. Zero occupancy is valid. The check passes when occupancy is within capacity and the difference is strictly between −0.5 and +0.5. Incomplete readings must block defense purchases. Prevent the `rbg_ssm_4k_df_d_used` error during editor button evaluation.
2. For each defense row being built, log the template number, row, target and actual count of that design at the base after delivery in `game.log`. Format the message in owner scope. Clear temporary log variables immediately. Preserve the independent fleet count check against the target and the stop on mismatch.
3. Pass the template number to delivery and reserve refund logs without embedding `$SLOT$` in the message. Avoid missing numbers, stray dollar signs and `Unknown property` errors. Preserve balance and owner output.

## Shared definitions

Have the generator extract repeated complete blocks of option preparation and selection by price and energy into shared parameterless effects with `optimize_memory`. Share only byte-identical bodies. Preserve order, execution scope and every call. The original RB_ST build contains 57 groups of repeated blocks. The count depends on game data.

For identical repeated button visibility and availability checks, use shared scripted triggers with `optimize_memory` where the definition and its calls reduce text size. Preserve `from`, session, tab and lock checks, failure reasons and button actions. Keep the directive out of layout, buttons and text tables.

## Resource shortage display

For all ten templates and ten resources, test direct display of the existing `rbg_ssm_4k_missing` through `defined_text` with a `value` field. Preserve the icon, color and missing amount after bonuses. Hide the line when stock is sufficient. Stock changes while paused must update the amount without reopening the editor.

If in-game testing shows lost precision, incorrect starbase context or stale amounts, keep digit formatting and check each position's visibility once before selecting the digit. Ship only one method at a time. Purchase and payment checks stay unchanged.

## Checks and connection

- Generate and test 4K with RB_ST and reserves, without reserves, and without either reserves or RB_ST. Compare expanded shared blocks with the originals. Check call depth, all buttons, prices, locks and delivery. Check that standard SSM is unchanged.
- Test occupancy boundaries, missing readings, all 73 defense rows, repeat orders and temporary log variable cleanup. Test shortages of zero, 0.00001, 4.75 and 100003.00005. Distinguish model checks from required in-game tests.
- After synthetic checks, connect the 4K trial with RB_ST and reserves through the external `RBG_SSM_4K.mod`. Leave saves and playsets alone. Update bilingual documentation and changelogs.
- In game the player tests hovering over Previous, switching 01 → 02 → 01, empty and occupied bases, RU and EN shortage display, cancellation and completion of a mixed order on a campaign copy. Compare fresh logs with actual counts for each design.
- Compare file sizes separately from Stellaris private memory. Measure memory in 0.2.2 and 0.2.3 with the same save and playset after stabilization at the main menu, after loading and after identical sequences of editor openings.
