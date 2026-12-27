# SSM 4K — order tooltip under Defenses

## Contents

- [Player request](#player-request)
- [Sources of the lines](#sources-of-the-lines)
- [Quote data](#quote-data)
- [In-game checks](#in-game-checks)

[Русский](RESEARCH_TOOLTIP_RU.md) · [Draft specification 0.0.24](TZ_AUTO_DESIGNS_EN.md) · [List layout](RESEARCH_DEFENSE_LIST_EN.md)

## Player request

When hovering over an SSM order in the defense design list, omit Size, Hull Points, Power, Sensor Range and FTL Capability. Retain the title, build time and reasons why an order is unavailable. Add the price at the selected starbase and the composition in saved group order. The player chose to show both the target and the quantity to build. For example, ten installed shipyards with a target of thirteen should read “Shipyard ×13, build 3”.

Keep regular platform and ion cannon tooltips intact. Grouping and the class label remain unchanged.

## Sources of the lines

The investigation covered Stellaris 4.6.2 (9281), Proper 4K UI (3846408463) and SSM 4K 0.0.23. Addresses are relative to the start of the installed game image. The `starbase_view_buildable_ship_list_entry` row in `interface/starbase_view.gui` defines fields in the list itself. The five tooltip attributes have no separate widgets in that row.

| Stage | Game behavior |
|---|---|
| `0x174D400` → `0xC18750` | Assembles the platform purchase tooltip, including the title and cost. |
| `0xC18AB5` → `0xDF4AB0` → `0xF3A160` | Adds the design description. The size heading uses `SIZE`. The game selects `SHIP_FTL_YES` or `SHIP_FTL_NO` after the stats. |
| `0xF3A8AE` → `0xFAC330` | Iterates over nonzero stats. The table at `0x25D37A0` includes `SHIP_STAT_HITPOINTS`, `SHIP_STAT_BUILD_TIME`, `SHIP_STAT_POWER_USAGE` and `SHIP_STAT_SENSOR_RANGE`. |
| After the description, `0xC19940` → `0xF3C2F0` → `0xE4AD40` | Checks purchase requirements including the hull's `possible_construction`. This is where SSM already provides the rejection reasons in the screenshot. |

The `custom_tooltip` entry in `logs/script_documentation/triggers.log` describes text replacement for enclosed conditions. This agrees with the [community trigger reference](https://github.com/OldEnt/stellaris-triggers-modifiers-effects-list/blob/master/4.4.5_game_triggers.log) for an earlier version. SSM conditions have no control over the preceding design description. No per-hull switch for these five lines was found in the inspected path. Clearing shared keys would affect other designs and could leave unlabeled values. Changing hull stats would affect the design itself.

**Agreed trial for 01.** Add a summary to SSM purchase conditions, retaining the native description above it. A fully custom tooltip would require a separate hover area specific to SSM rows or a custom interface. Binding that area to the correct design while preserving the native click action remains unverified. These changes are outside the current implementation.

## Quote data

- The owner's [saved record](../../Instruments/RBG_SSM/records.py) for 01 stores order in `rbg_ssm_s1_rN` and targets in `rbg_ssm_s1_qtyI`. N is a row position and I is a component ID. Show each group once. Use the saved template and exclude the draft and data from the last station opened.
- The [starbase quote](../../Instruments/RBG_SSM/economy.py) for 01 stores `rbg_ssm_4k_q1_dueI`, six resource amounts and `rbg_ssm_4k_q1_days`. Use the adjusted totals, preserve fractions and show nonzero resources with their icons. Use `$COST$` for the price label and existing names such as `$sm_shipyard$`. A separate SSM key is proposed for Composition. The game key `FLEET_COMPOSITION` means Fleet Composition.
- The screenshot's 21600 matches the service hull's `base_buildtime`. The price and duration depend on the station. If the native block remains, label the calculated order duration explicitly. Show the reason when no work remains. Check for duplicate cost information on available orders.
- Verify current demand, component eligibility, resource totals and duration. For completed targets, show “build 0”. Explain local exclusions. Distinguish an empire limit from a target already met at this base. Hide stale amounts and quantities. Insufficient stock alone does not invalidate a quote. Slots 02–10 have no separate saved starbase quote yet. Never substitute 01's price or change purchase eligibility.

**Verified in the [model](../../Instruments/RBG_SSM/check.py).** The tests covered variable values and purchase eligibility. The model does not render tooltips.

| Scenario | Result |
|---|---|
| Target 13 Shipyards and 1 Crew Quarters, existing 10 and 1 | Build 3 and 0. With no bonuses, 150 alloys and 540 days. |
| Shipyard count increased to 13 after the quote | Purchase blocked. The old 150 and 540 remain until recalculation. Opening the editor clears the quote. |
| Nebula Refinery and two Shipyards | Outside a nebula, 0 and 2, 100 alloys and 360 days. Inside, 1 and 2, 200 alloys and 720 days. |
| Two resources with modifiers | 146 alloys and 75 Zro, 360 days. With 74 Zro the quote remains valid but purchase is blocked. |
| One Shipyard at a 45% discount | 27.5 alloys and 180 days. |

## In-game checks

1. First test a single shipyard group at two bases with different installations. [Earlier diagnostics](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md) found that localization received the station ship as `This`. In `scopes.log`, scripts can use `starbase` from a ship. In `localizations.log`, the ship lists `Owner` and `Fleet`. Direct access to starbase variables from text needs verification. Compare base name, target, remaining quantity and cost after closing the editor and switching bases.
2. Check whether a summary appears on available orders through `success_text` and unavailable orders through condition text. Retain resource and slot shortage messages. Once the manual button is removed, `rbg_ssm_4k_quote_refresh` should direct the player to open the editor at this base. Suppress that prompt if no work remains.
3. Check totals against the queue, exclusions, order and readability for long templates of up to 77 groups and 300 positions. Check 02–10, a regular platform, an ion cannon and the error log. If data access or success text fails, never substitute values from another base.

No in-game checks were performed. The [draft specification for 0.0.24](TZ_AUTO_DESIGNS_EN.md#order-tooltip) includes the summary below the native lines.
