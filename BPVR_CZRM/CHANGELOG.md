# Changelog

## Contents

- [2.0.1](#201)
- [2.0.0](#200)
- [1.1.10](#1110)
- [1.1.9](#119)
- [1.1.8](#118)
- [1.1.7](#117)
- [1.1.6](#116)
- [1.1.5](#115)
- [1.1.4](#114)
- [1.1.3](#113)
- [1.1.2](#112)
- [1.1.1](#111)
- [1.1.0](#110)
- [Unreleased](#unreleased)

## 2.0.1

- Declared Stellaris `v4.6.*` support and selected `S05_G024_MS012_R020_default` as the release layout, matching the MZBS 2.1.0 defaults.

## 2.0.0

[Русская версия](CHANGELOG_RU.md)

- Synchronized all 500 profiles with PIF_MZBS 2.0.1. Resource and specialized zones support 4, 8, 20, 40 and 60 building slots. The active profile is `S05_G024_MS012_R020_default`.
- Recalculated building and marker rows, lower card heights and pitches, and scroll grid heights. R020 has five building rows in a 325-unit card. R060 has fifteen rows in an 845-unit card.
- Updated the settings, worked examples and preset indexes in English and Russian. Updated the local launcher descriptor to version 2.0.0.

## 1.1.10

- Replaced the mod cover with a planetary capital at dawn and two holographic specialization rows for Archives and Mixed Industry.

## 1.1.9

- Removed the trial feature list. The 180-unit strip between the planet portrait and colony summary is empty. Restored the active GUI and default MZBS preset from version 1.1.7.

## 1.1.8

- Added a trial feature list between the planet portrait and colony summary in the active GUI and `S05_G024_MS012_R024_default`. It uses the native `deposits_list` name, its own scroll area and 5 × 10 margins. Population of the second list and the entries it receives require an in-game check.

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

- Aligned the colony summary, designation, resource and construction queue panels to one width. The default side margins are 5 GUI units, with 10 above, below and between panels.
- Made the queue use the remaining column height across all supported window sizes. Updated the active GUI and all 500 MZBS presets. [Layout settings](README.md#colony-summary-column)

## 1.1.1

- Ported the Stellaris v4.6.1 arkship portrait, tab and controls, decision progress, ideology, and current and wanted population factions from Zone Double Row Mode into the configurable Planet View.
- Updated the three window heights, portrait anchors, sidebar lists, resource panel and construction queues. The tall layout below a scaled width of 2560 uses the 1000-unit window and shorter lists.
- Updated the root GUI and all 500 MZBS visual presets. Each keeps its original slot counts, vertical specialization stack and two district scroll areas.

## 1.1.0

### Added

- Added 500 generated visual presets for **PIF - More Secondary Zones and Building Slots**.
- Added `_presets/PIF_More_Secondary_Zones_and_Building_Slots/` with one complete `interface/zz_bpv_planet_view.gui` per gameplay preset combination.
- Added `PIF_PRESET_INDEX.md` with naming rules, formulas, and all generated preset values.
- Added `VALIDATION_REPORT.json` for generated preset verification.

### Changed

- Updated `descriptor.mod` version to `1.1.0`.
- Updated `README.md` with PIF gameplay preset compatibility instructions.

### Preserved

- The active root `interface/zz_bpv_planet_view.gui` is intentionally unchanged from the previous active configuration.

## Unreleased

### Changed

- Updated visual spacing values in `zz_bpv_planet_view.gui`:
  - `@BPV_SECONDARY_ZONE_ENTRY_BOTTOM_PADDING = 2`
  - `@BPV_SECONDARY_ZONE_ENTRY_VERTICAL_GAP = 10`
  - `@BPV_MAIN_DISTRICTS_VIEWPORT_HEIGHT = 264`
  - `@BPV_MAIN_TO_LOWER_DISTRICTS_GAP = 10`
- Recalculated default derived geometry values:
  - `@BPV_MAIN_DISTRICT_CARD_HEIGHT = 891`
  - `@BPV_MAIN_DISTRICTS_SCROLL_CONTENT_HEIGHT = 891`
  - `@BPV_LOWER_DISTRICT_CARD_HEIGHT = 897`
  - `@BPV_LOWER_DISTRICTS_GRID_ROW_HEIGHT = 907`
  - `@BPV_LOWER_DISTRICTS_SCROLL_CONTENT_HEIGHT = 907`
- Updated every README calculation and preset block to use the new visual spacing values.
- Added a table of contents to `README.md`.
- Replaced incomplete preset starting values with full Vanilla, Expanded, and Huge preset calculation blocks in `README.md`.
- Added the layout safety rule that presets should scale vertically by rows and keep column counts fixed.
- Restored the detailed variable reference and default value descriptions in `README.md`.
- Reorganized `zz_bpv_planet_view.gui` header and active layout parameters.
- Removed the large in-code variable documentation block from the GUI file.
- Kept only short local notes near non-obvious derived layout values.
- Moved the full configuration guide and manual layout calculations to `README.md`.
- Added a testing checklist to `README.md`.
- Added a maintenance note explaining why `planet_district_entry_width_3` is intentionally not overridden.

### Preserved

- Existing UOD dependency model.
- Existing override scope: `planet_view`, `planet_district_entry_width_1`, `planet_district_entry_width_2`, and `zone_entry`.
