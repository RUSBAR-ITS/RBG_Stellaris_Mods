"""Record a PDE author's review or explicitly adopt a reviewed game snapshot."""
import argparse
from contextlib import contextmanager
from hashlib import sha256
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from decision_review import compare, questions
from prepare import HERE, ROOT, read_json


INITIAL = "tests/fixtures/pde_review_game_4.6.0.json.gz"
STATE = HERE / "review_state.json"


def snapshot_path(state, ref):
    return HERE / INITIAL if ref == INITIAL else state.parent / "review_snapshots" / (ref + ".json.gz")


def read_state(path):
    return read_json(path) if path.exists() else dict(accepted=INITIAL, decisions={})


def build_review(snapshot, previous, choices, state, ledger, override=False):
    default = ledger["accepted"]
    deltas = compare(previous, snapshot, choices)
    bases = dict.fromkeys(deltas, default)
    definitions = {name: previous["definitions"].get(name.split("/")[0]) for name in deltas}
    versions = {default: previous["version"]}
    coverage = {default: previous.get("review_limitations", [])}
    by_ref = {}
    if not override:
        for target, entry in ledger["decisions"].items():
            ref = entry["basis"]
            if ref != default:
                by_ref.setdefault(ref, []).append(target)
    for ref, targets in by_ref.items():
        earlier = read_json(snapshot_path(state, ref))
        versions[ref] = earlier["version"]
        coverage[ref] = earlier.get("review_limitations", [])
        diff = compare(earlier, snapshot, choices)
        for target in targets:
            if target in diff:
                deltas[target] = diff[target]
                bases[target] = ref
                definitions[target] = earlier["definitions"].get(target.split("/")[0])
            else:
                deltas.pop(target, None)
    result = questions(deltas, choices, snapshot["review_facts"], bases)
    for question in result:
        question["basis_version"] = versions[question["basis"]]
        if coverage[question["basis"]]:
            question["limitations"] = coverage[question["basis"]]
        for target in question["targets"]:
            key = target.split("/")[0]
            question.setdefault("definition_changed", {})[key] = definitions[target] != snapshot["definitions"].get(key)
    return dict(baseline=previous["version"], game=snapshot["version"], accepted=default, comparison_only=override,
                limitations=list(dict.fromkeys(line for items in coverage.values() for line in items)), questions=result)


@contextmanager
def writer_lock():
    # A stable, existing inode is shared by all author commands. The OS releases
    # the lock even if a writer terminates before publishing its state file.
    with open(__file__, "rb") as stream:
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(stream.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(stream, fcntl.LOCK_EX)
        yield


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            stream.close()
            temp.unlink(missing_ok=True)
            raise
    try:
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def update(run, action, targets=(), note=None, status="confirmed", state=STATE):
    if not state.resolve().is_relative_to(ROOT):
        raise ValueError("Review state must be inside the repository")
    report = read_json(run / "decision_review.json")
    data = (run / "snapshot.json.gz").read_bytes()
    fingerprint = sha256(data).hexdigest()
    if report["comparison_only"] or fingerprint != report["snapshot"]:
        raise ValueError("Use an ordinary build with its matching snapshot")
    pending = {target: q["basis"] for q in report["questions"] for target in q["targets"]}
    with writer_lock():
        ledger = read_state(state)
        if ledger["accepted"] != report["accepted"]:
            raise ValueError("The accepted snapshot has changed; rebuild the report")
        entries = ledger["decisions"]
        if action == "resolve":
            if not targets or not set(targets) <= pending.keys():
                raise ValueError("Choose exact open targets from decision_review.json")
            for target in targets:
                current = entries.get(target, {}).get("basis", ledger["accepted"])
                if current not in (pending[target], fingerprint):
                    raise ValueError("This decision has newer evidence; rebuild the report")
            for target in targets:
                entries[target] = dict(basis=fingerprint, status=status, note=note)
                if target.endswith("/inventory"):
                    # A reviewed new ID now has a reference for each subsequent aspect.
                    key = target.split("/")[0]
                    for aspect in ("effects", "acquisition", "placement", "action", "removal",
                                   "classification", "add_tip", "remove_tip"):
                        entries.setdefault(key + "/" + aspect, dict(basis=fingerprint, status="inventory baseline"))
        elif action == "accept":
            for target, basis in pending.items():
                entries.setdefault(target, dict(basis=basis, status="open"))
            ledger["accepted"] = fingerprint
        else:
            raise ValueError("Unknown review action")
        dest = snapshot_path(state, fingerprint)
        if not dest.exists():
            atomic(dest, data)
        atomic(state, (json.dumps(ledger, ensure_ascii=False, indent=2) + "\n").encode("utf8"))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="action", required=True)
    resolve = sub.add_parser("resolve")
    resolve.add_argument("--target", action="append", required=True)
    resolve.add_argument("--status", choices=["confirmed", "revised"], required=True)
    resolve.add_argument("--note", required=True)
    for command in (resolve, sub.add_parser("accept")):
        command.add_argument("--run", type=Path, required=True)
    args = cli.parse_args()
    update(args.run, args.action, getattr(args, "target", ()), getattr(args, "note", None), getattr(args, "status", None))
