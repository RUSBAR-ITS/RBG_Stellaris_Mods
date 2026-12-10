"""Exercise catalogue discovery and review decisions with small versioned parser inputs."""
import importlib.util
from pathlib import Path
import sys
import unittest
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
from inputs import GameData, ROOT, load, save
from review import compare, inventory, portrait_pool_extension, selector_extension
from prepare import CONFIG, load_syntax, parse_text, project

spec = importlib.util.spec_from_file_location("le_portrait_compiler", HERE.parent / "RB_LE_Portraits/build.py")
portraits = importlib.util.module_from_spec(spec)
spec.loader.exec_module(portraits)


class ReviewTests(unittest.TestCase):
    def test_portrait_discovery(self):
        syntax = load_syntax(*(CONFIG / (n + ".json") for n in ("lexical", "constructs", "logical_operators")))
        (ROOT / "TMP/RB_LE").mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=ROOT / "TMP/RB_LE") as temp:
            root = Path(temp)
            assets = root / "assets"
            (assets / "gfx").mkdir(parents=True)
            for n in ("coat", "hat"):
                (assets / "gfx" / (n + ".dds")).write_bytes(n.encode())
            fixture = load(HERE / "tests/fixtures/portrait_discovery_v1.json")

            def game():
                for p, text in fixture.items():
                    doc = parse_text(text, syntax, p)
                    save(root / "definitions" / (p + ".json.gz"), [project(n, p) for n in doc.items])
                save(root / "manifest.json", {"version": "test-v1", "documents": list(fixture), "errors": {}})
                save(root / "grant_sites.json.gz", {"sites": {}, "libraries": {}, "errors": {}})
                return GameData(root, assets)

            first, warnings = inventory(game())
            self.assertFalse(warnings)
            selector = "gfx/portraits/asset_selectors/test.txt"
            fixture[selector] = fixture[selector].replace('default = "gfx/coat.dds"',
                'default = "gfx/coat.dds" leader = { "gfx/hat.dds" = { always = yes } }')
            data = game()
            second, warnings = inventory(data)
            self.assertFalse(warnings)
            result = portraits.compile_catalogue(data)
            looks = result["gfx/portraits/portraits/rb_le_appearances.txt"]
            lookup = result["common/scripted_effects/rb_le_portrait_lookup.txt"]
            for face in ("new_humanoid", "new_nonhumanoid"):
                key = f"rb_le_vis_{face}_t1_s1_h1_o2"
                self.assertIn(key, looks)
                self.assertIn(key, lookup)
            self.assertIn("gfx/hat.dds", second["facts"]["layers"]["outfit"]["value"])
            (assets / "gfx/hat.dds").unlink()
            _, warnings = inventory(data)
            self.assertIn("Missing portrait asset", [w["rule"] for w in warnings])
            self.assertNotEqual(first["facts"]["layers"], second["facts"]["layers"])

    def test_review_and_reopen(self):
        def row(value):
            return {"value": value, "source": "fixture:1"}
        base = {"version": "v1", "facts": {"traits": {"parent": row(["basic", ["scientist"], [], []])},
                                           "portrait": {"retired": row("old")}, "grant conditions": {"job": row("old scope")}}}
        current = {"version": "v2", "facts": {"traits": {**base["facts"]["traits"],
            "next_rank": row(["basic", ["scientist"], ["parent"], []]), "ambiguous": row(["basic", ["scientist"], [], []])},
            "portrait": {}, "grant conditions": {"job": row("new scope")}}}
        result = compare(base, current, [], {})
        self.assertIn("next_rank", [d["id"] for d in result["changes"]])
        questions = {q["id"]: q for group in result["review"] for q in group["items"]}
        self.assertEqual(set(questions), {"ambiguous", "retired", "job"})
        accepted = {q["evidence"]: "Reviewed test case" for q in questions.values()}
        self.assertFalse(compare(base, current, [], accepted)["review"])
        current["facts"]["grant conditions"]["job"] = row("different new scope")
        self.assertEqual(compare(base, current, [], accepted)["review"][0]["items"][0]["id"], "job")
        original = [["leader", "=", [['"gfx/a.dds"', "=", [["gender", "=", "male"]]]]]]
        added = [["leader", "=", original[0][2] + [['"gfx/b.dds"', "=", []]]]]
        self.assertTrue(selector_extension(original, added))
        self.assertFalse(selector_extension(original, [["leader", "=", [['"gfx/a.dds"', "=", []]]]]))
        other_gate = ['"gfx/b.dds"', "=", [["unknown_guard", "=", "yes"]]]
        self.assertFalse(selector_extension(original, [["leader", "=", original[0][2] + [other_gate]]]))
        pool = [["portraits", "=", ["a", "b"]], ["trigger", "=", [["gender", "=", "male"]]]]
        self.assertTrue(portrait_pool_extension(pool, [["portraits", "=", ["a", "new", "b"]], pool[1]]))
        self.assertFalse(portrait_pool_extension(pool, [["portraits", "=", ["b", "a"]], pool[1]]))
        self.assertFalse(portrait_pool_extension(pool, [pool[0], ["trigger", "=", [["unknown_guard", "=", "yes"]]]]))


if __name__ == "__main__":
    unittest.main()
