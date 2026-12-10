"""Verify the accepted 4.6.2 sample and exercise replay, discovery and condition changes."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import shutil
import sys

TOOL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOL))
from generate import generate
from pagination import verify_pagination
from prepare import ROOT, ScriptSettings, parse_text, read_json, serialize_document, write_json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def tree(folder):
    return {p.relative_to(folder).as_posix(): sha256(p.read_bytes()).hexdigest()
            for p in folder.rglob("*") if p.is_file()}


def entries(path):
    lines = path.read_bytes()
    require(lines.startswith(b"\xef\xbb\xbf"), str(path) + ": missing UTF-8 BOM")
    return dict(re.findall(r'^ ([\w.-]+): "(.*)"$', lines.decode("utf-8-sig"), re.M))


def verify(run, work):
    parsed = run / "parser"
    installed = ROOT / "PDE"
    candidate = run / "PDE"
    report = read_json(run / "report.json")
    require("v4.6.2" in report["game"], "These checks require the 4.6.2 sample")
    require(report["counts"] == {"definitions": 593, "add": 529, "remove": 592, "screens": 270}, "Catalog counts")
    require(not report["added"] and not report["removed"], "Unexpected ID difference")
    require(not any(report["missing_localization_references"].values()), "Missing localization reference")
    checks = {(case["id"], case["object"]): case["evidence"] for case in report["external_checks"]}
    require(all(checks.values()) and len(checks["d_deep_sleep_cryo_pods", "civic_deep_sleep"]) == 4, "Missing external requirements")
    require(not any(k in report["changed_definitions"] for k in ("d_volcanic_fumarole", "d_volcanic_stifling_atmosphere")),
            "Volcanic test requires unchanged definitions")
    require({"d_volcanic_fumarole", "d_volcanic_stifling_atmosphere"} <=
            {row["id"] for row in report["changed_references"]["added"]}, "Missing new external reference")

    original, result = tree(installed), tree(candidate)
    require(original.keys() == result.keys(), "File inventory differs from the published PDE release")
    changed = {name for name in original if original[name] != result[name]}
    require(changed <= {"descriptor.mod"}, f"Unexplained release difference: {changed - {'descriptor.mod'}}")
    released = (installed / "descriptor.mod").read_bytes()
    version = re.search(rb'(?m)^version="(\d+\.\d+\.)(\d+)"\r?$', released)
    require(version is not None, "Expected an X.Y.Z release version")
    patch = str(int(version[2]) + 1).encode()
    next_descriptor = released[:version.start(2)] + patch + released[version.end(2):]
    require((candidate / "descriptor.mod").read_bytes() in (released, next_descriptor), "Candidate descriptor")
    verify_pagination(candidate, parsed)
    preview = "common/inline_scripts/cdpd/catalog/blockers/unusual/nomads/cdpd_deep_sleep.txt"
    addition = " custom_tooltip = cdpd_deep_sleep_cryo_pods_additional"
    new = (candidate / preview).read_text()
    require(new.count(addition) == 1, "Deep Sleep preview")
    effects = (candidate / "common/scripted_effects/cdpd_deposit_effects.txt").read_text()
    require("random_deposit = {" in effects and "limit = { is_deposit_type = $DEPOSIT$ }" in effects
            and "remove_deposit = yes" in effects, "Single-instance removal")
    for slug, body in re.findall(r"^cdpd_add_(\w+) = \{\n(.*?)^\}", effects, re.S | re.M):
        placements = re.findall(r"^\t(?:add_deposit = (d_\w+)|add_blocker = \{ type = (d_\w+) blocked_deposit = none \})$", body, re.M)
        require(len(placements) == 1 and "d_" + slug in placements[0], "Placement: " + slug)
    loc_delta = {}
    for lang in ("english", "russian"):
        loc = f"localisation/{lang}/cdpd_deposits_l_{lang}.yml"
        old, new = entries(installed / loc), entries(candidate / loc)
        delta = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
        removal_notes = {
            "nature_preserve_blocker": ("holding_park_ranger_lodge",),
            "old_towns": ("d_old_towns_no_icons", "synth.305.name"),
            "spawning_complex_blocker": ("holding_splinter_hive", "d_splinter_hive_link"),
            "splinter_hive_link": ("holding_splinter_hive",),
            "wilderness_glade_blocker": ("holding_wilderness_glade",),
        }
        for slug, references in removal_notes.items():
            prefix = f"cdpd_remove_{slug}"
            warning = prefix + "_warning"
            tip = prefix + "_tip"
            require(new[tip].startswith("$" + warning + "$") and "$cdpd_remove_quest_warning$" not in new[tip],
                    f"Expected a specific removal note: {slug}")
            require(all("$" + key + "$" in new[warning] for key in references), f"Incomplete {lang} note: {slug}")
        atmosphere = "cdpd_remove_volcanic_stifling_atmosphere"
        atmosphere_note = atmosphere + "_warning"
        require(new[atmosphere + "_tip"].endswith("$" + atmosphere_note + "$")
                and "$volatile_motes$" in new[atmosphere_note], f"Missing {lang} alternative deposit note")
        require(all(atmosphere_note not in value for key, value in new.items() if key != atmosphere + "_tip"),
                f"Unexpected {lang} reference to the alternative deposit note")
        require(not delta, f"Unexplained {lang} localization change: {delta}")
        for slug, key in (("volcanic_fumarole", "building_volcanic_gas_extractors"),
                          ("volcanic_fumarole", "zone_exotic_gases_volcanic"),
                          ("volcanic_fumarole", "tech_mine_exotic_gases"),
                          ("volcanic_stifling_atmosphere", "building_mote_harvesters"),
                          ("deep_sleep_cryo_pods_renewed", "decision_install_cryo_pods"),
                          ("deep_sleep_cryo_pods_renewed", "decision_deep_sleep"),
                          ("machine_prototype_pc_machine", "job_mining_drone_plural")):
            for field in ("properties", "additional"):
                require("$" + key + "$" in new["cdpd_" + slug + "_" + field], f"Missing {lang} tooltip: {slug}")
        loc_delta[lang] = delta

    replay = work / "replay"
    replay.mkdir()
    generate(parsed, replay)
    replay_files = tree(replay / "PDE")
    require(replay_files == (result | {"descriptor.mod": sha256(next_descriptor).hexdigest()}),
            "Replay must match the tested files with the next patch version")

    modified = work / "synthetic_parser"
    shutil.copytree(parsed, modified)
    relative = "common/deposits/zz_pde_discovery_test.txt"
    script = work / "synthetic_game" / relative
    script.parent.mkdir(parents=True)
    script.write_text("d_pde_discovery_test = { category = deposit_cat_misc }\n", encoding="utf8")
    settings = ScriptSettings(parsed / "config.json")
    doc = parse_text(script.read_text("utf8"), settings.syntax, relative)
    for group in ("definitions", "resolved"):
        write_json(modified / group / (relative + ".json.gz"), serialize_document(doc))
    building = modified / "sources/common/buildings/10_deposit_buildings.txt.json.gz"
    objects = read_json(building)
    obj = next(n[2] for n in objects if n[0] == "building_volcanic_gas_extractors")
    prereq = next(n[2] for n in obj if n[0] == "prerequisites")
    prereq[0][2] = "tech_pde_synthetic_changed_requirement"
    write_json(building, objects)
    test = work / "synthetic_result"
    test.mkdir()
    generate(modified, test, run / "snapshot.json.gz")
    changed_report = read_json(test / "report.json")
    require(changed_report["added"] == ["d_pde_discovery_test"], "Synthetic deposit discovery")
    require(any(d.get("id") == "d_pde_discovery_test" and d.get("file") == relative for d in changed_report["decisions"]),
            "Missing classification decision and source")
    require("d_volcanic_fumarole" in changed_report["changed_reference_conditions"], "Changed construction condition")
    require(not next(e["evidence"] for e in changed_report["external_checks"]
                     if e["object"] == "building_volcanic_gas_extractors"), "Stale extractor note")
    write_json(work / "verification.json", dict(game=report["game"], files=len(result), changed_files=sorted(changed),
               localization_changes=loc_delta, replay_identical=(replay_files == result),
               synthetic_discovery=True, condition_change=True))
    print(f"Verified {len(result)} candidate files, both languages, replay and synthetic changes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    args = parser.parse_args()
    work = args.work.resolve()
    if (ROOT / "TMP/PDE").resolve() not in work.parents or work.exists():
        parser.error("--work must be a new directory below TMP/PDE")
    work.mkdir(parents=True)
    verify(args.run.resolve(), work)

