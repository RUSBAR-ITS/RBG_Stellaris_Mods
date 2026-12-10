"""Regression tests for the external profile compiler and its independent checks."""

from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "build-scripts"))
from pif_build import WORK, emit, package, write
from pif_check import verify
from pif_rules import load_rules, plan_object
from pif_source import Field, Formula, Reader, source_objects


class FullBuildTests(unittest.TestCase):
    def setUp(self):
        WORK.mkdir(parents=True, exist_ok=True)
        temp = TemporaryDirectory(dir=WORK)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.common = self.root / "vanilla/common"
        self.stage = self.root / "mod"
        self.profiles, self.scalar = load_rules()
        self.file = self.common / "zones/00_zones.txt"
        self.profile = self.profiles["zones"]
        write(self.common / "defines/00_defines.txt", "DEFAULT_MAX_PLANET_BUILDINGS_PER_ZONE = 3\n")
        self.source = ("zone_one = { max_buildings = 3 planet_modifier = { zone_building_slots_add = 3 } }\n"
                       "zone_two = { planet_modifier = { zone_building_slots_add = 3 } }\n")
        write(self.file, self.source)

    def plans(self, family="zones"):
        reader = Reader(self.common)
        profile = self.profiles[family]
        shared = reader.variables()
        return [plan_object(family, profile, self.scalar, path, key, body, self.common, shared, local)
                for path, key, body, local in source_objects(reader, profile)]

    def check(self, plans, family="zones"):
        shared = Reader(self.common).variables()
        return verify(plans, {family: self.profiles[family]}, self.stage, self.common, shared, self.scalar)["findings"]

    def test_default_and_independent_overrides(self):
        plans = self.plans()
        self.assertFalse(any(plan.issues for plan in plans))
        emit(plans, self.profiles, self.stage)
        self.assertEqual([], self.check(plans))
        self.assertEqual([2, 2], [len(next(iter(plan.uses.values()))) for plan in plans])
        first = next(self.stage.glob("common/zones/*zone_one.txt"))
        text = first.read_text()
        first.write_text(text.replace('inline_script = "pif/zones/zone_one/ai"', ''))
        self.assertTrue(any("hook owner" in row.get("reason", "") for row in self.check(plans)))

    def test_variable_cross_wiring_with_identical_defaults(self):
        plans = self.plans()
        emit(plans, self.profiles, self.stage)
        file = self.stage / "common/inline_scripts/pif/zones/zone_one/tpm.txt"
        file.write_text(file.read_text().replace("@pif_zone_one_", "@pif_zone_two_"))
        self.assertTrue(any("zone_one" in issue["path"] for issue in self.check(plans)))

    def test_stability_after_reordering_insertion_and_value_change(self):
        write(self.file, "zone_one = { base_buildtime = 10 ai_priority = 2 }")
        before = self.plans()[0]
        write(self.file, "zone_one = { ai_priority = 4 ai_weight_coefficient = 1 base_buildtime = 90 }")
        after = self.plans()[0]
        for name, locations in before.uses.items():
            self.assertEqual(locations[0]["path"], after.uses[name][0]["path"])
            self.assertNotEqual(before.variables[name], after.variables[name])

    def test_unknowns_and_disagreeing_link(self):
        write(self.file, "zone_one = { unknown = 4 max_buildings = 5 planet_modifier = { zone_building_slots_add = 3 } }")
        issues = self.plans()[0].issues
        self.assertEqual({"unknown field", "unclassified numeric value", "linked fields differ"},
                         {i["reason"] for i in issues})
        difference = next(i for i in issues if i["reason"] == "linked fields differ")
        self.assertEqual(["5", "3"], [site["value"] for site in difference["value"]])

    def test_mask_field_remains_in_oracle(self):
        path = self.common / "districts/test.txt"
        write(path, "district_mask = { zone_slots = { slot_empty } potential = { always = no } "
                    "show_on_uncolonized = { always = no } new_mask_field = vanilla }")
        plans = self.plans("districts")
        self.assertIn("unknown field", [i["reason"] for i in plans[0].issues])
        emit(plans, self.profiles, self.stage)
        file = next(self.stage.glob("common/districts/*.txt"))
        file.write_text(file.read_text().replace("new_mask_field = vanilla", ""))
        self.assertTrue(any("new_mask_field" in i["path"] for i in self.check(plans, "districts")))

    def test_indistinguishable_blocks_follow_source_order(self):
        prefix = "@pif_zones_zone_one_ai_resource_production_energy"
        for values in [("5", "3", "5"), ("3", "5", "5")]:
            with self.subTest(values=values):
                blocks = [f"ai_resource_production = {{ energy = {value} }}" for value in values]
                blocks.insert(1, "ai_resource_production = { trigger = { always = no } energy = 77 }")
                write(self.file, "zone_one = { " + " ".join(blocks) + " }")
                plan, = self.plans()
                self.assertFalse(plan.issues)
                for ordinal, (value, index) in enumerate(zip(values, [0, 2, 3]), start=1):
                    name = f"{prefix}_{ordinal}"
                    self.assertEqual(value, plan.variables[name])
                    self.assertEqual(name, plan.expected_symbols[index, 0])
                self.assertNotIn(prefix, plan.variables)
                emit([plan], self.profiles, self.stage)
                self.assertEqual([], self.check([plan]))

    def test_equal_numbered_settings_can_be_overridden_independently(self):
        write(self.file, "zone_one = { planet_modifier = { planet_housing_add = 300 } "
                         "planet_modifier = { planet_housing_add = 300 } }")
        plan, = self.plans()
        emit([plan], self.profiles, self.stage)
        self.assertEqual([], self.check([plan]))
        name = "@pif_zones_zone_one_planet_modifier_planet_housing_add"
        hook = self.stage / "common/inline_scripts/pif/zones/zone_one/tpm.txt"
        hook.write_text(hook.read_text().replace(name + "_2", name + "_1"))
        self.assertTrue(self.check([plan]))

    def test_numbering_never_shadows_an_existing_setting(self):
        write(self.file, "zone_one = { ai_resource_production = { energy = 5 energy_1 = 7 } "
                         "ai_resource_production = { energy = 3 } }")
        plan = self.plans()[0]
        issue, = plan.issues
        self.assertEqual("conflicting setting names", issue["reason"])
        self.assertEqual("7", plan.variables["@pif_zones_zone_one_ai_resource_production_energy_1"])

    def test_same_field_repeated_within_one_of_two_blocks(self):
        write(self.file, "zone_one = { triggered_district_planet_modifier = { mult = 3 mult = 0.2 } "
                         "triggered_district_planet_modifier = { mult = 7 } }")
        plan, = self.plans()
        self.assertFalse(plan.issues)
        self.assertEqual("0.2", plan.variables["@pif_zones_zone_one_triggered_district_planet_modifier_mult_1"])
        self.assertEqual("7", plan.variables["@pif_zones_zone_one_triggered_district_planet_modifier_mult_2"])
        emit([plan], self.profiles, self.stage)
        self.assertEqual([], self.check([plan]))

    def test_named_block_settings_survive_reordering_and_equal_defaults(self):
        path = self.common / "districts/test.txt"
        def district(order, base):
            blocks = [f"triggered_planet_modifier = {{ potential = {{ always = yes }} "
                      f"modifier = {{ job_resort_worker_add = @{role}_district_jobs }} }}" for role in order]
            write(path, f"@base_district_jobs = {base}\n@special_district_jobs = 300\n"
                        + "district_test = { " + " ".join(blocks) + " }")
            plan, = self.plans("districts")
            self.assertFalse(plan.issues)
            return plan
        first = district(["special", "base"], 300)
        second = district(["base", "special"], 101)
        self.assertEqual(set(first.variables), set(second.variables))
        for role, expected in [("base", "101"), ("special", "300")]:
            values = [value for name, value in second.variables.items() if name.endswith(f"_{role}_district_jobs")]
            self.assertEqual([expected], values)
        emit([second], self.profiles, self.stage)
        self.assertEqual([], self.check([second], "districts"))
        write(path, path.read_text().replace("= @base_district_jobs", "= 101"))
        self.assertIn("missing block name reference", [i["reason"] for i in self.plans("districts")[0].issues])

    def test_repeated_field_in_one_block(self):
        write(self.file, "zone_one = { ai_resource_production = { energy = 3 energy = 0.2 } }")
        issue, = self.plans()[0].issues
        self.assertEqual("repeated field in one block", issue["reason"])
        self.assertEqual(["3", "0.2"], [site["value"] for site in issue["value"]])

    def test_sum_exact_values_across_inline_and_keep_blocks_separate(self):
        write(self.common / "inline_scripts/test/add.txt", "job_x_add = $AMOUNT$\n")
        write(self.file, "@part = 0.2\nzone_one = { triggered_district_planet_modifier = { "
                         "potential = { always = yes } job_x_add = 0.1 planet_housing_add = 7 "
                         "inline_script = { script = test/add AMOUNT = @part } job_x_add = -0.05 } "
                         "triggered_district_planet_modifier = { potential = { always = no } job_x_add = 2 } }")
        plan, = self.plans()
        self.assertFalse(plan.issues)
        self.assertEqual({"sum": 1}, plan.repeat_counts)
        first, second = plan.buckets["tpm"]
        self.assertEqual(["potential", "job_x_add", "planet_housing_add"], [f.key for f in first.value])
        summed = first.value[1].value
        self.assertEqual("0.25", plan.variables[summed])
        self.assertEqual("2", plan.variables[second.value[1].value])
        self.assertNotEqual(summed, second.value[1].value)
        emit([plan], self.profiles, self.stage)
        self.assertEqual([], self.check([plan]))
        # A wrong default written consistently by the generator must still fail the vanilla check.
        plan.variables[summed] = "0.24"
        emit([plan], self.profiles, self.stage)
        self.assertTrue(any(i.get("expected") == "0.25" and i.get("actual") == "0.24" for i in self.check([plan])))

    def test_last_boolean_keeps_its_position_and_value(self):
        for first, last in [("yes", "no"), ("no", "yes")]:
            with self.subTest(last=last):
                write(self.common / "pop_jobs/test.txt", f"test_job = {{ auto_generate_description = {first} "
                      f"tags = {{ research }} auto_generate_description = {last} }}")
                plan, = self.plans("jobs")
                self.assertFalse(plan.issues)
                self.assertEqual({"last_boolean": 1}, plan.repeat_counts)
                tags, flag = plan.buckets["pop_config"]
                self.assertEqual(("tags", "auto_generate_description"), (tags.key, flag.key))
                self.assertEqual(last, plan.variables[flag.value])
                emit([plan], self.profiles, self.stage)
                self.assertEqual([], self.check([plan], "jobs"))

    def test_scoped_multiplier_and_number_keep_source_order(self):
        expression = "owner.value:hab_void_dweller_jobs"
        for values in [(expression, "0.2"), ("0.2", expression)]:
            with self.subTest(values=values):
                write(self.file, f"zone_one = {{ triggered_district_planet_modifier = {{ mult = {values[0]} "
                                 f"mult = {values[1]} }} }}")
                plan, = self.plans()
                self.assertFalse(plan.issues)
                self.assertEqual({"preserved_script_mult": 1}, plan.repeat_counts)
                block, = plan.buckets["tpm"]
                self.assertEqual(values, tuple(plan.variables.get(f.value, f.value) for f in block.value))
                emit([plan], self.profiles, self.stage)
                self.assertEqual([], self.check([plan]))

    def test_dynamic_add_is_reported_and_conditions_are_preserved(self):
        write(self.file, "zone_one = { triggered_planet_modifier = { "
                         "potential = { custom_add = 4 custom_add = 9 } modifier = { "
                         "job_x_add = 1 job_x_add = value:example } } }")
        plan, = self.plans()
        issue, = plan.issues
        self.assertEqual(("unsupported repeated field", "triggered_planet_modifier/modifier/job_x_add"),
                         (issue["reason"], issue["path"]))
        block, = plan.buckets["tpm"]
        self.assertEqual(["4", "9"], [f.value for f in block.value[0].value])
        self.assertEqual(2, len(block.value[1].value))

    def test_summed_value_keeps_explicit_binding(self):
        write(self.file, "zone_one = { max_buildings = 3 planet_modifier = { "
                         "zone_building_slots_add = 1 zone_building_slots_add = 2 } }")
        plan, = self.plans()
        self.assertFalse(plan.issues)
        sites, = plan.uses.values()
        self.assertEqual(["max_buildings", "planet_modifier/zone_building_slots_add"], [s["path"] for s in sites])
        emit([plan], self.profiles, self.stage)
        self.assertEqual([], self.check([plan]))

    def test_local_constants_and_scripted_calls(self):
        write(self.file, "@time = 50\nzone_one = { base_buildtime = @time "
                         "triggered_desc = { trigger = { example_trigger = yes count >= @time } text = label } "
                         "ai_resource_production = { mult = value:example } }")
        plans = self.plans()
        self.assertFalse(plans[0].issues)
        emit(plans, self.profiles, self.stage)
        self.assertEqual([], self.check(plans))
        root = next(self.stage.glob("common/zones/*.txt")).read_text()
        for expression in ("example_trigger = yes", "count >= @time"):
            self.assertIn(expression, root)
        hook = self.stage / "common/inline_scripts/pif/zones/zone_one/ai.txt"
        self.assertIn("value:example", hook.read_text())

    def test_clone_vats_weight_and_inaccessible_hook_operand(self):
        file = self.common / "buildings/01_pop_assembly_buildings.txt"
        original = "@[ pop_assembly_ai_weight * 1.5 ]"
        for weight in (80, 100):
            write(file, f"@pop_assembly_ai_weight = {weight}\nbuilding_clone_vats = {{ additional_ai_weight = {original} }}")
            plan, = self.plans("buildings")
            self.assertFalse(plan.issues)
            emit([plan], self.profiles, self.stage)
            hook = self.stage / "common/inline_scripts/pif/buildings/building_clone_vats/ai.txt"
            self.assertEqual(f"additional_ai_weight = @[ {weight} * 1.5 ]\n", hook.read_text())
            self.assertEqual([], self.check([plan], "buildings"))

        # Even if the build plan expects the same broken file, its caller's declaration is out of scope.
        plan.buckets["ai"] = [Field("additional_ai_weight", "=", Formula(original))]
        write(hook, f"additional_ai_weight = {original}\n")
        findings = self.check([plan], "buildings")
        self.assertTrue(any(row.get("reason") == "Unknown formula variable @pop_assembly_ai_weight"
                            and "ai.txt/additional_ai_weight" in row["path"] for row in findings))

    def test_formula_preserves_global_operands_and_detects_local_shadowing(self):
        write(self.common / "scripted_variables/shared.txt", "@weight = 7\n@weight_bonus = 3\n")
        file = self.common / "buildings/test.txt"
        write(file, "@weight = -2\n@alias = @weight_bonus\n"
                    r"building_one = { additional_ai_weight = @\[weight * 1e-2 + alias + @weight_bonus] }")
        plan, = self.plans("buildings")
        self.assertFalse(plan.issues)
        emit([plan], self.profiles, self.stage)
        hook = self.stage / "common/inline_scripts/pif/buildings/building_one/ai.txt"
        correct = r"@\[(-2) * 1e-2 + weight_bonus + @weight_bonus]"
        self.assertIn(correct, hook.read_text())
        self.assertEqual([], self.check([plan], "buildings"))

        # The old spelling is valid here but would read the global 7 instead of the local -2.
        wrong = correct.replace("(-2)", "weight")
        plan.buckets["ai"] = [Field("additional_ai_weight", "=", Formula(wrong))]
        write(hook, f"additional_ai_weight = {wrong}\n")
        self.assertTrue(any(row.get("expected") == correct and row.get("actual") == wrong
                            for row in self.check([plan], "buildings")))

    def test_unresolved_formula_is_reported_at_source_field(self):
        file = self.common / "buildings/test.txt"
        for declarations, name, reason in (("", "absent", "Unknown formula variable"),
                                           ("@x = @y\n@y = @x", "x", "Recursive formula operand"),
                                           ("@x = some_label", "x", "Non-numeric local formula operand")):
            with self.subTest(reason=reason):
                write(file, f"{declarations}\nbuilding_one = {{ additional_ai_weight = @[ {name} * 2 ] }}")
                plan, = self.plans("buildings")
                issue, = plan.issues
                self.assertIn(reason, issue["reason"])
                self.assertEqual(("buildings/test.txt", "building_one", "additional_ai_weight"),
                                 (issue["source"], issue["object"], issue["path"]))

    def test_local_alias_exports_global_formula_or_binds_local_formula(self):
        write(self.common / "scripted_variables/shared.txt", "@factor = 7\n@global_weight = @[ factor * 2 ]\n")
        file = self.common / "buildings/test.txt"
        for definition, expected in (("@global_weight", "@global_weight"),
                                     ("@[ factor * 2 ]", "@[ 3 * 2 ]")):
            with self.subTest(definition=definition):
                write(file, f"@factor = 3\n@alias = {definition}\nbuilding_one = {{ additional_ai_weight = @alias }}")
                plan, = self.plans("buildings")
                self.assertFalse(plan.issues)
                emit([plan], self.profiles, self.stage)
                hook = self.stage / "common/inline_scripts/pif/buildings/building_one/ai.txt"
                self.assertEqual(f"additional_ai_weight = {expected}\n", hook.read_text())
                self.assertEqual([], self.check([plan], "buildings"))

    def test_candidate_metadata(self):
        dist = self.root / "distribution"
        write(dist / "descriptor.mod", 'name="PIF"\nversion="1.2.3"\nsupported_version="v4.3.7"\n')
        (dist / "thumbnail.png").write_bytes(b"thumbnail")
        self.stage.mkdir()
        self.assertEqual("1.2.4", package(self.stage, dist, "v4.6.1", "1.2"))
        self.assertEqual("1.2.5", package(self.stage, dist, "v4.6.1", "1.2", "1.2.4"))
        self.assertEqual("1.2.4", package(self.stage, dist, "v4.6.1", "1.2", "1.2.1"))
        self.assertEqual("2.0.1", package(self.stage, dist, "v4.6.1", "2.0", "2.0.0"))
        self.assertEqual("2.0.0", package(self.stage, dist, "v4.6.1", "2.0", "1.2.4"))
        self.assertIn('version="2.0.0"', (self.stage / "descriptor.mod").read_text())
        self.assertIn('supported_version="v4.6.1"', (self.stage / "descriptor.mod").read_text())
        self.assertIn('version="1.2.3"', (dist / "descriptor.mod").read_text())


if __name__ == "__main__":
    unittest.main()
