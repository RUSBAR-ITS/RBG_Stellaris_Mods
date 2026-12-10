"""Compile the approved destiny catalog against the installed vanilla definitions."""
import re

from catalog import tokens
from vanilla import render, rule
from veterans import alternatives

POLICY = rule("destiny")
PERSONAL = POLICY["personal"]


class Destiny:
    def __init__(self, definitions, game):
        self.game = game
        self.defs = {k: d for k, d in definitions.items() if tokens(d, "leader_trait_type", game) == ["destiny"]}
        self.folders = rule("destiny")["folders"]
        self.branch = {key: folder for folder, entries in self.folders.items() for key in entries}
        self.dlc = rule("destiny")["dlc"]
        if self.branch.keys() != self.defs.keys():
            raise ValueError(f"Destiny traits need review: {sorted(self.branch.keys() ^ self.defs.keys())}")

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
            for original, replacement in POLICY["context_substitutions"].get(key, {}).items():
                if original not in potential:
                    raise ValueError(f"{key}: expected recipient condition {original}")
                potential = potential.replace(original, replacement)
            checks.append(potential)
        checks.extend(POLICY["folder_conditions"].get(folder, ()))
        checks.extend(POLICY["recipient_conditions"].get(key, ()))
        if folder == "destiny_unique":
            checks.append(self.dlc[key] + " = yes")
            identity = PERSONAL.get(key.removeprefix("leader_trait_"))
            if identity:
                checks.append(identity)
            for parent in tokens(d, "replace_traits", self.game):
                checks.append("has_trait = " + parent)
        forbidden.extend(POLICY["additional_opposites"].get(key, ()))
        checks.append(alternatives("has_trait", forbidden, "NOR"))
        return list(dict.fromkeys(checks))
