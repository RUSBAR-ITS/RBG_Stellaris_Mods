# (Cheat/Debug) Planetary Deposits Editor 4K vanilla files and functions

## Contents

- [Interface](#interface)
- [Gameplay functions](#gameplay-functions)

## Interface

Version 2.2.1 for Stellaris `v4.6.*` uses windows supplied by its dependencies. The package overrides no vanilla GUI, font or shared texture files. [Descriptor](../../PDE_4K/descriptor.mod)

The planet window in `interface/planet_view.gui` displays the [decision](../../PDE_4K/common/decisions/cdpd_decisions.txt) with `decision_cdpd_editor.dds`. The game looks up the icon by name. [Editor sprites](../../PDE_4K/interface/cdpd_event_pictures.gfx) use the standard `gfx/interface/situation_log/event_mask.dds` mask. Proper 4K UI sets `scale = 1.5` in `interface/eventwindow.gui`, yielding 1215 × 405 before masking.

## Gameplay functions

Empire border checks, target selection, feature filters and add and remove operations are unchanged. Deposit and blocker cards retain their previous game images.

Gameplay scope matches the [regular edition inventory](../PDE/VANILLA_CHANGES_EN.md). The [specification](TZ_EN.md) lists the artwork sources and dimensions for this edition.
