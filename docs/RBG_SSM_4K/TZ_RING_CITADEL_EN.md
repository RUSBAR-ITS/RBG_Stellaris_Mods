# SSM 4K — orbital ring and deep space citadel templates

## Contents

- [Approved scope](#approved-scope)
- [Target and editor](#target-and-editor)
- [Levels and capacity](#levels-and-capacity)
- [Equipment selection](#equipment-selection)
- [Defense and ordering](#defense-and-ordering)
- [Implementation sequence](#implementation-sequence)
- [Verification and acceptance](#verification-and-acceptance)

## Approved scope

**Approved, including the amendment to item 3 from 0.3.4 and the [orbital ring rules](TZ_RING_CONFLICTS_EN.md) for [trial build 0.3.5](CHANGELOG_EN.md#orbital-ring-restrictions-035).** [Русский](TZ_RING_CITADEL_RU.md) · [Release 0.3.0](README_EN.md#version-030) · [Catalogue with costs](CATALOG_RING_CITADEL_EN.md)

Extend single-player SSM 4K to player-owned orbital rings and deep space citadels. Preserve the behaviour of standard starbases in 0.3.0. Support for both new objects is outside release 0.3.0. Leave standard SSM, ESS, RB_ST, playsets and game files unchanged.

**Numbering.** Each empire has three independent sets of ten slots, 01–10. All levels of a type share its set. A player can open template 03 from a tier III ring on a tier I ring. Template 03 on standard starbases and deep space citadels retains its own contents. Independent slots permit concurrent orders across types. This requires separate service designs and reserves. A global slot lock would couple unrelated orders.

| Object | Equipment | Defenses | Editing during construction |
|---|---|---|---|
| Standard starbase | 22 modules, 55 buildings | As in 0.3.0 | Lock 01 and 02 |
| Orbital ring | 18 modules, up to 45 buildings | Platforms, cannons from tier III | Lock 01 and 02 for rings |
| Deep space citadel | Up to 18 buildings | Platforms and cannons from tier I | Lock 01 and 02 for deep space citadels |

The counts cover candidates. Re-evaluate availability at the selected object. The regular `starbase_citadel` remains a standard starbase. Waystations and arkships are outside this scope.

## Target and editor

1. Place Templates in the selected ESS window, beside modules on a ring and buildings on a deep space citadel. Show the type and name, plus the planet for a ring. Confirm that the button identifies the actual station, its ship or its fleet. If only a system is available, prevent opening for new types until the target is unambiguous. The `galactic_object.starbase` path can resolve to the primary starbase.
2. Bind the target and owner until the editor closes. Validate them before saving, recalculating, purchasing and delivering. Store composition, defense projects, order, visibility and reserves by owner, type and slot. Bind quotes to the individual object and current composition. A level change keeps the template set and requires recalculation. Ownership loss, a missing target or a type mismatch must never redirect a job.
3. Reuse one editor with navigation, creation, switch confirmation, cancellation, save and Recalculate. Keep both standard equipment columns on rings and deep space citadels. On deep space citadels leave the Modules heading and empty list on the left and show all available buildings with checkboxes under Buildings on the right. Remove the separate full-width list. Omit module counters and module slot checks on deep space citadels. Show composition and estimates underneath. Retain both design lists on Defense. The visibility checkbox applies to the saved slot within its type.
4. Limit equipment to 300 units per template in total. Repeated modules raise the target, each building can be selected once. Count existing equipment on the target only. Build `max(0, target − installed)` per ID. Retain excess items. Preserve the 0.3.0 gap warning and the first write at installed count + 1. Saving is allowed when slots are scarce. Purchase requires enough room for the entire applicable remainder.
5. Prevent edits to 01 and 02 while any order for the corresponding type and slot remains active. Allow viewing, navigation and a second order on another object. Cancelling one of two orders leaves the lock in place until the other unit returns. Slots 03–10 retain the 0.3.0 behaviour without reserves.

## Levels and capacity

| Hull | Modules | Buildings | Defense slots | Ion cannon |
|---|---:|---:|---:|---|
| `orbital_ring_tier_1` | 2 | 0 | 2 | No |
| `orbital_ring_tier_2` | 3 | 1 | 4 | No |
| `orbital_ring_tier_3` | 4 | 2 | 6 | Yes |
| `starbase_deep_space_citadel_1` | 0 | 1 | 9 | Yes |
| `starbase_deep_space_citadel_2` | 0 | 2 | 12 | Yes |
| `starbase_deep_space_citadel_3` | 0 | 4 | 15 | Yes |

These are Stellaris 4.6.2 base values. Use effective ESS limits and the actual occupancy of each row. A tier I ring with no extra slots cannot fit a building. For defenses include the hull, active local and owner modifiers, occupancy and queue checks as in 0.3.0. Require native room for the service order even for equipment alone. Exclude future capacity from the same order.

The Defense-Grid Supercomputer adds 8 slots and the Reloading Bay 2. The 13 ring weapon module types can each add one slot per instance only when `triggered_station_modifier` applies. Check the attached planet for `holding_orbital_assembly_complex` held by the owner's overlord. Exclude other rings and neighboring stations.

## Equipment selection

The [catalogue](CATALOG_RING_CITADEL_EN.md) contains 74 distinct definitions. Rings have 18 dedicated buildings, 25 explicitly shared buildings and two broadly gated ones. Deep space citadels have 16 explicitly allowed buildings and two broadly gated ones. Seven occur in both lists. Apply the actual `reloading_bay` and `immigration_bureau` conditions, including government and neighbors. A filename, `starbase_type` or economic category alone cannot identify the correct list.

| Case | Behaviour |
|---|---|
| Catalogue filter | Preserve `potential`, technology, DLC, traditions, empire type, planet, capital status, designation, owner and system conditions. Keep saved rows when changing the target. |
| Missing dependency or conflict | For visible entries block addition in both directions and explain why. Allow removal, decrement and reordering. Until corrected, block both direct saving and saving when switching slots. |
| Already present, unsuitable environment under 0.3.0 rules or occupied empire limit | Explain the skip and exclude it from totals. Keep the remaining applicable rows. Disable orders when nothing remains. |
| Mandatory condition fails for a remaining row, busy row, insufficient space or stock | Block payment. Show missing quantities in the final column. Recheck eligibility before installation. |

**Ring.** Orbital Shipyard and Orbital Beastport exclude one another in the template and system, including construction. Use `orbital_ring_shipyard` and `orbital_ring_beastport`. An ordinary shipyard on a starbase does not impose that restriction. Orbital Growth Chamber requires an Orbital Shipyard. Naval Logistics Office requires an Orbital Anchorage. Count ordinary `anchorage` only if already present on this very object. Each dependency accepts one installed unit or an applicable earlier row of the same template. A separate queue or another station cannot satisfy it.

Under the [0.3.5 amendment](TZ_RING_CONFLICTS_EN.md), check the six pairs below when applying a template. Completed and queued equivalents on the host planet, capital status and planetary specialization allow adding and saving the rows. Skip ineligible rows without charging resources, time or slots. On rings the same skip rule covers system limits for the Communications Jammer, Disruption Field Generator, Transit Hub and Command Center.

| Ring building | Conflicting planet buildings |
|---|---|
| `ring_psi_corps` | `building_psi_corps` |
| `ring_orbital_shield_generator` | `building_planetary_shield_generator` |
| `ring_galactic_stock_exchange` | `building_galactic_stock_exchange` |
| `ring_embassy_complex` | `building_embassy`, `building_grand_embassy` |
| `ring_noble_estates` | `building_noble_estates` |
| `ring_slave_processing_facility` | `building_slave_processing` |

**Deep space citadel.** Listening Post and Dark Matter Listening Post conflict on the same object. Preserve checks for installed `detection_array` and `dark_matter_detector` without adding them to this catalogue. Opposite storm arrays conflict in the template and across the system, counting stations, planets and construction.

**Shared limits.** Where available, enforce a system limit of one each for Communications Jammer, Disruption Field Generator, Transit Hub, Command Center and Mercenary Garrison. Command Center requires ring tier III. Include native construction. Interstellar Recruitment Office has one shared empire limit including standard starbases. Concurrent paid orders must never deliver two copies. Preserve individual conditions for nebulae, ice, colonies, enclaves, dimensional objects and voidlures.

**Checks before enabling.** The filters for `dragon_hatchery`, `ice_mining_station`, `offspring_outlook` and `mercenary_garrison` admit rings, but `possible` checks a standard starbase level. Dragon Hatchery also checks ordinary `shipyard` or `beastport`. Avoid equating ring tier III with a standard citadel or substituting ring modules without confirmation. Enable only combinations confirmed by the native menu. On rings use the separate limits of `transit_hub` and `command_center` regardless of the reference to `communications_jammer` in `abort_construction_trigger`.

## Defense and ordering

- List up to 73 designs of each kind and allow 73 distinct defense targets in total, separate from equipment. Use this empire's designs, retain exact references and check type and availability before payment and delivery. Calculate each deficit on the target. A platform uses one slot, a cannon eight. Keep cannon targets saved on ring tiers I and II, skip them with an explanation and zero contribution to all totals. On ring III and all deep space citadel levels check technology, design and free slots.
- Retain technology-based platform and cannon pricing and the empire-wide RB_ST rule. When Soviet section technology is available, use Soviet rates regardless of actual sections. Deliver the selected designs. Refresh rates on load, first open without rates, relevant research and manual recalculation, including while paused. Reject stale or incomplete quotes.
- Compute four totals independently per tab. Sum base resources, adjusted resources, base days and days after each applicable bonus for the eligible remainder only. Each tab shows its own totals. The summary tooltip and the single queue entry combine both tabs. Add fractional times before rounding up once. Exclude time waiting behind other orders. Retain composition wherever 0.3.0 displays it.
- Include `influence` for Habitation Module from price extraction through stock checks, payment and native refund on cancellation. Ring equipment also needs `volatile_motes`. Preserve fractions and the actual economic categories. `ring_aura_emitter` uses a building slot and the `starbase_modules` cost category. Follow the parent of `sb_dimensional_shrines`. Check the conditional crystal cost of `storm_attraction_computer`. Exclude upkeep.
- One purchase from the selected object's Defense view charges the combined total once. On completion verify owner, type, station, paid composition and available space. Install in order, excluding new unpaid groups. Verify the result and remove only the service ship. Retain 0.3.0 post-payment failure behaviour without assuming automatic rollback.
- Send one SSM notification with object name and slot after verifying the entire order. Keep the setting, 30-day duration and navigation to the object or system. Cancellation, rejection, partial delivery, repeated events and ordinary construction must never create false or duplicate successes. Release the reserve exactly once under the 0.3.0 rules.

## Implementation sequence

1. **Target probe.** After approval, use a separate test build to follow the ESS button to the selected station and `on_ship_built` through `fleet.starbase` back to that station. Verify owner, type, ship, queue and defense spawn location for two adjacent citadels and the ring. Keep purchase disabled for any unverified route. Save IDs are test data only.
2. **Generator and data.** Extend the [profile](../../Instruments/RBG_SSM/profile.json) and [equipment selection](../../Instruments/RBG_SSM/equipment.py) using shared parser JSON. Keep one code per definition with per-type eligibility lists. Preserve `potential`, `possible`, `abort_trigger`, `abort_construction_trigger` and `destroy_trigger` in their respective contexts. Share eligibility logic, costs, UI and text. Allocate records and service designs on first use of each type. Compare definition count, payload size and memory use against 0.3.0.
3. **Order identity.** Key records, designs and visibility by type and slot. Use one service hull per pair and two reserves per type, giving 30 service designs and 6 resources. Extend [purchase checks](../../Instruments/RBG_SSM/orders.py), [defense estimates](../../Instruments/RBG_SSM/defense.py), cost, time and delivery. Review all cannon checks limited to `starbase_citadel`, including quote invalidation. Exclude service designs from combat design lists.
4. **Installation.** For the 12 definitions with `on_finished`, verify what `set_starbase_module` and `set_starbase_building` actually apply. Prioritize shipyard and beastport production modes, psionic auras, storms and voidlures. Prevent duplicate effects. Check planet and system state after delivery. Keep existing standard starbase restrictions.

Sources under the installed game's `common/` are `starbase_levels/02_orbital_ring_levels.txt`, `starbase_levels/04_space_citadel_levels.txt`, `ship_sizes/00_orbital_rings.txt`, `ship_sizes/00_space_citadel.txt`, `ship_sizes/00_starbases.txt`, `scripted_triggers/00_scripted_triggers.txt` and `scripted_triggers/05_scripted_triggers_biogenesis.txt`. For ESS use [station conditions](../../RBG_ESS_4K/mod/common/scripted_triggers/rbg_ess_station.txt) and [capacity](../../RBG_ESS_4K/mod/common/script_values/rbg_ess_capacity.txt). SSM baselines cover [composition](TZ_EQUIPMENT_RULES_EN.md), [pricing and reserves](TZ_REFINEMENTS_EN.md) and [completion](TZ_025_EN.md).

## Verification and acceptance

**Reference data.** In `TEST-2.sav`, Deneb contains five stations. The table records actual IDs and occupied rows in the save. In-game verification of the proposed implementation is pending.

| Object | Station | Ship | Queue | Modules / buildings |
|---|---:|---:|---:|---:|
| Standard starbase | 0 | 0 | 2 | 150 / 20 |
| Tier III ring at Avangard | 234 | 9662 | 10713 | 120 / 14 |
| Tier III deep space citadel | 280 | 10386 | 10767 | 0 / 7 |
| Tier III deep space citadel | 281 | 10388 | 10768 | 0 / 7 |
| Tier III deep space citadel | 282 | 10391 | 10769 | 0 / 7 |

**Synthetic checks after implementation**

- Verify two non-overlapping columns, an empty module list and building selection on a full deep space citadel.
- Verify both languages, 74 definitions, three 4K variants, every level and 30 type and slot combinations. Check independent drafts, visibility, reserves and quotes after switching and reloading. Repeat standard starbase regression checks from 0.3.0.
- Cover 299, 300 and 301 units, repeated modules, unique buildings, queues and exact fits. Check both conflict orders, all six planet pairs, prerequisite reordering, corrections and both save paths. Change level, owner, design and capacity after the quote.
- A ring targeting 11 Habitation Modules and 13 Orbital Anchorages with 10 of each installed needs 1 + 3 units, 350 alloys, 25 influence and 900 base days. An existing Naval Logistics Office adds zero. Reject three free slots and accept four with sufficient resources. Verify separate discounts and a single final rounding for a mixed order.
- With no bonuses or existing defenses, a tier I deep space citadel fits 1 cannon and 1 platform in 9 slots. Another platform exceeds capacity. On ring II the same target yields just 1 platform. Ring III permits a cannon by level, but 6 slots are insufficient. An installed Defense-Grid Supercomputer raises capacity to 14.

**Player verification on a save copy after building**

1. While paused, open the five objects in turn. On a deep space citadel select and clear checkboxes before and after scrolling, save a template containing selected buildings and reopen it. Compare titles, catalogues, occupancy and capacity with the native UI. The ring has 10 Orbital Beastports. All three deep space citadels have a Listening Post. Verify that Orbital Shipyard and Dark Matter Listening Post are blocked respectively.
2. Place an order on station 281 with room available. Only queue 10768 may change before completion. Then verify installed equipment, defenses and notification. The starbase, ring and two other citadels should retain their state except for native system-wide effects. Repeat for the ring and a second citadel. If equipment rows are full, first verify rejection and a defense-only order, then use an object with spare slots.
3. Order 01 on two deep space citadels, cancel one, save and reload, then complete the second. Verify that 01 remains available for rings and standard starbases while 01 is locked on deep space citadels. Check one payment per purchase, cancellation refund, unlocking, a single success, no duplicates or unexpected errors in `game.log` and `error.log`.
