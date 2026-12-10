"""Build a PDE candidate from a game installation or replay prepared JSON."""
import argparse
from pathlib import Path
from prepare import ROOT, prepare


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--game", type=Path)
    source.add_argument("--from-json", type=Path, metavar="PARSER_DIRECTORY")
    parser.add_argument("--run", type=Path, required=True, help="New directory below TMP/PDE")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--baseline", type=Path, help="Compare against a previous snapshot.json.gz")
    args = parser.parse_args()
    run = args.run.resolve()
    target = (ROOT / "TMP/PDE").resolve()
    if target not in run.parents or run.exists() and any(run.iterdir()):
        parser.error("--run must be a new or empty directory below TMP/PDE")
    if args.workers < 1:
        parser.error("--workers must be positive")
    run.mkdir(parents=True, exist_ok=True)
    if args.game:
        parsed = run / "parser"
        prepare(args.game.resolve(), parsed, args.workers)
    else:
        parsed = args.from_json.resolve()
    from generate import generate
    generate(parsed, run, args.baseline)


if __name__ == "__main__":
    main()

