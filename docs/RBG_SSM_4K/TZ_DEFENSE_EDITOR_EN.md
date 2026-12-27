# RBG_SSM_4K — Defenses tab and order tooltip

## Contents

- [Scope](#scope)
- [Shared template editor](#shared-template-editor)
- [Order tooltip](#order-tooltip)
- [Reference case](#reference-case)
- [Checks](#checks)

**Approved 0.1.2 specification** · [Русский](TZ_DEFENSE_EDITOR_RU.md) · [Defense research](DEFENSE_ORDERS_EN.md) · [General specification](../RBG_SSM/TZ_EN.md)

## Scope

Add defense selection to each of the [ten templates](TZ_ALL_SLOTS_EN.md) for regular starbases in SSM 4K on Stellaris `v4.6.*`. The first stage covers choosing and saving designs, calculating shortfalls and displaying the planned work before purchase. Equipment-only purchases retain the 0.1.1 rules.

A working order requires verified resource prices, duration, queue handling, available capacity and construction of the selected design. While these [research questions](DEFENSE_ORDERS_EN.md#proposed-test) remain open, mark orders containing defenses as previews in the test build and disable payment for them. Never present the equipment subtotal as the combined total. Agree on payment and fulfillment of mixed orders after testing.

## Shared template editor

- Place Equipment and Defenses tabs to the right of “+ New”. Preserve the movable window’s dimensions and position, template number, starbase name and design warnings. Both tabs share one draft, a visibility checkbox and the Save and Cancel buttons. Switching tabs keeps edits without committing them.
- Keep the existing catalogs, group order and 300-position limit for modules and buildings under Equipment. A template can contain equipment, defenses or both.
- Under Defenses, display one full-width scrollable catalog with Defense Platforms and Ion Cannons sections. Each row shows a type icon, the player’s design name, capacity per unit and a “+” button. Exclude foreign designs and SSM service hulls. Store a reference to the specific design. Matching the name or hull type alone is insufficient.
- Below the catalog display capacity before and after the order, then a Design / Built / To build / Target table. Selecting the same design again raises the target in its existing row. Support “−”, “+” and group removal. Lowering a target leaves existing defenses in place. Defense capacity depends on the starbase and stays separate from the 300 equipment positions.
- The final quote should show equipment and defense subtotals, then total resources and adjusted duration. Explicitly identify any incomplete estimate.

## Order tooltip

Extend the [existing summary](TZ_AUTO_DESIGNS_EN.md#order-tooltip) when hovering over any visible template in Defenses → Defense Designs. Use the saved slot and selected base even after closing the editor or opening a different draft.

1. In Composition, show Defenses after equipment. For each design to be built, show type, name, target and remaining quantity. Use one row per design in template order. Count only units of that design at the selected base. Distinguish platforms from cannons even when names match.
2. Show the additional capacity and resulting usage at the base. Each `military_station_small` platform takes 1 unit and each `ion_cannon` takes 8. See the [game data table](DEFENSE_ORDERS_EN.md#available-stellaris-features) for sources and conditions. Populate the tooltip from the calculation.
3. Keep completed targets in the editor. Hide empty sections in the tooltip. Show reasons for skipped work, insufficient capacity or rejection separately from the work list. Retain a valid quote during a resource shortage.
4. Ask the player to reselect a missing or ambiguous design. Hide stale numbers and suggest refreshing the quote at this base. Never substitute an individual ship name, service hull or unrelated design. Preserve native lines and rejection reasons.

## Reference case

Use [Deneb in TEST.sav](DEFENSE_ORDERS_EN.md#reference-case) with no other orders for these designs. The editor already counts 10 platforms and 8 cannons of the respective designs. Targets of 13 and 10 should produce the following tooltip excerpt.

> **Defenses**<br>
> Platform “Admiral Ushakov” ×13, build 3<br>
> Ion Cannon “Nikolai Basov” ×10, build 2<br>
> Defense capacity used 154 → 173 (+19)

These numbers are test data. If all 13 platforms are present, only two cannons remain in the work list, taking 16 additional units.

## Checks

- First verify retrieval of the design name in the catalog and tooltip, including a design with zero built units. In `logs/script_documentation/localizations.log`, `GetDesignName` is listed for ships and starbases. Direct text substitution from `design` needs in-game confirmation. Check access to saved references after closing the window.
- Synthetically check slot isolation across 01–10, repeated selections, distinct designs of one type, targets below and above existing counts, two bases, all 300 equipment positions filled and the calculation 3 + 2 × 8 = 19. Test 18 and 19 free units, stale row removal and matching substitutions in both languages.
- In game, use a save copy to check scrolling and hidden tabs releasing the mouse wheel, long names, saving and canceling on both tabs, switching slots, reloading, renaming, revising and deleting a design. Compare the summary at two bases and after meeting a target. Verify that previews take no payment and equipment-only orders still work as before.
