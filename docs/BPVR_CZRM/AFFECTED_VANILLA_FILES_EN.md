# Affected Stellaris files and widgets

## Contents

- [Planet View](#planet-view)
- [Related templates](#related-templates)

## Planet View

CZRM overrides four definitions from vanilla `interface/planet_view.gui` on top of UI Overhaul Dynamic. The root file and every MZBS profile use the same set of definitions. [CZRM GUI](../../BPVR_CZRM/interface/zz_bpv_planet_view.gui)

| Definition | Purpose |
|---|---|
| `planet_view` | Planet window, actions, tabs, population details, districts, resources and construction queues. Version 1.1.2 aligns the panels in `summary_side_window` and `colonized_planet_window/planetary_resources`. In 1.1.3 the header `districts_header_bg`, the offset of `bpv_districts_area`, the window height and the queue height were updated. |
| `planet_district_entry_width_2` | Main district card containing the city zone and the vertical specialization list. |
| `planet_district_entry_width_1` | Lower district card. |
| `zone_entry` | Specialization row with its name and building grid. |

In 1.1.4 the outer frame of `planet_view` and both colony summary containers follow the extra window width. The statistics bar, portrait overlays, arkship elements and left tab content use the original portrait width as their reference. [Window dimensions](TZ_WINDOW_WIDTH_EN.md#dimensions)

In 1.1.5 both `district_box_grid` widgets use five columns. The width of `zone_entry` and its title and status fields follows the window width. In 1.1.6 `districts_grid_window` owns the scrollbar again and its direct child `districts_grid_box` has an explicit width and height. The grid height equals the reserved row count multiplied by the row pitch.

In 1.1.7 the building frame and selection controls in `planet_district_entry_width_1` span four building slots per row. The district icon, counter and five markers share a center to the left. Each preset supplies its lower card height and `districts_grid_box` row pitch.

In 2.0.0 the parameters of these widgets size all 500 MZBS 2.0.1 layouts. [Profiles and dimensions](../../BPVR_CZRM/PIF_PRESET_INDEX_EN.md)

## Related templates

The arkship panel uses `arkship_side_view` and `arkship_build_queue_entry`, supplied by both the game and UI Overhaul Dynamic in `interface/planet_view.gui`. CZRM inherits those definitions. Gameplay definitions determine zone and slot availability.

The header draws markers with the native `available_planet_district_grid_box_entry` template supplied by UI Overhaul Dynamic.
