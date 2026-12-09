# BPVR_CZRM changelog

## Contents

- [1.1.7](#117)
- [1.1.6](#116)
- [1.1.5](#115)
- [1.1.4](#114)
- [1.1.3](#113)
- [1.1.2](#112)
- [1.1.1](#111)
- [Earlier versions](#earlier-versions)

## 1.1.7

- Lower district cards now fit four buildings per row and five district markers at a 22-unit horizontal pitch. Recalculated card heights, row pitches, marker rows and scroll extents across all 500 MZBS presets and the active GUI. The default 24-slot card uses six rows and is 377 units tall.

## 1.1.6

- Restored the lower district scrollbar on `districts_grid_window` and gave its direct grid an explicit scroll extent across all 500 MZBS presets and the active layout. `@BPV_LOWER_DISTRICT_SCROLL_ROWS` reserves three rows of three cards by default.

## 1.1.5

- Widened the districts header and both district areas to 1060 GUI units. City and specialization building grids retain six slots per row. Specialization names gain 132 units.
- Each district card fits five built or available district markers per row. Marker capacity follows card height. Lower districts use three 345-unit cards per row, and the scrolling grid grows with the number of displayed district types. The active GUI and all 500 MZBS profiles use this layout.

## 1.1.4

- Widened Planet View from 1220 to 1400 GUI units. `@BPV_VIEW_EXTRA_WIDTH` adds 180 units of free space between districts and the colony summary. All four right panels move together and keep their 320-unit width.
- Preserved the dimensions of the panorama, statistics, districts header, district cards and bottom tabs in the active GUI and all 500 MZBS presets. The top window controls and the district details drawer follow the new right edge.

## 1.1.3

- Ported the 60-unit Districts and Buildings header from CCV, including the centered title and counter and space for 250 markers in 50 columns of five.
- A shared 22-unit increase moves both district areas down and grows the window at its lower edge. The construction queue gains the same space. Applied to the active GUI and all 500 MZBS presets.

## 1.1.2

- Aligned all four summary column blocks to a width of 320 at a window width of 1220 and portrait width of 890. Side margins are 5 GUI units. Top and bottom margins and the gaps between blocks are 10. The same settings position the resource panel within its native parent.
- The designation button occupies the full panel. A background fills the transparent rim of its sprite. The queue and its list use the remaining space below resources. The active profile and all 500 MZBS presets include the update. [Settings](README_EN.md#window-settings)

## 1.1.1

- Ported the Stellaris v4.6.1 changes from Zone Double Row Mode. Planet View gained the arkship portrait, tab and controls, decision progress and the ideology panel. Population details now show current and wanted factions.
- Updated portrait and panel anchors, list heights and construction queues for the 940-, 1000- and 1040-unit windows. The invisible right-column background passes pointer input through. At a scaled height of at least 1440 and a width below 2560, the lower districts and queues use the 1000-unit window height.
- Updated the root GUI, all 500 MZBS profiles and the settings guide. Each profile retains its district settings, vertical specialization stack and independently scrolling district areas. [User guide](README_EN.md)
- Installed the five-specialization `S05_G024_MS012_R024_default` profile for the local `RB_TEST` playset. The launcher loads CZRM from the working directory after MZBS. CCV is disabled in that playset.

## Earlier versions

Version 1.1.0 introduced the 500 MZBS presets and the combination index. [Packaged changelog](../../BPVR_CZRM/CHANGELOG.md#110)
