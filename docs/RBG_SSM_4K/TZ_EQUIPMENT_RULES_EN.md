# SSM 4K 0.2.4 — equipment compatibility in the editor

## Contents

- [Scope](#scope)
- [Mutually exclusive pairs](#mutually-exclusive-pairs)
- [Prerequisites and order](#prerequisites-and-order)
- [Editing](#editing)
- [Implementation](#implementation)
- [Checks](#checks)

**Approved.** [Русский](TZ_EQUIPMENT_RULES_RU.md) · [Baseline trial](TZ_023_EN.md)

## Scope

Check the Equipment tab in all ten SSM 4K templates. Rules apply within a single template. An empire can keep separate templates for shipyards and beastports.

The review covered all 22 modules and 55 buildings for ordinary starbases in Stellaris 4.6.2. Restrictions follow availability, construction and cancellation conditions. AI preferences, synergy bonuses and purely geographical conditions do not create dependencies between rows.

## Mutually exclusive pairs

When either item is in the template, prevent adding the other in either order. Count an item even when the current base already meets its target.

| First item | Second item |
|---|---|
| Shipyard | Beastport |
| Storm Attraction Array | Storm Repulsion Array |
| Dark Matter Listening Post | Detection Array |
| Dark Matter Listening Post | Dark Matter Resonance Chamber |
| Dark Matter Listening Post | Listening Post |

Check external conflicts at the selected base within the vanilla scope. Shipyards and beastports check the system including construction in progress. Opposing storm control technology can be present or under construction at another starbase or planet in the system. The three Dark Matter Listening Post restrictions apply to the base itself. An ordinary Listening Post is compatible with a Detection Array and the resonance chamber.

## Prerequisites and order

A building requires at least one suitable module already installed at the selected starbase or a qualifying row above the building in the template. Use the overall group order. Rows need not be adjacent and quantities need not match. A completed module on another base in the system or an unfinished standalone order does not satisfy the requirement.

| Building | Qualifying module |
|---|---|
| Fleet Academy | Shipyard |
| Capital Assembly Yards | Shipyard |
| Irassian Naval Yards | Shipyard |
| Growth Chamber | Shipyard |
| Dragon Hatchery | Shipyard or Beastport |
| Offworld Trading Company | Trade Hub |
| Naval Logistics Office | Anchorage |
| Astro-Mining Hub | Astro-Mining Bay |
| Dark Matter Resonance Chamber | Detection Array |

The vanilla orbital ring alternative for the Naval Logistics Office is outside the ordinary starbase catalog. The vanilla Dragon Hatchery accepts both completed modules but only a Shipyard in the queue. Within an SSM 4K template, also accept a Beastport above the hatchery. Apply this rule in the editor, quotation, purchase and installation checks. Leave the standalone game queue unchanged.

## Editing

- Preserve existing catalog filtering. For a visible conflicting entry, disable adding it and show the specific conflicting or required item by name. Update availability as soon as the cause is removed. Do not add or delete other rows automatically.
- Allow decrementing, removing the last required module and moving rows even when this temporarily breaks a dependency. Recheck the draft immediately. If no suitable module is installed or listed above the building, disable saving and name the building and required module in the tooltip. Enable saving as soon as all violations have been resolved. One remaining unit of the module is sufficient.
- Recheck conditions when opening a template at a different base. Preserve the saved template. If a prerequisite relied solely on an installed module at the previous base, show the reason and allow adding the missing row and moving it up. Allow corrective actions and cancellation. Block invalid dependency saves both directly and while switching templates.
- Preserve existing rules for skipping inapplicable groups, empire limits, prices, duration, reserves and editing locks. Leave Defense, order tooltip composition and standard SSM unchanged.

## Implementation

Use the same data for the editor and order validation. [orders.py](../../Instruments/RBG_SSM/orders.py) already defines the five pairs and handles `starbase_buildable_is_in_queue_before` conditions. Distinguish installed modules from qualifying earlier rows. Use the component ID after catalog filtering, group quantity and position. Cover both increment buttons, unchecking, decrementing, deletion and both arrows in [panel.py](../../Instruments/RBG_SSM/panel.py). Validate additions before changing the draft. Use the actual position when incrementing an existing group. Refresh add and save availability after every edit. Recheck the full composition before writing, including when saving during a slot switch. Retain independent purchase and installation checks.

Use the shared parser output for `common/starbase_modules/00_starbase_modules.txt`, `common/starbase_modules/01_starbase_weapon_modules.txt` and `common/starbase_buildings/00_starbase_buildings.txt`. For storms account for `system_has_storm_repelling_tech` and `system_has_storm_attraction_tech` in `common/scripted_triggers/00_scripted_triggers.txt`. Reuse game name keys in Russian and English tooltips.

## Checks

- In the model, test all five pairs in both orders, unlocking and compatible combinations. Test each of the nine buildings with a missing module, an installed module and an earlier or later row. For the Dragon Hatchery, check an installed Beastport, a Beastport above and below the hatchery, quoting both items and installing them in sequence. Test two buildings sharing one Shipyard and external system conflicts.
- Check repeated additions, decrementing to one, removing the last unit, moving in both directions, fixing a loaded composition, both save paths, cancellation, reserves and slot isolation for 01–10. Check all three 4K variants and verify standard SSM is unchanged.
- In game, check both templates on a copy of `TEST-2.sav`. Template 01 has the Trade Hub above the company. Template 02 contains Beastports. Khamkad already has Shipyards after completing 01. Test 02 on another eligible base and add the company at an empty base and one with an installed hub. At the empty base, move the hub below the company and remove it. Check that both edits are allowed, saving is blocked and restoring the hub above the company enables saving. Repeat at a base with an installed hub and verify that saving remains available. Check disabled action reasons in RU and EN and review fresh logs.
