"""Acceptance cases for PDE editorial review using real and synthetic parser JSON."""
import argparse
from copy import deepcopy
from pathlib import Path
import shutil
import sys

TOOL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOL))
from analysis import definitions
from generate import generate, rule
from prepare import ROOT, Parser, ScriptSettings, Source, parse_text, project, read_json, serialize_document, write_json
from review import build_review, read_state, snapshot_path, update
from review_facts import choices


def lookup(questions, target):
    matches = [q for q in questions if target in q["targets"]]
    assert len(matches) == 1, (target, len(matches))
    return matches[0]


def verify(run, work):
    source = run / "parser"
    # The historical upgrade must still open these questions after the author has answered them.
    state = work / "ledger/state.json"
    upgrade = work / "upgrade"
    upgrade.mkdir()
    generate(source, upgrade, state=state)
    report = read_json(upgrade / "decision_review.json")
    add = "d_volcanic_fumarole/add_tip"
    remove = "d_volcanic_fumarole/remove_tip"
    q = lookup(report["questions"], add)
    assert q["targets"] == [add, remove] and not q["definition_changed"]["d_volcanic_fumarole"]
    assert all(not c["before"] for c in q["changes"])
    assert {r["object"] for c in q["changes"] for r in c["after"]} == {
        "zone_exotic_gases_volcanic", "building_volcanic_gas_extractors"}
    choice = q["current_decisions"]["d_volcanic_fumarole"]
    assert "pc_volcanic" in choice["manual_placement"] and "mining" in choice["sections"][0]["catalog"]

    ref = report["snapshot"]
    baseline = snapshot_path(state, ref)
    baseline.parent.mkdir(parents=True)
    shutil.copyfile(upgrade / "snapshot.json.gz", baseline)
    write_json(state, dict(accepted=ref, decisions={}))
    parsed = work / "parser"
    shutil.copytree(source, parsed)
    settings = ScriptSettings(parsed / "config.json")
    manifest = read_json(parsed / "manifest.json")

    def script(path, content, deposit=False):
        nodes, _ = Parser(Source(content, path), settings.syntax, specials=False).sequence()
        write_json(parsed / "sources" / (path + ".json.gz"), [project(n) for n in nodes])
        if path not in manifest["sources"]:
            manifest["sources"].append(path)
        if deposit:
            doc = serialize_document(parse_text(content, settings.syntax, path))
            for directory in ("definitions", "resolved"):
                write_json(parsed / directory / (path + ".json.gz"), doc)

    test_id = "d_pde_two_sources"
    script("common/deposits/zz_pde_review.txt", f"""
        {test_id} = {{ category = deposit_cat_misc }}
        d_pde_unknown_a = {{ category = deposit_cat_misc pde_future = {{ amount > 3 }} }}
        d_pde_unknown_b = {{ category = deposit_cat_misc pde_future = {{ amount > 3 }} }}
    """, deposit=True)
    script("common/anomalies/zz_pde_review.txt", "pde_anomaly = { on_success = { 1 = pde_review.1 } }")
    script("events/zz_pde_review.txt", f"planet_event = {{ id = pde_review.1 immediate = {{ add_deposit = {test_id} }} }}")
    script("common/scripted_effects/zz_pde_review.txt", "pde_place = { add_deposit = $TARGET$ }")
    script("common/governments/civics/zz_pde_review.txt", f"origin_pde = {{ effect = {{ pde_place = {{ TARGET = {test_id} }} }} }}")
    script("common/buildings/zz_pde_review.txt", """
        building_pde_probe = {
            potential = { pde_outer_condition = yes OR = { has_deposit = d_pde_unknown_a has_deposit = d_pde_unknown_b } }
            pde_new_gate = { owner = { has_technology = tech_pde_gate } }
        }
    """)
    triggers = "common/scripted_triggers/zz_pde_review.txt"
    predicates = "pde_outer_condition = { pde_inner_condition = yes } pde_inner_condition = { has_technology = tech_first }"
    script(triggers, predicates)
    write_json(parsed / "manifest.json", manifest)
    building = "common/buildings/10_deposit_buildings.txt"
    path = parsed / "sources" / (building + ".json.gz")
    data = read_json(path)
    for name in ("building_volcanic_gas_extractors", "building_mote_harvesters"):
        body = next(n[2] for n in data if n[0] == name)
        next(n[2] for n in body if n[0] == "prerequisites")[0][2] = "tech_pde_changed"
    write_json(path, data)
    trial = work / "trial"
    trial.mkdir()
    generate(parsed, trial, state=state)
    questions = read_json(trial / "decision_review.json")["questions"]
    data = lookup(questions, test_id + "/inventory")
    candidates = {item["section"]: item for item in data["changes"][0]["candidates"]}
    anomaly = candidates["cdpd_section_event_deposits_anomalies"]
    assert anomaly["priority"] and anomaly["evidence"][0]["object"] == "pde_anomaly"
    assert candidates["cdpd_section_origins"]["evidence"][0]["object"] == "origin_pde"
    assert data["current_decisions"][test_id] is None
    unknown = lookup(questions, "d_pde_unknown_a/unknown/pde_future")
    assert len(unknown["targets"]) == 2 and "amount > 3" in str(unknown["changes"]) and unknown["changes"][0]["conclusion"]
    uncertain = lookup(questions, "d_pde_unknown_a/unknown_requirement/pde_new_gate")
    assert len(uncertain["targets"]) == 2 and "tech_pde_gate" in str(uncertain["changes"])
    for target in (add, "d_volcanic_stifling_atmosphere/add_tip"):
        changes = lookup(questions, target)["changes"]
        assert any("tech_pde_changed" in str(c["after"]) and "tech_mine_" in str(c["before"]) for c in changes)
    assert not any("d_volcanic_fumarole/acquisition" in q["targets"] for q in questions)
    original = read_json(baseline)
    current = read_json(trial / "snapshot.json.gz")
    policies = choices(rule)

    def opened(snap):
        ledger = read_state(state)
        old = read_json(snapshot_path(state, ledger["accepted"]))
        return [t for q in build_review(snap, old, policies, state, ledger)["questions"] for t in q["targets"]]

    first = opened(current)
    assert first == opened(current) and len(first) == len(set(first))
    update(trial, "resolve", [add], "Keep the placement tooltip.", state=state)
    assert set(opened(current)) == set(first) - {add}
    assert add in opened(original), "A reversion to the original technology must reopen the reviewed tooltip"
    update(trial, "accept", state=state)
    assert set(opened(current)) == set(first) - {add}, "Advancing the baseline lost open questions"
    restored = deepcopy(current)
    restored["review_facts"]["d_volcanic_fumarole"] = original["review_facts"]["d_volcanic_fumarole"]
    assert add in opened(restored)

    # Parse the very same vanilla building file with only a comment and extra lines.
    # Use an untouched clone for the normal generator entry point.
    formatting = work / "formatting-parser"
    shutil.copytree(source, formatting)
    game = Path(read_json(source / "config.json")["roots"][0])
    content = "# A moved comment\n\n" + (game / building).read_text("utf-8-sig")
    nodes, _ = Parser(Source(content, building), settings.syntax, specials=False).sequence()
    write_json(formatting / "sources" / (building + ".json.gz"), [project(n) for n in nodes])
    fmt_run = work / "formatting"
    fmt_run.mkdir()
    generate(formatting, fmt_run, baseline=baseline)
    assert read_json(fmt_run / "decision_review.json")["questions"] == []
    script(triggers, predicates.replace("tech_first", "tech_second"))
    nested = work / "nested"
    nested.mkdir()
    generate(parsed, nested, baseline=trial / "snapshot.json.gz")
    nested_questions = read_json(nested / "decision_review.json")["questions"]
    nested_changes = lookup(nested_questions, "d_pde_unknown_a/add_tip")["changes"]
    proof = next(c["predicates"]["pde_inner_condition"] for c in nested_changes if "predicates" in c)
    assert "tech_first" in proof["before"]["expression"] and "tech_second" in proof["after"]["expression"]
    # An unknown property on included IDs must not produce a misleading published tooltip.
    affected = {"d_volcanic_fumarole", "d_volcanic_stifling_atmosphere"}
    field = serialize_document(parse_text("pde_future_effect = { amount > 3 }", settings.syntax,
                                          "pde_synthetic.txt"))["items"][0]
    for directory in ("definitions", "resolved"):
        files = {file for file, key, _ in definitions(parsed, "deposits", directory) if key in affected}
        for file in files:
            path = parsed / directory / (file + ".json.gz")
            document = read_json(path)
            for obj in document["items"]:
                if obj["key"]["text"] in affected:
                    obj["value"]["items"].append(field)
            write_json(path, document)
    incomplete = work / "incomplete"
    incomplete.mkdir()
    try:
        generate(parsed, incomplete, baseline=baseline)
    except ValueError as exc:
        assert "Incomplete tooltip evidence" in str(exc)
    else:
        raise AssertionError("Published an unsupported tooltip")
    assert not (incomplete / "PDE").exists()
    issues = read_json(incomplete / "decision_review.json")["questions"]
    assert len(lookup(issues, "d_volcanic_fumarole/unknown/pde_future_effect")["targets"]) == 2
    print("Verified real upgrade, two source categories, parameter and trigger chains, unknown grouping, "
          "per-tooltip decisions, pending work after acceptance, reversion, and formatting-only replay.")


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
