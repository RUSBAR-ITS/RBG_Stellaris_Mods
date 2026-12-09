# PIF - More Secondary Zones and Building Slots

## Contents

- [Load order](#load-order)
- [Default active configuration](#default-active-configuration)
- [Preset categories](#preset-categories)
  - [Resource and specialized zones](#resource-and-specialized-zones)
- [How to switch presets](#how-to-switch-presets)
- [Example](#example)
- [Scripted variable load order](#scripted-variable-load-order)
- [Zone slot behavior](#zone-slot-behavior)
- [Troubleshooting](#troubleshooting)
- [Existing saves and secondary zone count](#existing-saves-and-secondary-zone-count)

## Load order

MZBS `2.0.1` is a `Gameplay` mod that requires Planetary Infrastructure Framework (PIF) `2.0.0` for Stellaris `v4.6.1`. Its presets control how many secondary zones a district has and how many buildings each zone can hold.

```txt
Planetary Infrastructure Framework
PIF - More Secondary Zones and Building Slots
Optional UI compatibility mod
```

The mod must load after PIF so its PIF inline-script hook files replace the default PIF hook files.

## Default active configuration

| Preset type | Active default |
|---|---:|
| Secondary zone slots | 5 |
| Government zone building capacity | 24 |
| Main secondary zone building capacity | 12 |
| Resource / specialized zone building capacity | 20 |

With the default presets, an arkship's urban district has one government zone and five secondary zones. The government zone holds up to 24 buildings, and each of the nine new urban specializations holds up to 12. The reactor, basic resource, military and Forever Cruise districts each have one specialization slot. Each of the 17 specialized arkship zones and both new rural fortress zones can each hold up to 20 buildings.

## Preset categories

| Folder | Controls | Active target file(s) |
|---|---|---|
| `_presets/01_secondary_zone_slots/` | Number of secondary zone slots in supported main-like districts | `common/inline_scripts/pif/districts/<district>/zone_slots.txt` |
| `_presets/02_government_zone_capacity/` | `zone_default` building capacity | `common/scripted_variables/000_piz_01_government_zone_capacity_variables.txt` |
| `_presets/03_main_secondary_zone_capacity/` | Building capacity of main-district secondary zones | `common/scripted_variables/000_piz_02_main_secondary_zone_capacity_variables.txt` |
| `_presets/04_resource_zone_capacity/` | Building capacity of resource / specialized zones | `common/scripted_variables/000_piz_03_resource_zone_capacity_variables.txt` |

### Resource and specialized zones

| Category 04 preset | Buildings per zone | Four-slot rows in CZRM |
|---|---:|---:|
| [`004_buildings`](_presets/04_resource_zone_capacity/004_buildings/common) | 4 | 1 |
| [`008_buildings`](_presets/04_resource_zone_capacity/008_buildings/common) | 8 | 2 |
| [`020_buildings_default`](_presets/04_resource_zone_capacity/020_buildings_default/common) | 20 | 5 |
| [`040_buildings`](_presets/04_resource_zone_capacity/040_buildings/common) | 40 | 10 |
| [`060_buildings`](_presets/04_resource_zone_capacity/060_buildings/common) | 60 | 15 |

In BPVR_CZRM 2.0.0, select a profile with the matching R value. R020 fits 20 buildings in five rows and R060 fits 60 buildings in fifteen.

## How to switch presets

1. Open the mod folder.
2. Open `_presets/`.
3. Choose one preset from the category you want to change.
4. Copy the preset's `common` folder into the mod root.
5. Confirm file replacement.
6. Repeat for other preset categories if needed.
7. Restart the game.

Copy order between different categories does not matter because each category writes to different target files. Within the same category, the last copied preset is active.

## Example

To use 10 secondary zones, 48 buildings in the government zone, 18 buildings in main secondary zones, and 20 buildings in resource zones, copy these folders into the mod root:

```txt
_presets/01_secondary_zone_slots/10_secondary_zones/common
_presets/02_government_zone_capacity/048_buildings/common
_presets/03_main_secondary_zone_capacity/018_buildings/common
_presets/04_resource_zone_capacity/020_buildings_default/common
```

## Scripted variable load order

This mod intentionally stores capacity presets in files starting with `000_piz_`.

Stellaris uses the first scripted variable declaration it loads. The `000_piz_` prefix makes the game read the preset values before the defaults in PIF 2.0.0's `pif_zones_variables.txt`.

Expected duplicate-variable warnings, if present, must point to PIF files. If duplicate-variable warnings point to `000_piz_*` files, the preset did not load early enough.

## Zone slot behavior

Additional secondary zone slots reuse the existing final secondary slot type:

```txt
slot_city_02
slot_habitat_02
slot_resort_02
slot_ark_city_02
```

The zone count preset applies to 17 districts. Each extra slot inherits the unlock conditions of the repeated slot type. The arkship's first secondary urban slot is always `slot_ark_city_01`. For example, the five-zone preset follows it with four copies of `slot_ark_city_02`. The government slot is counted separately.

## Troubleshooting

If extra zone rows appear but you cannot select a zone, or switching presets has no effect, clear the Stellaris cache and restart the game.

```txt
Documents/Paradox Interactive/Stellaris/cache
```

Manual preset changes may be overwritten by Workshop updates. For a permanent custom configuration, make a local copy of the mod and switch presets inside that copy.

## Existing saves and secondary zone count

Changing the number of secondary zones is strongly recommended for a new game.

Existing saves can keep old district-instance state. In such saves, already-built districts may show additional zone positions in the UI but may not allow selecting new zone specializations correctly. This is a Stellaris 4.x save-state limitation for already-created districts.

This mod does not recommend third-party save-fixer tools.

To return secondary zone behavior to the PIF baseline, delete this folder from this mod:

```txt
common/inline_scripts/pif/districts/
```

This removes only the secondary-zone-count override. Building-slot capacity presets remain active.

A separate vanilla preset for secondary zones is intentionally not included because the PIF baseline already provides the vanilla-style zone-slot setup.
