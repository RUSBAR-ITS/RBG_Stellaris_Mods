# FEL affected vanilla definitions

## Contents

- [Status](#status)
- [Override](#override)
- [Unchanged dependencies](#unchanged-dependencies)

## Status

FEL 0.0.2 for Stellaris 4.6.2, `supported_version="v4.6.*"`. Paths are relative to the game folder. The original files on disk remain unchanged. The [new artwork](TZ_ARTWORK_EN.md) affects no additional vanilla definitions. [Русская версия](VANILLA_CHANGES_RU.md) · [Specification](TZ_EN.md)

## Override

The mod overrides [one technology file](../../FEL/mod/common/technology/00_fallen_empire_tech.txt) at `common/technology/00_fallen_empire_tech.txt`. It adds the constant `@fel_building_draw` for the access rules in `weight_modifier` for [16 technology pairs](TZ_EN.md#technology-list). The same file retains `tech_dark_matter_deflector`, `tech_dark_matter_power_core` and `tech_dark_matter_propulsion` unchanged. Compare the entire file after game updates. Mods replacing the same path can conflict.

## Unchanged dependencies

| File | Behavior used or checked |
|---|---|
| `common/ascension_perks/00_ascension_perks.txt` | Requirements and keys for `ap_enigmatic_engineering` and `ap_cosmogenesis`. The new perk belongs in a separate file. |
| `common/game_concepts/00_game_concepts.txt` | Tooltips refer to `concept_fallen_empires`. |
| `interface/ascension_perks.gfx` | Sprite naming and icon format. FEL registers its own sprite separately. |
| `common/buildings/13_fallen_empire_buildings.txt` | Vanilla construction and upgrade checks. |
| `common/inline_scripts/technologies/rare_technologies_weight_modifiers.txt` | Existing rare research modifiers in definitions that already use them. |
| `common/scripted_triggers/02_scripted_triggers_machine_age.txt` | The `just_researched_fe_tech` check on research completion. |
| `common/on_actions/00_on_actions.txt` and `events/machine_age_crisis_events.txt` | Calls and conditions for `crisis.7275` and `crisis.7280`. |
| `common/opinion_modifiers/00_opinion_modifiers.txt` | Vanilla effects of `opinion_fallen_wannabe` and `opinion_fallen_wannabe_materialist`. |

When `crisis.7275` fires, each such technology incurs a −20 opinion penalty with Fallen and Awakened Empires that have the `fallen_empire_materialist` personality and −10 with other Fallen and Awakened Empires. These penalties stack. FEL preserves the vanilla event conditions and exceptions.
