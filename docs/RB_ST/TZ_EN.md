# RB_ST — Soviet Interceptor and utility slot scrolling

## Contents

- [Corvette section](#corvette-section)
- [Scrolling in the ship designer](#scrolling-in-the-ship-designer)
- [Verification](#verification)

## Corvette section

Approved for Stellaris 4.6.2. Add the Soviet Interceptor («Советский перехватчик») to the regular corvette's section choices. Base it on `CORVETTE_MID_S3` in `common/section_templates/corvette.txt`. Use the same `corvette` ship size, `mid` section slot, model and cost. Make the section available alongside the regular Interceptor with no additional technology requirement.

| Ship designer group | New section loadout |
|---|---|
| Upper grid, weapons | Three small weapons on the Interceptor's existing mounts |
| Lower grid, defenses | Five small S slots for armor and shields (`small_utility_slots = 5`) |
| Lower grid, auxiliary systems | Forty A slots (`aux_utility_slots = 40`) |

## Scrolling in the ship designer

Update the lower `utility_slots` grid in the `section_instance_entry` template in UI Overhaul Dynamic's ship designer (`interface/ship_designer.gui`). Keep five columns per section and anchor the grid at the bottom. Keep the existing layout for sections with up to 25 slots. Starting at 26 slots, show a vertical scrollbar and limit the visible grid to five rows. Count all slots provided by the section, including unequipped slots. The fifth column must remain fully visible and clickable beside the scrollbar.

The Soviet Interceptor's 45 lower slots occupy nine rows. Scrolling must give access to all nine within the same height as the Juggernaut's five-row grid.

## Verification

- Check the section availability, three weapon mounts, both utility slot counts, English and Russian section names, and the lower grid binding against the UI Overhaul Dynamic layout.
- In game with UI Overhaul Dynamic at 200% scale, open the regular Interceptor and the Juggernaut. The former should retain two rows of slot outlines and the latter five rows of systems. The scrollbar should be hidden in both cases.
- Select the Soviet Interceptor from the same list as the regular Interceptor. Use the mouse wheel and scrollbar thumb to reach both ends and check tooltips and component selection in the outermost rows. Fit a component in the last row, save the design and reopen it. Switch back to the regular Interceptor and verify the grid position and that the scrollbar disappears.
