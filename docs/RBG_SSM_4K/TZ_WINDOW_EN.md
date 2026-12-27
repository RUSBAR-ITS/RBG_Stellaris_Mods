# RBG_SSM_4K 0.0.18 — independent editor window

## Contents

- [Problem and goal](#problem-and-goal)
- [Window](#window)
- [Starbase and template](#starbase-and-template)
- [Checks](#checks)

**Specification · Approved** · [Русский](TZ_WINDOW_RU.md) · [0.0.17 trial](TZ_CLOSED_PANEL_EN.md)

## Problem and goal

In 0.0.16 the catalog scrollbar remained over the map after the editor closed. In 0.0.17 all four SSM thumbs disappeared. The player reported that scrolling in templates stopped working. Stellaris 4.6.2 logged `uses scrollbar but has no background` for each list.

Move the entire editor into a movable window. Restore wheel scrolling and thumb dragging. Closing the window must remove the editor and release its input areas.

## Window

- Keep the Templates button in the ESS 4K view. Open one native `country_event` window via `custom_gui`. Examples include `events/biogenesis_crisis_events.txt`, `interface/diplomacy_curator_event_view.gui` and the installed Ultimate Automation mod. The window must work without adding another mod dependency.
- Use an independent window with `moveable = yes` and a draggable header. Start beside the starbase window’s default position. Moving the editor leaves the starbase in place. Do not script position persistence between openings. Allow extra footer height for native event options.
- Restore the four 0.0.16 lists with individual backgrounds, `right_vertical_slider_thick`, smooth scrolling and wheel factor 16 instead of 8 as requested by the player. Keep composition labels in their own layer. Remove the 0.0.17 track clips. Closing the window must leave the map and outliner clear. Recalculating scroll ranges from visible rows is outside this version.

## Starbase and template

- Bind the session to the owned regular starbase that opened Templates. Support selection through the station, fleet, ship or system. Read data, names, existing equipment and estimates from the original base and its owner. Changing map selection must not redirect editing. Close and reopen at another base to change targets. Prevent duplicate windows. Losing the base must not write an order or template to another object.
- Save commits the template, updates the quote on the original base and closes the window. Cancel, X and Esc close without committing the current draft. Use native event dismissal. Clear the session flag, the base reference and draft data. Keep the in-editor prompt when switching templates.
- Keep ten slots, the 300-position limit, grouping, game icons, visibility flags and purchase rules. Leave standard SSM, ESS, playsets and other mods unchanged. Update the local 4K entry. Do not add separate test menus.

## Checks

- Rebuild 4K and compare the package. Check window placement at 3840 × 2160 and 3840 × 2400, button bindings, four backgrounds and scrollbars, the absence of SSM lists from the station view, graphic group separation and both localisations. Test session logic, base selection, selection changes, save, cancel, reopen, capacity and ordering. Check standard SSM.
- On a save copy, the player checks opening while paused, header dragging, icons and counts, native save and close actions, another base and the current `error.log`. Add six distinct designs to exercise all lists. Test wheel and thumb movement to the last row and back. After each close action, test the map, outliner and regular selection menu. Window behaviour, Esc, button context and input routing require in-game confirmation.
