# Leader Editor requirements — Destiny Traits

## Contents

- [Scope and sources](#scope-and-sources)
- [Menu behavior](#menu-behavior)
- [Level-up traits](#level-up-traits)
- [Origin and civic traits](#origin-and-civic-traits)
- [Event traits](#event-traits)
- [Unique leader traits](#unique-leader-traits)
- [Acceptance checks](#acceptance-checks)

## Scope and sources

**Implemented in RB_LE 0.1.9. In-game acceptance is pending.** The grant catalog covers all vanilla definitions with `leader_trait_type = destiny` in Stellaris 4.6.1 (25d2). The catalog contains 85 IDs in 84 families. Each ID has one menu location based on its acquisition route. Class, assignment and personal ethic can further restrict visibility.

| Branch | IDs | Families |
|---|---:|---:|
| Level-up Traits | 40 | 40 |
| Origin and Civic Traits | 2 | 2 |
| Event Traits | 4 | 4 |
| Unique Leader Traits | 39 | 38 |

Game rules and trait definitions govern level-up acquisition. The other 45 IDs have a documented vanilla event or scripted grant. Of those, 44 explicitly set `randomized = no`. Kronen’s rank II sets `replace_traits` and omits `randomized`. Both ranks belong to the same personal family in the editor. Level 8 and the default choice of three apply to natural progression. The editor lists all eligible entries without a level threshold. Retain applicable DLC, technology, tradition, empire and personal ethic requirements. Story completion and selection weights do not by themselves gate a button. [Game rules](<E:/SteamLibrary/steamapps/common/Stellaris/common/game_rules/00_rules.txt:1703>) · [Game defines](<E:/SteamLibrary/steamapps/common/Stellaris/common/defines/00_defines.txt:835>) · [Vanilla trait definitions](<E:/SteamLibrary/steamapps/common/Stellaris/common/traits>)

## Menu behavior

Place Destiny Traits after Veteran Traits under Dossier → Traits → Add Traits. Its four branches appear in the order shown above. Each opens a flat list. A branch, its parent and Add Traits are visible while any grant below them is available to the selected leader. Gaining a veteran class alone does not expose an empty branch.

- Show up to ten eligible rows per page. With two or more pages, display the page counter and the wraparound Next and Previous buttons. Then show Back and Exit. A single page needs only Back and Exit for navigation.
- A grant row shows the assembled icon and localized name of the offered rank. Folders and navigation have no trait icon. The tooltip gives the name, description, effects and conditions for those effects. A council trait identifies which effects apply while serving on the council. Require the current assignment for a grant only when it identifies the recipient, as for a gestalt node.
- On entry and immediately before a grant, check the selected leader, player ownership, held ranks, direct opposites and row-specific conditions. After granting, refresh the current page, clamp to the last remaining page if needed, or return to the nearest available parent. Rebuild the set when switching leaders.
- Grant the chosen ID using the normal trait effect. Preserve the leader’s pending vanilla level-up choice. Do not hire or spawn a leader or run the acquisition storyline. The engine handles effects intrinsic to gaining the trait. Removal continues to use the general catalog and the selected leader’s actual `has_trait`. [Navigation and removal](DOSSIER_MENU_REQUIREMENTS_EN.md#trait-removal)

## Level-up traits

The shared gate for this branch excludes gestalt owners and crisis factions, following `can_leader_get_destiny_trait`. Then check the selected leader’s class and veteran specialization. The ordinary route requires Galactic Paragons except for the documented fallback for `leader_trait_collective_wisdom`. A dash means that the shared gates and the listed specialization suffice. Order the first 24 rows by function, followed by the 16 with the vanilla subtitle `paragon_councilor_trait`. Preserve relative order when filtering.

| Trait | ID | Veteran class | Additional condition or exception |
|---|---|---|---|
| Master Gunner | `leader_trait_master_gunner` | Admiral | — |
| Resilient Commander | `leader_trait_destiny_engineer` | Admiral | — |
| Guerilla Tactician | `leader_trait_guerilla_tactics` | Admiral | — |
| Shield of the Empire | `leader_trait_survivalist` | Admiral | `trait_is_nomad_check = no` |
| Fortress Cracker | `leader_trait_fortress_cracker` | General | — |
| Supreme Warrior | `leader_trait_supreme_warrior` | General | — |
| Chainbreaker | `leader_trait_chainbreaker` | General | Personal egalitarian ethic |
| Xeno Cataloger | `leader_trait_xeno_cataloger` | Explorer | — |
| Frontier Adventurer | `leader_trait_frontier_adventurer` | Explorer | Also requires Ancient Relics |
| Vibrant Storyteller | `leader_trait_midas_touch` | Scholar | — |
| Detail-Oriented | `leader_trait_collective_wisdom` | Scholar | Without Galactic Paragons, any scientist qualifies, including one without a veteran class. |
| Planetary Analyst | `leader_trait_surveyor` | Commissioner / Analyst | — |
| Xeno-Mediator | `leader_trait_mediator` | Commissioner / Industrialist / Analyst | Personal xenophile ethic |
| Shroud Preacher | `leader_trait_shroud_preacher` | Commissioner / Industrialist / Analyst | Psionic restriction¹. Owner lacks `origin_mindwardens` and leader lacks `mindwarden_commander`. |
| Bot Lord | `leader_trait_robotist` | Commissioner / Industrialist / Analyst | Owner has `tech_robotic_workers`, cybernetic ascension or `is_individual_machine = yes`. |
| Truth Seeker | `leader_trait_truth_seeker` | Analyst | Psionic restriction¹ |
| Grand Taskmaster | `leader_trait_taskmaster` | Commissioner | — |
| Ruthless Developer | `leader_trait_arbiter` | Commissioner | — |
| Honored Warmaster | `leader_trait_honored_warmaster` | Commissioner | Personal xenophile ethic |
| Academic Recruiter | `leader_trait_academia_recruiter` | Commissioner | Personal materialist ethic |
| Urbanist | `leader_trait_urbanist` | Industrialist | — |
| Elite Benefactor | `leader_trait_efficient` | Industrialist | — |
| Utopian Idealist | `leader_trait_utopian_idealist` | Industrialist | — |
| Galvanizer | `leader_trait_galvanizer` | Industrialist | — |
| Perceptive Mentor | `leader_trait_educator` | Strategist / Ambassador / Advisor / Statistician | — |
| Master Bureaucrat | `leader_trait_master_bureaucrat` | Strategist / Ambassador / Advisor / Statistician | — |
| Military Overseer | `leader_trait_military_overseer` | Strategist | — |
| Genius Armorer | `leader_trait_armorer` | Strategist | — |
| Architect of War | `leader_trait_maven_of_war` | Strategist | — |
| Esteemed Quartermaster | `leader_trait_bellicose` | Strategist | — |
| Peacekeeper | `leader_trait_peacekeeper` | Strategist / Advisor | — |
| Shadow Broker | `leader_trait_spymaster` | Ambassador | — |
| Master Diplomat | `leader_trait_master_diplomat` | Ambassador | Owner meets `is_homicidal = no`. Both ranks of `leader_trait_reclusive` are absent. |
| Herald of the Empire | `leader_trait_totalitarian` | Ambassador | Personal authoritarian ethic |
| Gray Eminence | `leader_trait_supreme_organizer` | Advisor | `trait_is_wilderness_check = no` |
| Gravitas | `leader_trait_diplo_weight` | Delegate | — |
| Mutual Support | `leader_trait_supporting_voter` | Delegate | — |
| Driven Educator | `leader_trait_knowledge_for_the_masses` | Statistician | — |
| Great Researcher | `leader_trait_great_researcher` | Statistician | — |
| Brilliant Shipwright | `leader_trait_brilliant_shipwright` | Statistician | — |

¹ Shroud Preacher and Truth Seeker exclude cybernetic, genetic and synthetic ascension, Natural Design and individualist machines. Psionic ascension increases the natural selection weight. Passing the listed restrictions is sufficient to show the row. Check personal ethics only where specified. For Master Diplomat check both direct opposites, `leader_trait_reclusive` and `leader_trait_reclusive_2`. None of the 85 destiny IDs directly opposes another destiny ID.

Candidate counts with the relevant DLC, before applying individual and empire-specific filters:

| Leader class | Candidate count per veteran class |
|---|---|
| Commander | Admiral 4, General 3, Commissioner 8, Strategist 7 |
| Official | Delegate 2, Industrialist 7, Ambassador 5, Advisor 4 |
| Scientist | Explorer 2, Scholar 2, Analyst 5, Statistician 5 |

## Origin and civic traits

| Trait and ID | Editor eligibility | Vanilla source |
|---|---|---|
| Tactical Algorithms · `leader_trait_tactical_algorithms` | Regular commander in a machine intelligence with `civic_machine_tactical_algorithms`. Requires The Machine Age. Exclude nodes. Recruitment and hiring-pool status are not required. | [leader_events_2.txt:103](<E:/SteamLibrary/steamapps/common/Stellaris/events/leader_events_2.txt:103>), [leader_events_2.txt:531](<E:/SteamLibrary/steamapps/common/Stellaris/events/leader_events_2.txt:531>) |
| Apex Predator · `trait_ruler_apex_predator` | Current ruler of a dictatorial empire with `origin_evolutionary_predators`. Requires BioGenesis and either a mutation authority (`is_mutation_authority`) or the `tr_mutation_finish` finisher. | [biogenesis_events.txt:3409](<E:/SteamLibrary/steamapps/common/Stellaris/events/biogenesis_events.txt:3409>), [biogenesis_origin_events.txt:1631](<E:/SteamLibrary/steamapps/common/Stellaris/events/biogenesis_origin_events.txt:1631>) |

There is no shared gestalt exclusion here. Granting Apex Predator must not set defeated-opponent flags or reproduce their rewards.

## Event traits

Vanilla can award these to a serving leader or council node. Show a row when its recipient conditions and DLC requirements hold.

| Trait and ID | Recipient and additional conditions | Vanilla grant |
|---|---|---|
| Foreign Consciousness · `leader_trait_foreign_consciousness` | Scientist in a non-gestalt empire with Astral Planes and `tech_rift_sphere`. Either the scientist passes `has_psionic_leader_trait` or the owner passes `is_egalitarian = no`. | [astral_rifts_2_events.txt:2098](<E:/SteamLibrary/steamapps/common/Stellaris/events/astral_rifts_2_events.txt:2098>), [astral_rifts_2_events.txt:2150](<E:/SteamLibrary/steamapps/common/Stellaris/events/astral_rifts_2_events.txt:2150>) |
| Corrosive Survivor Teachings · `leader_trait_admiral_warform_node` | Gestalt legion node, commander holding `councilor_gestalt_legion`. Requires Distant Stars. Exclude `civic_fanatic_purifiers` and `civic_hive_devouring_swarm`. | [distant_stars_events_1.txt:5057](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:5057>), [distant_stars_events_1.txt:5095](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:5095>), [distant_stars_events_1.txt:5170](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:5170>) |
| Caretaker Teachings · `leader_trait_govenor_caretaker_node` | Gestalt growth node, official holding `councilor_gestalt_growth`. Requires Distant Stars. Apply the same two civic exclusions. Exclude Wilderness empires and owners with the `ai_outlawed` policy flag. The ID uses vanilla’s spelling `govenor`. | [distant_stars_events_1.txt:9098](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:9098>) |
| Unholy Teachings · `leader_trait_unholy_node` | Gestalt legion node, commander holding `councilor_gestalt_legion`. Requires The Machine Age. Exclude `civic_fanatic_purifiers` and `civic_hive_devouring_swarm`. | [machine_age_crisis_events.txt:14422](<E:/SteamLibrary/steamapps/common/Stellaris/events/machine_age_crisis_events.txt:14422>) |

Foreign Consciousness preserves other traits and the current level. It requires no ongoing rift expedition. A node receives only the node version. The individual leaders with related traits appear in the next section.

## Unique leader traits

The branch name identifies the vanilla source. Of 39 IDs, **31 can be granted to regular leaders** and **8 are personal** (seven families). All 39 use the same flat list, filters and navigation.

Check player ownership, the DLC and the recipient in the table. A base class alone includes leaders without a veteran specialization. A named specialization is required. The original holder’s species, portrait, name and origin are outside the shared eligibility rules. Explain council, fleet, governor and target-specific conditions alongside their effects in the tooltip. Preserve the trait’s own on-gain behavior. The editor does not create the original arkship, assign story flags or initialize personal or empire counters.

For the eight personal IDs, use a vanilla flag or event target that identifies the actual leader instance in player service. A per-family `rb_le_` marker may authorize restoration after editor removal from that verified holder. Holding the ID alone does not establish identity. Hide the row without reliable evidence. The last column identifies the original character in the scripts and links to the vanilla grant.

| Trait and ID | Eligible recipient | Required DLC | Effect condition or reason for personal restriction | Original character and grant |
|---|---|---|---|---|
| Aturion Efficiency · `leader_trait_aturion_organizer` | Commander | Galactic Paragons | Council effects change the empire size penalty, ethics attraction and happiness. | `renowned_xenophobe2` · [paragon_events_4.txt:702](<E:/SteamLibrary/steamapps/common/Stellaris/events/paragon_events_4.txt:702>) |
| Tzynn Tithe · `leader_trait_tzrynn_tithe` | Commander | Galactic Paragons | Affects armies. Winning an invasion can forcibly resettle pops. | `renowned_militarist2` · [paragon_events_4.txt:516](<E:/SteamLibrary/steamapps/common/Stellaris/events/paragon_events_4.txt:516>) |
| Hell's Heart · `leader_trait_admiral_hells_heart` | Original character only (Commander) | Distant Stars | The arkship race identifies the participant by this trait. [nomads_effects.txt:2484](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/nomads_effects.txt:2484>) | `NAME_Reth_Unddol` · [distant_stars_events_1.txt:6833](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:6833>) |
| Corrosive Survivor · `leader_trait_admiral_warform` | Original character only (Commander) | Distant Stars | Losing the leader can remove teachings from the gestalt military node. [distant_stars_events_1.txt:5257](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:5257>) | `NAME_S8751` · [distant_stars_events_1.txt:4701](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:4701>) |
| Caretaker · `leader_trait_govenor_caretaker` | Original character only (Official) | Distant Stars | Losing the leader can remove teachings from a gestalt council node. [distant_stars_events_1.txt:5257](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:5257>) | `NAME_Caretaker` · [distant_stars_events_1.txt:8997](<E:/SteamLibrary/steamapps/common/Stellaris/events/distant_stars_events_1.txt:8997>) |
| Unholy · `leader_trait_unholy` | Commander | The Machine Age | Grants immortality. Its council effect increases damage against Cetana’s forces. | `NAME_Apostate` · [machine_age_crisis_events.txt:14304](<E:/SteamLibrary/steamapps/common/Stellaris/events/machine_age_crisis_events.txt:14304>) |
| Spacebender · `leader_trait_spacebender` | Commander | Astral Planes | Produces Astral Threads and improves jump drives on ships under the leader’s command. | `formless_leader` · [astral_planes_events.txt:2454](<E:/SteamLibrary/steamapps/common/Stellaris/events/astral_planes_events.txt:2454>) |
| Blorg Insight · `leader_trait_blorg_insight` | Official | Astral Planes | Grants immortality and council modifiers. Owning the trait also affects diplomatic opinion. [00_opinion_modifiers.txt:4976](<E:/SteamLibrary/steamapps/common/Stellaris/common/opinion_modifiers/00_opinion_modifiers.txt:4976>) | `NAME_Mercedes` · [astral_planes_events.txt:5356](<E:/SteamLibrary/steamapps/common/Stellaris/events/astral_planes_events.txt:5356>) |
| Pirate Queen · `leader_trait_pirate_queen` | Admiral | Grand Archive | Improves fleet damage and allows the capture of defeated ships. | `captain_ness_leader` · [grand_archive_effects.txt:2752](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/grand_archive_effects.txt:2752>) |
| Trophy Hunter · `leader_trait_trophy_hunter` | Admiral | Grand Archive | Fleet bonuses to accuracy, tracking and damage against space fauna. | `NAME_PrimalHunter` · [origin_events_grand_archive.txt:1004](<E:/SteamLibrary/steamapps/common/Stellaris/events/origin_events_grand_archive.txt:1004>) |
| Gifted Trapper · `leader_trait_gifted_trapper` | Scientist (Explorer) | Grand Archive | Improves fauna capture and reduces gravity snare cooldown. | `NAME_PrimalRancher` · [origin_events_grand_archive.txt:1137](<E:/SteamLibrary/steamapps/common/Stellaris/events/origin_events_grand_archive.txt:1137>) |
| Hardened Survivalist · `leader_trait_hardened_survivalist` | Scientist | Shadows of the Shroud | Improves surveying and anomaly work on uninhabitable bodies. | `survivalist_scru` · [extreme_frontiers_scripted_effects.txt:108](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/extreme_frontiers_scripted_effects.txt:108>) |
| Judicial Subjugation · `leader_trait_judicial_subjugation` | Official | Shadows of the Shroud | Affects stability and crime when governing. Also affects happiness for non-gestalts. | `leader_sidni` · [extreme_frontiers_scripted_effects.txt:185](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/extreme_frontiers_scripted_effects.txt:185>) |
| Judicial Execution Routines · `leader_trait_judicial_execution` | Commander | Shadows of the Shroud | Additional resources from purging depend on purge type and on governing the colony or sector capital. [on_action_events_1.txt:4868](<E:/SteamLibrary/steamapps/common/Stellaris/events/on_action_events_1.txt:4868>) | `leader_sidni` · [extreme_frontiers_scripted_effects.txt:223](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/extreme_frontiers_scripted_effects.txt:223>) |
| Disciple of the Cradle · `leader_trait_disciple_of_the_cradle` | Official | Shadows of the Shroud | Extends lifespan and provides governor and council effects. | `ganthuata` · [shroud_events.txt:18895](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:18895>) |
| Bloodbringer · `leader_trait_disciple_of_the_eater` | Commander | Shadows of the Shroud | Improves fleets and armies. Additional rewards depend on combat. | `koborokra` · [shroud_events.txt:18989](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:18989>) |
| Heart of Avarice · `leader_trait_disciple_of_the_instrument` | Official | Shadows of the Shroud | Improves production and unlocks a decision with an eligible governor. [14_shroud_decisions.txt:150](<E:/SteamLibrary/steamapps/common/Stellaris/common/decisions/14_shroud_decisions.txt:150>) | `morr` · [shroud_events.txt:19081](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19081>) |
| Strand Afflicted · `leader_trait_disciple_of_the_composer` | Original character only (Scientist) | Shadows of the Shroud | Pop growth under the governor feeds Kronen’s personal counter and dialogue. [shroud_events.txt:19732](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19732>) | `kronen` · [shroud_events.txt:19169](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19169>) |
| Strand Afflicted II · `leader_trait_disciple_of_the_composer_2` | Original character only (Scientist) | Shadows of the Shroud | Upgrade from rank I on the same character only. | `kronen` · [shroud_events.txt:19351](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19351>), [shroud_events.txt:19363](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19363>) |
| Shrouded Whispers · `leader_trait_disciple_of_the_whisperers` | Scientist | Shadows of the Shroud | Improves rare research while on the council. Research rewards depend on the technology type. | `zulyn` · [shroud_events.txt:19418](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19418>) |
| Apostle of the End · `leader_trait_disciple_of_the_end` | Original character only (Commander) | Shadows of the Shroud | Refusing the End of the Cycle covenant selects each holder, creates a hostile copy and kills the original leader. [shroud_events.txt:9022](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:9022>) · [shroud_events.txt:19909](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19909>) | `ouwron` · [shroud_events.txt:19519](<E:/SteamLibrary/steamapps/common/Stellaris/events/shroud_events.txt:19519>) |
| Oath of the Revenant · `leader_trait_nomadic_revenant` | Admiral | Nomads | The fleet bonus scales with the empire’s oath counter and can be zero. Increasing the counter is tied to the original character. [nomads_events_1.txt:8316](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:8316>) | `nomadic_revenant` · [nomads_events_1.txt:8257](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:8257>) |
| Weightless Guidance · `leader_trait_nomadic_sage` | Industrialist | Nomads | Council effects and leader-cap exemption. The original sage also qualifies with its starting Advisor specialization. [nomads_events_1.txt:8462](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:8462>) | `nomadic_sage` · [nomads_events_1.txt:8482](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:8482>) |
| Life in Motion · `leader_trait_nomadic_naturalist` | Statistician | Nomads | Survey and council bonuses apply to a regular leader. Deep scans require the naturalist’s personal flag. [03_arkships.txt:216](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_actions/03_arkships.txt:216>) | `nomadic_naturalist` · [nomads_events_1.txt:8591](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:8591>) |
| Steward of Learning · `leader_trait_nomadic_caregiver` | Original character only (Industrialist) | Nomads | Contract completion checks for any holder and can trigger the original caregiver’s events. [nomads_events_1.txt:11358](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:11358>) | `nomadic_caregiver` · [nomads_events_1.txt:8884](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:8884>) |
| Joyous Warrior · `leader_trait_nomadic_champion` | General | Nomads | Fleet and army bonuses transfer. The trophy script requires the champion’s personal flag. [nomads_events_1.txt:9236](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:9236>) | `nomadic_champion` · [nomads_events_1.txt:9135](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:9135>) |
| Amnesiac · `leader_trait_amnesiac` | Delegate | Nomads | Grants no numerical bonus to a regular delegate. Memory recovery belongs to the princess’s story. [nomads_events_1.txt:9876](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:9876>) | `nomadic_princess` · [nomads_events_1.txt:9390](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:9390>) |
| Inherited Grace · `leader_trait_nomadic_princess_1` | Delegate | Nomads | Increases pacifist ethics attraction and the trust cap while on the council. | `nomadic_princess` · [nomads_events_1.txt:9880](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:9880>) |
| Rightful Steward · `leader_trait_nomadic_princess_2` | Delegate | Nomads | Output and construction speed improve only when governing the arkship flagged `nomadic_princess_ship`. [18_nomads_leader_traits.txt:453](<E:/SteamLibrary/steamapps/common/Stellaris/common/traits/18_nomads_leader_traits.txt:453>) | `nomadic_princess` · [nomads_events_1.txt:9884](<E:/SteamLibrary/steamapps/common/Stellaris/events/nomads_events_1.txt:9884>) |
| Spiritual Prodigy · `leader_trait_spiritual_prodigy` | Official | Willpower | Extends lifespan and grants governor and council effects. | `miracle_child` · [forceofwill_events.txt:1407](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:1407>) |
| Abduction Protocol · `leader_trait_abduction_protocol` | Commander | Willpower | Fleet effects during orbital bombardment, including access to pop abduction. | `renowned_absolute_xenophobe` · [forceofwill_events.txt:11729](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11729>) |
| Harmonist · `leader_trait_harmonist` | Official | Willpower | Governor effects scale with up to five additional species on the planet or in the sector. | `renowned_absolute_xenophile` · [forceofwill_events.txt:11845](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11845>) |
| Unitary Admin · `leader_trait_unitary_admin` | Official | Willpower | Affects bureaucrats and crime in the governed area. | `renowned_absolute_authoritarian` · [forceofwill_events.txt:11929](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11929>) |
| Harkaloid Organ · `leader_trait_harkaloid_organ` | Commander | Willpower | Sets minimum lifespan. The holder can gain additional years in combat. | `renowned_absolute_militarist` · [forceofwill_events.txt:11349](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11349>) |
| Citizen Advocate · `leader_trait_citizen_advocate` | Official | Willpower | Increases ideological reach on the governed planet and in the sector. | `renowned_absolute_egalitarian` · [forceofwill_events.txt:12014](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:12014>) |
| The Last Word · `leader_trait_the_last_word` | Scientist | Willpower | Materialist pops produce research. A planetary decision is available when appointed governor. | `renowned_absolute_materialist` · [forceofwill_events.txt:11644](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11644>) |
| Tranquil Steward · `leader_trait_tranquil_steward` | Official | Willpower | Several governor bonuses require the empire to be at peace. | `renowned_absolute_pacifist` · [forceofwill_events.txt:11459](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11459>) |
| The Awakener · `leader_trait_awakener` | Scientist | Willpower | Additional jobs scale with skill. A planetary decision becomes available when appointed governor. | `renowned_absolute_spiritualist` · [forceofwill_events.txt:11559](<E:/SteamLibrary/steamapps/common/Stellaris/events/forceofwill_events.txt:11559>) |
| The Great Khan · `leader_trait_great_khan` | Original character only (Commander) | Apocalypse | The arkship race identifies the Great Khan by this trait ID. [nomads_effects.txt:2507](<E:/SteamLibrary/steamapps/common/Stellaris/common/scripted_effects/nomads_effects.txt:2507>) | `great_khan` · [marauder_events.txt:7330](<E:/SteamLibrary/steamapps/common/Stellaris/events/marauder_events.txt:7330>) |

- Kronen can upgrade Strand Afflicted from rank I to rank II. Replace I on upgrade and hide I while II is held.
- The princess’s two final traits have separate buttons and can coexist on any delegate. Hide both while Amnesiac is held, and hide Amnesiac while either final trait is held.
- Weightless Guidance requires the Industrialist specialization on a regular official, as specified in the trait definition. The Advisor exception requires the original sage’s identity.

The recruitment events keep only temporary references for `leader_trait_admiral_hells_heart` and `leader_trait_govenor_caretaker`, so both grant rows stay hidden. `leader_trait_admiral_warform` uses the saved `warform_leader` target. The other five personal IDs use persistent flags on Kronen, Ouwron, the nomadic caregiver or the Great Khan. Removal remains available when the selected leader holds the trait.

## Acceptance checks

In the Add and Remove views for Harkaloid Organ, evaluate the vanilla accumulated-years formula only if the selected leader has the `harkaloid_lifespan_bonus` counter. Show the vanilla explanation of how days accrue for a leader without a counter. For a holder with a counter, also show the actual extra years. Conditional tooltip lines read prepared amounts from the current leader’s owner through `This.Owner`. Calculate colony ideological reach from the owner’s current wars. Viewing the tooltip must leave the leader’s counter untouched.

**Static and simulated checks during implementation**

1. Compare IDs with the vanilla type filter. Expect 40 + 2 + 4 + 39 with no duplicates and 84 families. Verify all 12 specialization counts and the order of the 16 council entries.
2. Exercise all eight availability combinations across the three Add Traits branches, empty branches and switching leaders. Use 0, 1, 10 and 11 eligible entries to test page edges, wraparound and the return path after granting the last candidate.
3. Validate all 39 rows against the table. For the 31 transferable IDs test a regular eligible leader and a wrong class or specialization. For the eight personal IDs test the original and an unrelated leader of the same class and species. Disable the required DLC independently. Retain technology, tradition, ethic, Apex Predator alternate routes, the exception without Galactic Paragons and Master Diplomat opposite-trait coverage in the other branches.
4. Check restoration, both Kronen ranks, delegate states (Amnesiac, either or both final traits), both Sidni classes and the sage’s personal exception. Check localization, icons and effect conditions in tooltips.

**In-game acceptance after implementation**

Compare the Harkaloid Organ grant tooltip on a commander without a counter and the removal tooltip on a holder with accumulated days. Check ideological reach at peace, during one war and during two wars (0%, +50%, +100%). Check the log for unset-variable and localization scope errors.

Open an ordinary admiral, a scientist, a councilor and a gestalt node. Compare names, ranks, effects and navigation with the leader card. Grant an entry and verify both the card and the refreshed catalog. Repeat for a unique recipient and an ordinary leader of the same class. Check save/load and the game log after a full restart. The user performs in-game acceptance.

Test Trophy Hunter on a regular admiral. Compare Rightful Steward on a regular colony and on the marked arkship. After granting, check that the editor itself has set no story flags or changed story counters. Confirm that Apostle of the End is hidden for a regular commander with the required DLC.
