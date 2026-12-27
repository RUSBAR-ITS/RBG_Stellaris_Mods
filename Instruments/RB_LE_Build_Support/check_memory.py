"""Check sharing coverage and count local assignments, not runtime bytes."""
import argparse
from collections import Counter
from pathlib import Path

from inputs import ROOT, load
from prepare import CONFIG
from stellaris_parser.script.inline import Expansion, MemoryTemplates
from stellaris_parser.script.nodes import Assignment, Block, Scalar
from stellaris_parser.script.parser import parse_text
from stellaris_parser.script.syntax import load_syntax
from stellaris_parser.script.traversal import walk


def graph(mod):
    syntax = load_syntax(*(CONFIG / (k + ".json") for k in ("lexical", "constructs", "logical_operators")))
    options = load(CONFIG / "inline_scripts.json")
    library = mod / "common/inline_scripts"
    templates = {p.relative_to(library).as_posix(): p.read_text("utf-8-sig") for p in library.rglob("*.txt")}
    expander = Expansion(MemoryTemplates(templates, options), options)
    roots, sizes, calls, shared, parameters = [], {}, {}, set(), set()
    for folder in ("common/scripted_effects", "common/scripted_triggers", "common/decisions",
                   "common/scripted_loc", "events"):
        script = folder in ("common/scripted_effects", "common/scripted_triggers")
        for path in sorted((mod / folder).glob("*.txt")):
            text = path.read_text("utf-8-sig")
            doc = parse_text(text, syntax, str(path), role="template")
            markers = 0
            for node in expander.expand(doc, syntax).items:
                if not isinstance(node, Assignment) or not isinstance(node.value, Block):
                    continue
                name, items = node.key.text, node.value.items
                if not script:
                    name = f"{path.name}:{len(roots)}"
                    roots.append(name)
                elif items and isinstance(items[0], Scalar) and items[0].raw == "optimize_memory":
                    shared.add(name)
                    markers += 1
                if name in sizes:
                    raise ValueError(f"Duplicate script {name}")
                sizes[name], calls[name] = 0, Counter()
                for entry in walk(items):
                    if not isinstance(entry, Assignment):
                        continue
                    sizes[name] += 1
                    key = entry.key.text
                    if not key.startswith("rb_le_") and not key.startswith("$"):
                        continue
                    args = ()
                    if isinstance(entry.value, Block):
                        parameters.add(key)
                        # Only these arguments can select another editor definition.
                        args = tuple((field.key.text, field.value.text) for field in entry.value.items
                                     if isinstance(field, Assignment) and field.key.text in ("SCAN", "MATCH", "ACTION"))
                    calls[name][key, args] += 1
            if markers != text.count("optimize_memory"):
                raise ValueError(f"Unexpected directive position or duplicate in {path}")
    return roots, sizes, calls, shared, parameters


def count(roots, sizes, calls, shared):
    uses = Counter()

    def visit(name, env, copies):
        if name in shared:
            if uses[name]:
                return
            copies = 1
        uses[name] += copies
        for (target, args), times in calls[name].items():
            if target.startswith("$"):
                target = env[target[1:-1]]
            if target in sizes:
                bound = {k: env[v[1:-1]] if v.startswith("$") else v for k, v in args}
                visit(target, bound, copies * times)

    for root in roots:
        visit(root, {}, 1)
    return uses, sum(sizes[name] * n for name, n in uses.items())


def check(mod):
    for path in mod.rglob("*.txt"):
        if path.parent.name not in ("scripted_effects", "scripted_triggers"):
            if b"optimize_memory" in path.read_bytes():
                raise ValueError(f"Directive outside a scripted effect or trigger in {path}")
    roots, sizes, calls, shared, parameters = graph(mod)
    uses, full = count(roots, sizes, calls, set())
    eligible = {key for key, n in uses.items() if n > 1} - parameters
    if eligible != shared:
        raise ValueError(f"Missing {sorted(eligible - shared)}, unexpected {sorted(shared - eligible)}")
    _, reduced = count(roots, sizes, calls, shared)
    print(f"{len(shared)} shared definitions. Local assignments: {full:,} expanded, {reduced:,} shared.")
    for name in ("has_veteran", "reopen_removable", "render_choices", "render_pose",
                 "identify_portrait", "paint_portrait"):
        print(f"rb_le_{name}: {uses['rb_le_' + name]:,}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mod", type=Path, default=ROOT / "RB_LE/mod")
    check(parser.parse_args().mod)
