# RBG_SSM_4K — defense pricing and the native queue

## Contents

- [Implications for templates](#implications-for-templates)
- [From the menu to payment](#from-the-menu-to-payment)
- [What the game saves](#what-the-game-saves)
- [Script access](#script-access)
- [Scope of verification](#scope-of-verification)

[Русский](RESEARCH_DEFENSE_QUEUE_RU.md) · [Design cost calculation](RESEARCH_DEFENSE_COST_EN.md) · [Defenses in templates](DEFENSE_ORDERS_EN.md)

## Implications for templates

Stellaris 4.6.2 can price even the first platform of a given design without placing an order. The engine requests the price when filling the menu, validating the command and processing the order. No script interface was found for SSM to request that calculation for a design and a specific base or to read its result from the queue before payment.

A combined order requires base and adjusted costs per resource, plus base and adjusted time. Only applicable work and missing units contribute to the totals. Even access to a previous payment would leave the base cost and the current bonuses at another station unresolved. Reusing a previous price or treating an unknown resource as free would be unsafe.

## From the menu to payment

The installed build has SHA-256 `051e30fd356609ce7ab3c9ec51d0a6a3227b46613c8e1664c0dbc4ad170f598a`. Addresses are relative to the image base and specific to this build.

| Stage | Static observations |
|---|---|
| List and tooltip | Calls at 0x174AE36 and 0xC18A75 use method 0x48 of table 0x2599030. Handler 0xC195B0 supplies the design and construction context to the calculation at 0xC1EF00. |
| Design selection | Code at 0x174D4B0 prepares a buildable with the same table and a command with table 0x25B7800. The call at 0x174D5F6 validates the command before dispatch at 0x174D626. |
| Validation | The path at 0xBDC7E0 goes through 0xBDC720 to request the price again at 0xBDC7CC. Construction eligibility is checked separately via 0x89E140 and method 0x60 at 0x89E276. The `possible_construction` conditions do not receive the price table as a result of this check. |
| Order processing | The `CAddBuildableToQueueCommand` path at 0xBDC5B0 passes the order to 0x89E550. When filling the item via 0x89F080, the call at 0x89F0C5 requests the price using the same method 0x48. The call at 0x89F3E0 passes resources to the economy for processing. |

The command writer at 0xBDC490 specifies `country` and `queue`, then passes the buildable to 0x89F8C0. This data contains no amount taken from the text in the `cost` field. Placing a regular order initiates its own calculation and payment. It provides no advance quote for a combined template purchase.

## What the game saves

For `construction.item_mgr.items` the writer at 0x89EDC0 records `queue`, `paying_country`, `progress`, `progress_needed` and `resources`. It then calls 0x89F8C0 for the nested object. For `buildable_defense_platform` the writer at 0x9DEBE0 records `ship_design_implementation` and `starbase`. The design description contains `design`, `upgrade` and `growth_stage`. The amount belongs to the queue item. There is no separate price before discounts in that record.

Two items in `TEST.sav` at base `304`, queue `10798`, payer `0`. Only alloys from `resources` are shown. Both orders also require other resources.

| Item | Design | Name | Alloys | `progress` | `progress_needed` |
|---|---|---|---:|---:|---:|
| `234881285` | `100669164` | Admiral Ushakov | 2,091.6 | 0 | 0.01874 |
| `201326920` | `33555827` | Nikolai Basov | 5,706 | 0 | 0.14995 |

Zero progress on a placed order does not imply that payment is still pending. For Admiral Ushakov the [component comparison](RESEARCH_DEFENSE_COST_EN.md#queue-comparison) yielded 2,324 alloys before the discount. The queue records the discounted amount.

## Script access

| Name | Registration |
|---|---|
| `buildable_defense_platform` | Data type 0x3E4D, registered at 0x70B40. Used when reading and writing the buildable description. |
| `add_buildable_to_queue_command` | Internal command 0x3E35, registered at 0x9EA80 via 0x1C3F2C0. Of 364 command registrations examined, this one handles placing an order. |
| `starbase_buildable_is_in_queue_before` | Trigger 0x4A8B in `starbase` scope. At 0x1BF9950 both arguments are resolved via 0x1BF9760. Diagnostics at 0x1BF9A00 identify modules and buildings as valid inputs. The order check at 0x1BF9BF0 returns a boolean. |

An example in `common/starbase_buildings/00_starbase_buildings.txt` checks whether `shipyard` precedes `fleet_academy`. This trigger cannot read a platform design, quantity or price. The `queue_actions` effect concerns fleet orders.

The review of `logs/script_documentation/` covered `effects.log`, `triggers.log`, `scopes.log` and `localizations.log`. Neither the buildable type nor the queue insertion command appears as a script operation. No scope link to `construction_queue` or `queue_item` was found either.

The numbers of registration sites for effects at 0x43D000 and triggers at 0x3DBE90 matched the documented name counts of 1,147 and 1,176 respectively. Constant identifiers matched 811 effects and 950 triggers. All remaining documented names belonged to the `every_`, `ordered_`, `random_`, `any_` and `count_` families. Checking names matters because some internal commands, such as `remove_ship_design`, have effects of the same name.

## Scope of verification

For payer `0` the checks covered queue references, reverse membership in `items`, buildable fields and resource amounts. `GAME.sav` contained 521 orders at six bases and `TEST.sav` contained 397 at five. All 397 matched the earlier snapshot by identifier and checked fields. This yields 521 distinct orders for 13 designs in one campaign.

This was a static review of the installed build and two saves. No game session or trial purchase was started. The finding is limited to the native queue access path examined here. The research leaves the editor, purchase conditions and 0.1.5 launcher configuration unchanged.
