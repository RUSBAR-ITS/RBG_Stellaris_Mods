"""Compile the approved table into leader-scoped conditions and navigation folders."""
import re
from dataclasses import dataclass, field

from vanilla import REPO, render

DOCS = REPO / "docs/RB_LE"
REFERENCE = {f"leader_trait_legendary_terraformation_nucleus_{s}" for s in ("1_bud", "2_buds", "3_buds")}


@dataclass
class Folder:
    label: str
    parent: str
    number: int
    children: list = field(default_factory=list)
    entries: list = field(default_factory=list)


def table(language):
    path = DOCS / f"BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_{language}.md"
    section = ()
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line in ("## Reference only", "## Только в справочнике"):
            break
        if line.startswith("## "):
            section = (line[3:],)
        elif line.startswith("### "):
            section = (section[0], line[4:])
        elif line.startswith("| ") and "<br>" in line:
            label, classes, leader, owner, rank = (v.strip() for v in line.strip("|").split("|"))
            key = re.search(r"<br>`(\w+)`", label)[1]
            assert key not in rows
            rows[key] = (section, classes, leader, owner, rank)
    return rows


def tokens(definition, key, game):
    if key not in definition:
        return []
    return [v.strip('"') for v in render(*definition[key], game).strip("{} ").split()]


def species_of(target):
    scope = "event_target:" + target
    return f"AND = {{ exists = {scope} is_same_species = {scope} }}"


ETHICS = "Authoritarian Egalitarian Materialist Militarist Pacifist Spiritualist Xenophile Xenophobe".split()
PERSONAL = {
    **{ethic: "has_ethic = ethic_" + ethic.lower() for ethic in ETHICS},
    "personal Spiritualist ethic": "has_ethic = ethic_spiritualist",
    "personal gestalt ethic": "has_ethic = ethic_gestalt_consciousness",
    "any personal ethic except gestalt": "NOT = { has_ethic = ethic_gestalt_consciousness }",
    "gestalt": "has_ethic = ethic_gestalt_consciousness",
    "non-gestalt": "NOT = { has_ethic = ethic_gestalt_consciousness }",
    "non-gestalt or a council member": "OR = { NOT = { has_ethic = ethic_gestalt_consciousness } is_councilor = yes }",
    "robotic species": "species = { is_robotic = yes }",
    "non-robotic species": "species = { is_robotic = no }",
    "cybernetic species or the Cyborg leader trait": "OR = { species = { has_trait = trait_cybernetic } has_trait = leader_trait_cyborg }",
    "heir": "is_heir = yes", "ruler": "is_ruler = yes",
    "Zosira K’Tun’s species": species_of("renowned_egalitarian2"),
    "the Oracle’s species": species_of("oracle_leader"),
    "Keides’ species": species_of("legendary_lost_leader"),
    "the Beholder’s species": species_of("beholder_leader"),
    "Gray’s species": "OR = { " + species_of("gray_official") +
                      " AND = { NOT = { exists = event_target:gray_official } exists = event_target:gray_country "
                      "event_target:gray_country = { exists = ruler } is_same_species = event_target:gray_country.ruler } }",
}
EMPIRE = {
    "crisis faction": "is_crisis_faction", "Wilderness": "is_wilderness_empire", "gestalt": "is_gestalt",
    "machine intelligence": "is_machine_empire", "hive mind": "is_hive_empire", "nomadic empire": "is_nomadic",
}


def conditions(row, key):
    _, classes, personal, empire, _ = row
    allowed = ["commander", "official", "scientist"] if classes == "all three" else classes.split(", ")
    assert set(allowed) <= {"commander", "official", "scientist"}
    checks = ["leader_class = " + c for c in allowed]
    leader = [checks[0] if len(checks) == 1 else "OR = { " + " ".join(checks) + " }"]
    leader.extend(PERSONAL[c] for c in personal.split(" + ") if c != "—")
    owner = []
    for c in empire.split(" + "):
        if c == "—":
            continue
        name = c.removeprefix("no · ")
        if name in EMPIRE:
            owner.append(f"{EMPIRE[name]} = {'yes' if name == c else 'no'}")
        elif c.startswith("researched "):
            owner.append("has_technology = " + re.fullmatch(r"researched `(tech_\w+)`", c)[1])
        elif c == "host has Astral Planes":
            owner.append("has_astral_planes_dlc = yes")
        elif c == "hive mind excluded":
            owner.append("is_hive_empire = no")
        elif c == "non-gestalt":
            owner.append("is_gestalt = no")
        elif c == "with `origin_synthetic_fertility`, requires `tech_synthetic_workers`":
            owner.append("OR = { NOT = { has_origin = origin_synthetic_fertility } has_technology = tech_synthetic_workers }")
        elif key == "leader_trait_environmental_engineer":
            owner.append("has_blocker_removal_tech = yes")
        elif key == "leader_trait_elite_alumnus":
            owner.append("num_buildings = { type = building_elite_academy value > 0 disabled = no in_construction = no }")
        elif key in ("leader_trait_has_backup_clone", "leader_trait_synthetic"):
            leader.append("rb_le_backup_clone_route = yes" if key.endswith("backup_clone") else "rb_le_synthetic_route = yes")
        else:
            raise ValueError((key, c))
    if owner:
        leader.append("owner = { " + " ".join(dict.fromkeys(owner)) + " }")
    return list(dict.fromkeys(leader))


class Catalog:
    def __init__(self, definitions, game):
        self.rows = table("EN")
        self.russian = table("RU")
        assert self.rows.keys() == self.russian.keys() == definitions.keys() - REFERENCE
        assert len(self.rows) == 251
        self.parents = {}
        self.opposites = {}
        doc = (DOCS / "BASIC_TRAIT_MENU_REQUIREMENTS_4_6_0_EN.md").read_text(encoding="utf8")
        documented = {k: re.findall(r"`(\w+)`", v) for k, v in
                      re.findall(r"^\| `(\w+)` \| ([^|]+) \|$", doc.split("\n## Direct opposites\n")[1], re.M)}
        self.paths = {}
        self.folders = {"basic": Folder("Basic Traits", "", 100)}
        self.translations = {"basic": "Базовые черты"}
        for key, (path, _, _, _, rank) in self.rows.items():
            definition = definitions[key]
            parents = tokens(definition, "replace_traits", game)
            assert parents == re.findall(r"`(\w+)`", rank), (key, rank, parents)
            if parents:
                self.parents[key], = parents
            self.opposites[key] = tokens(definition, "opposites", game)
            assert set(self.opposites[key]) == set(documented.get(key, [])), key
            parent = "basic"
            ru_path = self.russian[key][0]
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
        assert len(self.parents) == 36 and len(self.folders["basic"].children) == 9
        assert all(self.paths[k] == self.paths[p] for k, p in self.parents.items())
        assert all(bool(f.entries) != bool(f.children) for f in self.folders.values())

    def eligibility(self, key):
        predicates = conditions(self.rows[key], key)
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
