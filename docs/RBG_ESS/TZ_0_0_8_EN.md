# Expanded Starbase Slots 0.0.8 — add ten slots at a time

## Contents

- [Behavior](#behavior)
- [Verification](#verification)

## Behavior

Separate proposal for the menu increment. Version 0.0.8 implements the first technical-tier experiment and uses a one-slot increment. [Approved specification](TZ_TECHNICAL_LEVELS_EN.md)

Each click on Add increases the selected station’s accumulated bonus by 10 slots. Starbases, Orbital Rings, and Deep Space Citadels gain building capacity. Waystations gain module capacity. The Add increment has a named value and appears in the English and Russian action labels. Remove deducts one slot under the existing rules.

This change applies to the Add menu action. The counter stores the number of bonus slots. If a station already has a bonus of +5, the next addition brings it to +15.

## Verification

- Check the Add increment, both action labels, and the accumulated slot count passed to the modifier.
- In game, start at zero bonus and click Add twice. The menu and log should show 10 and then 20. With spare capacity, one removal brings the total to 19.
- On a Citadel, record how many building slots are visible and how many allow construction after adding the bonus. On a Waystation, check that the bonus applies to modules.
