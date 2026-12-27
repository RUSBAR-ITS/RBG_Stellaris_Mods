# SSM 4K 0.3.5 — local orbital ring restrictions

## Contents

- [Scope](#scope)
- [Skip rules](#skip-rules)
- [Tests](#tests)

## Scope

**Approved for [trial build 0.3.5](CHANGELOG_EN.md#orbital-ring-restrictions-035).** [Русский](TZ_RING_CONFLICTS_RU.md) · [Original specification](TZ_RING_CITADEL_EN.md#equipment-selection) · [Catalogue](CATALOG_RING_CITADEL_EN.md).

On rings, allow adding and saving buildings through both save paths even if another installation on the planet or in the system precludes construction. Keep mutually exclusive choices within the template, module dependencies and ordering, empire, research and DLC requirements, the 300 limit and locks on active slots. Keep existing rules for regular starbases, deep space citadels, defense and the four entries awaiting verification.

## Skip rules

- Check the host planet for installed and queued equivalents of six buildings. These cover the orbital stock exchange, orbital embassy complex (both embassy levels), orbital shield generator, orbital Psi Corps, noble estates and orbital slave processing facility. For these rows also check capital status and planetary specialization when applying the template. An equivalent on another planet does not interfere.
- Check the entire system for installed and queued transit hubs, communications jammers, disruption field generators and command centers. Each has a separate limit. The command center requires ring tier III. Retain the owned colony requirement for the hub. A jammer does not exclude a hub or command center. The mercenary garrison remains unavailable on rings under the original specification.
- Mark an installation already on the ring as present. For a local conflict, retain the target, explain the skip and show zero to build. Exclude the row from required slots, all resources and times before and after bonuses, the combined tooltip's work total and delivery. Other equipment and defense remain eligible. Disable purchases with no work left.
- Recheck on ring changes and recalculation. Retain stale order checks at purchase and completion. Never add an unpaid item. Keep the existing busy row restriction when the row still has eligible work.

## Tests

1. In `GAME.sav`, Avangard has `building_galactic_stock_exchange`, `building_grand_embassy` and `building_planetary_shield_generator`. Deneb's main starbase has `transit_hub`. All four entries can be added and saved. Together they require zero slots, resources and days. With one eligible platform added, only that platform is charged and built.
2. In the model, the same four entries on an eligible empty ring require 4 buildings, 700 alloys, 900 rare crystals and 1,260 base days. Test partial skips, discounts, both queues, both embassy levels, a different planet, a different system, capital changes and recalculation.
3. Check both save commands, unchanged shipyard and beastport exclusion and growth chamber dependency, empty orders, combined orders, delivery, repeat application, RU/EN UI and three 4K variants. In the game use a save copy and compare charges, logs and actual installations.
