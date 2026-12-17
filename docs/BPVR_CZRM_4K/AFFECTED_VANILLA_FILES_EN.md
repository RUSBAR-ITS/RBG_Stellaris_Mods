# Affected Stellaris elements

## Contents

- [Planet view](#planet-view)
- [Dependencies](#dependencies)

## Planet view

Version 1.0.0 overrides four templates from `interface/planet_view.gui` through [interface/zz_bpv_planet_view.gui](../../BPVR_CZRM_4K/interface/zz_bpv_planet_view.gui). This set is identical across all 500 profiles.

| Name | Changes |
|---|---|
| `planet_view` | Window and anchors, cityscape, tabs, side panels, right column, queue, header and both district scroll areas. |
| `planet_district_entry_width_1` | Lower card, district markers, counter and four building columns. |
| `planet_district_entry_width_2` | Main district, six building columns and vertical specialization list. |
| `zone_entry` | Labels, highlights, selection buttons and six building columns in a specialization. |

## Dependencies

The layout uses Improved Text fonts at Proper 4K UI sizes, existing sprites and scrollbars. It inherits `planet_building_entry`, `rectangle_district_grid_box_entry`, `available_planet_district_grid_box_entry` and `planet_district_entry_width_3`. Gameplay rules and available zone and building counts remain unchanged.
