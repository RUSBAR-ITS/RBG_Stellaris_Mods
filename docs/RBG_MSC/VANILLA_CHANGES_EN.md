# RBG_MSC — Affected vanilla files and functions

## Contents

- [Override](#override)
- [Trigger calls](#trigger-calls)
- [Separate restrictions and consequences](#separate-restrictions-and-consequences)

## Override

Version 0.0.1 · Stellaris 4.6.2 (9281) · [Русский](VANILLA_CHANGES_RU.md) · [Specification](TZ_EN.md) · [Changelog](CHANGELOG_EN.md)

The [mod file](../../RBG_MSC/mod/common/scripted_triggers/rbg_msc_megastructure_triggers.txt) overrides only `has_no_non_gate_megastructure` from `common/scripted_triggers/00_scripted_triggers.txt` (line 2230). The game loads all other definitions from the original file.

| Original lines | Omitted `is_megastructure_type` checks |
|---|---|
| 2321–2323 | `dyson_swarm_1`, `dyson_swarm_2`, `dyson_swarm_3` |
| 2325–2328 | `orbital_arc_furnace_1`, `orbital_arc_furnace_2`, `orbital_arc_furnace_3`, `orbital_arc_furnace_4` |

The override retains 85 of 92 direct type checks, the `has_any_megastructure` and `ring_world_built` conditions and the call to `is_quantum_catapult_megastructure`. Compare the entire trigger with the new original after a game update.

## Trigger calls

The game uses the shared check in 14 megastructure definitions and the Aetherophasic Anchor module. All these files remain unchanged.

| File relative to `common/` | Line | Object |
|---|---:|---|
| `megastructures/00_ring_world.txt` | 83 | `ring_world_1` |
| `megastructures/01_dyson_sphere.txt` | 149 | `dyson_sphere_0` |
| `megastructures/02_spy_orb.txt` | 58 | `spy_orb_0` |
| `megastructures/03_think_tank.txt` | 61 | `think_tank_0` |
| `megastructures/06_matter_decompressor.txt` | 97 | `matter_decompressor_0` |
| `megastructures/07_strategic_coordination_center.txt` | 55 | `strategic_coordination_center_0` |
| `megastructures/08_mega_art_installation.txt` | 54 | `mega_art_installation_0` |
| `megastructures/09_interstellar_assembly.txt` | 54 | `interstellar_assembly_0` |
| `megastructures/11_mega_shipyard.txt` | 90 | `mega_shipyard_0` |
| `megastructures/13_quantum_catapult.txt` | 49 | `quantum_catapult_0` |
| `megastructures/16_cosmogenesis_world.txt` | 63 | `cosmogenesis_world_0` |
| `megastructures/21_behemoth_egg.txt` | 41 | `behemoth_egg` |
| `megastructures/22_galactic_crucible.txt` | 53 | `galactic_crucible_0` |
| `megastructures/31_dyson_gun.txt` | 61 | `dyson_gun_0` |
| `starbase_modules/00_waystation_modules.txt` | 4116 | `waystation_aetherophasic_anchor` |

## Separate restrictions and consequences

- **Ring world.** When `ring_world_2_intermediate` finishes, the `remove_planet` effect in `00_ring_world.txt` removes every nonstellar body, including the planet hosting the furnace (lines 193–198). The mod provides no furnace relocation or planet protection. Test this scenario on a copy of a save.
- **Dyson Sphere and Galactic Crucible.** The independent `system_has_arc_furnace` and `arc_furnace_construction` checks in `01_dyson_sphere.txt` and `22_galactic_crucible.txt` still block construction if a furnace exists or is under construction. This includes the upgrade from `dyson_swarm_3` to `dyson_sphere_2`.
- **Furnace and swarm.** Their own construction rules in `17_orbital_arc_furnace.txt` and `18_dyson_swarm.txt` remain unchanged. The new structure still requires a suitable celestial body and must meet all other construction conditions.
