# RBG_SSM_4K 0.0.21 — buildings with an empire limit

## Contents

- [Scope](#scope)
- [Calculation and installation](#calculation-and-installation)
- [Checks](#checks)

**Specification · Approved** · [Русский](TZ_EMPIRE_LIMIT_RU.md) · [Catalog rules](../RBG_SSM/TZ_CATALOG_EN.md)

## Scope

Refine the `empire_limit` rejection rule for regular starbases in SSM 4K. Of the 55 buildings in the Stellaris 4.6.2 catalog, only the Interstellar Recruitment Office (`recruitment_office`, `common/starbase_buildings/00_starbase_buildings.txt`) has an explicit `empire_limit = 1`. Identify these buildings by the field in the shared parser data. AI preferences in `ai_weight`, individual `possible` conditions, modules for other station types and per-base limits are outside this rule.

## Calculation and installation

1. Preserve the group, target and order in the template. Keep filtering the catalog by `potential`. A building already installed on this base takes the Already built status.
2. If the owner's empire limit is occupied, including regular construction queues, show the reason for skipping. Use `count_starbase_buildings` in owner scope with the building type and `include_being_constructed = yes`. Exclude foreign buildings. An SSM order appears to the engine as a service platform until installation and does not reserve a building by itself.
3. A skipped group contributes zero work, slots, cost and time. It cannot satisfy a dependency. Install the remaining eligible groups in order. Disable purchase if nothing remains. Apply the normal rules when the limit is free.
4. Retain price and composition checks before purchase. If another base takes the limit after payment, skip the redundant building and install the remaining eligible work. Do not add automatic refunds or adjust the paid duration. If the limit becomes available, never add an unpaid building. Keep safeguards for other composition changes.
5. Apply the calculation to all ten templates. Keep purchases limited to 01. Preserve other checks, including busy rows, technologies, order and capacity. Update both localizations, the generator, tests, documentation, build and 4K launcher entry. Leave standard SSM, ESS and playsets unchanged.

## Checks

- On an empty base without bonuses, a template containing the office and Crew Quarters should require two buildings, 100 alloys and 900 days when the limit is free. With the limit occupied, only Crew Quarters should require a slot, 50 alloys and 180 days. If the office is already here, keep it and add only Crew Quarters.
- Check target persistence, another base's queue, a foreign office, no remaining work, changes before and after payment, other rejection reasons, both SSM builds and package parity.
- In a save copy, test two owned bases and an orbital ring, the skip reason, price, duration and installation without duplicates. Test concurrent orders separately. The script model cannot establish how the game counts rings and queues.
