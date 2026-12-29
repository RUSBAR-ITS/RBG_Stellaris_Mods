# REF 0.0.25 — equipment editor fixes

## Contents

- [Scope](#scope)
- [Requirements](#requirements)
- [Acceptance](#acceptance)

[Русский](TZ_EDITOR_FIXES_RU.md) · **Amendment to the [consolidated specification](TZ_EDITOR_LAYOUT_EN.md) approved on 29 December 2026** · Stellaris `v4.6.*`

## Scope

Fix opening and calculation errors in editor 0.0.24. Keep `optimize_memory`, catalog contents and order, the Expanded Starbase Slots 4K dependency and single-player restrictions. Defense, construction queues, legacy save migration and changes to other mods are outside this iteration.

## Requirements

1. Use direct global targets `player`, `focus` and `planet` with the REF prefix for the single open window. This replaces only `focus@country` and `planet@country` in the [session data](TZ_DATA_EN.md). Validate the exact station, owner, family and ring planet. Never infer a replacement from the system. Release temporary targets on close and prevent a stale planet from carrying over. Preserve persistent references and reserves.
2. Show the selected station name through a dynamic caption. If the station is lost, prevent missing-target access and edits from being saved.
3. Pass each handler only the parameters it consumes. Preserve a single source of data, row order and the call depth limit in the [generation rules](TZ_GENERATION_EN.md).
4. Check the row count before reading it. An absent required count invalidates the record. Explicit zero is valid for an empty composition.
5. Supply the expected icons for 30 reserve resources, their grayscale variants and modifiers without changing the economy.

## Acceptance

Synthetic checks cover actual station binding, population of both columns, target loss and owner change, cleanup, caption binding, expanded call arguments, missing and zero counts, icons, memory directives and reproducible builds.

The user performs the in-game check. After a restart, verify the name, lists and editor availability at Khamkad, add one shipyard and check the preview. Check the fresh log for REF entries and confirm the previous memory peak has not returned during loading.
