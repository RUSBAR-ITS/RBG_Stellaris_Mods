# RBG_SSM_4K 0.0.17 — scrolling behind the closed editor

## Contents

- [Diagnosis](#diagnosis)
- [Changes](#changes)
- [Checks](#checks)

**Specification · Approved** · [Русский](TZ_CLOSED_PANEL_RU.md) · [Previous version](TZ_CAPACITY_EN.md)

## Diagnosis

In 0.0.16 the Templates button is visible and the editor is closed, yet the module catalog scrollbar remains over the map. At 3840 × 2400 and 100% UI scale the catalog occupies (1890, 938) to (2448, 1170). The scrollbar takes the rightmost 29 pixels. Scaling to 3298 × 2061 puts its center at x ≈ 2090 and scales the thumb height from 155 to 133 pixels. This matches the marked area. The buildings scrollbar crosses the outliner at x ≈ 2587.

The `potential` conditions hide buttons. All four SSM containers retain their own scrollbars and permanent input backgrounds. Auto-hide based on content size does not guarantee that closing the editor hides the bars.

## Changes

- Test wheel scrolling in SSM 4K. Give the module catalog, building catalog, composition and estimate separate clipping parents without backgrounds. Keep native scrolling and place each full scrollbar beyond the right edge of the clip. This temporarily removes visible thumbs and dragging even while the editor is open.
- Remove the permanent background from each list. Use only rows subject to editor and starbase visibility conditions for input. Keep content coordinates, vertical clipping, smooth scrolling, wheel factor 8 and the separate composition label layer. Do not add paging buttons.
- Preserve all template data, the 300-position limit, order rules and calculations. Leave ESS, standard SSM, playsets and shared scrollbar resources unchanged. Update the local 4K launcher entry.

## Checks

- Verify the bounds of all four scrollbars and buttons, absence of permanent backgrounds, open and closed visibility conditions, graphic counts per group and unchanged ESS grids. Rebuild and run the standard checks for both versions.
- In a save copy, the player tests the map, main selection menu and outliner before first opening and after canceling, saving and closing via X. Test wheel input over icons, text and buttons, last-row access, changing the station and reopening. Native scrollbar clipping, wheel routing and click handling need in-game verification.
