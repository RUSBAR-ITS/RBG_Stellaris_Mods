# RB Citadel UI Fix — affected vanilla files

## Contents

- [Design selection window](#design-selection-window)

## Design selection window

Version 0.0.1 for Stellaris 4.6.2 overrides `interface/megastructure_selection.gui`. The base layout is the file at the same path in UI Overhaul Dynamic (Workshop ID `1623423360`). The root container `design_selection_window` restores the vanilla fields `orientation = center` and `origo = center`. Its title key is `MEGASTRUCTURE_SELECTION_PICK_DESIGN`. [Mod file](../../RB_CITADEL_UI_FIX/interface/megastructure_selection.gui)

Version 0.0.2 adds an `if_scaled_resolution` block to the same container for an effective resolution of 1920×1200. When the condition matches, the configured position is `x = 0 y = -900`.
