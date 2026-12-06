# UIOD_FIXES — affected vanilla files and functions

## Contents

- [Version 0.0.1](#version-001)

## Version 0.0.1

Overrides the vanilla `desire_aura_max_intensity_effect` from `common/scripted_effects/psionic_auras_scripted_effects.txt` through the matching Ascension Slots file `common/scripted_effects/uiod_psionic_auras_scripted_effects.txt`. For planets and colony ships the effect reads `event_target:global_event_country.uiod_ascension_limit` from the Ascension Slots events. The new tier for the current object comes from `uiod_fixes_next_ascension_tier` in `common/script_values/uiod_fixes_ascension_values.txt`. Other callers continue to use the vanilla `add_planet_ascension_tier` from `common/script_values/01_script_values_paragon.txt`.
