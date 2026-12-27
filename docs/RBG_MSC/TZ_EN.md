# RBG_MSC — Megastructure Coexistence

## Contents

- [Objective](#objective)
- [Scope](#scope)
- [Package](#package)
- [Checks](#checks)

## Objective

Approved on 25 December 2026. Version 0.0.1. [Русский](TZ_RU.md) · [Changelog](CHANGELOG_EN.md) · [Vanilla files](VANILLA_CHANGES_EN.md)

In vanilla Stellaris 4.6.2 (9281), allow construction in an otherwise eligible system containing an Arc Furnace, a Dyson Swarm or both. The rule applies to players and AI. Any other structure on the vanilla exclusion list still blocks construction.

## Scope

Override only the vanilla `has_no_non_gate_megastructure` trigger from `common/scripted_triggers/00_scripted_triggers.txt` in a separate file. Omit exactly seven type checks from lines 2321–2328 of the reference version.

| Structure | Stages to omit |
|---|---|
| Arc Furnace | `orbital_arc_furnace_1` … `orbital_arc_furnace_4` |
| Dyson Swarm | `dyson_swarm_1` … `dyson_swarm_3` |

Preserve the remaining conditions, including the ring world flag and the quantum catapult check. Keep empire limits, celestial body requirements, technology, ownership, simultaneous construction, upgrades and dismantling unchanged. Separate Arc Furnace restrictions for the Dyson Sphere and Galactic Crucible still apply, including the swarm-to-sphere upgrade.

The shared check affects 14 megastructure files and the nomad Aetherophasic Anchor module. The change applies to all those callers. Ring worlds require special care. Completing `ring_world_2_intermediate` removes every nonstellar body, including the planet hosting the furnace. The mod provides no planet protection or furnace relocation. Document this risk.

## Package

Standalone mod `RBG_MSC - Megastructure Coexistence`, version `0.0.1`, prefix `rbg_msc_`, `supported_version="v4.6.*"`. Ship a descriptor and one trigger file in `RBG_MSC/mod/`. Keep the original trigger identifier. Avoid replacing the entire vanilla file, adding game objects, localization or events, or editing saves.

Keep the specification, changelog and separate list of affected vanilla files and functions in Russian and English under `docs/RBG_MSC/`. Leave version 0.0.1 unregistered. Playsets and Workshop publishing are outside the scope.

## Checks

- Compare the definition with the installed game. Removing seven checks must leave 85 of 92 direct type checks and all other logic intact. Check syntax, version, package contents and documentation links.
- Simulate an empty system, each stage alone, all 12 pairs, combinations with another blocking structure and the ring world flag. Compare control cases with vanilla behavior.
- In game, the user checks mod loading and `error.log`, placing a Science Nexus on a free planet alongside either structure and both together, rejecting a second major structure and blocking conversion of a swarm into a sphere with an Arc Furnace present. Test ring worlds on a copy of a save.
