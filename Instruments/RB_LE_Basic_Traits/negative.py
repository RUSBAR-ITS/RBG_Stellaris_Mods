"""Compile negative grants in the reviewed family order, using vanilla rank definitions."""
import re

from catalog import tokens
from vanilla import render, rule
from veterans import alternatives


SECTIONS = rule("negative")["labels"]
CURSE = rule("negative")["excluded"]
ETHIC_PAIRS = rule("negative")["ethic_pairs"]
SPECIAL = rule("negative")["special"]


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
        children = {}
        for key, definition in self.defs.items():
            for parent in tokens(definition, "replace_traits", game):
                if parent in children:
                    raise ValueError(f"Ambiguous negative trait rank after {parent}")
                children[parent] = key
        for folder, roots in rule("negative")["folders"].items():
            for root in roots:
                family, key = [], root
                while key:
                    if key in self.root or key not in self.defs:
                        raise ValueError(f"Invalid negative trait family {root}: {key}")
                    self.root[key] = root
                    family.append(key)
                    key = children.get(key)
                self.families[root] = family
                self.folders[folder].extend(family)
        if self.root.keys() != self.defs.keys():
            raise ValueError(f"Negative traits need placement: {sorted(self.defs.keys() - self.root.keys())}")

    def eligibility(self, key):
        root = self.root[key]
        family = self.families[root]
        rank = family.index(key)
        first, current = self.defs[root], self.defs[key]
        checks = [alternatives("leader_class", tokens(current, "leader_class", self.game))]
        if rank:
            checks.append("has_trait = " + family[rank-1])
        # Acquisition in the recruitment pool is a source, not a recipient restriction.
        if "leader_potential_add" in first and root not in rule("negative")["recruitment_only"]:
            condition = render(*first["leader_potential_add"], self.game)[1:-1].strip()
            for short, country in (("crisis_faction", "is_crisis_faction"), ("gestalt", "is_gestalt"),
                                   ("wilderness", "is_wilderness_empire")):
                condition = condition.replace(f"trait_is_{short}_check = no", f"owner = {{ {country} = no }}")
            condition = re.sub(r"NOT = \{ has_trait_tier1or2 = \{ TRAIT = (\w+) \} \}",
                               lambda m: alternatives("has_trait", self.families[m[1]], "NOR"), condition)
            checks.append(condition)
        short = root.removeprefix("leader_trait_")
        checks.extend(disillusioned_recipient() if short == rule("negative")["ethic_pair_recipient"] else SPECIAL.get(short, []))
        forbidden = [*family[rank:], *tokens(current, "opposites", self.game)]
        checks.append(alternatives("has_trait", dict.fromkeys(forbidden), "NOR"))
        return checks
