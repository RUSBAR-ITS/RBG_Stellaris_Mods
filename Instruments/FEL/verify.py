"""Check the built FEL package and simulate only its eligibility and draw conditions."""

from itertools import product
from math import isclose
import re
import struct

from build import GAME, MOD, PERK, PERK_FILE, TECH_FILE, fields, one, parse
from stellaris_parser.localization.reader import read_entries
from stellaris_parser.localization.snapshot import Snapshot

EE = "ap_enigmatic_engineering"
COSMO = "ap_cosmogenesis"
GFX = "interface/fel_ascension_perks.gfx"
LEVELS = {
    "dome": 1, "security": 1, "silo": 1,
    "nourishment": 2, "singularity": 2, "mine": 2,
    "fortress": 3, "administration": 3, "market": 3,
    "fabricator": 4, "assembly": 4, "clinic": 4, "entertainment": 4,
    "affluence": 5, "forge": 5, "lab": 5,
}
FIRST = [f"tech_fe_{stem}_1" for stem in LEVELS]
SECOND = [key[:-1] + "2" for key in FIRST]


def script(root, name):
    return parse((root / name).read_text("utf-8-sig"), name)


def test(node, state):
    """Evaluate the subset of country triggers present in these two files."""
    _, key, op, value, *_ = node
    if key == "num_ascension_perks":
        assert op == ">"
        return state["count"] > int(value)
    assert op == "=", node
    if key in ("has_ascension_perk", "has_technology", "has_crisis_level"):
        return value in state[key]
    if key in ("NOR", "NOT", "OR"):
        results = [test(child, state) for child in value[1]]
        if key == "NOT":
            assert len(results) == 1
        return any(results) if key == "OR" else not any(results)
    if key == "calc_true_if":
        amount = one(node, "amount")
        assert amount[2] == ">="
        return sum(test(c, state) for c in fields(node, "has_technology")) >= int(amount[3])
    if key == "any_owned_planet":
        return state["special_planet"]
    if key == "has_policy_flag":
        return value == state.get(key)
    assert value in ("yes", "no") and key in state, key
    return state[key] == (value == "yes")


def eligibility():
    perk, = script(MOD, PERK_FILE)
    assert perk[1] == PERK
    assert [n[1] for n in perk[3][1]] == ["potential", "possible", "custom_tooltip", "ai_weight"]
    assert one(one(perk, "ai_weight"), "factor")[3] == "1"
    potential = one(perk, "potential")[3][1]
    tips = fields(one(perk, "possible"), "custom_tooltip")
    assert len(tips) == 3
    checks = [c for tip in tips for c in tip[3][1] if c[1] != "fail_text"]
    cap, = [c for c in checks if c[1] == "calc_true_if"]
    assert sorted(c[3] for c in fields(cap, "has_technology")) == sorted(FIRST)
    cases = 0
    for count, ee, taken, num in product((2, 3, 4), (False, True), (False, True), (0, 3, 4, 5, 16)):
        known = {"tech_fe_lab_1", "tech_fe_market_1", "tech_fe_forge_1", "tech_fe_silo_1"}
        techs = list(sorted(known)) + sorted(set(FIRST) - known)
        state = {"has_ascension_perk": ({EE} if ee else set()) | ({PERK} if taken else set()),
                 "count": count, "has_technology": set(techs[:num] + SECOND)}
        ok = all(test(c, state) for c in potential + checks)
        assert ok == (ee and not taken and count >= 3 and num >= 4), state
        cases += 1
    print(f"Eligibility: {cases} cases passed")
    return {PERK, PERK + "_desc", one(perk, "custom_tooltip")[3],
            *(one(tip, "fail_text")[3].strip('"') for tip in tips)}


def canonical(node):
    """Drop parser source coordinates while retaining order, operators and repeated keys."""
    if isinstance(node, str):
        return node
    if node[0] == "{}":
        return [canonical(c) for c in node[1]]
    return node[1], node[2], canonical(node[3])


def compare_sources(original, built):
    assert list(original) == [k for k in built if k != "@fel_building_draw"]
    assert set(k for k in built if k.startswith("tech_fe_")) == set(FIRST + SECOND)
    for name, old in original.items():
        new = built[name]
        if not name.startswith("tech_fe_"):
            assert canonical(old) == canonical(new), name
            continue

        def invariant(tech):
            for part in tech[3][1]:
                if part[1] != "weight_modifier":
                    yield canonical(part)
                else:
                    for mod in part[3][1]:
                        tree = canonical(mod)
                        if "has_crisis_level" not in str(tree) and "has_ascension_perk" not in str(tree):
                            yield tree
        assert list(invariant(old)) == list(invariant(new)), name
        if name in SECOND:
            assert one(new, "prerequisites")[3][1] == ['"' + name[:-1] + '1"']
    print("All 16 pairs, prerequisites, unrelated modifiers and dark matter technologies match vanilla")


def draw(tech, state, constants):
    if tech[1] in SECOND:
        required, = one(tech, "prerequisites")[3][1]
        if required.strip('"') not in state["has_technology"]:
            return 0
    weight = 1.0
    for mod in one(tech, "weight_modifier")[3][1]:
        if mod[1] == "inline_script":
            # Its complete call is compared with vanilla above. Simulate the federation bonus.
            assert one(mod, "script")[3] == "technologies/rare_technologies_weight_modifiers"
            if state["federation_bonus"]:
                weight *= 2
            continue
        assert mod[1] == "modifier"
        factor = one(mod, "factor")[3]
        if all(test(c, state) for c in mod[3][1] if c[1] != "factor"):
            weight *= float(constants[factor][3] if factor.startswith("@") else factor)
    return weight


