# Expanded Starbase Slots 0.0.3 — station button

## Contents

- [Scope](#scope)
- [Button and dynamic menu](#button-and-dynamic-menu)
- [Verification](#verification)

## Scope

Restore vanilla slot capacity for starbases, orbital rings, deep space citadels and waystations in Stellaris `v4.6.*`. Remove the four hull files, four tier files and the capacity variables file shipped in 0.0.2. This version tests the selection of an individual station.

## Button and dynamic menu

- On the command tab, place a button immediately to the right of the details button, as marked in the screenshot. Use the UI Overhaul Dynamic layouts for `starbase_view.gui` and `waystation_view.gui`. Both buttons call the same handler.
- Embed the RUSBAR Stellaris Dynamic Menu (RB_SDM) template under the `rbg_ess_` prefix. Open the root event for the player's country and carry the selected station as a local event target. This screen shows the station name and a Close action. [RB_SDM guide](../../RB_SDM/README_EN.md)
- Handle a selected station directly, or its station ship or fleet if the engine supplies one. Check the station type and ownership. If the target is ambiguous, display a brief diagnostic and log the available selection type in `game.log`. Looking up a system's primary starbase or searching by name could select another station.
- Display the target's current in-game name through `GetName`. Supply English and Russian strings for the button and the event.

## Verification

1. Check the package inventory, the changes to both UI Overhaul Dynamic windows, the button-to-event references, localization and descriptor version.
2. In game, open a starbase and an orbital ring in the same system, then a deep space citadel and a waystation. Compare each event name with the window title, close the menu and repeat with another station.
3. Compare opening a station from the map and from the outliner where available. Check that ambiguous selections cannot display an unrelated station's name. Compare available slots with the vanilla tier.

On 9 December 2026, the user confirmed in game that the menu displayed the selected object's own name when opening a starbase, an orbital ring, a deep space citadel and a waystation.
