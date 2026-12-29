# RBG_SSM_4K_REF — manual defense design prices

## Contents

- [Purpose](#purpose)
- [Window files](#window-files)
- [Design row button](#design-row-button)
- [Price panel](#price-panel)
- [Draft and saving](#draft-and-saving)
- [Checks](#checks)

[Русский](TZ_MANUAL_PRICE_RU.md) · **Approved on 29 December 2026 as part of the [consolidated specification](TZ_EDITOR_LAYOUT_EN.md)** · Stellaris `v4.6.*`

Related sections cover [draft fields](TZ_DATA_EN.md#draft-and-save-validation) and [outstanding work and cost](TZ_PROCESSES_EN.md#outstanding-work-and-cost).

## Purpose

The player enters the base cost of **one** defense platform or ion cannon before discounts. Each resource takes a nonnegative integer. The player rounds fractional costs up per unit before applying modifiers or multiplying by quantity. For example, the player enters 16 for 15.332 units of gas. Two cannons then cost 32 before discounts.

The price belongs to a specific design revision. All templates using that revision share its price in the [shared registry](TZ_DEFENSE_CATALOG_EN.md). Station selection, template quantities and technology unlocks leave the entered values unchanged.

## Window files

Keep each independent editor window in its own `.gui` file and preserve that separation in the build. Tabs, buttons, values and lists within a window stay in its file.

| Window | File under `RBG_SSM_4K_REF/mod/interface/` |
|---|---|
| Template editor with the Equipment and Defense tabs | `rbg_ssm_4k_ref_editor.gui` |
| Price window for the selected design | `rbg_ssm_4k_ref_manual_price.gui` |

One price window serves all designs of both types. Preserve the shared draft when returning to the editor. Switching windows does not commit changes to the registry.

## Design row button

Place an Edit Price button on every defense platform and ion cannon row in both catalog columns and the template contents. On an [outdated row](TZ_EDITOR_LAYOUT_EN.md#template-rows), disable the button until the player selects a replacement. Omit it from module and building rows.

The button opens the shared price window for the exact design revision in the clicked row. An active revision outside the first 30 remains accessible from the template. In the [data layout](TZ_DATA_EN.md#session-and-catalogs) both lists address the same price by H. Reopening it from either list shows any price edits already in the draft. Clicking the button does not add the design to a template, change quantities or rebind a design. An obsolete row must never silently select a newer revision with the same name.

When any template using the revision has an [active order](TZ_EDITOR_LAYOUT_EN.md#active-orders), open the price in read-only mode from both the catalog and template rows. Show the reason in the [status bar](TZ_EDITOR_LAYOUT_EN.md#status-bar). Recheck the locks for every price change before saving.

## Price panel

Show one panel with three rows for the selected design.

1. Ten buttons with vanilla resource icons. From left to right the resources are alloys, minerals, rare crystals, volatile motes, exotic gases, dark matter, living metal, zro, nanites and minor artifacts. Highlight the selected resource. Select alloys when opening the panel.
2. Show the current price directly below each icon at all times, including zeros. Switching columns preserves all ten values.
3. Place a single shared row of controls below the values in the order shown in the mockup.

| −1 | −10 | −100 | −1000 | 0 | +1 | +10 | +100 | +1000 |
|---|---|---|---|---|---|---|---|---|

Each click changes only the selected resource. Subtraction below zero yields zero. The `0` button clears only the selected column. Update the displayed value immediately. Keyboard input is unnecessary.

## Draft and saving

Start a design with no saved price at ten zeros. Show the saved values for existing entries. Keep changes to each design in the draft as the player switches selections. The main Save button and [Save when switching slots](TZ_EDITOR_LAYOUT_EN.md#template-selection) commit prices together with all other edits. Cancel discards the current draft. Previously saved changes remain in effect. Follow the existing [rebinding rules](TZ_DEFENSE_CATALOG_EN.md#global-rebinding). Matching names do not transfer prices.

Under the [agreed calculation rules](TZ_EDITOR_LAYOUT_EN.md#tab-and-order-totals), ten zeros before discounts mean the price is missing. The player can still save. A missing price blocks an order only if additional units of that design must be built. A zero cost after discounts is valid.

At save time use the final binding count. For an active revision with no bindings, create or retain an entry in the [shared registry](TZ_EDITOR_LAYOUT_EN.md#data-storage) only if at least one amount is positive. Its template count is zero. Reuse the entry on first addition to a template. After removal of the last binding, retain a nonzero price for an active revision. With no bindings, release the slot if all ten amounts are zero or the revision leaves the collection. While any binding remains, retain the slot even with ten zero amounts. A draft reset to zero takes precedence over a saved price.

An order uses each revision's price and its missing unit count. For example, a target of 13 with 10 already present at 2,324 alloys per unit costs 6,972 before discounts. A 10% discount yields 6,274.8. The panel still displays 2,324. Apply station modifiers once. At 30 designs and ten resources, a template contains at most 300 design and resource pairs. Manual prices require no component selection or technology lookup.

Use one formula for the [preview and station quote](TZ_EDITOR_LAYOUT_EN.md#tab-and-order-totals). The preview includes pending price edits. The construction menu uses saved prices only. Never substitute a technology estimate for a missing price. The price window itself charges nothing.

## Checks

- Open Edit Price for a platform and an ion cannon in the catalog. Verify that the template contents stay unchanged. For a design already included in the template, edit its price from the catalog and reopen it from the contents. Check the draft price and original quantity. Verify that module and building rows have no Edit Price button.
- Check the two separately authored `.gui` files and button bindings in both windows. Refresh the dictionaries and compare both files with their originals. In game, open the price window from the editor and return without losing the draft.
- In the model, test all nine actions for each resource. Press `−1` at zero and `−100` at 16. Both results should be zero. Verify that other columns stay unchanged.
- Set 2,324 alloys and 16 gas. Switch resources and designs, then return. Clear gas, verify the alloy value and cancel. Repeat with Save.
- Check two revisions with identical names and one design shared by two templates. After saving, both templates use the shared price. The other revision's price and row quantities stay unchanged.
- In game, check icon and value placement, selection, button response, saving and cancellation. Verify the amounts after reloading and researching a technology. Check `game.log` and `error.log`. These checks follow implementation.
