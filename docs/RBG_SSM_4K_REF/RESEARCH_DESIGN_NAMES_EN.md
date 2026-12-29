# RBG_SSM_4K_REF — comparing design names

## Contents

- [Implications for templates](#implications-for-templates)
- [What a variable stores](#what-a-variable-stores)
- [What the game compares](#what-the-game-compares)
- [Save comparison](#save-comparison)
- [Scope of verification](#scope-of-verification)

[Русский](RESEARCH_DESIGN_NAMES_RU.md)

## Implications for templates

Stellaris 4.6.2 can compare two numeric variables with `check_variable`. The scripts and engine handlers examined provide no way to store the result of `GetName` in such a variable or test two arbitrary objects for equal names. Even if a script could compare the text, matching names alone would not prove that the player upgraded a design.

The editor can use the name as a label. If a reference stops matching an active design, the editor could keep the index and quantities in the templates and ask the player to choose a replacement once for that index. This is a proposal for discussion. Editor behavior is unchanged.

## What a variable stores

In `logs/script_documentation/effects.log` (line 546), `set_variable` uses `which` to identify the key. The `value` parameter accepts a number, a variable, a variable in another scope or a numeric trigger result. The [CWTools rules](https://github.com/cwtools/cwtools-stellaris-config/blob/master/config/effects.cwt#L787-L793) also distinguish these fields. In `triggers.log` (line 1305), `check_variable` accepts the same kinds of operands. See `events/machine_age_situation_events_1.txt` (line 5751) for a vanilla comparison of two variables.

The REF [effect](archive/0.0.11/mod/common/scripted_effects/rbg_ssm_4k_ref_name.txt#L5) saves a fleet reference and copies the design name to the fleet with `set_name`. The [event text](archive/0.0.11/mod/localisation/english/rbg_ssm_4k_ref_l_english.yml#L6) reads it through `GetName`. After [fleet cleanup](archive/0.0.11/README_EN.md#design-names-before-construction), no separate string variable holds that text.

In `common/megastructures/30_nomad_waystation.txt` (lines 382–390) the game uses `variable_string` within `set_name` to insert text into a composite name. A dynamic key of the form `key@scope` also cannot solve this problem. The engine builds the key by appending the numeric object identifier.

## What the game compares

| Mechanism | Finding |
|---|---|
| `is_same_value` | Compares object references. Two revisions sharing a name can fail the test. |
| `has_existing_ship_design` | Checks whether a country has a design of a specified ship size. It parses the argument the same way as `is_ship_size`. There is no pair of references for a name comparison. |
| `SHIP_DESIGN_SAME_NAME_FACTOR` | Internal design selection weight for upgrades in `common/defines/00_defines.txt` (line 761). The trigger list contains no corresponding name test. |

## Save comparison

The original reference still pointed to `83891952` in each branch. The table shows the ID of Marshal Pokryshkin in the player's active catalog. IDs were read from the saves.

| Save | Action | Catalog ID |
|---|---|---|
| `REF-START` | Initial state | `83891952` |
| `REF-EDIT` | Change equipment under the same name | `9411` |
| `REF-DELETE` | Delete the original design in a separate branch | — |
| `REF-RECREATE` | Create a design under the same name after deletion | `9728` |

After the [overwrite](archive/0.0.11/README_EN.md#L135), the old reference matched none of the 12 active platform designs. After [recreation](archive/0.0.11/README_EN.md#L180), the save contained three records with the same name. Only one belonged to the catalog. If the deletion goes unobserved, both branches show a single ID replacement with the name preserved.

## Scope of verification

The review covered the game's generated documentation, vanilla scripts, REF code, saves and handlers in the installed build. No new game session was run. Addresses below are relative to the base of `stellaris.exe` with SHA-256 `051e30fd356609ce7ab3c9ec51d0a6a3227b46613c8e1664c0dbc4ad170f598a`.

- `0x18F34A0` and `0x1B232B0` share the numeric evaluator at `0x3E5350`. The comparison at `0x53B0F0` operates on two 64-bit numbers.
- `0xB06840` builds the dynamic key and converts the ID to decimal through `0x2DA8E0`.
- `0x1B0A1B0` compares reference fields. The handler tables at `0x275CC20` and `0x275DDF0` for design availability and ship size share argument readers `0x1B888A0` and `0x1B889A0`.
