# Planetary Capacity Extender 4K specification

## Contents

- [Edition scope](#edition-scope)
- [Planning center](#planning-center)
- [Feature icons](#feature-icons)
- [Cover and documentation](#cover-and-documentation)
- [Preflight checks](#preflight-checks)
- [In-game acceptance](#in-game-acceptance)

## Edition scope

Approved on 17 December 2026. [Русский](TZ_RU.md)

Prepare a standalone 4K edition of [`PCE 2.0.1`](../../PCE/descriptor.mod) for Stellaris `v4.6.*` at **100% (1.0)** UI scale. The player selects one edition per playset. Leave the regular edition and its launcher entry unchanged.

Load order

[UI Overhaul Dynamic](https://steamcommunity.com/sharedfiles/filedetails/?id=1623423360) → [UI Overhaul Dynamic - Improved Text](https://steamcommunity.com/sharedfiles/filedetails/?id=2830996776) → [Proper 4K UI (x1.8) for UIOD](https://steamcommunity.com/sharedfiles/filedetails/?id=3846408463) → **Planetary Capacity Extender 4K**

| Setting | Value |
|---|---|
| Launcher and Steam title | `Planetary Capacity Extender 4K` |
| Distribution directory | `PCE_4K/` |
| Local launcher entry | `PCE_4K.mod` → `PCE_4K/` |
| First build | `version="0.0.1"`, `supported_version="v4.6.*"`, `Utilities` |

List the first three dependencies in the order above and set `picture="thumbnail.png"` in both `descriptor.mod` and the external `.mod`. Omit the original Workshop ID (`remote_file_id` of `3736987219`). Set `path` to the distribution directory only in the external file. Leave the playset untouched and the build unpublished.

Keep `common/`, `events/`, `localisation/` and `interface/` byte-identical to `PCE/`. Preserve all game identifiers and texture paths. Reserve `pce_4k_` for any new custom identifiers. Leave shared windows and fonts to the dependencies. Bottom padding in event descriptions remains [a separate task, UI-4K-001](../../TO_DO_EN.md#ui-4k-001--bottom-padding-in-event-windows).

## Planning center

Use the [original PCE artwork](../PCE/REQUIREMENTS_EN.md). Target dimensions were checked against the installed Proper 4K UI 0.1. Retain uncompressed 32-bit DDS with alpha and the original filenames for all 50 textures.

| Element | Source | Output and dimensions |
|---|---|---|
| Banner | [Planning center](../PCE/artwork/interface/pce_menu_planning_center.png) 2172 × 724 | `gfx/event_pictures/pce_capacity_extension.dds` 810 × 270 |
| [Planetary decision](../../PCE/common/decisions/pce_decisions.txt) | [New tier](../PCE/artwork/interface/pce_decision_new_tier.png) 1254 × 1254 | `gfx/interface/icons/decisions/pce_extend_planetary_capacity.dds` 81 × 81 |

[Events](../../PCE/events/pce_events.txt) `pce.1` (menu), `pce.2` (add) and `pce.3` (remove) share the [sprite](../../PCE/interface/pce_event_pictures.gfx) `GFX_evt_pce_capacity_extension`. Keep its existing unmasked definition. With `scale = 1.5` in the Proper 4K UI event window the expected image size is 1215 × 405. [Refresh events](../../PCE/events/pce_refresh_events.txt) `pce.10`–`pce.13` remain hidden.

The decision icon size matches `decisions/default.dds` in Proper 4K UI. Keep `GFX_decision_pce_extend_planetary_capacity` and verify in game that the icon fits the same slot.

## Feature icons

Use [pce_icons.gfx](../../PCE/interface/pce_icons.gfx) as the file inventory. The [49 definitions](../../PCE/common/deposits/pce_deposits.txt) use 48 unique icons in `gfx/interface/icons/deposits/`. Keep `pce_habitat_galleries_of_the_order` as the shared icon for `pce_habitat_galleries_of_the_order` and `pce_arkship_galleries_of_the_order`.

The [source directory](../PCE/artwork/deposits/) contains 57 originals at 1448 × 1086. Use the matching PNG basename for 42 textures. For the six exceptions, use the versions below. Pixel comparison matched all 48 DDS files from version 2.0.1 to their `*_98x75.png` previews.

| DDS basename | Approved PNG |
|---|---|
| `pce_multilayered_cities` | [pce_multilayered_cities_v2.png](../PCE/artwork/deposits/pce_multilayered_cities_v2.png) |
| `pce_biosphere_layers` | [pce_biosphere_layers_v2.png](../PCE/artwork/deposits/pce_biosphere_layers_v2.png) |
| `pce_modular_quarters` | [pce_modular_quarters_v2.png](../PCE/artwork/deposits/pce_modular_quarters_v2.png) |
| `pce_habitat_airlock_workshops` | [pce_habitat_airlock_workshops_v3.png](../PCE/artwork/deposits/pce_habitat_airlock_workshops_v3.png) |
| `pce_habitat_brood_compartments` | [pce_habitat_brood_compartments_v3.png](../PCE/artwork/deposits/pce_habitat_brood_compartments_v3.png) |
| `pce_habitat_galleries_of_the_order` | [pce_habitat_galleries_of_the_order_v3.png](../PCE/artwork/deposits/pce_habitat_galleries_of_the_order_v3.png) |

Export **176 × 135** DDS files directly from the selected originals to match `deposits/default.dds` in Proper 4K UI. Preserve proportions and the center of the composition. Compare the crop with the approved preview. The existing `planet_deposit_entry` applies `scale = 0.69`, yielding approximately 121 × 93 on screen. Leave this scaling to the UI.

## Cover and documentation

Append `4K` to the title on the [City above the City cover](../PCE/artwork/interface/pce_workshop_city_above_the_city.png). Keep `thumbnail.png` at 1254 × 1254 with a title legible at thumbnail size.

Under `docs/PCE_4K/` prepare a guide, changelog, list of affected vanilla files and functions and [Steam description](../PCE/WORKSHOP_DESCRIPTION_EN.txt) in Russian and English. Explain the Proper 4K UI requirement, load order, 100% scale and choice of one edition. Keep existing credits and thank vexo following [ESS 4K](../RBG_ESS_4K/WORKSHOP_DESCRIPTION_EN.txt). Keep test output under `TMP/PCE_4K/` outside the distribution.

## Preflight checks

1. Verify both descriptors and the cover. Compare all unchanged directories with PCE 2.0.1. Exclude working PNGs, early drafts and shared window files.
2. Decode all 50 DDS files and check dimensions, alpha and source selection. Resolve references from the three screens, the decision and all 49 feature types through the two GFX files to the corresponding textures. Check for duplicates and confirm that the Galleries of the Order icon is the only shared feature image.

## In-game acceptance

The player tests at 100% on 3840 × 2400 and, where possible, 3840 × 2160 with Russian and English text.

1. Open the decision on an owned planet and arkship. Compare the icon with adjacent decisions. On all three screens, the image should fill the frame like a standard event. Check edges, back navigation and closing.
2. Add 1 and 10 slots, remove some and then choose Remove All. Check tooltips, the selected colony’s index, the appearance of one feature card and its disappearance at zero. Allow several game days for the district cap to update.
3. Compare the card with adjacent features. The icon must retain its proportions and fit the frame without covering text. Where possible, check [artwork selection](../../PCE/common/scripted_effects/pce_select_feature.txt) for a special colony, habitat and arkship. Compare `error.log` with a control run using regular PCE and the same mods. Expect no new event, feature or graphics errors.
