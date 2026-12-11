# RB_ST — Soviet Deep Space Citadels

## Contents

- [Equipment](#equipment)
- [Construction and upgrades](#construction-and-upgrades)
- [PIF buildings](#pif-buildings)
- [Acceptance checks](#acceptance-checks)

## Equipment

Approved addendum to the Soviet hull specification for Stellaris 4.6.2. Citadels were introduced in RB_ST 0.0.11. Hull availability was updated in 0.0.12. [Base specification](TZ_SOVIET_HULLS_EN.md) · [Русская версия](TZ_DEEP_SPACE_CITADELS_RU.md)

| Stage | Section position | Large defensive slots (L) | Auxiliary slots (A) |
|---|---|---:|---:|
| I | core | 15 | 60 |
| II | core | 20 | 60 |
| III | core | 30 | 60 |

Copy each stage’s section from `common/section_templates/space_citadel.txt` with all its weapon mounts and hangars. The three Soviet hulls share the appropriate Soviet starbase reactor variants with doubled output, including biological reactors. Preserve access to combat computers and auras according to the source stage’s rules. Localize hull and new component names according to the RB_ST conventions.

## Construction and upgrades

The stock `deep_space_citadel_0` asks for a design and creates a station at `starbase_level_deep_space_citadel_1`. The upgrade button follows the level’s `next_level` field. [Megastructure](<E:/SteamLibrary/steamapps/common/Stellaris/common/megastructures/19_deep_space_citadel.txt>) · [Starbase levels](<E:/SteamLibrary/steamapps/common/Stellaris/common/starbase_levels/04_space_citadel_levels.txt>)

Select the station family when construction is ordered. With Switch to a Planned Economy enabled, the player selects a Soviet design. With the edict off, the player selects a standard design. The stock technology `tech_deep_space_citadel` unlocks both families. Each family has its own I → II → III upgrade path. After an edict toggle, pending orders finish in their original family and built stations continue to upgrade within that family.

The New Design menu offers only Soviet citadel hulls I–III while the edict is active and only standard hulls I–III when it is inactive. This also applies when the empire owns sites or stations of either family.

Preserve stock costs, construction times, placement rules, buildings and equipment access. Count both families toward the same per-system citadel limit. Include both families in citadel checks used by buildings, modifiers and defense platform construction.

## PIF buildings

Base edited buildings on their Planetary Infrastructure Framework definitions. In RB_ST 0.0.13 this applies to the Citadel Uplink. Preserve the PIF variables and calls to its inline scripts at their original paths. Both building tooltips, for regular and gestalt empires, recognize a stage III citadel of either family in the planet's system. Load PIF before RB_ST. [PIF definition](../../PIF/common/buildings/pif_22_biogenesis_buildings_building_citadel_uplink.txt)

## Acceptance checks

- Verify design and megastructure availability in both flag states, each level’s hull and section, both upgrade chains and the combined limit. Compare weapon mounts, lower slots and reactor output against game data.
- In game, order a stage I Soviet citadel, upgrade it to II and III and inspect its equipment at each stage. Check the last slot and the output of conventional and biological reactors.
- Toggle the edict during construction and after stage I is built. Check order completion, upgrade availability for the existing station and the design picker for a new station. A system at its citadel limit must remain at its limit after the toggle.
- With a standard citadel or its construction site, enable the edict and open New Design. Only Soviet citadels I–III should be listed. Repeat in the opposite direction with a Soviet citadel or site.
- Compare the building with PIF and resolve all inline script references. For both regular and gestalt empires, a standard stage I and a Soviet stage III in the same system give a job multiplier of three and hide the upgrade hint. When stage II is the highest stage, the multiplier is two and the hint is visible.
