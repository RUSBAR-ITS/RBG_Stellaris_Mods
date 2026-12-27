# SSM 4K 0.2.5 — row removal and construction completion

## Contents

- [Status and scope](#status-and-scope)
- [Removing rows](#removing-rows)
- [Player notification](#player-notification)
- [Confirming completion](#confirming-completion)
- [Checks](#checks)

## Status and scope

**Approved specification.** [Русский](TZ_025_RU.md) · [Baseline 0.2.4](TZ_EQUIPMENT_RULES_EN.md) · [Notification research](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#completion-notification)

The plan covers two tasks for all ten SSM 4K slots. Preserve equipment filtering and order, skipping rules, costs, duration, payments, reserves and native queues. Keep standard SSM and ESS unchanged.

## Removing rows

At 14:53:04 on 2026-12-27, the 0.2.4 log recorded 77 reads of the unset `rbg_ssm_d_pick` variable. All refer to the handler for unchecking the first visible building. In `rbg_ssm_shift_rows`, each of the 77 entries compares its position with this variable. The log cannot distinguish an effect preview from a click.

- Initialize the selection to zero when creating or loading a draft, including a slot switch. Never carry a selection between drafts.
- In the [record operations generator](../../Instruments/RBG_SSM/records.py), avoid comparing against an unset index. Before resetting a quantity, shifting rows or reducing the group count, check that the selection is between 1 and the current group count. Preserve the composition if the selection is invalid.
- Keep reordering and removal available so the player can repair dependencies before saving.

## Player notification

Send the owner one notification per successfully completed order. Include the starbase name and the localized name of the completed template 01–10. The following example uses Khamkad.

> **Template construction complete**
>
> Khamkad Station · Template 01

Create a dedicated SSM notification type with its own setting in the economy category. Reuse the native `GFX_message_other_construction_spaceport` icon and `advisor_notification_construction_complete` sound from `STARBASE_CONSTRUCTION_MESSAGE_TYPE` in `common/message_types/00_message_types.txt`. Provide localized title and setting keys prefixed with `rbg_ssm_4k_`. Show a standard notification by default with no automatic pause or modal window. Respect player settings. Toggling SSM notifications must leave ordinary construction settings unchanged.

- Keep the notification for 30 game days. Clicking it should lead to the base or its system. The target must survive service platform removal. Read the name from the order's base and the slot from the completed design. Avoid relying on the editor, player selection or service ship name.
- A mixed order produces one message. Two completed orders produce two messages, even on the same day. Make no claim about an empty queue.
- Suppress success on cancellation, rejection, loss of the base, shortfall or design mismatch. Preserve existing failure diagnostics. Saving, queuing and building regular platforms should produce no SSM success notification.

## Confirming completion

Use the shared installation branch in [orders.py](../../Instruments/RBG_SSM/orders.py) for slots with and without reserves. Run `create_message` after equipment and defense verification while the starbase is available and before temporary state is cleared. Preserve the `rbg_ssm_4k_processed` guard against duplicate processing.

Consider only items in the accepted order. Retain any equipment shortfall until the notification decision. The defense check in [defense.py](../../Instruments/RBG_SSM/defense.py) resets its own failure indicator on entry. A successful defense check must never mask an equipment shortfall. Avoid reading uninitialized defense variables on equipment-only orders. Keep delivery, reserve refunds and cleanup independent of messaging.

## Checks

- Model empty and restored drafts, selection after switching 01 → 02 → 01, an unset index, unchecking, decrementing to zero, removing the first and last rows, cancellation and saving. Ensure the test detects missing variable reads without silently substituting zero.
- Check all three 4K variants, RU and EN, slots 01–10, equipment-only, defense-only and mixed orders. Cover repeated events, consecutive orders, different bases, valid skips, ownership changes, cancellation, a regular platform, equipment shortfall with successful defense and defense failure with successful equipment. Verify reserves, cleanup and suppression of false success.
- Test independent settings. Disable SSM messages and leave native notifications on, then reverse the settings. In both cases complete a template and an ordinary starbase construction order.
- In game on a save copy, hover and uncheck the first building before reordering, then repeat after changing slots. Inspect a fresh `error.log`. Complete a template followed by a regular platform and two consecutive orders. Check the title, base name, slot, navigation after service ship removal, sound, settings and duplicate notifications. Compare the resulting equipment and defenses with `game.log`.
