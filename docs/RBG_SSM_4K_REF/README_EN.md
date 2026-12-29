# RBG_SSM_4K_REF 0.0.43 — station template editor

## Contents

- [Implementation status](#implementation-status)
- [Game procedures](#game-procedures)
- [Checks](#checks)
- [Archive](#archive)

[Русский](README_RU.md) · [Consolidated specification](TZ_EDITOR_LAYOUT_EN.md) · [Interface specification](TZ_EDITOR_UI_EN.md) · [Changes](CHANGELOG_EN.md) · [Vanilla sources](VANILLA_CHANGES_EN.md)

## Implementation status

The [REF build](../../RBG_SSM_4K_REF/mod/descriptor.mod) for Stellaris `v4.6.*` includes an editor for equipment and defense. Enable Expanded Starbase Slots 4K in the playset. Keep the separate SSM 4K 0.4.0 release disabled while testing REF because both define the station window.

On starbases and orbital rings the buttons appear in the Modules header. On deep space citadels they appear in the Buildings header. Refresh recalculates ten templates at that station. Templates also opens the last slot selected for that family. Outposts allow planning.

Click a module to increase its target or a building to toggle it. Row arrows move groups. Minus at one and the cross remove a group from the template. Preview shows the target, installed count, outstanding work and reasons for skipped or blocked items. The status tooltip lists skipped equipment even when an error takes priority. When changing slots, save, discard or stay. Cancel closes the editor without committing.

The Defense tab lists defense platforms and ion cannons separately. The catalog and composition use the same white icons as the native design list. The catalog holds up to 30 designs in total. Repeated clicks increase the target in a single row. Replace lets you select an active design of the same type for every template using the obsolete revision. Saving commits the replacement. Each template keeps its own quantity.

In Defense, select Edit price from the catalog or composition. In the design tooltip, find the Base lines under Components and Sections. The sections belong to the platform or cannon itself. For each resource add the base amounts for one unit and round the result up. Discounts apply automatically. The window starts on alloys. The 0 button clears one resource. Back, the close button and Esc return to the same template. Save records prices for all templates using the same revision. Cancel discards the edits. Ten zeros mean no price is set. You can still save the template.

Totals include only outstanding units. Hover over the Defense totals to see the combined quote, occupied slots, station cap, free slots and additional slots needed. A platform takes one slot and an ion cannon takes eight. The editor warns when there is insufficient space or the game reports different usage. You can still save the template.

Enable Show in construction menu and save the template. Open Defense → Defense Designs. Only checked slots for that station family appear. Hover over a template for outstanding quantities, price and time or a reason for unavailability. If the quote is stale, click Refresh at that station. Click an available template to queue it and pay its cost. An order requires one free defense slot. Cancel it in the station queue. Changes to the template and shared prices are locked during construction.

Check module and building rows before purchase. Installation starts at the number of occupied slots plus one. A gap can cause installed equipment to be replaced. Changes to the station or a design after payment can interrupt delivery. Full refunds and rollback of partial installations are not guaranteed in that case.

Templates use a white station silhouette with three arms. The game dims the icon for unavailable projects. Both ship class sheets use Proper 4K UI dimensions. The icons work independently of the separate SSM 4K mod.

Opening, refreshing and saving recalculate the ten templates for the station family, including hidden ones. Until saved, draft edits appear only in the editor.

## Game procedures

Names below omit the `rbg_ssm_4k_ref_` prefix. The [variable dictionary](TZ_DATA_EN.md) describes scopes and field lifetimes.

- The [window session](TZ_EDITOR_FIXES_EN.md) stores direct targets `player`, `focus` and, for a ring, `planet`. Opening, preview and saving validate station ownership and family. Closing releases the targets.
- The country runs `begin_technologies`, uses `catalog` to populate the bound station catalog and releases the results with `end_technologies`. Outside this command the tests read the owner's technologies directly. Folding keeps component positions intact.
- `load_gear_s1`…`load_gear_s30` restore rows by saved position. `draft_index` builds the reverse index and checks quantity, uniqueness, availability and order. `pass_error` holds the refusal reason. `clear_index` preserves the technology cache until the command ends.
- At the station `equipment_pass` copies the preview to the owner. `equipment_s1`…`equipment_s30` calculate the saved slot equipment at the station. The caller must check paid order protection before calculation. `same_equipment_s1`…`same_equipment_s30` perform read-only checks on outstanding work, space and duration eligibility. Purchase also requires the remaining [order procedure](TZ_PROCESSES_EN.md) checks.
- `designs = { FILL = yes }` selects the first 30 matching revisions and reverses platforms and cannons separately. `FILL = no` rechecks references against the whole collection while retaining draft bindings. `release_designs` releases temporary references.
- The [Defense tab](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_defense.txt) matches rows by revision reference. When a revision first appears in a slot, `capture_caption` copies its name to a temporary empty fleet without an owner and immediately requests deletion of that object alone. The type appears if the name is unavailable. When switching slots or closing the editor, `forget_captions` releases the references.
- The [price panel](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_manual_price.txt) opens event `rbg_ssm_4k_ref.2` over the editor. The temporary fields `ui_price` and `ui_resource` are cleared on return. After an edit all ten `d_price{H}_{U}` fields override the stored price, including zeros.
- The [defense quote](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_defense_bill.txt) sums base amounts by type and resource. For each type it divides unit time by speed and multiplies by outstanding quantity. Each update adds the new defense result to the equipment subtotals retained in the session. Total duration is rounded up once.
- The `v_limit` field holds the [defense cap](TZ_PROCESSES_EN.md#L65). The hull capacity, installed equipment bonuses from `v_installed_bonus` and the owner’s flat bonus are summed. Multiply by one plus the owner’s relative modifier, clamp to zero from below and round up. No second equipment scan is needed.
- The [station refresh](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_saved_defense.txt) runs `scan_saved` once and reads only saved rows for each unlocked slot. After calculation the station clears temporary `ui_`, `d_`, `v_`, `work_` and `scan_` fields. The country session remains separate. `same_quote_s1`…`same_quote_s30` check the quote without writes. The `s{N}_rev` revision covers shared price edits.
- [Registration](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_menu.txt) adds only missing designs for the ten hulls of this family to the owner. [Visibility](../../RBG_SSM_4K_REF/mod/common/scripted_triggers/rbg_ssm_4k_ref_menu.txt) requires exactly one design and `s{N}_show = 1`. Refreshing an unlocked slot clears previous modifiers, the `payer_{N}@this` reference and the ship's copy of the tooltip fields. Valid quotes with positive duration apply absolute amounts for 11 resources and a [speed adjustment](TZ_PROCESSES_EN.md#L72). The `possible_construction` gate checks the quote and stockpiles before purchase.
- [Completion](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_orders.txt) processes the service ship once. It verifies the payer, revision, contents and actual counts before installation. Delivery uses paid quantities and rechecks the empire limit for the unique building. After verification, the identified payer receives one reservation unit and the service ship is removed.
- The [slot check](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_defense_bill.txt) compares `v_used` across the entire fleet with `v_fraction × v_limit`. A discrepancy of half a slot or more makes the free count unknown. A zero cap or an over-cap fleet leaves no free slots. If `v_extra` is positive and space is insufficient or unknown, the preview fails the capacity check. Quantities, costs and time remain visible.
- The [registry](../../RBG_SSM_4K_REF/mod/common/scripted_effects/rbg_ssm_4k_ref_registry.txt) prepares final rows for affected templates in `registry_plan`. The `assign_registry` effect distributes up to 30 positions and validates each assignment. Only after successful validation does `registry_commit` write the changes. Editing a shared price affects every template using it. A quantity change applies to one template.
- Both save commands use [one script](../../RBG_SSM_4K_REF/mod/common/inline_scripts/rbg_ssm_4k_ref_commands/save.txt). It checks station binding, ownership, revision, reserve and contents before writing. A visibility-only change retains the revision. An empty slot clears its prior calculation. Refresh retains a quote at a station with a duration, a payer, an outstanding reservation and at least half a slot of difference between occupied capacity and actual defenses. This is an indirect order signal.

## Checks

1. Fully restart the game. Use a copy of a save for the test. Disabling the mod and loading a game with its service designs can leave designs without hulls. If a saved template is already checked, click Refresh at the station and reopen Defense Designs. You do not need to save the template again. Compare the template, platform and ion cannon icons in the same list. Start with an empty station and a small template. Wait for completion and compare installed equipment with the order.
2. Save a visible mixed template and a hidden template. Toggle visibility in the draft and cancel. Check both slots in the defense design list. Edit the composition and choose Save and switch. Compare the tooltip to the editor quote. Queue the template, compare the charge to the quote and cancel the order. Verify the refund and edit access. Repeat through completion and check the exact designs and quantities of platforms and cannons.
3. Refresh both stations with the same template while the first is building. The first should retain its quote and the second should recalculate. After completion change the template at the first. Check for a refresh prompt at the second station. Repeat opening and refreshing on an orbital ring and a deep space citadel. Check the ship designer for unexpected `rbg_ssm_4k_ref_design_*` entries and `error.log` for `Invalid context switch [owner]` from `scan_design`.

## Archive

The [0.0.21 archive](archive/0.0.21/README_EN.md) retains the game files, instructions and results of individual experiments. Events `.101`–`.105` and `.109` are absent from the current build. There is no need to repeat those checks.
