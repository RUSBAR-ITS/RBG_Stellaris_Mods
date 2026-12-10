"""Build all configured PIF layers in a fresh staging directory and verify them."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
from shutil import copyfile
from tempfile import mkdtemp

from document_package.errors import BuildError
from pif_check import verify
from pif_rules import CONFIG_DIR, ROOT, load_rules, plan_object
from pif_source import Field, Reader, script, source_objects


PROJECT = Path(__file__).resolve().parents[1]
WORK = PROJECT.parents[1] / "TMP" / "PIF_Build_Support"


def write(file, contents):
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(contents, encoding="utf-8", newline="\n")


def emit(plans, profiles, stage):
    totals = defaultdict(dict)
    for plan in plans:
        top = list(plan.buckets[ROOT])
        for category in plan.hooks:
            name = plan.hook(category)
            write(stage / "common/inline_scripts" / (name + ".txt"), script(plan.buckets[category]) or "# PIF extension point.\n")
            top.append(Field("inline_script", "=", '"' + name + '"'))
        source = Path(plan.source)
        folder = stage / "common" / profiles[plan.family]["source"]
        local = [Field(key, "=", value) for key, value in plan.locals.items()]
        write(folder / f"pif_{source.stem}_{plan.key}.txt", script([*local, Field(plan.key, "=", tuple(top))]))
        for name, value in plan.variables.items():
            if name in totals[plan.family]:
                raise ValueError(f"Duplicate variable {name}")
            totals[plan.family][name] = value
    for family, variables in totals.items():
        write(stage / "common/scripted_variables" / f"pif_{family}_variables.txt",
              "".join(f"{name} = {value}\n" for name, value in sorted(variables.items())))


def summarize(issues):
    groups = defaultdict(list)
    for issue in issues:
        reason = issue["reason"]
        path = issue["path"]
        if reason in {"indistinguishable blocks", "repeated field in one block", "linked fields differ"}:
            path = issue["value"][0]["path"]
        groups[reason, path].append(issue)
    return [dict(reason=reason, field=field, occurrences=items) for (reason, field), items in sorted(groups.items())]


def package(stage, distribution, game_version, release_series, previous_candidate=None):
    """Complete a verified candidate using the repository's distribution metadata."""
    descriptor = (distribution / "descriptor.mod").read_text(encoding="utf-8-sig")
    match = re.search(r'(?m)^version="(\d+)\.(\d+)\.(\d+)"\s*$', descriptor)
    if not match or not re.fullmatch(r"v\d+\.\d+\.\d+", game_version):
        raise ValueError("Expected an X.Y.Z mod version and a vX.Y.Z game version")
    if not re.fullmatch(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)", release_series):
        raise ValueError("Expected an X.Y mod series in release_series.txt")
    patch = int(match[3]) + 1 if release_series == f"{match[1]}.{match[2]}" else 0
    if previous_candidate is not None:
        candidate = re.fullmatch(r"((?:0|[1-9]\d*)\.(?:0|[1-9]\d*))\.(0|[1-9]\d*)", previous_candidate)
        if not candidate:
            raise ValueError("Expected an X.Y.Z version in previous_candidate.txt")
        if candidate[1] == release_series:
            patch = max(patch, int(candidate[2]) + 1)
    version = f"{release_series}.{patch}"
    descriptor = re.sub(r'(?m)^version="[^"]+"', f'version="{version}"', descriptor)
    descriptor, count = re.subn(r'(?m)^supported_version="[^"]+"', f'supported_version="{game_version}"', descriptor)
    if count != 1:
        raise ValueError("Expected one supported_version in the distribution descriptor")
    copyfile(distribution / "thumbnail.png", stage / "thumbnail.png")
    write(stage / "descriptor.mod", descriptor)
    return version


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--game", type=Path, default=Path("E:/SteamLibrary/steamapps/common/Stellaris"))
    cli.add_argument("--config", type=Path, default=CONFIG_DIR)
    cli.add_argument("--verify", type=Path, help="Validate an existing mod instead of generating a new candidate")
    args = cli.parse_args(argv)
    WORK.mkdir(parents=True, exist_ok=True)
    run = Path(mkdtemp(prefix="build-", dir=WORK))
    report = dict(status="incomplete")
    print(f"Run directory: {run}", flush=True)
    try:
        profiles, scalar = load_rules(args.config)
        vanilla = args.game.resolve() / "common"
        launcher = args.game / "launcher-settings.json"
        metadata = json.loads(launcher.read_text(encoding="utf-8-sig"))
        report["game_version"] = metadata["version"]
        reader = Reader(vanilla)
        variables = reader.variables()
        plans, issues = [], []
        inventory = {}
        for family, profile in profiles.items():
            seen = set()
            for path, key, body, local in source_objects(reader, profile):
                if key in seen:
                    issues.append(dict(reason="duplicate source object", path=key, object=key, source=str(path), value=key))
                seen.add(key)
                plan = plan_object(family, profile, scalar, path, key, body, vanilla, variables, local)
                plans.append(plan)
                issues.extend(plan.issues)
                inventory.setdefault(plan.source, []).append(key)
            if not seen:
                raise ValueError(f"Empty source layer: {profile['source']}")
            print(f"{family}: {len(seen)} objects", flush=True)
        report["sources"] = inventory
        repeat_counts = Counter()
        for plan in plans:
            repeat_counts.update(plan.repeat_counts)
        report["repeated_fields"] = dict(sorted(repeat_counts.items()))
        report["classification"] = summarize(issues)
        unresolved = bool(issues)
        stage = args.verify.resolve() if args.verify else run / ("partial" if unresolved else "PIF")
        if unresolved and not args.verify:
            blocked = {(i["source"], i["object"]) for i in issues}
            plans = [plan for plan in plans if (plan.source, plan.key) not in blocked]
            report["partial_check"] = True
            print(f"Unresolved findings: {len(issues)}. Checking {len(plans)} independent objects.", flush=True)
        if not args.verify:
            emit(plans, profiles, stage)
        print("Validating vanilla behavior and extension points", flush=True)
        result = verify(plans, profiles, stage, vanilla, variables, scalar)
        report["validation"] = result
        report["status"] = "unresolved" if unresolved else "verified"
        if result["findings"]:
            report["status"] = "failed"
        if not args.verify and report["status"] == "verified":
            series = (args.config / "release_series.txt").read_text(encoding="utf-8-sig").strip()
            previous_file = args.config / "previous_candidate.txt"
            previous = previous_file.read_text(encoding="utf-8-sig").strip() if previous_file.is_file() else None
            report["mod_version"] = package(stage, PROJECT.parents[1] / "PIF", metadata["rawVersion"], series, previous)
        print(report["status"], {k: v for k, v in result.items() if k != "findings"}, flush=True)
        return int(bool(result["findings"] or issues))
    except (BuildError, ValueError, KeyError, OSError, RuntimeError) as exc:
        report["status"] = "failed"
        report["error"] = str(exc)
        print(str(exc), flush=True)
        return 1
    finally:
        write(run / "report.json", json.dumps(report, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    raise SystemExit(main())
