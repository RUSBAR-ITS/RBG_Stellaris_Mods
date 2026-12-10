"""Compile the approved table into leader-scoped conditions and navigation folders."""
import re
from dataclasses import dataclass, field

from vanilla import REPO, render, rule

DOCS = REPO / "docs/RB_LE"
REFERENCE = set(rule("basic")["reference_only"])


@dataclass
class Folder:
    label: str
    parent: str
    number: int
    children: list = field(default_factory=list)
    entries: list = field(default_factory=list)


def tokens(definition, key, game):
    if key not in definition:
        return []
    return [v.strip('"') for v in render(*definition[key], game).strip("{} ").split()]


class Catalog:
    def __init__(self, definitions, game):
        self.rows = dict(rule("basic")["placements"])
        self.parents = {}
        self.opposites = {}
        # A newly added rank inherits the reviewed position and recipient policy of its family.
        pending = set(definitions) - self.rows.keys() - REFERENCE
        while pending:
            inherited = {k: self.rows[p[0]] for k in sorted(pending)
                         if len(p := tokens(definitions[k], "replace_traits", game)) == 1 and p[0] in self.rows}
            if not inherited:
                raise ValueError(f"Basic traits need placement decisions: {sorted(pending)}")
            self.rows.update(inherited)
            pending.difference_update(inherited)
        self.paths = {}
        self.folders = {"basic": Folder("Basic Traits", "", 100)}
        self.translations = {"basic": "Базовые черты"}
        for key, row in self.rows.items():
            path = row["folder"]
            definition = definitions[key]
            parents = tokens(definition, "replace_traits", game)
            if parents:
                self.parents[key], = parents
            self.opposites[key] = tokens(definition, "opposites", game)
            parent = "basic"
            ru_path = row["russian"]
            assert len(ru_path) == len(path)
            for label, translated in zip(path, ru_path):
                name = re.sub(r"[^a-z0-9]+", "_", label.lower()).strip("_")
                if name not in self.folders:
                    self.folders[name] = Folder(label, parent, 100 + len(self.folders))
                    self.folders[parent].children.append(name)
                    self.translations[name] = translated
                assert self.folders[name].parent == parent and self.translations[name] == translated
                parent = name
            self.folders[parent].entries.append(key)
            self.paths[key] = parent
        assert all(self.paths[k] == self.paths[p] for k, p in self.parents.items())
        assert all(bool(f.entries) != bool(f.children) for f in self.folders.values())

    def eligibility(self, key):
        predicates = list(self.rows[key]["eligibility"])
        parent = self.parents.get(key)
        if parent:
            predicates.append("has_trait = " + parent)
        excluded = [key, *self.opposites[key]]
        for higher in self.parents:
            previous = self.parents[higher]
            while previous:
                if previous == key:
                    excluded.append(higher)
                    break
                previous = self.parents.get(previous)
        predicates.append("NOR = { " + " ".join("has_trait = " + t for t in dict.fromkeys(excluded)) + " }")
        return predicates