def technologies():
    def objects(root):
        parsed = script(root, TECH_FILE)
        unique = {item[1]: item for item in parsed}
        assert len(unique) == len(parsed)
        return unique

    original, built = objects(GAME), objects(MOD)
    compare_sources(original, built)
    baseline = dict(is_gestalt=False, is_hive_empire=False, is_machine_empire=False,
                    country_uses_food=True, country_uses_consumer_goods=True,
                    special_planet=False, country_uses_bio_ships=False, federation_bonus=False)
    cases = 0
    for name in FIRST + SECOND:
        first = name[:-1] + "1"
        level = LEVELS[name[8:-2]]
        others = [k for k in FIRST if k != first]
        for ee, fel, cosmo in product((False, True), repeat=3):
            if fel and not ee:
                continue
            perks = {p for p, active in [(PERK, fel), (EE, ee), (COSMO, cosmo)] if active}
            for num, matched, extra, reached in product((3, 4, 5), (False, True), (False, True), (False, True)):
                state = dict(baseline, has_ascension_perk=perks,
                             has_technology=others[:num - matched] + ([first] if matched else []),
                             has_crisis_level={f"crisis_cosmogenesis_level_{n}"
                                               for n in range(1, level + 1)} if cosmo and reached else set(),
                             special_planet=extra, country_uses_bio_ships=extra, federation_bonus=extra)
                if not fel:
                    expected = draw(original[name], state, original)
                else:
                    if name in FIRST:
                        expected = 1.5 if cosmo and reached else 0.5
                    else:
                        expected = (1 if cosmo else 0.5) if matched else 0
                    if extra:
                        expected *= 2 if name in FIRST else 1
                        expected *= 2 if name.startswith("tech_fe_nourishment_") else 1
                        expected *= 2 if fields(one(original[name], "weight_modifier"), "inline_script") else 1
                actual = draw(built[name], state, built)
                assert isclose(actual, expected), (name, state, actual, expected)
                cases += 1
    restrictions = {
        "assembly_1": {"has_policy_flag": "robots_outlawed", "is_hive_empire": True},
        "assembly_2": {"has_policy_flag": "robots_outlawed"},
        "clinic_1": {"is_machine_empire": True},
        "market_1": {"is_gestalt": True}, "entertainment_1": {"is_gestalt": True},
        "affluence_2": {"country_uses_consumer_goods": False},
        "nourishment_2": {"country_uses_food": False},
    }
    for name, flags in restrictions.items():
        for flag, value in flags.items():
            blocked = dict(baseline, has_technology=FIRST, has_ascension_perk={PERK, EE}, has_crisis_level=set())
            tech = built["tech_fe_" + name]
            assert draw(tech, blocked, built) > 0
            blocked[flag] = value
            assert draw(tech, blocked, built) == 0
            cases += 1
    print(f"Draw weights: {cases} cases passed")


def package(required):
    from stellaris_parser.localization.reader import read_entries
    from stellaris_parser.localization.snapshot import Snapshot
    expected = {TECH_FILE, PERK_FILE, GFX, "descriptor.mod", "thumbnail.png"}
    descriptor = dict((item[1], item[3]) for item in script(MOD, "descriptor.mod"))
    assert descriptor["supported_version"] == '"v4.6.*"'
    assert re.fullmatch(r'"\d+\.\d+\.\d+"', descriptor["version"])
    assert "replace_path" not in descriptor and "path" not in descriptor
    assert descriptor["picture"] == '"thumbnail.png"'
    cover = (MOD / "thumbnail.png").read_bytes()
    assert cover[:16] == b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
    assert struct.unpack_from(">II", cover, 16) == (512, 512)
    assert cover.endswith(b"\x00\x00\x00\x00IEND\xae\x42\x60\x82")
    for language in ("english", "russian"):
        path = f"localisation/{language}/fel_l_{language}.yml"
        expected.add(path)
        assert (MOD / path).read_bytes().startswith(b"\xef\xbb\xbf")
        snapshot = Snapshot({"inputs": []})
        entries = list(read_entries(MOD / path, "l_" + language, "utf-8", snapshot))
        loc = {k: v for k, v, _ in entries}
        assert len(loc) == len(entries)
        assert set(loc) == {k for k in required if k.startswith("fel_")}
        refs = set(required) - set(loc)
        for text in loc.values():
            refs.update(re.findall(r"\$(\w+)\$", text))
            refs.update(re.findall(r"\['(\w+)'", text))
            assert text.count("§Y") == text.count("§!")
        for file in ("main_1", "traditions", "machine_age", "concepts"):
            source = GAME / f"localisation/{language}/{file}_l_{language}.yml"
            refs.difference_update(k for k, _, _ in read_entries(source, "l_" + language, "utf-8", snapshot))
        assert not refs, refs
    sprites, = script(MOD, GFX)
    sprite = one(sprites, "spriteType")
    assert one(sprite, "name")[3] == f'"GFX_{PERK}"'
    icon = one(sprite, "texturefile")[3].strip('"')
    assert icon == f"gfx/interface/icons/ascension_perks/{PERK}.dds"
    expected.add(icon)
    data = (MOD / icon).read_bytes()
    assert len(data) == 128 + 52 * 60 * 4 and data[:4] == b"DDS "
    assert struct.unpack_from("<III", data, 12) == (60, 52, 208)
    assert struct.unpack_from("<5I", data, 88) == (32, 0xff0000, 0xff00, 0xff, 0xff000000)
    alpha = data[131::4]
    assert all(alpha[52 * y + x] == 0 for x in (0, 51) for y in (0, 59))
    assert alpha[52 * 30 + 26] == 255
    assert {f.relative_to(MOD).as_posix() for f in MOD.rglob("*") if f.is_file()} == expected
    print("Descriptor, package contents, both localizations, sprite, DDS and PNG cover passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions")
    package(eligibility())
    technologies()
