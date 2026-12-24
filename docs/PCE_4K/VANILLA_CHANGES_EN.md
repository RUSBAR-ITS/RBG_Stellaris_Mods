# Planetary Capacity Extender 4K vanilla files and functions

## Contents

- [Interface](#interface)
- [Gameplay functions](#gameplay-functions)

## Interface

Version 2.0.2 for Stellaris `v4.6.*` uses windows supplied by its dependencies. The package overrides no vanilla GUI, font or shared texture files. [Descriptor](../../PCE_4K/descriptor.mod)

The `interface/planet_view.gui` window uses `decision_icon` and `planet_deposit_entry`. The [sprite registry](../../PCE_4K/interface/pce_icons.gfx) links the decision and 49 images to their DDS textures. At `scale = 0.69` the feature icon occupies about 121 × 93. The six screens in `interface/eventwindow.gui` use [two panoramas](../../PCE_4K/interface/pce_event_pictures.gfx) at 810 × 270 without extra masks, one per group of three.

## Gameplay functions

Preserved [49 definitions](../../PCE_4K/common/deposits/pce_deposits.txt), feature selection, `carrier_event` behavior, the colony index and deferred district limit updates. `pce_habitat_galleries_of_the_order` and `pce_arkship_galleries_of_the_order` refer to the same icon.

[Construction teams](../PCE/TZ_CONSTRUCTION_TEAMS_EN.md) add the 50th feature type and use `planet_building_capacity_add`. The transfer and colony loss handlers disband the teams.

Gameplay scope matches the [regular edition inventory](../PCE/VANILLA_CHANGES_EN.md). The [specification](TZ_EN.md) lists the artwork sources and dimensions for the initial 4K edition.
