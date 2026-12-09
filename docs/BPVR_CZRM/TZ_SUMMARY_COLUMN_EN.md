# CZRM colony summary column alignment

## Contents

- [Bounds and spacing](#bounds-and-spacing)
- [GUI settings](#gui-settings)
- [Verification](#verification)

## Bounds and spacing

Approved for version 1.1.2. The scope is the column highlighted in the Infrastructure tab screenshot. It spans from the right edge of the portrait to the right edge of the window. Vertically it runs from below the top controls to the bottom of the main panel.

Four blocks run down the column in order: colony summary, designation, production and deficit in one panel, and construction queue. All four share the same left and right edges. Leave 5 px on each side, 10 px at the top and bottom, and 10 px between consecutive blocks. These are Stellaris GUI units before interface scaling.

## GUI settings

Define common horizontal and vertical spacing settings. Calculate block width from the available column width minus two horizontal margins. With the current window width of 1220 and portrait width of 890, the column is 330 units wide and each block is 320. Reuse shared widths for backgrounds, the designation button and child controls that serve the same layout role.

Derive each block's position from the previous block's lower edge plus the vertical spacing. Let the queue fill the space down to the bottom margin. The production and deficit panel belongs to a different parent, so calculate its position in that parent's coordinates using the same visible bounds. [Active GUI](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui)

## Verification

Check the active root GUI and all 500 MZBS presets. For each, verify the four outer widths, side margins, top and bottom margins and three intervening gaps. Test window heights of 940, 1000 and 1040, including the tall, narrow layout. Verify each preset's individual district settings and the active `S05_G024_MS012_R024_default` profile.

In game, inspect the visible background and designation button edges, resource tooltips and the ability to scroll to the last item in a long queue.
