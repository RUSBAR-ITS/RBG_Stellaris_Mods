# RBG_SSM_4K 0.0.24 — automatic design checks, template icon and order tooltip

## Contents

- [Opening the editor](#opening-the-editor)
- [Design status](#design-status)
- [Template icon](#template-icon)
- [Order tooltip](#order-tooltip)
- [Checks](#checks)

**Approved specification · Automatic checks, Station icon and tooltip trial** · [Русский](TZ_AUTO_DESIGNS_RU.md) · [General specification](../RBG_SSM/TZ_EN.md#3-creating-an-order-and-listing-the-template-in-the-purchase-menu)

## Opening the editor

In 0.0.23, opening the editor counts designs and Check designs also creates any missing ones. Move that operation to opening Templates on an owned starbase. Remove the manual button and its tooltip. Keep the number selector, template name and creation button.

- At the start of an editor session in single player, check all ten service hulls for the owner. Retain the AI and multiplayer restrictions. Run on open even while paused, without periodic events.
- Reuse the existing grants in `rbg_ssm_4k_check_designs`. Create only missing designs. Keep the `last_created_design` validation and count actual matches after the grants. Switching templates or editing a draft must not trigger further grants.
- Retain the quote for the original base on open and save. Reopening refreshes price and duration even if all designs already exist. Preserve visibility flags, template content and purchase rules. Granting a design alone does not list a template for purchase.
- Service designs belong to the empire. Cancel discards the draft and leaves granted designs with the owner. An existing save with all ten designs needs no additions.

## Design status

When the selected hull has exactly one design, omit the green connection confirmation. If the design is still missing after the grant or duplicates exist, show a warning for the selected number. Keep per-number logging and the uniqueness check for listing an order. Do not delete duplicates automatically. Retry only missing designs on the next open.

Retain ten separate hulls, economic categories and purchase restrictions for 02–10. The [shared Templates group was rejected](RESEARCH_GROUPING_EN.md#decision). Keep a separate heading for each slot. The proposed class label change was canceled. Leave the name format and `BUILDABLE_SHIP_NAME` intact. Do not change standard SSM, ESS or playsets.

## Template icon

Use [option 02, Station](artwork/rbg_ssm_4k_icon_concepts.png), in the middle column for all ten templates under Defenses. Use a white silhouette on a transparent background. Three arms extend from a central hexagon to large docking blocks. One arm points up and the other two point diagonally down. Three ring segments sit between the arms. Keep the gaps between the segments and the arms visible at both sizes, including in the disabled gray state. Omit the concept sheet numbers and labels. Keep the ion cannon artwork and the module and building icons in the editor unchanged.

**Implementation candidate.** In the [native row](RESEARCH_DEFENSE_LIST_EN.md#blue-box-and-the-icon), the frame number comes from the hull type. In a trial build assign `ship_class_icon_frame = 71` only to `rbg_ssm_template_01` through `10`. Retain frame 26. Both shared sprites must agree on 71 frames. A separate texture in the hull’s `icon` field does not select this image.

| Proper 4K UI sprite | Frame | 70 frames | 71 frames |
|---|---:|---:|---:|
| `GFX_ship_class_medium` | 58 × 65 | 4060 × 65 | 4118 × 65 |
| `GFX_ship_class_small` | 43 × 49 | 3010 × 49 | 3053 × 49 |

Use the `rbg_ssm_` prefix for new resources. The two shared sprite names are required by existing references. Limit overrides to these two names without replacing the entire `icons.gfx` file. Game and Workshop originals are read-only. Keep SSM’s original artwork separate. Use authorized source material for combined sheet tests. Do not publish third-party sheets without permission.

Frame 71 and both overrides need in-game verification in the active UI. If dimensions, loading or preservation of other frames fail validation, retain frame 26 in the working build and document the cause. Do not repurpose an existing frame for new artwork.

## Order tooltip

**Agreed for the trial build.** When hovering over Template 01 in the defense design list, append Cost, Time to complete and Composition in that order below the native stats. Retain the design name and reasons for unavailability. Use the saved template and the selected starbase, including after the editor closes.

The [engine investigation](RESEARCH_TOOLTIP_EN.md) found that the game displays stats before SSM conditions. Retain Size, Hull Points, Power, Sensor Range and FTL Capability in this version. Preserve shared localization keys, hull stats and purchase rules. Retain the preview-only notice for 02–10.

- **Cost and time.** Show the adjusted cost of the remaining work. Display each nonzero resource with its icon and preserve fractional amounts. Show the estimated time to complete the order at this base separately. The native value 21600 belongs to the service hull.
- **Composition.** Show each group once in saved order. For a target of 13 shipyards and ten already built, show “Shipyard ×13, build 3”. Populate both numbers from data. Show zero remaining for a completed target. Explain exclusions due to station conditions or empire limits.
- Avoid stale amounts and quantities, duplicate pricing and quotes from other templates. When a refresh is necessary, prompt the player to open the editor at this base. Remove the reference to the retiring Check designs button from `rbg_ssm_4k_quote_refresh`. Suppress the refresh prompt if the target is met.
- **Reference case.** With targets of 13 Shipyards and 1 Crew Quarters, a base with 10 Shipyards and 1 Crew Quarters and no bonuses should show 150 alloys, 540 days, “Shipyard ×13, build 3” and “Crew Quarters ×1, build 0”. If alloy stock is insufficient, show the valid quote together with the reason for rejection.

## Checks

- In the synthetic model, open the editor without a manual button in a new game and in saves with zero, some or all ten designs. Check reopening, switching numbers, canceling and saving without creating duplicates.
- Simulate a failed grant, an incorrect last-created hull and a duplicate. Check the warning and log, skip intact designs and keep other slots independent.
- Check the existing quote on open, save and switching bases. Verify visibility, purchase and completion for 01, restrictions for 02–10, header geometry and localization. Run both SSM test suites and compare the 4K trial with the distribution.
- Verify all ten assignments, frame counts, dimensions and transparency. Compare pixels in the first 70 frames with the Proper 4K UI reference. Check the boundaries of frames 70 and 71 and references to 22 and 61 in `interface/icons.gfx`. Confirm that regular hulls remain unchanged and no full UI copy is included.
- In game, open the editor while paused on a save copy, save a visible 01, compare price and duration under Defenses and complete the order. Reopen after loading and at another base. Check for duplicates, the green status and SSM errors in fresh logs. In the 58 × 65 and 43 × 49 frames verify that all three docking blocks and three separate arcs remain distinguishable.
- In game, compare available 01, disabled 02, the last slot 10, a regular platform and an ion cannon in one list. Inspect the queue, shipyard, fleet list and outliner, including the small icon. Check both texture widths, load order and the new `logs/error.log`.
- Test the summary for available and blocked orders of 01 at two bases. Cover fractional costs after discounts, insufficient stock, local exclusions, no work left, stale quotes and long compositions. After closing the editor and switching bases, compare price and duration with the queue, check other designs and inspect the error log.
