"""Group veteran ranks for display and compile leader-scoped grant conditions."""
import re

from catalog import tokens
from vanilla import render


SUBCLASSES = [
    "subclass_" + leader + "_" + role
    for leader, roles in (
        ("scientist", "explorer scholar governor councilor"),
        ("official", "delegate governor diplomacy_councilor economy_councilor"),
        ("commander", "admiral general governor councilor"),
    )
    for role in roles.split()
]

# Each line is a theme in display order. A trailing * expands a vanilla ID prefix
# in source order. A lock names the vanilla first-rank exclusion test, if any.
THEMES = (
    ("scout observant commanding_presence artillerist shipbreaker corsair plunderer", ""),
    ("wrecker juryrigger", "opposites"),
    ("artillery_specialization carrier_specialization rocketry_specialization gunship_specialization", "has_any_admiral_speciality"),
    ("archaeo_specialization energy_weapon_specialist", ""),
    ("annihilator demolisher surgical_bombardment heavy_hitter hardy dreaded interrogator crusader iron_will", ""),
    ("gale_speed armada_logistician trait_ruler_military_pioneer crew_trainer trait_ruler_from_the_ranks trait_ruler_recruiter", ""),
    ("trait_ruler_fortifier border_guard home_guard guardian intimidator", ""),
    ("martinet warden reinforcer conscripter", ""),
    ("mining_focus generator_focus farming_focus forge_focus industrial_focus refinement_focus", "has_any_governor_focus"),
    ("space_miner manufacturer assembler naturalist settler pop_focused distribution_lines collaborator", ""),
    ("frontier_spirit cartographer trait_ruler_architectural_sense trait_ruler_investor cultural_focus reformer", ""),
    ("slippery prospector tuner explorer_cloaking_focus", ""),
    ("academic_dig_site_expert academic_minor_artifacts_expert academic_astral_rift_expert salvager", ""),
    ("physics_focus society_focus engineering_focus", "has_scientist_focus"),
    ("inquisitive maniacal science_communicator trait_ruler_expansionist", ""),
    ("expertise_field_manipulation expertise_particles expertise_computing", "is_specialist_researcher_physics"),
    ("expertise_biology expertise_new_worlds expertise_statecraft expertise_military_theory expertise_psionics expertise_archaeostudies", "is_specialist_researcher_society"),
    ("expertise_materials expertise_propulsion expertise_voidcraft expertise_industry", "is_specialist_researcher_engineering"),
    ("resolution_category_*", ""),
    ("federal_*", ""),
    ("consul_general overseer courtroom_training trait_ruler_deep_connections shadow_broker ambassador_*", ""),
    ("adventurous_spirit", ""),
    ("legendary_*", ""),
)


def alternatives(trigger, values, operator="OR"):
    checks = [f"{trigger} = {value}" for value in values]
    if len(checks) == 1 and operator == "OR":
        return checks[0]
    return operator + " = { " + " ".join(checks) + " }"


class Veterans:
    def __init__(self, definitions, game):
        self.game = game
        self.defs = {k: d for k, d in definitions.items() if tokens(d, "leader_trait_type", game) == ["veteran"]}
        assert set(SUBCLASSES) == {k for k, d in definitions.items() if tokens(d, "leader_trait_type", game) == ["subclass"]}
        child = {}
        for key, d in self.defs.items():
            previous = tokens(d, "replace_traits", game)
            if previous:
                parent, = previous
                assert parent in self.defs and parent not in child, key
                child[parent] = key
        self.families = {}
        self.root = {}
        for root in self.defs.keys() - set(child.values()):
            ranks = [root]
            while ranks[-1] in child:
                ranks.append(child[ranks[-1]])
            self.families[root] = ranks
            self.root.update(dict.fromkeys(ranks, root))
        self.groups = []
        self.lock = {}
        for names, lock in THEMES:
            members = []
            for name in names.split():
                prefix = name if name.startswith("trait_ruler_") else "leader_trait_" + name
                if prefix.endswith("*"):
                    members.extend(k for k in self.defs if k in self.families and k.startswith(prefix[:-1]))
                else:
                    members.append(prefix)
            keys = [k for root in members for k in self.families[root]]
            self.groups.append((keys, bool(lock)))
            if lock and lock != "opposites":
                for root in members:
                    self.lock[root] = (lock, [k for k in keys if self.root[k] != root])
        flat = [k for group, _ in self.groups for k in group]
        assert len(flat) == len(set(flat)) and set(flat) == self.defs.keys(), self.defs.keys() - set(flat)

    def eligibility(self, key):
        root = self.root[key]
        family = self.families[root]
        rank = family.index(key)
        first, current = self.defs[root], self.defs[key]
        checks = [alternatives("leader_class", tokens(current, "leader_class", self.game))]
        excluded = [*family[rank:]]
        if rank:
            checks.append("has_trait = " + family[rank - 1])
        for entry in dict.fromkeys([root, key]):
            d = self.defs[entry]
            excluded.extend(tokens(d, "opposites", self.game))
            if "leader_potential_add" in d:
                condition = render(*d["leader_potential_add"], self.game)[1:-1].strip()
                condition = re.sub(r"\bFROM\??(?= =)", "owner", condition, flags=re.I)
                condition = condition.replace(" exists = event_target:officer", "")
                for vanilla, owner in (("nomad", "is_nomadic"), ("wilderness", "is_wilderness_empire"),
                                       ("crisis_faction", "is_crisis_faction")):
                    condition = condition.replace(f"trait_is_{vanilla}_check = no", f"owner = {{ {owner} = no }}")
                if entry == root and root in self.lock:
                    lock, others = self.lock[root]
                    assert lock + " = no" in condition, root
                    condition = condition.replace(lock + " = no", alternatives("has_trait", others, "NOR"))
                if key == "leader_trait_maniacal_3" and entry == root:
                    # Its third rank also has a vanilla commander route.
                    condition = "OR = { has_leader_flag = renowned_materialist1 " + condition + " }"
                if entry == root and root == "leader_trait_plunderer":
                    condition = "OR = { AND = { species = { has_trait = trait_reavers } is_xenophile = no is_pacifist = no } " + condition + " }"
                if entry == root and root == "leader_trait_energy_weapon_specialist":
                    condition = ("OR = { AND = { " + condition + " species = { is_species_class = EXD } } "
                                 "AND = { has_paragon_dlc = yes exists = event_target:beholder_leader "
                                 "is_same_species = event_target:beholder_leader } }")
                checks.append(condition)
            if "prerequisites" in d:
                techs = render(*d["prerequisites"], self.game)
                checks.append("owner = " + re.sub(r"\b(tech_\w+)", r"has_technology = \1", techs))
        if "allowed_origins" in first:
            assert tokens(first, "allowed_origins", self.game) == ["origin_legendary_leader"]
            # The origin changes ID when the campaign starts and branches again later.
            origins = ["origin_legendary_leader", "origin_legendary_leader_dictatorial", "origin_legendary_leader_imperial"]
            checks.append("owner = { " + alternatives("has_origin", origins) + " " +
                          alternatives("has_ethic", tokens(first, "allowed_ethics", self.game)) + " }")
            checks.append("has_leader_flag = paragon_origin_legendary_leader")
        if root == "leader_trait_iron_will":
            checks.extend(["has_shroud_dlc = yes", "exists = event_target:mindwarden_enclave_species",
                           "is_same_species = event_target:mindwarden_enclave_species"])
        checks.append(alternatives("has_trait", dict.fromkeys(excluded), "NOR"))
        return list(dict.fromkeys(checks))
