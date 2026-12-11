# RB Citadel UI Fix — specification 0.0.1

## Contents

- [Objective](#objective)
- [Change](#change)
- [Verification](#verification)

## Objective

Approved on 10 December 2026 for the construction window. In Stellaris 4.6.2 with UI Overhaul Dynamic, the “Select Design” window for building a Deep Space Citadel should open at the centre of the screen. The first in-game test uses a 3840×2400 display and 200% UI scale.

The `deep_space_citadel_0` definition in `common/megastructures/19_deep_space_citadel.txt` sets `must_select_ship_design = yes`. The second window in `interface/megastructure_selection.gui` uses the title key `MEGASTRUCTURE_SELECTION_PICK_DESIGN`. In the current mod set, UI Overhaul Dynamic (Workshop ID `1623423360`) provides this GUI file. The construction ship's megastructure selection opens this window. The “Retrofit” command on a completed station is a separate scenario.

## Change

Create a standalone `RB_CITADEL_UI_FIX` version `0.0.1`, with a dependency on `UI Overhaul Dynamic` and `supported_version="v4.6.*"`. Use the installed UI Overhaul Dynamic version of `interface/megastructure_selection.gui` as the base. Restore the vanilla `orientation = center` and `origo = center` fields on the root container `design_selection_window`. Keep its zero offset, 600×600 size, design list, selection, close and drag behaviour. The first megastructure selection window retains its UI Overhaul Dynamic layout.

The anchoring applies at every UI scale that uses this container. The fix loads after UI Overhaul Dynamic and works independently of ESS.

## Verification

1. Compare the patch file with the installed UI Overhaul Dynamic file. The diff should contain two fields in `design_selection_window`. Verify the descriptor and package contents.
2. In game at 3840×2400 and 200% UI scale, select a construction ship, start building a Deep Space Citadel and open “Select Design”. The expected centre on first opening is screen coordinate (1920, 1200). Check that the title, list and close button are visible.
3. Close the window with Esc, reopen it and select a design. Check the first window's position and inspect the log for GUI parsing errors. Verify the window position and selection in game.
