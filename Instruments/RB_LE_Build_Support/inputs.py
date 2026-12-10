"""Paths, JSON IO and lossless node views shared by the Leader Editor generators."""
from functools import lru_cache
import gzip
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE.parent / name) for name in ("Stellaris_Parser", "Document_Package")]
from stellaris_parser.script.nodes import Assignment, Block, Scalar, Span, TaggedBlock


def load(path):
    data = path.read_bytes()
    return json.loads(gzip.decompress(data) if path.suffix == ".gz" else data)


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    path.write_bytes(gzip.compress(raw, compresslevel=1, mtime=0) if path.suffix == ".gz" else raw)


@lru_cache
def rule(name):
    return load(HERE / "rules" / (name + ".json"))


EMPTY_SPAN = Span(0, 0, 0, 0, 0, 0)


def decode(entry):
    if isinstance(entry, str):
        quoted = len(entry) >= 2 and entry[0] == entry[-1] == '"'
        return Scalar(entry, entry[1:-1] if quoted else entry, quoted, (), EMPTY_SPAN)
    if entry[0] == "{}":
        return Block([decode(item) for item in entry[1]], EMPTY_SPAN)
    if entry[0] == "tag":
        return TaggedBlock(decode(entry[1]), decode(entry[2]), EMPTY_SPAN)
    _, key, op, value, path, line = entry
    return Assignment(decode(key), op, decode(value), EMPTY_SPAN, origin={"file": path, "line": line})


def literal(node):
    if isinstance(node, Block):
        return "{ " + " ".join(map(literal, node.items)) + " }"
    if isinstance(node, Assignment):
        return f"{node.key.raw} {node.operator} {literal(node.value)}"
    if isinstance(node, TaggedBlock):
        return node.tag.raw + " " + literal(node.block)
    return node.raw


class GameData:
    def __init__(self, directory, assets):
        self.directory = directory
        self.assets = assets
        self.manifest = load(directory / "manifest.json")

    def files(self, folder):
        return [p for p in self.manifest["documents"] if p.rpartition("/")[0] == folder]

    def entries(self, relative):
        return load(self.directory / "definitions" / (relative + ".json.gz"))

    def nodes(self, relative):
        return [decode(entry) for entry in self.entries(relative)]

    def localization(self, language):
        return load(self.directory / (language + ".json.gz"))
