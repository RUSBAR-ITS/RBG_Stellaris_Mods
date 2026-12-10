"""Prepare replayable PDE inputs using Stellaris_Parser."""
from concurrent.futures import ProcessPoolExecutor
import gzip
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE.parent / name) for name in ("Stellaris_Parser", "Document_Package")]
from document_package.errors import BuildError
from stellaris_parser.localization.reader import read_entries
from stellaris_parser.localization.snapshot import Snapshot
from stellaris_parser.script.inline import Expansion, MemoryTemplates
from stellaris_parser.script.nodes import Assignment, Block, Conditional, Formula, Scalar, Source, TaggedBlock
from stellaris_parser.script.parser import Parser, parse_text
from stellaris_parser.script.serialization import serialize_document
from stellaris_parser.script_settings import ScriptSettings
from stellaris_parser.libraries.inventory import select
from stellaris_parser.libraries.preparation import prepare_libraries
from stellaris_parser.libraries.runtime import Runtime

PROFILE = json.loads((HERE / "profile.json").read_bytes())


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    if path.suffix == ".gz":
        data = gzip.compress(data, compresslevel=1, mtime=0)
    path.write_bytes(data)


def read_json(path):
    data = path.read_bytes()
    return json.loads(gzip.decompress(data) if path.suffix == ".gz" else data)


def project(node):
    """Compact source-tree projection for reference searches; retain operations and line numbers."""
    key, op, value = "", "", node
    if isinstance(node, Assignment):
        key, op, value = node.key.text, node.operator, node.value
    if isinstance(value, (Block, Conditional)):
        if isinstance(value, Conditional):
            key = ("!" if value.negated else "") + "$" + value.parameter + "$"
        result = [project(item) for item in value.items]
    elif isinstance(value, TaggedBlock):
        result = [[value.tag.text, "", [project(n) for n in value.block.items], value.span.line]]
    elif isinstance(value, (Scalar, Formula)):
        result = getattr(value, "text", value.raw)
    else:
        raise ValueError(f"Unsupported source node {type(value).__name__}")
    return [key, op, result, node.span.line]


def initialize(syntax, rules):
    global SYNTAX, SEPARATORS
    SYNTAX = syntax
    SEPARATORS = {}
    for rule in rules:
        if rule["kind"] == "missing_library_block_separator":
            for relative in rule["match"]["root_files"]:
                SEPARATORS.setdefault(relative, set()).add(rule["match"]["field"])


def source_job(job):
    path, relative, dest = job
    raw = path.read_bytes()
    try:
        source = Source(raw.decode("utf-8-sig"), relative)
        nodes, _ = Parser(source, SYNTAX, specials=False).sequence(root_block_rules=SEPARATORS.get(relative))
        write_json(dest / "sources" / (relative + ".json.gz"), [project(node) for node in nodes])
    except (BuildError, UnicodeError, ValueError) as exc:
        return relative, str(exc)
    return relative, True


def dictionaries(game, destination):
    translations = ROOT / "Localisation_Base"
    for lang in PROFILE["languages"]:
        paths = [(game / "localisation" / lang, False)]
        if lang == "russian":
            fix = translations / "1-Prio_Russian_Localization_Fix_RE"
            paths += [(translations / "2-Prio_Vanilla", False), (fix, True), (fix / "replace", False)]
        entries = {}
        manifest = Snapshot({"inputs": []})
        for directory, skip_replace in paths:
            for path in sorted(directory.rglob("*.yml")):
                if skip_replace and "replace" in path.relative_to(directory).parts:
                    continue
                for key, value, _ in read_entries(path, "l_" + lang, "utf-8-sig", manifest):
                    entries[key] = value
        if not entries:
            raise ValueError(f"Empty {lang} localization in {game}")
        write_json(destination / (lang + ".json.gz"), entries)


def resolved_deposits(settings, game, destination):
    catalogs, _ = prepare_libraries(settings, select(settings), 1)
    runtime = Runtime(settings, catalogs)
    for group in ("deposits", "deposit_categories"):
        for path in sorted((game / "common" / group).rglob("*.txt")):
            relative = path.relative_to(game).as_posix()
            write_json(destination / "resolved" / (relative + ".json.gz"), runtime.parse(relative, path))


def prepare(game, destination, workers):
    version = read_json(game / "launcher-settings.json")["version"]
    config = destination / "config.json"
    write_json(config, {"roots": [str(game)], "library_directory": "libraries"})
    settings = ScriptSettings(config)
    template_dir = game / "common/inline_scripts"
    templates = MemoryTemplates({p.relative_to(template_dir).as_posix(): p.read_text("utf-8-sig")
                                 for p in template_dir.rglob("*.txt")}, settings.inline)
    counts = {}
    for group in PROFILE["definitions"]:
        files = sorted((game / "common" / group).rglob("*.txt"))
        if not files:
            raise ValueError(f"Empty source group: {group}")
        for path in files:
            relative = path.relative_to(game).as_posix()
            expansion = Expansion(templates, settings.inline, exceptions=settings.source_corrections())
            doc = parse_text(path.read_text("utf-8-sig"), settings.syntax, relative, expansion=expansion)
            write_json(destination / "definitions" / (relative + ".json.gz"), serialize_document(doc))
        counts[group] = len(files)
    print("Prepared definitions", counts, flush=True)
    dictionaries(game, destination)
    print("Prepared both localization dictionaries", flush=True)
    jobs = []
    for root in PROFILE["script_roots"]:
        for path in sorted((game / root).rglob("*.txt")):
            relative = path.relative_to(game)
            jobs.append((path, relative.as_posix(), destination))
    limitations = {}
    sources = []
    def collect(results):
        for relative, status in results:
            if status is True:
                sources.append(relative)
            else:
                limitations[relative] = status
    options = (settings.syntax, settings.corrections["rules"])
    if workers == 1:
        initialize(*options)
        collect(map(source_job, jobs))
    else:
        with ProcessPoolExecutor(workers, initializer=initialize, initargs=options) as pool:
            collect(pool.map(source_job, jobs, chunksize=6))
    resolved_deposits(settings, game, destination)
    coverage = {group: sum(f.startswith("common/" + group + "/") for f in sources)
                for group in PROFILE["condition_sources"]}
    write_json(destination / "manifest.json", {"version": version, "definition_files": counts,
               "condition_sources": coverage, "examined_files": len(jobs), "sources": sources, "limitations": limitations})
    print("Prepared reference documents", len(sources), "diagnostics", len(limitations), flush=True)

