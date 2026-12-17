"""Build a complete, reviewable Leader Editor candidate in an isolated workspace."""
import argparse
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import re
import shutil
import subprocess
import sys
from inputs import GameData, HERE, ROOT, load, rule, save
from prepare import prepare
from review import compare, inventory, portrait_counts
from package_checks import verify as verify_package

COMPONENTS = {"traits": "RB_LE_Basic_Traits", "occupations": "RB_LE_Background_Jobs", "portraits": "RB_LE_Portraits"}


def path_hashes(directory):
    return {p.relative_to(directory).as_posix(): sha256(p.read_bytes()).hexdigest()
            for p in sorted(directory.rglob("*")) if p.is_file()}


def package_delta(owners, prior, hashes):
    notes = load(HERE / "rules/release_comparison.json")
    delta = []
    for path, owner in owners.items():
        before, after = prior.get(path), hashes.get(path)
        if before == after:
            continue
        # A reviewed explanation applies only to the exact old and new file contents.
        known = notes["files"].get(path, {})
        if (before, after) == (known.get("before"), known.get("after")):
            reason = notes["reasons"][known["reason"]]
        else:
            action = "removed" if after is None else "added" if before is None else "changed"
            reason = f"{owner}: {action} relative to the reference release; inspect the component and semantic report."
        delta.append({"path": path, "component": owner, "before": before, "after": after, "reason": reason})
    return delta


def copy_authored(target):
    release = ROOT / "RB_LE/mod"
    policy = rule("package")
    for name in policy["authored"]:
        dest = target / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(release / name, dest)
    descriptor = policy["descriptor"]
    raw = (release / descriptor).read_bytes()
    raw, count = re.subn(rb'(?m)^version="[^"]+"', ('version="' + policy["candidate_version"] + '"').encode(), raw)
    if count != 1:
        raise ValueError("Expected a single release version in the descriptor")
    (target / descriptor).write_bytes(raw)


def component(which, action, game, inputs, target, trait_icon_size=24):
    command = [sys.executable, "-B", str(HERE.parent / COMPONENTS[which] / (action + ".py")),
               "--game", str(game), "--mod", str(target)]
    command.extend(["--inputs", str(inputs)])
    if which == "traits":
        command.extend(["--trait-icon-size", str(trait_icon_size)])
    result = subprocess.run(command, text=True, capture_output=True, errors="replace")
    return {"ok": result.returncode == 0, "message": (result.stdout + result.stderr).strip()}


def run(game, work, replay=None, baseline=None, verify=True, trait_icon_size=24):
    work.mkdir(parents=True, exist_ok=False)
    inputs = replay or work / "inputs"
    if replay is None:
        prepare(game, inputs)
    data = GameData(inputs, game)
    snapshot, issues = inventory(data)
    save(work / "snapshot.json.gz", snapshot)
    old = load(baseline or HERE / rule("baseline")["snapshot"])
    review = compare(old, snapshot, issues, rule("review")["decisions"])
    target = work / "candidate"
    copy_authored(target)
    checks = {}
    for which in COMPONENTS:
        checks[which] = component(which, "build", game, inputs, target, trait_icon_size)
        if not checks[which]["ok"]:
            review["review"].append({"reason": "Generation failed", "component": which,
                                     "source": COMPONENTS[which], "items": [checks[which]["message"]]})
    if verify:
        for which in COMPONENTS:
            if checks[which]["ok"]:
                checks[which + " checks"] = component(which, "verify", game, inputs, target, trait_icon_size)
        if all(checks[which]["ok"] for which in COMPONENTS):
            try:
                checks["package"] = {"ok": True, "message": verify_package(data, target)}
            except (ValueError, OSError, KeyError) as exc:
                checks["package"] = {"ok": False, "message": str(exc)}
    hashes = path_hashes(target)
    prior = load(HERE / "tests/fixtures/release_1_0_0.json")
    owners = {}
    for name in sorted(prior.keys() | hashes.keys()):
        if name in rule("package")["authored"]:
            owner = "authored"
        elif name == "descriptor.mod":
            owner = "descriptor"
        elif "/rb_le_occupation" in name or "/occupation_" in name:
            owner = "occupations"
        elif "/portraits/" in name or "/rb_le_portrait_" in name:
            owner = "portraits"
        else:
            owner = "traits"
        owners[name] = owner
    delta = package_delta(owners, prior, hashes)
    save(work / "package.json", {"files": hashes, "components": owners, "release_delta": delta})
    review["checks"] = checks
    review["snapshot_sha256"] = sha256((work / "snapshot.json.gz").read_bytes()).hexdigest()
    review["portrait_counts"] = portrait_counts(data, target)
    review["status"] = ("incomplete" if review["review"] or not all(step["ok"] for step in checks.values())
                        else "verified candidate" if verify else "built, checks pending")
    save(work / "review.json", review)
    print(f"{review['status']}. {len(hashes)} files, {len(delta)} package changes, "
          f"{len(review['review'])} review groups. {work}", flush=True)
    return review


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--game", type=Path, default=Path("E:/SteamLibrary/steamapps/common/Stellaris"))
    cli.add_argument("--work", type=Path)
    cli.add_argument("--from-json", type=Path)
    cli.add_argument("--baseline", type=Path)
    cli.add_argument("--trait-icon-size", type=int, choices=(24, 43), default=24,
                     help="Render and verify trait icons in pixels (24 for regular, 43 for Proper 4K UI)")
    args = cli.parse_args()
    base = ROOT / "TMP" / ("RB_LE_4K" if args.trait_icon_size == 43 else "RB_LE")
    workspace = (args.work or base / datetime.now().strftime("build_%Y%m%d_%H%M%S_%f")).resolve()
    if not workspace.is_relative_to(base):
        cli.error(f"--work must be a fresh directory under {base}")
    result = run(args.game.resolve(), workspace, args.from_json, args.baseline, trait_icon_size=args.trait_icon_size)
    sys.exit(2 if result["status"] == "incomplete" else 0)
