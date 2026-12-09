# Expanded Starbase Slots 0.0.4 — per-station capacity bonus

## Contents

- [Scope](#scope)
- [Menu actions](#menu-actions)
- [Verification](#verification)

## Scope

Approved on 9 December 2026.

Test whether a cumulative bonus on a selected station opens an extra slot that accepts a construction order in Stellaris `v4.6.*`. The first experiment uses building slots for starbases, orbital rings and deep space citadels. Waystations use their shared module slots.

Vanilla defines capacity on the hull and lists slots in the tier definition. A starport, for example, has a base building capacity of 1 and one key in `building_slots`. The experiment uses the original hulls and tiers to isolate the effect of the bonus.

## Menu actions

- Show the number and type of slots added by the mod alongside the station name in the RB_SDM menu. “Add 1 slot” and “Remove 1 slot” change the bonus by one. Refresh the count for the same station after each action. Close ends the session.
- Store the number of increments on the selected station. Apply one modifier to that station using the count as its multiplier and either `starbase_building_capacity_add` or `starbase_module_capacity_add`. Remove the modifier when the count returns to zero. Preserve capacity granted by other sources.
- Recheck the event target and its current owner before applying changes. An unavailable target shows a diagnostic and the Close action. Removal requires a positive bonus. Block removal if the resulting capacity would be lower than the number of occupied and queued slots of that type.

## Verification

1. Check both slot types, the increment, the lower bound, the owner check, the menu refresh and both localizations in the files. Verify the package contents against this specification.
2. In game, record the available slots on a starport and an orbital ring in the same system. Add one slot to the starport, open it and queue an eligible building. Check that the ring retains its original capacity. If the bonus increases but the extra slot cannot accept an order, record that outcome.
3. Increase the bonus from zero to two, then free the extra slots one by one and return the bonus to zero. Also try removing a slot when capacity is fully occupied, including a case with a pending order. Check the selected station's bonus after closing the menu and after reloading the save.
4. Repeat the extra-slot construction check on an orbital ring, a deep space citadel and a waystation. On a tier I ring, specifically check whether its first building slot appears when the starting capacity is zero.

On 9 December 2026 the player confirmed in version 0.0.6 that Deneb Station allowed removal of a spare slot and blocked further removal at full occupancy. The game log shows a base capacity of 1 and two slots in use as the bonus fell from 2 to 1, leaving exactly two slots for the two items.
