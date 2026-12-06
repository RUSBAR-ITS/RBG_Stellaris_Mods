# Separating UIOD_RUS and the Ascension Slots fixes

## Contents

- [Mod contents](#mod-contents)
- [Load order](#load-order)
- [Acceptance](#acceptance)

## Mod contents

Approved by the user on December 6, 2026.

| Mod | Version | Player-facing content |
| --- | --- | --- |
| `UIOD_RUS` | `0.0.5` | 12 Russian strings for UI Overhaul Dynamic and 7 for Ascension Slots, including the name of the repeatable technology. |
| `UIOD_FIXES` | `0.0.1` | The Instrument of Desire aura fix for every language. A surge raises an eligible planet or arkship by one tier up to the Ascension Slots limit. The ten-year cooldown per colony and the notification to the aura owner are preserved. |
| `UIOD_FIXES_OLD` | `0.0.1` | An archived copy of the repeatable technology definition with the obsolete `ai_update_type` field removed. The installed Ascension Slots release already ships the same file. |

Give each mod its own directory and `descriptor.mod` for `v4.6.*`. Move `common/scripted_effects/uiod_psionic_auras_scripted_effects.txt` into UIOD_FIXES at the same path used by Ascension Slots. Move the custom formula to `common/script_values/uiod_fixes_ascension_values.txt` and update both callers to use `uiod_fixes_next_ascension_tier`. Move `common/technology/ui_tech_ascension_theory_repeatable.txt` to UIOD_FIXES_OLD, preserving its path and contents.

## Load order

Each package depends on UI Overhaul Dynamic and UI Overhaul Dynamic - Ascension Slots. The translation and the active fixes can be enabled independently in either order after those two mods. The archive is intended for manual use with an older Ascension Slots version that still carries the obsolete field. On the current installation the upstream submod supplies the technology.

## Acceptance

1. Compare both translation files byte for byte with the UIOD_RUS 0.0.4 distribution and count their keys.
2. Compare the aura effect and formula with 0.0.4, allowing for the renamed identifier. Check that both references resolve inside UIOD_FIXES.
3. Compare the technology byte for byte with 0.0.4 and the installed Workshop copy. With the translation and active fixes loaded, verify that Ascension Slots supplies the technology.
4. Verify the separate descriptors, the contents of each mod and their independence from one another. Maintain bilingual instructions, changelogs and lists of affected definitions.
5. In game, check the Russian technology dialog and a surge from tier 10 to 11 on a planet and an arkship with a sufficient limit. The user runs the in-game check.
