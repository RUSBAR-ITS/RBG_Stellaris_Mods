# CZRM — four buildings per row in lower district cards

## Contents

- [Layout](#layout)
- [Height calculations](#height-calculations)
- [Checks](#checks)

## Layout

Approved specification for CZRM 1.1.7, based on version 1.1.6. The lower district area fits three cards, each 345 GUI units wide. Inside each card, allocate 114 units to the icon, counter and district markers, and 216 to buildings. Use `@BPV_LOWER_GRID_INSET` (5) for both outer margins, the gap between columns and the building buttons' inset. The building frame spans X = 124…340 relative to the card. Buttons are 50 units wide and start at X = 129, 181, 233 and 285. Center the left group at X = 62. Its five 20-unit markers have a horizontal pitch of 22. The city card keeps its marker pitch of 24.

## Height calculations

Apply the calculation to the root GUI and the 500 existing MZBS profiles. The `R` value in each profile name specifies the building count. Update the building row count, lower card height, card row pitch, marker row count and preset index. The layout preserves the gameplay district capacities and preset combinations.

- Building rows equal `ceil(R / 4)`. Buildings start at Y = 55, with a pitch of 52 and 10 units of bottom padding.
- Markers start at Y = 190. Nine rows at a pitch of 10 require a card height of at least 280.
- Card height equals `max(280, 55 + 52 × building rows + 10)`. Card row pitch equals card height plus 10.
- Marker rows equal `floor((card height − 190) / 10)`. The current `@BPV_LOWER_DISTRICT_SCROLL_ROWS = 3` reserve sets the scroll grid height to three card row pitches.

| R | Building rows | Card height, old → new | Card row pitch | Marker rows | Scroll grid height |
|---:|---:|---:|---:|---:|---:|
| 6 | 2 | 280 → 280 | 290 | 9 | 870 |
| 12 | 3 | 280 → 280 | 290 | 9 | 870 |
| 18 | 5 | 377 → 325 | 335 | 13 | 1005 |
| 24 | 6 | 481 → 377 | 387 | 18 | 1161 |
| 48 | 12 | 897 → 689 | 699 | 49 | 2097 |

In the active `S05_G024_MS012_R024_default` profile the lower card height decreases by 104 units. Window height, city card height and the lower viewport retain their previous settings.

## Checks

Check each GUI against its `R` value and index entry. Check the last button in partial rows for `R = 6` and `R = 18`, marker 41 on the shortest card and scrolling to the bottom of the seventh card with viewport heights of 244 and 284. The active GUI must match the default MZBS preset. In game, check the rightmost building button, the counter above its markers and scrolling to the final row.
