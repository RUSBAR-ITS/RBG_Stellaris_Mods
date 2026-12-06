"""Display order within each basic grant menu. Each line lists first-rank families."""

# A leading ! keeps visible alternatives on the same page. Short IDs omit leader_trait_.
THEMES = {
    "level_up_traits": """
        adaptable resilient roamer whispering_mind bureaucrat environmental_engineer

        void_tracker archaeologist void_hunter fleet_logistician engineer
        enlister iron_fist architectural_interest righteous trade_focus

        !carefree meticulous
        !custom_AI_assistant sapient_AI_assistant
        !aggressive cautious
        !trickster unyielding
        !butcher restrained

        trait_ruler_eye_for_talent politician trait_ruler_charismatic
        principled trait_ruler_champion_of_the_people trait_ruler_feedback_loop spycraft
        ideologue_authoritarian ideologue_egalitarian ideologue_materialist ideologue_spiritualist
        ideologue_militarist ideologue_pacifist ideologue_xenophile ideologue_xenophobe
        spark_of_genius planar_theorist
        trait_ruler_frontier_spirit trait_ruler_fertility_preacher trait_ruler_industrialist trait_ruler_space_miner
        trait_ruler_warlike skirmisher fleet_organizer trait_ruler_logistic_understanding
        shipwright
        !trait_ruler_corvette_focus trait_ruler_destroyer_focus trait_ruler_cruiser_focus trait_ruler_battleship_focus
        defence_engineer trait_ruler_home_in_the_sky

        !capitalist private_mines homesteader entrepreneur scrapper venerated
    """,
    "recruitment_pool_traits": """
        eager gifted emotional_support_pet agrarian_upbringing
        !army_veteran retired_fleet_officer
    """,
    "genetics_and_cloning": """
        erudite trait_leader_genetic_purist
        has_backup_clone trait_leader_second_chanced
    """,
    "cybernetics": """
        !limited_cyborg cyborg
        firewalled
    """,
    "under_one_rule": """
        legendary_leader legendary_offspring legendary_delusional
        !legendary_bad_meritocracy legendary_dreamlike legendary_harsh_ruler legendary_hoplofobia legendary_too_open legendary_unfriendly legendary_warmonger
        the_apparatus_luminary the_cybernetic_luminary the_synth_luminary the_genetic_luminary the_psionic_luminary
    """,
    "golden_generation": """
        golden_generation golden_cooperator golden_exclusivist elite_alumnus
        organ_transplant spark_of_genius_other_classes
        shipwright_scientist defence_engineer_scientist fleet_organizer_official trait_ruler_warlike_all_classes spycraft_commander
    """,
    "cultural_envoys": """
        cultural_envoy_negotiator cultural_envoy_persuasive_luminary cultural_envoy_indoctrinator cultural_envoy_zealot
    """,
    "paladins": """
        paladin paladin_knight paladin_spearhead paladin_ambusher paladin_ace
        paladin_defender paladin_strategist paladin_logistician
    """,
    "the_shroud": """
        shroud_age shroud_warped shroudshaper
        chosen composer_chosen cradle_chosen eater_chosen instrument_chosen whisperers_chosen
        admiral_mind_wipe_01 admiral_mind_wipe_02 gestalt_trait_commander_mind_wipe_01 gestalt_trait_commander_mind_wipe_02
        general_mind_wipe_01 general_mind_wipe_02 gestalt_trait_general_mind_wipe_01 gestalt_trait_general_mind_wipe_02
        scientist_mind_wipe_01 scientist_mind_wipe_02 gestalt_trait_scientist_mind_wipe_02
        ruler_mind_wipe_01 ruler_mind_wipe_02
    """,
    "other_story_chains": """
        caravan_counter preftl_haggler
        intellectual zealot plague_hardened foredoomed_to_a_rendezvous
    """,
    "enclaves_and_caravaneers": """
        curator shroudwalker master_salvager waste_management_specialist mercenary_warrior
        muutagan_liaison riggan_liaison xuracorp_liaison nuumismatic_priest
    """,
    "crises_and_special_factions": """
        ruler_great_khan sentinel cybrex
        dimensional_stutter ethereal void_swimmer hive_affinity
    """,
    "special_traits": """
        inspired_surveyor inspired_archaeologist inspired_researcher
        enclave_trader gestalt_trait_ruler_mind_wipe_01 gestalt_trait_ruler_mind_wipe_02
    """,
}


def display_groups(name, entries, parents):
    families = {}
    for key in entries:
        root = key
        rank = 1
        while root in parents:
            root = parents[root]
            rank += 1
        families.setdefault(root, []).append((rank, key))
    if name in THEMES:
        lines = [line.strip() for line in THEMES[name].splitlines() if line.strip()]
        groups = []
        for line in lines:
            roots = [word if word in families else "leader_trait_" + word for word in line.lstrip("!").split()]
            groups.append((roots, line.startswith("!")))
    else:
        groups = [(list(families), False)]
    ordered = [([key for root in roots for _, key in sorted(families[root])], tight) for roots, tight in groups]
    all_keys = [key for keys, _ in ordered for key in keys]
    assert len(all_keys) == len(entries) and set(all_keys) == set(entries), name
    return ordered
