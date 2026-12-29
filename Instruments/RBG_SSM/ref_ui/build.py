"""Build the REF display data and bindings without rewriting handwritten files."""

from argparse import ArgumentParser
from datetime import datetime, timezone
from pathlib import Path

from catalog import BENCH as MOD, PROFILE, ROOT, dictionaries, dump, require, snapshot
from bindings import bindings, reachable


def render(items):
    files = {}
    for name, text in (*dictionaries(items), *bindings(items)):
        require(name not in files and not name.endswith(".gui"), f"Invalid output: {name}")
        files[name] = (text.rstrip() + "\n").encode("utf-8-sig" if name.endswith(".yml") else "utf-8")
    return files


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("trial", "check"))
    parser.add_argument("--game", type=Path, default=Path(PROFILE["game"]))
    args = parser.parse_args()
    work = ROOT / "TMP/RBG_SSM_4K_REF/probe14" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
    work.mkdir(parents=True)
    items = snapshot(args.game, work / "inputs")
    files = render(items)
    require(files == render(items), "Nondeterministic result")
    changed = []
    for name, data in files.items():
        path = MOD / name
        if not path.is_file() or path.read_bytes() != data:
            changed.append(name)
        target = (work / "trial" / name) if args.mode == "trial" else path
        if args.mode == "trial":
            require(target.resolve().is_relative_to(ROOT), str(target))
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
    stats = {col: [(len(d), sum(map(len, d.values()))) for d in reachable(items, col)] for col in "mb"}
    dump(work / "report.json", dict(mode=args.mode, snapshot=PROFILE["snapshot"], catalog=len(items),
                                   reachability=stats, bytes={k: len(v) for k, v in files.items()}, differences=changed))
    print(work, stats, len(files), "files,", len(changed), "differences")
    if args.mode == "check" and changed:
        raise SystemExit("\n".join(changed))


if __name__ == "__main__":
    main()
