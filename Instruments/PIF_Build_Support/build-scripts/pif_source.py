"""Read and render ordered game data with the repository's Stellaris parser."""

from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
import re

from document_package.json_io import read_json
from stellaris_parser.schema import CONFIG
from stellaris_parser.script import nodes
from stellaris_parser.script.inline import Expansion, MemoryTemplates
from stellaris_parser.script.inlining.loader import FileTemplates
from stellaris_parser.script.parser import parse_text
from stellaris_parser.script.syntax import load_syntax


UNSIGNED_NUMBER = r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
NUMBER = re.compile(r"[+-]?" + UNSIGNED_NUMBER)
FORMULA_TOKEN = re.compile(
    rf"\#[^\r\n]*|{UNSIGNED_NUMBER}|"
    r"(?P<name>@?[A-Za-z_][A-Za-z_0-9]*)|[\s+*/%()|^\-]+|(?P<unknown>.)"
)


class Formula(str):
    """An arithmetic expression identified by the Stellaris parser."""

    def __new__(cls, raw, source=""):
        formula = super().__new__(cls, raw)
        formula.source = source
        return formula

    def bind_locals(self, local, shared=None):
        def operand(token):
            if token.lastgroup == "unknown":
                raise ValueError(f"Unsupported formula token {token[0]!r} in {self}")
            if token.lastgroup != "name":
                return token[0]
            name = "@" + token[0].lstrip("@")
            seen = set()
            while name in local:
                if name in seen:
                    raise ValueError(f"Recursive formula operand {name}")
                seen.add(name)
                value = local[name]
                if isinstance(value, str) and NUMBER.fullmatch(value):
                    return f"({value})" if value.startswith(("+", "-")) else value
                if not isinstance(value, str) or not re.fullmatch(r"@\w+", value):
                    raise ValueError(f"Non-numeric local formula operand {name}: {value}")
                name = value
            if shared is not None and name not in shared:
                raise ValueError(f"Unknown formula variable {name}")
            return name if token[0].startswith("@") else name[1:]

        start = self.index("[") + 1
        return self[:start] + FORMULA_TOKEN.sub(operand, self[start:-1]) + self[-1]


@dataclass(frozen=True)
class Field:
    key: str
    op: str
    value: object
    source: str = field(default="", compare=False, repr=False)


def tree(node):
    if isinstance(node, nodes.Block):
        return tuple(tree(item) for item in node.items)
    if isinstance(node, nodes.Formula):
        return Formula(node.raw, node.origin["file"])
    if isinstance(node, nodes.Scalar):
        return node.raw
    origin = node.origin["file"]
    if isinstance(node, nodes.Assignment):
        return Field(node.key.raw, node.operator, tree(node.value), origin)
    if isinstance(node, nodes.LogicalOperation):
        return Field(node.name.raw, node.assignment_operator, tree(node.body), origin)
    if isinstance(node, nodes.TaggedBlock):
        return Field(node.tag.raw, "", tree(node.block), origin)
    raise ValueError(f"Unsupported {type(node).__name__} at {origin}:{node.span.line}")


def render(node, level=0):
    if isinstance(node, str):
        return node
    if isinstance(node, Field):
        return " ".join(part for part in (node.key, node.op, render(node.value, level)) if part)
    if not node:
        return "{ }"
    indent = "\t" * level
    return "{\n" + "".join(indent + "\t" + render(item, level + 1) + "\n" for item in node) + indent + "}"


def script(items):
    return "".join(render(item) + "\n" for item in items)


class Templates(FileTemplates):
    def __init__(self, root, options, exceptions):
        super().__init__(root, options, exceptions)
        self.manifest = {}

    @lru_cache(maxsize=512)
    def read(self, name):
        _, relative, path = self.identity(name)
        text = path.read_text(encoding="utf-8-sig")
        self.manifest[relative] = True
        return nodes.Source(text, relative, "INLINE_SCRIPTS_DIR")


class Reader:
    def __init__(self, common, texts=None):
        self.common = Path(common)
        self.syntax = load_syntax(*(CONFIG / f"{name}.json" for name in
                                    ("lexical", "constructs", "logical_operators")))
        self.options = read_json(CONFIG / "inline_scripts.json")
        exceptions = read_json(CONFIG / "exceptions.json")["inline_script_files"]
        if texts is None:
            self.templates = Templates(self.common / "inline_scripts", self.options, exceptions)
        else:
            self.templates = MemoryTemplates({name + ".txt": text for name, text in texts.items()}, self.options)

    def read(self, path):
        relative = path.relative_to(self.common).as_posix()
        expansion = Expansion(self.templates, self.options)
        doc = parse_text(path.read_text(encoding="utf-8-sig"), self.syntax, relative, expansion=expansion)
        return tuple(tree(item) for item in doc.items)

    def variables(self):
        result = {}
        for path in sorted((self.common / "scripted_variables").glob("*.txt")):
            for item in self.read(path):
                if isinstance(item, Field) and item.key.startswith("@"):
                    result.setdefault(item.key, item.value)
        return result


def resolved(value, variables):
    seen = set()
    while isinstance(value, str) and re.fullmatch(r"@\w+", value):
        if value in seen or value not in variables:
            raise ValueError(f"Unresolved or recursive scripted variable {value}")
        seen.add(value)
        value = variables[value]
    return value


def substitute(node, variables, local, root_file):
    if isinstance(node, str):
        value = resolved(node, variables)
        if isinstance(value, Formula):
            return value.bind_locals(local if value.source == root_file else {})
        return value
    if isinstance(node, Field):
        value = substitute(node.value, variables, local, root_file)
        return Field(node.key, node.op, value, node.source)
    return tuple(substitute(item, variables, local, root_file) for item in node)


def source_objects(reader, profile):
    for path in sorted((reader.common / profile["source"]).glob("*.txt")):
        if path.name in profile.get("exclude_files", []):
            continue
        items = reader.read(path)
        local = {i.key: i.value for i in items if isinstance(i, Field) and i.key.startswith("@")}
        for obj in items:
            if not isinstance(obj, Field) or not obj.key.startswith("@") and not isinstance(obj.value, tuple):
                raise ValueError(f"Unexpected top-level definition in {path}: {obj!r}")
            if not obj.key.startswith("@"):
                yield path, obj.key, obj.value, local
