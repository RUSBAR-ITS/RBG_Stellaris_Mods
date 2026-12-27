# RBG_SSM_4K — order protection, resource shortages and Soviet section pricing

## Contents

- [Scope](#scope)
- [Template lock](#template-lock)
- [Resource shortages](#resource-shortages)
- [Defense rate selection](#defense-rate-selection)
- [Soviet sections](#soviet-sections)
- [Reference calculation](#reference-calculation)
- [Checks](#checks)

**Approved for the trial build** · [Русский](TZ_REFINEMENTS_RU.md) · [Plan after 0.2.0](PLAN_EN.md)

## Scope

In the [consolidated 0.2.1 specification](TZ_021_EN.md) for Stellaris `v4.6.*`, shortages and rates apply to all ten templates. The experimental lock covers 01 and 02. Version 0.2.0 uses standard rates. [Tab subtotals](TZ_TAB_TOTALS_EN.md) have a separate specification.

## Template lock

- From payment until completion or cancellation of the last order for that number at any starbase in the empire, open the template in read-only mode. Include both waiting and active orders, even while paused. Apply the same rule to equipment, defenses and mixed orders.
- Keep both tabs and navigation to other numbers available. Prevent changes to contents, targets, sequence and menu visibility as well as any overwrite of the locked number. Check again before writing, including when saving a previously opened draft or creating a new template over an occupied number. Explain the lock in a tooltip.
- Scope each lock to one empire and template number. Other numbers, orders in other empires and ordinary defense platforms are independent. Preserve existing purchase requirements. Opening the editor, refreshing prices and loading a save must preserve the contents of paid orders and any active locks.

**Research result.** The [designer, queue and cancellation checks](RESEARCH_TEMPLATE_LOCK_EN.md) found no way for script to read a pending order’s template number in Stellaris 4.6.2. The `on_ship_built` callback distinguishes numbers at completion. The two-slot refundable reserve experiment is agreed. The player verifies the result in game. Do not lock every template based on starbase activity.

## Resource shortages

For each missing resource in the purchase rejection tooltip under Defense Platform Designs, show just its icon and the amount missing. Do not add columns for required amounts or stockpiles. Retain the regular summary of the whole order.

For each resource, subtract the owner's current stockpile from the discounted cost of all eligible additions in the saved template. Show only positive differences. Check `resource_stockpile_compare` in owner scope for reading the stockpile. Verify that the amount agrees with purchase eligibility as stocks change. At a price of 18.75 with 14 in stock, show 4.75. Hide the row at 18.75 or above. Exclude skipped items and existing equipment or defenses from charges.

## Defense rate selection

- Once the owner has researched `rb_st_soviet_technology`, apply Soviet rates to **all** of its platforms and ion cannons, including designs with standard sections. The `rb_st_soviet_sections` edict grants the technology. Edict status and actual design sections have no bearing on the rate.
- Without the technology, including games without `RB_ST`, retain standard [platform](TZ_PLATFORM_TECH_PRICE_EN.md) and [ion cannon](TZ_PLATFORM_ORDER_EN.md) rates. A game without `RB_ST` must run without errors from references to missing definitions.
- Store both base rates on the empire. Refresh on load, first opening with missing data, acquisition of a relevant technology and the Recalculate button. Replace all amounts on each refresh, including zeros. Recalculation while paused preserves the draft.
- Count only missing units of the selected designs. Apply the starbase's category cost modifiers once. Keep delivery of the chosen designs, capacity checks, time calculation and a single order including equipment.

## Soviet sections

Keep existing rules for weapons, hull, section costs, reactor, sensors and computer for each type. Retain the cannon's mandatory T weapon. Change the distribution of defenses and auxiliaries.

| Object | Slot size | Shields | Armor | Hull plating |
|---|---|---:|---:|---:|
| One platform section | M | 2 | 2 | 6 |
| Complete platform, two sections | M | 4 | 4 | 12 |
| Complete ion cannon, one section | L | 4 | 4 | 7 |

Count crystalline plating `*_CRYSTAL_ARMOR_*` as hull plating. Regeneration belongs to auxiliaries. Count archaeotech shields and armor in their respective groups.

| Auxiliary equipment | Component family | Count per complete design |
|---|---|---:|
| Reactor boosters | `REACTOR_BOOSTER_*` | 20 |
| Shield capacitors | `SHIELD_BOOSTER` | 20 |
| Shield hardeners | `SHIELD_HARDENER_*` | 5 |
| Armor hardeners | `ARMOR_HARDENER_*` | 5 |
| Hull regeneration | `AUTO_REPAIR`, `AUTO_REPAIR_2`, `AUTO_REPAIR_3` | 20 |
| Auxiliary fire control | `FIRE_CONTROL_1` | 5 |

For both models count up to 75 auxiliaries **once per complete design**. Only unlocked options qualify. A group with no available components contributes zero. Do not reassign unused slots to other groups.

Maximize each resource independently over available combinations with a nonnegative power balance. With all three regeneration options unlocked, 20 standard units yield a maximum of 400 alloys and 20 of the best nanite units yield a maximum of 60 nanites. Include both maxima in the rate. Each calculation still uses at most 20 units.

Round the total per unit under the existing rules before multiplying by quantity and applying discounts. Retain the platform's dark matter exception, independently adding 4 for the unlocked reactor and 3 for unlocked deflectors. For the cannon use component costs with four shield slots.

## Reference calculation

Calculation based on the player's technologies in `TEST-3.sav` and Stellaris 4.6.2 data. Soviet sections are unlocked. The defense allocations were checked against the Marshal Chuikov and Nikolai Basov designs. The following rates use unlocked parts before discounts. These are reference values for 0.2.1.

| Resource | Platform | Ion cannon |
|---|---:|---:|
| Alloys before rounding → rate | 3 484 → 3 500 | 6 396 → 6 400 |
| Exotic gases | 45 | 35 |
| Volatile motes | 10 | 0 |
| Rare crystals | 20 | 35 |
| Minor artifacts | 560 | 525 |
| Zro | 5 | 5 |
| Living metal | 5 | 5 |
| Dark matter, nanites, minerals | 0 | 0 |

Auxiliaries contribute 1 250 alloys to each rate. With these technologies, 23 missing platforms and 4 cannons cost 106 100 alloys before modifiers, excluding equipment. This empire has only standard regeneration unlocked among the three options, so the price includes no nanites.

## Checks

- Before implementing the lock, distinguish queued orders 01 and 02 with identical contents and an ordinary platform. Check ordering while paused, waiting behind another order, cancellation and completion. Then check one number at two bases, unlocking only after the last order, another empire, reloading and an attempt to save an old draft.
- In synthetic tests cover all ten numbers, fractional shortages and several missing resources at once, exact stock, both models with and without the technology, partial unlocks, three regeneration variants, power boundaries, rounding, discounts and repeated recalculation. Compare against an independent slot-by-slot calculation.
- In game the player checks an edict granting the technology, recalculation while paused, both rates on standard and Soviet designs, the tooltip as stocks change, mixed order charges, cancellation, delivery of the chosen designs and `error.log` on a copy of a save. Separately test startup without `RB_ST`.
