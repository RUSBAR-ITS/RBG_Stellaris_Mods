# Leader Editor — Negative Trait Menu Requirements

## Contents

- [Scope and structure](#scope-and-structure)
- [Eligibility and grants](#eligibility-and-grants)
- [Personal Flaws](#personal-flaws)
- [Command and Expeditions](#command-and-expeditions)
- [Colony Administration](#colony-administration)
- [Councilor Traits](#councilor-traits)
- [Event and Special Traits](#event-and-special-traits)
- [Obelisk curse exclusion](#obelisk-curse-exclusion)
- [Acceptance checks](#acceptance-checks)

## Scope and structure

**Implemented in 0.1.11.** Targets the installed Stellaris 4.6.1 (25d2) definitions and the mod’s `v4.6.*` compatibility range. The editor can grant 90 of the 91 vanilla IDs with `leader_trait_type = negative`. The sole exclusion is Obelisk’s Curse. The 49 families comprise nine single entries, 39 two-rank families and one three-rank family. The same catalog serves all three leader classes.

Under Dossier → Traits → Add Traits, place **Negative Traits** after Destiny Traits. List the five sections in the order below. Each opens a flat list of traits. Every family appears in one section, including families whose effects apply to several roles.

| Section | Families | Trait IDs |
| --- | ---: | ---: |
| Personal Flaws | 8 | 16 |
| Command and Expeditions | 11 | 22 |
| Colony Administration | 8 | 16 |
| Councilor Traits | 11 | 22 |
| Event and Special Traits | 11 | 14 |
| **Total** | **49** | **90** |

Each table lists the first ID in a family. Ranks II and III append `_2` and `_3` respectively. “All three” means commander, official and scientist. A dash means only the class and general rules apply. The names identify the entries for review. In game, use the selected rank’s localization in the selected leader’s context, including dynamic variants.

## Eligibility and grants

1. Show a section if at least one rank can be granted to the selected leader. Apply the same rule to its ancestors up to Add Traits. Check class, row conditions, traits already held and the candidate ID’s direct `opposites`. For example, ranks I and II of Procrastinator have different opposites. Evaluate country conditions on the owner and personal ethics on the leader. The family’s persistent conditions also apply to upgrades.
2. Offer the first entry to a leader who holds no rank in the family. An upgrade requires the exact predecessor from `replace_traits`. Hide the first entry if any rank is present. Offer only the next available upgrade and replace the previous rank on grant. Hide the family at its highest rank.
3. Preserve table order after filtering. Command lists five fleet traits, five army traits, then the scientist expedition trait. Keep Lawless and Corrupt together and check both ranks of the other family. Vanilla implements this exclusion in `leader_potential_add`. Governor, fleet and council assignments are generally conditions for modifiers to take effect. Display those conditions in the tooltip. Grant availability follows the recipient rules in the tables.
4. Show up to ten eligible traits per page. Move a mutually exclusive pair together if it would cross a page boundary. Multiple pages show Next, Previous, Back and Exit in that order, wrapping in both directions. One page shows Back and Exit. Show one trait icon on each grant row. On hover, display the rank’s name, description, effects and activation conditions. Reuse the removal catalog’s existing icons and tooltip data.
5. At click time recheck the same selected leader, player ownership and eligibility. Grant the selected ID once. Rebuild the current page, fall back to the last remaining page if its number no longer exists, or return to the closest visible ancestor when the list becomes empty.
6. The vanilla yearly grant runs `paragon_2.1020–1021`, selects `random_negative` and decrements `leader_pending_negative_traits_unmodified`. Manual selection bypasses the wait, probability and remaining natural grants. It leaves this counter and ordinary level-up choices intact and does not call the yearly event. Check technologies, traditions, buildings and DLC where they unlock an applicable route. One eligible route suffices. Quest completion, event options and temporary encounter flags are unnecessary. [Yearly grant](<E:/SteamLibrary/steamapps/common/Stellaris/events/paragon_events_2.txt:236>) · [Navigation and removal](DOSSIER_MENU_REQUIREMENTS_EN.md#trait-removal)

## Personal Flaws

| Trait | First ID | Ranks | Class | Additional conditions |
| --- | --- | --- | --- | --- |
| Fallible | `leader_trait_fallible` | I–II | All three | Available on hired leaders. Vanilla initially selects rank I in the recruitment pool. |
| Stubborn | `leader_trait_stubborn` | I–II | All three | — |
| Arrested Development | `leader_trait_arrested_development` | I–II | All three | — |
| Melancholic | `leader_trait_melancholic` | I–II | All three | — |
| Substance Abuser | `leader_trait_substance_abuser` | I–II | All three | Non-gestalt owner or the leader’s creator country satisfies `is_toxic_baths_empire`. |
| Lavish Lifestyle | `leader_trait_lavish_lifestyle` | I–II | All three | Owner is outside the crisis faction. |
| Excessive | `leader_trait_excessive` | I–II | All three | Non-gestalt leader, owner outside the crisis faction. |
| Destructive | `leader_trait_destructive` | I–II | All three | — |

## Command and Expeditions

| Trait | First ID | Ranks | Class | Additional conditions |
| --- | --- | --- | --- | --- |
| Nervous | `leader_trait_nervous` | I–II | Commander | Leader is non-gestalt. |
| Lethargic | `leader_trait_lethargic` | I–II | Commander | Leader is non-gestalt. |
| Micromanager | `leader_trait_micromanager` | I–II | Commander | — |
| Reckless | `leader_trait_reckless` | I–II | Commander | — |
| Slipshod | `leader_trait_slipshod` | I–II | Commander | — |
| Armchair Commander | `leader_trait_armchair_commander` | I–II | Commander | Non-gestalt leader, owner outside the crisis faction. |
| Uninspiring | `leader_trait_uninspiring` | I–II | Commander | Owner outside the crisis faction with `is_robot_empire = no`. |
| Slothful | `leader_trait_slothful` | I–II | Commander | Owner is outside the crisis faction. |
| Disrespectful | `leader_trait_victory_or_death` | I–II | Commander | Owner outside the crisis faction, leader lacks `ethic_pacifist`. |
| Disorganized | `leader_trait_disorganized` | I–II | Commander | Owner is outside the crisis faction. |
| Neurotic | `leader_trait_neurotic` | I–II | Scientist | — |

## Colony Administration

| Trait | First ID | Ranks | Class | Additional conditions |
| --- | --- | --- | --- | --- |
| Lawless | `leader_trait_lawless` | I–II | All three | Owner outside the crisis faction. Either rank of the other trait in this pair blocks the grant. |
| Corrupt | `leader_trait_corrupt` | I–II | All three | Owner outside the crisis faction. Either rank of the other trait in this pair blocks the grant. |
| Cruel | `leader_trait_sadistic` | I–II | All three | Owner outside the crisis faction, leader lacks `ethic_pacifist`. |
| Polluter | `leader_trait_polluter` | I–II | All three | Owner outside the crisis faction, `is_wilderness_empire = no` and `is_machine_empire = no`. |
| Wasteful | `leader_trait_profligate` | I–II | All three | Owner is outside the crisis faction. |
| Insider Trading | `leader_trait_insider_trading` | I–II | All three | Owner is outside the crisis faction. |
| Procrastinator | `leader_trait_procrastinator` | I–II | All three | Owner is outside the crisis faction. |
| Opinionated | `leader_trait_opinionated` | I–II | Scientist | — |

## Councilor Traits

| Trait | First ID | Ranks | Class | Additional conditions |
| --- | --- | --- | --- | --- |
| Reclusive | `leader_trait_reclusive` | I–II | All three | — |
| Intolerant | `leader_trait_intolerant` | I–II | All three | — |
| Gullible | `leader_trait_gullible` | I–II | All three | — |
| Amicable | `leader_trait_irenic` | I–II | Official | — |
| Volatile | `leader_trait_volatile` | I–II | All three | — |
| Passive | `leader_trait_passive` | I–II | All three | — |
| Bureaucratic | `leader_trait_bureaucratic` | I–II | All three | Owner is outside the Wilderness empire type. |
| Tyrannical | `leader_trait_tyrannical` | I–II | All three | — |
| Embezzler | `leader_trait_embezzler` | I–II | All three | — |
| Paranoid | `leader_trait_paranoid` | I–II | Scientist | — |
| Narrow-Minded | `leader_trait_narrow_minded` | I–II | Scientist | — |

## Event and Special Traits

| Trait | First ID | Ranks | Class | Additional conditions |
| --- | --- | --- | --- | --- |
| Traumatized | `leader_trait_traumatized` | I–II | Scientist | Several routes include an anomaly. Astral Planes unlocks an additional effect. Rank II requires rank I. Rank II has a vanilla selection weight. |
| Maimed | `leader_trait_maimed` | 1 | All three | Multiple dig sites and events can grant it. One eligible route suffices. |
| Partially Digested | `leader_trait_partially_digested` | 1 | Scientist | Astral Planes. The rift grants it to a returning scientist. The editor applies it to the selected scientist and preserves their species and portrait. |
| Black Light Blinded | `leader_trait_black_light_blinded` | 1 | Scientist | Astral Planes. Grant only this trait. The rift's accompanying Spark of Genius II is a separate award. |
| Cutholoid Victim | `leader_trait_cutholoid_victim` | 1 | Scientist | Grand Archive. The leader need not have survived the encounter. |
| Hibernating | `leader_trait_hibernating` | 1 | Scientist | Infernals. Non-robotic species and owner satisfies `is_homicidal = no`. Astral Planes only gates one modifier. |
| Blinded | `leader_trait_blinded` | 1 | All three | Shadows of the Shroud, owner has `origin_endbringers`, leader belongs to the owner’s founder species. Ignore the event’s preference for selecting a scientist. |
| Cyber Puppet | `leader_trait_hacked` | 1 | All three | The Machine Age and `leader_trait_cyborg` on the recipient. Only the selected leader is affected. |
| Clone (dynamic name) | `leader_trait_backup_clone` | I–III | All three | Non-robotic species. Requires an eligible backup cloning route or an existing `leader_trait_has_backup_clone`. |
| Dissident | `leader_trait_dissident` | 1 | All three | `has_force_of_will_dlc`, non-gestalt empire with an ideology. Vanilla selects a non-ruler who governs a colony or sits on the council. Manual grant is available regardless of current assignment. |
| Disillusioned | `leader_trait_disillusioned` | 1 | All three | `has_force_of_will_dlc` ideological paragon matching one of the eight `renowned_absolute_*` variants. Apply the ethic mismatch rule below. |

**Clone.** Reuse the recipient and empire-development conditions from the agreed backup cloning routes. Also account for an existing entitlement to cloning (`leader_trait_has_backup_clone`). The complete basic-trait grant predicate includes an absence check and cannot serve as the negative trait's eligibility check. Ranks II and III also require the previous negative rank. Use vanilla localization with `GetBackupCloneName`. The editor changes only the selected character’s negative trait. Creating a copy, transferring an assignment and appointing a successor belong to the vanilla event. [Cloning routes](BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_EN.md#empire-progression-and-grant-sources) · [Vanilla clone creation](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/biogenesis_effects.txt:1662>)

**Disillusioned.** For a `willpower_paragon_leader` recipient, read the ethic from the matching `renowned_absolute_*` flag. Hide the grant if the country retains the matching absolute ethic or has adopted the opposing ethic. The remaining cases are eligible. Vanilla has a separate departure outcome for the opposing ethic. The editor does not call it. [Paragon and eight ethic branches](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:12066>) · [Vanilla outcomes](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/forceofwill_scripted_effects.txt:3367>)

**Other event effects.** Grant only the selected trait ID. For example, Black Light Blinded supplies its own modifiers, while Spark of Genius II is a separate event reward. [Rift outcome](<E:/SteamLibrary/steamapps/common/Stellaris/events/astral_rifts_2_events.txt:2582>) · [Trait definitions](<E:/SteamLibrary/steamapps/common/Stellaris/common/traits>)

## Obelisk curse exclusion

Exclude `leader_trait_obelisk_curse` from every Add Traits branch, grant dispatch and the eligible row and page counts. Even a scientist with Astral Planes cannot receive this trait through the editor.

The trait’s own `on_gained_effect` schedules `astral_rift.1960` after 360 days. While the leader exists, the event schedules itself again. If the leader sits on the council, it calls `kill_single_pop` on one of the owner’s colonies. Granting the ID alone would therefore start a recurring event. [Acquisition effect](<E:/SteamLibrary/steamapps/common/Stellaris/common/traits/12_astral_planes_traits.txt:46>) · [Recurring event](<E:/SteamLibrary/steamapps/common/Stellaris/events/astral_rifts_1_events.txt:5479>)

If the leader already acquired the curse, Remove Traits lists it through the ordinary `has_trait` check and removes that ID. An event already scheduled by vanilla checks the leader’s existence and council assignment. Removing the trait does not cancel that chain. All 91 negative IDs remain in the removal catalog.

## Acceptance checks

**Synthetic checks for the implementation**

- Parse vanilla with `inline_script` expansion. Verify exactly one outcome for each of the 91 IDs: one grant branch or the explicit curse exclusion. Compare `replace_traits` chains, classes, direct opposites, row conditions, RU/EN strings and icon references. Verify that row visibility and click dispatch refer to the same ID.
- For every family, check the initial state, each rank and the state after removal. Exercise both directions and both ranks for Lawless / Corrupt. Test an opposite that differs by rank for Procrastinator. Verify that granting a negative clone rank does not award the basic trait.
- Check all 16 combinations of the four Add Traits branches. Include a sole eligible negative trait, the curse as the sole test candidate, and no eligible entries. Coverage must yield 90 grant IDs and 91 removable negative IDs.

**User checks in game after implementation**

- In Add Traits and Remove Traits, both Disorganized ranks use the same description for commanders of any gender. The Russian wording describes the troops as behaving more like a gang than a proper army. The English tooltip uses the vanilla description. Check the text and army upkeep for both ranks (+40% and +100% respectively).
- For a regular empire, check the crime label on Lawless and Corrupt. Rank I should show +10 on the planet and +5 in the sector. Rank II should show +30 and +15 respectively.
- Open Command and Expeditions for an unspecialized commander, check that the section is hidden for an official and that a scientist can see Neurotic. Switch leaders through Back. Check the icon and tooltip for a councilor and a leader outside the council, including an inactive modifier.
- Check rank I → II, disappearance at the highest rank, availability after removal and preservation of other traits. Exercise the non-gestalt leader, crisis faction, Wilderness and cyborg conditions. Grant event traits without starting their source events.
- Check both localizations, navigation order and the absence of paging on a single page. Check the 10/11 boundary and wrapping with synthetic input if the selected leader has fewer than 11 compatible entries. Grant the final eligible trait and check the return to the parent. On a curse holder, confirm that it is available only in Remove Traits. Inspect `error.log` after startup and navigation for scope, localization, icon and trigger-depth errors.
