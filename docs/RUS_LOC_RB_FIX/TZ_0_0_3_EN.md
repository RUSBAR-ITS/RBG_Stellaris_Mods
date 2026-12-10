# Russian Localization Fix RE RB — specification 0.0.3

## Contents

- [Versions and scope](#versions-and-scope)
- [Five corrections](#five-corrections)
- [Nomadic revolt](#nomadic-revolt)
- [Verification](#verification)

## Versions and scope

Approved on 10 December 2026. Target Stellaris 4.6.2 and Russian Localization Fix RE 4.6.2, Workshop ID `681483874`. Set the RB version to `0.0.3`, retaining the Russian Localization Fix RE dependency and `supported_version="v4.6.*"`.

Retain eight restored keys, sixteen translations, three living standards labels and the `NInterface.SHIP_NAME_SIZE_MAX = 256` threshold. The retirement of one further override is described below. RE 4.6.2 already provides all 81 keys missing on the first 4.6.2 run with the previous RE release.

## Five corrections

Apply the changes in the patch's own `localisation/replace/rus_loc_rb_fix_l_russian.yml`. Use the existing key names referenced by the game and RE.

| Key | Required behaviour |
| --- | --- |
| `horizon_needle_dive_no_destination_tt` | When the player attempts to dive before choosing a destination, display “Мы ещё не выбрали точку исхода”. |
| `MESSAGE_SUBJECT_REVOLT_COLLAPSE_TITLE` | Use “Государство-подданный прекратило существование из-за восстания” as the title. The last colony passes to a new owner as described in `MESSAGE_SUBJECT_REVOLT_COLLAPSE_DESC`. |
| `end_ella` | Supply a valid entry with the value `ел\|\|\|fem:ла\|\|\|neut:ло\|\|\|pl:ли`. With the stem `выш`, the four forms are “вышел”, “вышла”, “вышло” and “вышли”. Upstream has uncommented text after the closing quote. |
| `end_yokkla` | Supply the missing ending `ёк\|\|\|fem:екла\|\|\|neut:екло\|\|\|pl:екли`. With the stem `зас` in `cstorms.2295.desc.end.psionic_individual_robot`, it produces “засёк”, “засекла”, “засекло” and “засекли”. |
| `infernals.2535.desc` | Preserve RE's grammatical agreement with the expedition leader's name. Insert `[GetInterstellarRefugiaDesc2535]` immediately after “образцы других видов”. Both branches supply their own sentence ending. Use the vanilla closing paragraph “Мы можем многое узнать, изучив их, — возможно, даже открыть новые формы жизни”. |

The branch conditions are in `common/scripted_loc/14_scripted_loc_infernals.txt`. If the owner lacks the `first_contact_protocol_event_happened` flag, the game inserts the full stop from `infernals.2535.nocontact`. The default branch inserts the RB translation of `infernals.2535.contact`, including its leading comma and final full stop.

## Nomadic revolt

RE 4.6.2 restored `unrest.4200.joiner_tooltip.nomadic`. The upstream tooltip agrees with the world's name via `end_ella` and identifies its new overlord. Keep the RB override in the working release until the upstream text has been checked in game. Use a test copy with this RB key omitted for that check. Retire only this override from the final release after the user confirms the result. Keep its retirement pending if the scenario has not yet been tested.

## Verification

1. Parse the RB file with the shared parser. Check UTF-8 with BOM, the `l_russian:` header, unique keys and the descriptor. Compare against the 28 keys of 0.0.2. Expect 33 RB keys before retiring the nomadic tooltip and 32 afterwards.
2. Verify both endings with all four grammatical forms and assemble both starport descriptions. Before first contact the sentence must end in a single full stop. After contact the fragment about ancestors must occur once. Check the original references, variables and formatting. Record the parse error in the upstream file separately from the RB file's validation result.
3. In game, check the negation in the destination tooltip, the subject collapse notification title, grammatical agreement in the revolt messages and Cosmic Storms event, and both starport branches when available. Compare `error.log` and `setup.log` after launch.
4. Record the implemented changes in both languages in the changelog and affected files list. Record which scenarios were actually tested in game.
