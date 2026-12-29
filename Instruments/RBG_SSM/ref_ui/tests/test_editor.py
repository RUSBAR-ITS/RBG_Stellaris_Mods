"""Regression checks for the approved 4.6.2 snapshot and the REF dictionary API."""

import csv
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from catalog import HERE, ROOT, PROFILE, children, one
from dictionary import BASE, analyze, index_inputs, render_data
from editor_data import equipment_order, verify_data, verify_language
from editor_bindings import render_bindings


def fixture(table):
    with (HERE / "tests/fixtures/4.6.2" / (table + ".tsv")).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


class EditorData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.game = Path(PROFILE["game"])
        cls.work = ROOT / "TMP/RBG_SSM_4K_REF/tests" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
        cls.inputs = index_inputs(cls.game, cls.work / "inputs")
        cls.model = analyze(cls.game, cls.inputs)
        cls.model["game"] = str(cls.game)
        cls.files = render_data(cls.model)

    def test_equipment(self):
        verify_language(self.model, self.work)
        verify_data(self.model, self.files)
        ref = fixture("equipment")
        self.assertEqual(len(ref), 113)
        for row in ref:
            code = int(row["code"])
            it = self.model["records"][code]
            with self.subTest(code=code):
                self.assertEqual(it["key"], row["key"])
                self.assertEqual(sorted(it["families"]), sorted(row["families"].lower()))
                self.assertEqual(it["column"] + "/" + it["category"][9], row["columns"].lower())
                self.assertEqual(",".join(f"{k}={n}" for k,n,_ in it["costs"]), row["costs"])
                self.assertEqual(it["days"], int(row["days"]))
                self.assertEqual(",".join(str(self.model["technologies"][k]["t"]) for k in it["tech"]), row["tech"])
                self.assertEqual(",".join(map(str, it["prior"])), row["prior"])
                self.assertEqual({n for n, _ in it["capacity"]} or {0}, {int(row["capacity"])})
                self.assertEqual(it["finish"], bool(int(row["finish"])))

    def test_order(self):
        for col, name in zip("mb", ("modules", "buildings")):
            actual = equipment_order(self.files, name)
            expected = [(group["group"], code) for group in fixture("order") if group[col] != "-"
                        for code in group[col].split(",")]
            self.assertEqual([(item["group"], item["code"]) for item in actual], expected)

    def test_references(self):
        self.assertEqual(self.model["technologies"],
                         {x["key"]: dict(t=int(x["t"]), codes=list(map(int, x["codes"].split(","))))
                          for x in fixture("technologies")})

    def test_one_cost_change(self):
        bindings = render_bindings()
        data = deepcopy(self.inputs)
        ore = one(children(one(children(one(children(data[1][1], "resources")), "cost")), "alloys"))
        ore[3] = "51"
        changed = render_data(analyze(self.game, data))
        self.assertEqual(set(changed), set(self.files))
        self.assertEqual([k for k,v in changed.items() if v != self.files[k]], [BASE + "equipment/c1.txt"])
        self.assertIn(b"AMOUNT1 = 51\n", changed[BASE + "equipment/c1.txt"])
        self.assertEqual(render_bindings(), bindings)

    def test_unreviewed_data(self):
        for case in ("Duplicate key", "Unknown cost", "Missing texture", "Unknown technology", "Review rule C=4"):
            with self.subTest(case=case):
                data = deepcopy(self.inputs)
                node = data[1][4]
                if case == "Duplicate key":
                    node[1] = data[1][1][1]
                elif case == "Unknown cost":
                    one(children(one(children(one(children(node, "resources")), "cost")), "alloys"))[1] = "unknown"
                elif case == "Missing texture":
                    data[0][4]["variants"][0]["texture"] = "missing.dds"
                elif case == "Unknown technology":
                    del data[4]["technology"]["tech_interstellar_fleet_traditions"]
                else:
                    one(children(node, "potential"))[3][1].append(["=", "new_gate", "=", "yes", node[4], node[5]])
                with self.assertRaisesRegex(ValueError, case):
                    render_data(analyze(self.game, data))

    def test_readers_reject_lost_key(self):
        files = dict(self.files)
        path = BASE + "equipment/c4.txt"
        files[path] = files[path].replace(b"fleet_academy", b"missing")
        with self.assertRaises(ValueError):
            verify_data(self.model, files)


if __name__ == "__main__":
    unittest.main()
