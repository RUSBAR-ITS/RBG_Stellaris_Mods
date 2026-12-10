# TCTE — Force of Will eligibility

## Contents

- [Error in Stellaris 4.6.2](#error-in-stellaris-462)
- [Change in TCTE](#change-in-tcte)
- [Verification](#verification)

## Error in Stellaris 4.6.2

Approved on 2026-12-10 and implemented in TCTE 0.0.10, based on 0.0.9 and Tass Cheat Tool `20261124` (Workshop ID `682851228`).

The game log reports a missing `requires_ideology_not_authoritarian` key at line 539 of `events/tass_cheat_events_6_ascension.txt`. In event `tass_cheat.6`, the `tass_cheat.6.force_of_will` option uses that tooltip to block an authoritarian ideology. In Stellaris 4.6.2, the vanilla `possible` block for `ap_force_of_will` in `common/ascension_perks/00_ascension_perks.txt` allows an authoritarian ideology if all other requirements are met. It still blocks militarist and xenophobe ideologies.

## Change in TCTE

Override the installed Tass event file in TCTE at the same relative path, `events/tass_cheat_events_6_ascension.txt`. Remove the one `custom_tooltip` block in the Force of Will option's `allow` that contains `fail_text = requires_ideology_not_authoritarian` and the `is_authoritarian = no` check. Take the rest of the file from the same Tass version, including visibility, fanaticism and ideology checks, the perk grant and return to the menu. Record the new file in the Tass override list. [Override list](BASE_MOD_CHANGES_EN.md)

## Verification

- Compare the resulting file with the Tass original. The diff must consist of the removal of the identified block. Check event structure and compare the remaining ideology checks with the vanilla 4.6.2 definition.
- In game with Tass and TCTE enabled, open the ascension perk menu as an empire with an authoritarian ideology that meets the other conditions. Selecting Force of Will should grant the perk and return to the menu. An empire with a militarist or xenophobe ideology should still encounter the corresponding restriction.
- Check the fresh `error.log` for the absence of the `requires_ideology_not_authoritarian` warning and any new event-file loading errors.
