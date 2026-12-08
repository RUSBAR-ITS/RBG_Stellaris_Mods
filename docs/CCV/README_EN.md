# Customizable Colony View

## Contents

- [First launch](#first-launch)
- [Matching MZBS presets](#matching-mzbs-presets)
- [Layout](#layout)
- [Colony playtest](#colony-playtest)

## First launch

CCV 0.0.23 supports Stellaris `v4.6.1`. Enable UI Overhaul Dynamic and load CCV after it. [Release changes](CHANGELOG_EN.md#version-0023)

## Matching MZBS presets

Four settings appear at the top of `CCV/interface/planet_view.gui`. The shipped values match the default **5 / 24 / 12 / 24** MZBS preset. When switching presets, look up the values below, edit the four settings and restart Stellaris. [Open the layout file](../../CCV/interface/planet_view.gui) · [Gameplay presets](../../PIF_MZBS/README_PRESETS_EN.md)

**1. Choose the building row counts.** Within each line, capacities and variable values are listed in the same order. A row fits six slots.

| MZBS group | CCV variable | MZBS capacity | Variable value in rows |
|---|---|---|---|
| Government zone | `@CCV_GOVERNMENT_BUILDING_ROWS` | 12, **24**, 48, 96, 120 | 2, **4**, 8, 16, 20 |
| Main district specialization | `@CCV_SPECIALIZATION_ROWS` | 6, **12**, 18, 24 | 1, **2**, 3, 4 |
| Resource or specialized zone | `@CCV_RESOURCE_BUILDING_ROWS` | 6, 12, 18, **24**, 48 | 1, 2, 3, **4**, 8 |

**2. Set the number of secondary zones.** Set `@CCV_SPECIALIZATION_COUNT` to the value from the first MZBS preset group — 3, **5**, 10, 20 or 30. The government zone is counted separately.

Shipped settings

```txt
@CCV_GOVERNMENT_BUILDING_ROWS = 4
@CCV_SPECIALIZATION_ROWS = 2
@CCV_RESOURCE_BUILDING_ROWS = 4
@CCV_SPECIALIZATION_COUNT = 5
```

At a capacity of 120 buildings the government zone holds 20 rows. Scroll within that zone to reach the last row. The game supplies the available cells. [Dimensions and anchors](TZ_EN.md#vertical-specialization-list-and-window-height)

## Layout

With `@CCV_WINDOW_EXTRA_WIDTH = 150`, the colony window is 1370 logical pixels wide. The left workspace is 1050 wide, with 1020 visible inside the district frames. Each standard lower card is 337 units wide. Each side of the main card receives half the extra width. Specialization titles have 159 units of text space. With `@CCV_WINDOW_EXTRA_HEIGHT = 40`, the bottom edge and tabs move down by 40 logical pixels. Each district viewport gains 20 pixels.

The Districts and Buildings header fits up to 250 markers, five per column. Below it, main and additional districts occupy equal-height areas that scroll independently. The lower area holds three standard cards per row. Each area background spans the header width. The outer gap `@CCV_DISTRICT_GAP` is 10. Within each background, `@CCV_DISTRICT_CARD_GAP` sets the four insets and the gaps between cards (5). The main frame spans the inner width. Each additional district row is 288 units high. The main card accounts for the full specialization stack.

In the default preset the government zone shows four rows of six buildings. The five specialization slots form a single column on the right. Each frame is 102 units tall and holds two rows of six buildings. Building rows are two units apart and specialization frames are three units apart. The stack is 522 units tall. Scroll down in the upper district area to reach the later slots. [Dimensions and anchors](TZ_EN.md#vertical-specialization-list-and-window-height)

The 310-unit right column shows colony production and deficit beneath automatic designation, followed by the construction queue. [Approved specification](TZ_EN.md#district-card-spacing)

## Colony playtest

1. On a standard colony, check the equal viewport heights and all three 10-unit gaps. Check the four five-unit margins around the main frame and both five-unit gaps across a full lower row. Hover and click near the right edge of the main frame to check the highlight and details. A row that fits should have no scroll travel. On a colony with many district slots, check the header markers and counter.
2. On a colony with four or more standard additional districts, scroll the lower area to the final card. Check the gap between rows and the bottom margin at full scroll. The upper area should stay in place. On a colony with multiple main districts, repeat the check by scrolling the upper area.
3. If a card is taller than its viewport, scroll to its counter. Open details, inspect specializations and buildings, then close details with Esc.
4. On a colony with a construction order, check the production and deficit values, alignment of the four right column panels and access to queue entries.
5. On a colony with six or more slots, open the sixth slot on each side. For seven or more, check the start of the next row in the same zone. Check a partial row, a long specialization title, the last specialization and the last slot on a narrow card with a visible scrollbar.
6. Open the city district on Unity. Check government slot 24, then slots 7 and 12 in Archives and Mixed Industry. Scroll down and open the plus button in the third, fourth and fifth slots in turn. Close the picker between checks. Check that a construction order to the right remains clickable.
7. Open a planet and an ark. Check the panorama and the right window edge, switch bottom tabs and open District Details. Check a long specialization title and select the sixth building slot in a row.
