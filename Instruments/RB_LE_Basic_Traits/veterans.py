"""Group veteran ranks for display and compile leader-scoped grant conditions."""
import re

from catalog import tokens
from vanilla import render, rule

POLICY = rule("veterans")

SUBCLASSES = rule("veterans")["subclasses"]
THEMES = rule("veterans")["themes"]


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
                if entry == root:
                    for mapping, subject in (("root_condition_by_rank", key), ("root_condition_by_family", root)):
                        if subject in POLICY[mapping]:
                            condition = POLICY[mapping][subject].replace("$CONDITION$", condition)
                checks.append(condition)
            if "prerequisites" in d:
                techs = render(*d["prerequisites"], self.game)
                checks.append("owner = " + re.sub(r"\b(tech_\w+)", r"has_technology = \1", techs))
        if "allowed_origins" in first:
            origin, = tokens(first, "allowed_origins", self.game)
            route = POLICY["origin_routes"][origin]
            checks.append("owner = { " + alternatives("has_origin", route["origins"]) + " " +
                          alternatives("has_ethic", tokens(first, "allowed_ethics", self.game)) + " }")
            checks.append(route["recipient"])
        checks.extend(POLICY["family_conditions"].get(root, ()))
        checks.append(alternatives("has_trait", dict.fromkeys(excluded), "NOR"))
        return list(dict.fromkeys(checks))
