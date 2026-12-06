"""Compile the approved destiny catalog against the installed vanilla definitions."""
import re

from catalog import DOCS, tokens
from vanilla import render
from veterans import alternatives


BRANCHES = {
    "Level-up traits": "destiny_level",
    "Origin and civic traits": "destiny_origin",
    "Event traits": "destiny_event",
    "Unique leader traits": "destiny_unique",
}
DLC = {
    "Galactic Paragons": "has_paragon_dlc", "Distant Stars": "has_distar",
    "The Machine Age": "has_machine_age_dlc", "Astral Planes": "has_astral_planes_dlc",
    "Grand Archive": "has_grand_archive_dlc", "Shadows of the Shroud": "has_shroud_dlc",
    "Nomads": "has_nomads_dlc", "Willpower": "has_force_of_will_dlc", "Apocalypse": "has_apocalypse_dlc",
}
PERSONAL = {
    "admiral_hells_heart": "always = no",
    "admiral_warform": "exists = event_target:warform_leader is_same_value = event_target:warform_leader",
    "govenor_caretaker": "always = no",
    "disciple_of_the_composer": "has_leader_flag = kronen",
    "disciple_of_the_composer_2": "has_leader_flag = kronen",
    "disciple_of_the_end": "has_leader_flag = ouwron",
    "nomadic_caregiver": "has_leader_flag = nomadic_caregiver",
    "great_khan": "has_leader_flag = great_khan",
}


def event_recipient(key):
    if key == "leader_trait_foreign_consciousness":
        return ["has_astral_planes_dlc = yes", "owner = { is_gestalt = no has_technology = tech_rift_sphere }",
                "OR = { has_psionic_leader_trait = yes owner = { is_egalitarian = no } }"]
    growth = key == "leader_trait_govenor_caretaker_node"
    role = "growth" if growth else "legion"
    excluded = "has_civic = civic_fanatic_purifiers has_civic = civic_hive_devouring_swarm"
    if growth:
        excluded += " is_wilderness_empire = yes has_policy_flag = ai_outlawed"
    dlc = "has_machine_age_dlc" if key == "leader_trait_unholy_node" else "has_distar"
    return [f"{dlc} = yes", f"is_councilor_type = councilor_gestalt_{role}",
            f"owner = {{ is_gestalt = yes NOR = {{ {excluded} }} }}"]


class Destiny:
    def __init__(self, definitions, game):
        self.game = game
        self.defs = {k: d for k, d in definitions.items() if tokens(d, "leader_trait_type", game) == ["destiny"]}
        self.folders = {folder: [] for folder in BRANCHES.values()}
        self.branch = {}
        self.dlc = {}
        folder = None
        for line in (DOCS / "DESTINY_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md").read_text(encoding="utf-8-sig").splitlines():
            if line.startswith("## "):
                folder = BRANCHES.get(line[3:])
            if not folder or not line.startswith("|"):
                continue
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            column = cells[1 if folder == "destiny_level" else 0]
            match = re.search(r"`((?:leader_trait_|trait_ruler_)\w+)`", column)
            if match:
                key = match[1]
                assert key in self.defs and key not in self.branch, key
                self.folders[folder].append(key)
                self.branch[key] = folder
                if folder == "destiny_unique":
                    self.dlc[key] = DLC[cells[2]]
        assert self.branch.keys() == self.defs.keys(), self.defs.keys() - self.branch.keys()
        assert [len(rows) for rows in self.folders.values()] == [40, 2, 4, 39]

    def eligibility(self, key):
        d = self.defs[key]
        checks = [alternatives("leader_class", tokens(d, "leader_class", self.game))]
        forbidden = [key, *tokens(d, "opposites", self.game)]
        folder = self.branch[key]
        if "leader_potential_add" in d:
            potential = render(*d["leader_potential_add"], self.game)[1:-1].strip()
            potential = re.sub(r"\bfrom(?= =)", "owner", potential, flags=re.I)
            for vanilla, owner in (("nomad", "is_nomadic"), ("wilderness", "is_wilderness_empire")):
                potential = potential.replace(f"trait_is_{vanilla}_check = no", f"owner = {{ {owner} = no }}")
            if key == "leader_trait_nomadic_sage":
                potential = potential.replace("has_trait = subclass_official_governor",
                    "OR = { has_trait = subclass_official_governor AND = { has_leader_flag = nomadic_sage "
                    "has_trait = subclass_official_economy_councilor } }")
            checks.append(potential)
        if folder == "destiny_level":
            checks.append("owner = { is_gestalt = no is_crisis_faction = no }")
            if key in ("leader_trait_shroud_preacher", "leader_trait_truth_seeker"):
                checks.append("owner = { NOR = { has_cybernetic_ascension = yes has_genetic_ascension = yes "
                              "has_synthetic_ascension = yes is_natural_design_empire = yes is_individual_machine = yes } }")
        elif folder == "destiny_origin":
            if key == "leader_trait_tactical_algorithms":
                checks.extend(["is_gestalt_node = no", "has_machine_age_dlc = yes",
                               "owner = { is_machine_empire = yes has_civic = civic_machine_tactical_algorithms }"])
            else:
                checks.extend(["is_ruler = yes", "has_biogenesis_dlc = yes",
                               "owner = { is_dictatorial_authority = yes has_origin = origin_evolutionary_predators "
                               "OR = { is_mutation_authority = yes has_tradition = tr_mutation_finish } }"])
        elif folder == "destiny_event":
            checks.extend(event_recipient(key))
        else:
            checks.append(self.dlc[key] + " = yes")
            identity = PERSONAL.get(key.removeprefix("leader_trait_"))
            if identity:
                checks.append(identity)
            if key == "leader_trait_disciple_of_the_composer":
                forbidden.append("leader_trait_disciple_of_the_composer_2")
            for parent in tokens(d, "replace_traits", self.game):
                checks.append("has_trait = " + parent)
            finals = ("leader_trait_nomadic_princess_1", "leader_trait_nomadic_princess_2")
            if key == "leader_trait_amnesiac":
                forbidden.extend(finals)
            elif key in finals:
                forbidden.append("leader_trait_amnesiac")
        checks.append(alternatives("has_trait", forbidden, "NOR"))
        return list(dict.fromkeys(checks))
