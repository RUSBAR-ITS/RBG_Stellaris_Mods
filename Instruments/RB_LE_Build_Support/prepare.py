"""Prepare expanded script and localisation JSON using the shared parser."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from inputs import HERE, ROOT, load, save
from document_package.errors import BuildError
from stellaris_parser.localization.reader import read_entries
from stellaris_parser.localization.snapshot import Snapshot
from stellaris_parser.script.inline import Expansion, MemoryTemplates
from stellaris_parser.script.ordered_json import project
from stellaris_parser.script.parser import parse_text
from stellaris_parser.script.source_exceptions import SourceExceptions
from stellaris_parser.script.syntax import load_syntax

PROFILE = load(HERE / "profile.json")
IMPLICIT_BLOCKS = load(HERE.parent / "Stellaris_Parser/stellaris_parser/config/implicit_graphics_blocks.json")
CONFIG = HERE.parent / "Stellaris_Parser/stellaris_parser/config"


def initialize(game, target):
    global GAME, TARGET, SYNTAX, OPTIONS, TEMPLATES, EXCEPTIONS
    GAME, TARGET = game, target
    SYNTAX = load_syntax(*(CONFIG / (name + ".json") for name in ("lexical", "constructs", "logical_operators")))
    OPTIONS = load(CONFIG / "inline_scripts.json")
    directory = game / "common/inline_scripts"
    TEMPLATES = MemoryTemplates({p.relative_to(directory).as_posix(): p.read_text("utf-8-sig")
                                 for p in directory.rglob("*.txt")}, OPTIONS)
    EXCEPTIONS = load(CONFIG / "source_exceptions.json")


def document(relative):
    try:
        corrections = SourceExceptions(EXCEPTIONS, None, "source_exceptions.json", "common/inline_scripts")
        expansion = Expansion(TEMPLATES, OPTIONS, exceptions=corrections)
        doc = parse_text((GAME / relative).read_text("utf-8-sig"), SYNTAX, relative,
                         expansion=expansion, implicit_blocks=IMPLICIT_BLOCKS.get(relative, ()))
        save(TARGET / "definitions" / (relative + ".json.gz"), [project(n, relative) for n in doc.items])
        return relative, None
    except (BuildError, ValueError, RuntimeError, UnicodeError) as exc:
        return relative, str(exc)


def dictionaries(game, destination):
    for lang in PROFILE["languages"]:
        base = ROOT / "Localisation_Base"
        fix = base / "1-Prio_Russian_Localization_Fix_RE"
        roots = [(game / "localisation" / lang, False)]
        if lang == "russian":
            roots.extend([(base / "2-Prio_Vanilla", False), (fix, True), (fix / "replace", False)])
        entries = {}
        snapshot = Snapshot({"inputs": []})
        for directory, skip_replace in roots:
            for path in sorted(directory.rglob("*.yml")):
                if skip_replace and "replace" in path.relative_to(directory).parts:
                    continue
                for key, value, _ in read_entries(path, "l_" + lang, "utf-8-sig", snapshot):
                    entries[key] = value
        if not entries:
            raise ValueError(f"Empty localization for {lang}")
        save(destination / (lang + ".json.gz"), entries)


def prepare(game, target, workers=4):
    paths = sorted({p.relative_to(game).as_posix() for pattern in PROFILE["definitions"] for p in game.glob(pattern)})
    with ProcessPoolExecutor(workers, initializer=initialize, initargs=(game, target)) as pool:
        results = dict(pool.map(document, paths, chunksize=2))
    errors = {p: e for p, e in results.items() if e}
    dictionaries(game, target)
    from source_index import prepare_index
    syntax = load_syntax(*(CONFIG / (name + ".json") for name in ("lexical", "constructs", "logical_operators")))
    save(target / "grant_sites.json.gz", prepare_index(game, syntax))
    save(target / "manifest.json", {"version": load(game / "launcher-settings.json")["rawVersion"],
         "documents": [p for p in paths if not results[p]], "errors": errors})
    print(f"Parsed {len(paths)} documents. Diagnostics: {len(errors)}", flush=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("game", type=Path)
    cli.add_argument("target", type=Path)
    args = cli.parse_args()
    prepare(args.game, args.target)
