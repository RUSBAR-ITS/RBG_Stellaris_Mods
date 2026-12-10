"""Index grant sites and their enclosing conditions for review on subsequent game updates."""
import re
from inputs import HERE, load
from document_package.errors import BuildError
from stellaris_parser.script.nodes import Assignment, Block, Conditional, Scalar, Source
from stellaris_parser.script.parser import Parser

PROFILE = load(HERE / "profile.json")
IMPLICIT_BLOCKS = load(HERE.parent / "Stellaris_Parser/stellaris_parser/config/implicit_graphics_blocks.json")
FIELDS = set(PROFILE["grant_fields"])
JOB = {"background_job", "change_background_job"}
GUARDS = {"trigger", "potential", "allow", "limit", "leader_potential_add"}
MARKERS = re.compile(rb"(?i)\b(?:background_job|change_background_job|add_(?:leader_|random_)?trait\w*|leader_trait_\w+|trait_(?:leader|ruler)_\w+|subclass_\w+)\b")


def tree(n):
    if isinstance(n, Assignment):
        return [n.key.raw, n.operator, tree(n.value)]
    if isinstance(n, (Block, Conditional)):
        items = [tree(c) for c in n.items]
        return ["parameter", n.parameter, n.negated, items] if isinstance(n, Conditional) else items
    if hasattr(n, "tag"):
        return [n.tag.raw, tree(n.block)]
    return n.raw


def index_file(relative, raw, syntax, implicit, libraries=None):
    """Store only grant operands, branch scopes and availability guards from the shared AST."""
    items, _ = Parser(Source(raw.decode("utf-8-sig"), relative), syntax, specials=False,
                      implicit_blocks=implicit).sequence(root_block_rules=ROOT_SEPARATORS.get(relative))
    if libraries is not None:
        for n in items:
            if isinstance(n, Assignment) and isinstance(n.value, Block):
                libraries.setdefault(n.key.text, []).append([relative, n.span.line, tree(n.value)])
    found = []

    def visit(items, scopes, guards):
        local = [tree(n) for n in items if isinstance(n, Assignment) and n.key.text in GUARDS]
        guards = guards + local
        for n in items:
            if isinstance(n, Conditional):
                visit(n.items, [*scopes, ("!" if n.negated else "") + "$" + n.parameter], guards)
            if not isinstance(n, Assignment):
                continue
            field, value = n.key.text, n.value
            if field in FIELDS or field.startswith(("add_trait_", "add_leader_trait_")):
                if isinstance(value, Scalar):
                    operands = [value.text]
                elif isinstance(value, Block):
                    operands = [v.text for v in value.items if isinstance(v, Scalar)]
                    operands.extend(v.value.text for v in value.items if isinstance(v, Assignment)
                                    and v.key.text in ("trait", "id") and isinstance(v.value, Scalar))
                else:
                    operands = []
                for operand in operands:
                    found.append([field, operand, scopes, guards, n.span.line])
            if isinstance(value, Block):
                identifier = next((v.value.text for v in value.items if isinstance(v, Assignment)
                                   and v.key.text == "id" and isinstance(v.value, Scalar)), None)
                visit(value.items, [*scopes, identifier or field], guards)
    visit(items, [], [])
    return found


def prepare_index(game, syntax):
    rows, errors, libraries, scanned = {}, {}, {}, 0
    for root in PROFILE["grant_sources"]:
        for path in sorted((game / root).rglob("*.txt")):
            relative = path.relative_to(game).as_posix()
            raw = path.read_bytes()
            scanned += 1
            library = path.parent.name in ("scripted_triggers", "scripted_effects", "script_values")
            if not library and not MARKERS.search(raw):
                continue
            try:
                sites = index_file(relative, raw, syntax, IMPLICIT_BLOCKS.get(relative, ()),
                                   libraries if library else None)
            except (BuildError, ValueError, UnicodeError) as error:
                errors[relative] = str(error)
                continue
            if sites:
                rows[relative] = sites
    return {"files_scanned": scanned, "sites": rows, "libraries": libraries, "errors": errors}


ROOT_SEPARATORS = {}
for correction in load(HERE.parent / "Stellaris_Parser/stellaris_parser/config/source_exceptions.json")["rules"]:
    if correction["kind"] == "missing_library_block_separator":
        for name in correction["match"]["root_files"]:
            ROOT_SEPARATORS.setdefault(name, set()).add(correction["match"]["field"])
