# RBG_SSM_4K 0.1.9 — ion cannon pricing and combined order trial

## Contents

- [Test sequence](#test-sequence)
- [Price per cannon](#price-per-cannon)
- [Template 01 at Khamkad](#template-01-at-khamkad)
- [Ordering and completion](#ordering-and-completion)
- [Acceptance](#acceptance)

**Approved** · [Русский](TZ_PLATFORM_ORDER_RU.md) · [Platform price](TZ_PLATFORM_TECH_PRICE_EN.md) · [Native queue](RESEARCH_DEFENSE_QUEUE_EN.md) · [Four totals](RESEARCH_DEFENSE_COST_EN.md#four-template-totals)

## Test sequence

In a separate 4K test build for Stellaris `v4.6.*`, first price ion cannons and check both defense categories, then test one paid order for the entire template in the screenshot. Keep the working 0.1.8 build separate. Leave playsets and saves unchanged.

The 0.1.8 simulation confirmed 55 slots and 3 300 base days for defenses. The displayed 52 900 alloys before discounts and 47 610 after cover only 23 platforms. Defense purchases remain blocked even without cannons. A separate anchorage order passed the simulation through installation in the first slot.

## Price per cannon

1. Apply a single standard mechanical `ion_cannon` rate based on owner research to all cannon designs, including Soviet designs. Build defenses from the selected designs. Keep platform rates from 0.1.8 unchanged. Store both sets on the empire and update them on load, first opening without data, relevant research and Recalculate.
2. Obtain inputs through `Instruments/Stellaris_Parser`. In 4.6.2 the hull costs 1 000 alloys and the `ION_CANNON_CORE` section another 500. Include one mandatory T weapon, 6 large defense slots, 3 auxiliary slots, reactor, sensors and platform computer. Independently maximize each resource across unlocked parts with nonnegative power balance. Include reactor boosters. Exclude unarmed builds. Check `tech_titans` and component conditions including `tech_archaeo_titan_beam`.
3. Round the unit rate before discounts using platform rules. For dark matter maximize across cannon parts. Its reactor costs 8 and each large deflector costs 1. Do not transfer platform rates of 4 and 3 to the cannon. Without the required technologies the corresponding costs are zero. Block orders with an explanation if any required type has an incomplete quote.
4. Apply common defense modifiers and applicable category bonuses. Exclude `ship_military_station_small_cost_mult` from cannons. Show subtotals per type and the overall total including equipment in the editor and tooltip. Label defense costs as research-based.

An external calculation using the technologies in `TEST-1.sav` on 2210.06.17 gives 5 224 alloys before rounding. This includes 1 500 for hull and section, 2 083 for the weapon, 1 320 for defenses, 90 for auxiliaries and 231 for required equipment. Gases peak at 9.999 and crystals at 31. Artifacts peak at 125 for the ancient weapon plus 6 × 50 for defenses.

| Resource | SSM rate per 1 cannon | Nikolai Basov in the queue per 1 cannon |
|---|---:|---:|
| Alloys | 5 250 | 5 706 |
| Exotic gases | 10 | 15.332 |
| Rare crystals | 35 | 29 |
| Minor artifacts | 425 | 0 |
| Zro | 3 | 5 |
| Living metal | 3 | 5 |

The remaining 4 resources are zero. The final column matched 32 orders for the design with the `RB_ST_ION_CANNON_CORE` section. For each resource the SSM rate may exceed or fall below the price of a specific design. The mod reads no saves and uses no hardcoded design names.

## Template 01 at Khamkad

Reference snapshot — `TEST-1.sav`, 2210.06.17, starbase 315. Out of 172 equipment targets, expect 150 modules and 18 buildings. The saved shortfall for this base excludes `deep_space_black_site`, `nebula_refinery`, `recruitment_office` and `transit_hub`. Use current applicability checks for new orders.

Defenses — Marshal Chuikov ×4, Marshal Kazakov ×5, General Rodimtsev ×4, Marshal Rokossovsky ×4, Nikolai Basov ×4 and Admiral Gorshkov ×6. This gives 23 platforms and 4 cannons. An empty base needs 23 + 4 × 8 = 55 slots out of approximately 230. The equipment limit of 300 is separate.

| Resource | Total base cost | Adjusted equipment | Adjusted platforms | Adjusted cannons | Total payable |
|---|---:|---:|---:|---:|---:|
| Alloys | 90 850 | 9 992.5 | 47 610 | 21 000 | 78 602.5 |
| Exotic gases | 500 | 0 | 414 | 40 | 454 |
| Volatile motes | 230 | 0 | 207 | 0 | 207 |
| Rare crystals | 370 | 0 | 207 | 140 | 347 |
| Minor artifacts | 16 385 | 1 523.75 | 10 764 | 1 700 | 13 987.75 |
| Dark matter | 25 | 18.75 | 0 | 0 | 18.75 |
| Zro | 58 | 0 | 41.4 | 12 | 53.4 |
| Living metal | 58 | 0 | 41.4 | 12 | 53.4 |

Minerals and nanites are zero. In this example platforms get a 10 % discount and cannons get 0 %. Total base time is 32 760 + 23 × 60 + 4 × 480 = 36 060 days. Adjusted duration in an empty queue is 10.23429 + 23 × 60 / 3 202.3 + 4 × 480 / 3 201 ≈ 11.265 days, rounded up once to 12 days. Defenses alone take 2 days. Do not add individually rounded durations. Verify income, balances and actual in-game duration separately.

## Ordering and completion

- For all 10 records, allow purchases through the existing template entry in the defense design list. Include only applicable shortfalls by component and design at this base. Before purchase check ownership, designs, quote freshness, limits, speed, equipment conditions and every resource balance. Block purchases for a detected defense queue, inconsistent occupancy, unknown price or zero total shortfall. Preserve the existing equipment-only order.
- Compute base and adjusted costs and durations independently. Pass the adjusted total to a single SSM service hull. Prevent bonuses from applying twice. Saving and recalculating never order construction. The native queue handles payment and cancellation.
- On `on_ship_built`, process the service hull once. Before installation check owner, starbase, template revision, design references, shortfalls and free capacity excluding the service hull. Install equipment under existing rules. In this base's fleet call `create_ship` for each missing `military_station_small` and `ion_cannon` using design references. Remove only the service hull. Prevent repeated charges or delivery. On a mismatch stop delivery, report the error and log expected and actual composition.
- A separate snapshot of the order at payment time remains unconfirmed. Test on a single-player save copy with an empty queue. Until completion avoid editing the template or designs, recalculating the price or adding orders. Automatic refunds are not guaranteed if data changes after payment.

## Acceptance

- Run synthetic checks for clean generation, both localizations, 10 records, 10 resources, partial research, power balance and independent maxima. Check the four totals against the snapshot, single-category and mixed orders, resource shortage, exact capacity and overflow, skipped entries, owner change, missing design, stale quote and repeated event.
- In game the player verifies the quote before purchase on a save copy. Stop before payment if it differs. While paused check one queue entry and a single charge. Separately test cancellation before work starts, refund and absence of delivery. Complete the entire order from the original copy.
- Check duration, equipment, all 6 designs, occupancy, absence of a service hull and doctrine compared with normal construction. Reopening and reloading should show 0 missing when targets are met. Increase one target by 1 and check an order for exactly 1 unit. Compare saves, `game.log` and `error.log`. Only the in-game trial confirms actual charges, duration and installation.
