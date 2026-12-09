# CZRM Districts and Buildings header

## Contents

- [Port from CCV](#port-from-ccv)
- [Window height](#window-height)
- [Verification](#verification)

## Port from CCV

Approved for version 1.1.3. Port the CCV `districts_header_bg` header to CZRM. Both layouts place its top edge at Y = 59 relative to its parent. Increase its height from 38 to 60 GUI units and center the title and counter vertically. Reserve space on the right for 250 markers in 50 columns of five at a 10 × 10 pitch. Fill each column from top to bottom, starting on the right. Use the native widget names and localization key. [CCV header](../../CCV/interface/planet_view.gui#L1579)

## Window height

The header grows by 22 units. Its lower edge moves from Y = 97 to 119. Keep the 10-unit gap below it by moving the shared district area from Y = 107 to 129. Both district viewports retain their heights. Apply the same increase to the main window, from 940 to 962, 1000 to 1022 and 1040 to 1062. Keep its top at the same screen coordinate in every layout, including the bottom-anchored variant.

Link the district offset and window height increase to one setting or shared formula. In the summary column, the construction queue gains the additional height and retains its 10-unit bottom margin. [CZRM layout](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui)

## Verification

Check the root GUI, all 500 presets and the active five-specialization MZBS profile. Check the window edges, header, both district viewports, bottom tabs and queue bounds for all three window heights and the tall, narrow layout. Verify marker capacity and space for the title and counter. In game, use a planet with many districts to check the last marker columns, counter readability and scrolling.
