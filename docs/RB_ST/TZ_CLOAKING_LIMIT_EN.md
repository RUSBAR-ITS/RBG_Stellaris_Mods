# RB_ST 1.0.5 — one cloaking field generator per ship

## Contents

- [Rule](#rule)
- [Changes](#changes)
- [Checks](#checks)

## Rule

In Stellaris 4.6.2 (`v4.6.*`), a Soviet ship may carry one cloaking field generator or none. The limit covers the entire design across all sections. It prohibits both duplicate generators and different tiers installed in either order. A higher tier can replace the installed generator. [Русская версия](TZ_CLOAKING_LIMIT_RU.md)

The rule covers corvettes and frigates (5 shared models), destroyers (4), cruisers (3), battleships and titans (2 shared models).

## Changes

Update the [hull generator](../../Instruments/RB_ST_Hulls/build.py) to use the corresponding `RB_ST_*` identifiers in the `blocked_by` lists of Soviet cloaking devices. These lists currently reference the vanilla components. Regenerate the [cloaking component file](../../RB_ST/mod/common/component_templates/rb_st_utilities_aux_first_contact.txt) from the installed `common/component_templates/00_utilities_aux_first_contact.txt`. Preserve `ship_limit = 1` and the `upgrades_to` chains.

Preserve stats, technology requirements, hull eligibility and the standard obsolete component filter. Leave other components, the interface, game files and saves unchanged. Do not add automatic migration for old designs.

Update the [build verifier](../../Instruments/RB_ST_Hulls/verify.py), both RB_ST descriptors to 1.0.5, the changelog and the list of affected game definitions in Russian and English.

## Checks

- Compare 14 models and 40 directed references against the source definitions. Check that all targets exist, all 20 pairs are reciprocal and no list references itself or a vanilla cloaking device. Verify the one-copy limit and all remaining fields for each model. Confirm that rebuilding reproduces the result.
- After restarting the game, open a design with tier I installed after researching tier II. Try to place tier II in another slot, including a different section where available. A valid design must never retain both devices. Remove tier I and fit tier II. Verify that the design saves and only tier II contributes cloaking strength.
- Test an empty design without cloaking, a duplicate tier, available tiers in reverse order and automatic upgrades. Repeat with the obsolete component filter on and off. If the old tier is hidden, use a design that already has it installed. Compare with a vanilla hull and check the error log.
