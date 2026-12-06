"""Compile negative grants in the reviewed family order, using vanilla rank definitions."""
import re

from catalog import DOCS, tokens
from vanilla import render
from veterans import alternatives


SECTIONS = {
    "Personal Flaws": ("negative_personal", "Личные недостатки"),
    "Command and Expeditions": ("negative_command", "Командование и экспедиции"),
    "Colony Administration": ("negative_colony", "Управление колониями"),
    "Councilor Traits": ("negative_council", "Черты советника"),
    "Event and Special Traits": ("negative_special", "Событийные и особые черты"),
}
CURSE = "leader_trait_obelisk_curse"
ETHIC_PAIRS = (("militarist", "pacifist"), ("spiritualist", "materialist"),
               ("xenophobe", "xenophile"), ("authoritarian", "egalitarian"))
SPECIAL = {
    "partially_digested": ["has_astral_planes_dlc = yes"],
    "black_light_blinded": ["has_astral_planes_dlc = yes"],
    "cutholoid_victim": ["has_grand_archive_dlc = yes"],
    "hibernating": ["has_infernals = yes", "species = { is_robotic = no }", "owner = { is_homicidal = no }"],
    "blinded": ["has_shroud_dlc = yes", "owner = { has_origin = origin_endbringers }", "is_same_species = owner.species"],
    "hacked": ["has_machine_age_dlc = yes", "has_trait = leader_trait_cyborg"],
    "backup_clone": ["species = { is_robotic = no }",
                     "OR = { has_trait = leader_trait_has_backup_clone rb_le_backup_clone_route = yes }"],
    "dissident": ["has_force_of_will_dlc = yes", "owner = { is_gestalt = no exists = ideology }"],
}


def disillusioned_recipient():
    branches = []
    for pair in ETHIC_PAIRS:
        for ethic, opposed in (pair, pair[::-1]):
            branches.append(f"AND = {{ has_leader_flag = renowned_absolute_{ethic} "
                            f"owner = {{ NOT = {{ has_ethic = ethic_absolute_{ethic} }} is_{opposed} = no }} }}")
    return ["has_force_of_will_dlc = yes", "has_leader_flag = willpower_paragon_leader",
            "OR = { " + " ".join(branches) + " }"]


class Negative:
    def __init__(self, definitions, game):
        self.game = game
        self.defs = {k: d for k, d in definitions.items() if tokens(d, "leader_trait_type", game) == ["negative"]}
        del self.defs[CURSE]
        self.folders = {folder: [] for folder, _ in SECTIONS.values()}
        self.families, self.root = {}, {}
        folder = None
        spec = DOCS / "NEGATIVE_TRAIT_MENU_REQUIREMENTS_4_6_1_EN.md"
        for line in spec.read_text(encoding="utf-8-sig").splitlines():
            if line.startswith("## "):
                folder = SECTIONS.get(line[3:], (None, None))[0]
            if not folder or not line.startswith("|"):
                continue
            cells = [s.strip() for s in line.strip("|").split("|")]
            match = re.fullmatch(r"`(leader_trait_\w+)`", cells[1])
            if not match:
                continue
            root = match[1]
            length = {"1": 1, "I–II": 2, "I–III": 3}[cells[2]]
            family = [root] + [f"{root}_{i}" for i in range(2, length + 1)]
            for i, key in enumerate(family):
                assert key not in self.root and tokens(self.defs[key], "replace_traits", game) == family[max(0, i-1):i], key
                self.root[key] = root
            self.families[root] = family
            self.folders[folder].extend(family)
        assert self.root.keys() == self.defs.keys() and len(self.families) == 49
        assert [len(keys) for keys in self.folders.values()] == [16, 22, 16, 22, 14]

    def eligibility(self, key):
        root = self.root[key]
        family = self.families[root]
        rank = family.index(key)
        first, current = self.defs[root], self.defs[key]
        checks = [alternatives("leader_class", tokens(current, "leader_class", self.game))]
        if rank:
            checks.append("has_trait = " + family[rank-1])
        # Acquisition in the recruitment pool is a source, not a recipient restriction.
        if "leader_potential_add" in first and root != "leader_trait_fallible":
            condition = render(*first["leader_potential_add"], self.game)[1:-1].strip()
            for short, country in (("crisis_faction", "is_crisis_faction"), ("gestalt", "is_gestalt"),
                                   ("wilderness", "is_wilderness_empire")):
                condition = condition.replace(f"trait_is_{short}_check = no", f"owner = {{ {country} = no }}")
            condition = re.sub(r"NOT = \{ has_trait_tier1or2 = \{ TRAIT = (\w+) \} \}",
                               lambda m: alternatives("has_trait", self.families[m[1]], "NOR"), condition)
            checks.append(condition)
        short = root.removeprefix("leader_trait_")
        checks.extend(disillusioned_recipient() if short == "disillusioned" else SPECIAL.get(short, []))
        forbidden = [*family[rank:], *tokens(current, "opposites", self.game)]
        checks.append(alternatives("has_trait", dict.fromkeys(forbidden), "NOR"))
        return checks
