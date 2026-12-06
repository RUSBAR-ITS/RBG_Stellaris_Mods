"""Read installed trait definitions and format Stellaris script blocks."""
import json
import re
import sys
from functools import cache
from pathlib import Path
from types import SimpleNamespace

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO / "Instruments" / name) for name in ("Stellaris_Parser", "Document_Package")]
from stellaris_parser.script.nodes import Assignment, Block, Conditional, Scalar, Source
from stellaris_parser.script.parser import Parser

CONFIG = REPO / "Instruments/Stellaris_Parser/stellaris_parser/config"
SYNTAX = SimpleNamespace(**{k: json.loads((CONFIG / (k + ".json")).read_bytes())
                            for k in ("lexical", "constructs", "logical_operators")})


def block(name, lines):
    body = "\n".join("\t" + line for entry in lines for line in entry.splitlines())
    return f"{name} = {{\n{body}\n}}"


def defined(name, default, branches):
    parts = ["name = " + name, "random = no"]
    for condition, key in branches:
        parts.append(block("text", ["trigger = " + condition, "localization_key = " + key]))
    return block("defined_text", parts + ["default = " + default])


@cache
def nodes(path):
    source = Source(path.read_text(encoding="utf-8-sig"))
    return Parser(source, SYNTAX, specials=False).sequence()[0]


def sub(text, env):
    return re.sub(r"\$(\w+)(?:\|([^$]*))?\$",
                  lambda m: env.get(m[1], m[2] if m[2] is not None else m[0]), text)


def expanded(items, env, game):
    for item in items:
        if isinstance(item, Conditional):
            if (item.parameter in env) != item.negated:
                yield from expanded(item.items, env, game)
        elif isinstance(item, Assignment) and item.key.text == "inline_script":
            if isinstance(item.value, Block):
                args = {n.key.text: sub(n.value.text, env) for n in item.value.items
                        if isinstance(n, Assignment) and isinstance(n.value, Scalar)}
                script = args.pop("script")
            else:
                script, args = sub(item.value.text, env), {}
            args.update({k: v for k, v in env.items() if k.startswith("@")})
            yield from expanded(nodes(game / "common/inline_scripts" / (script + ".txt")), args, game)
        else:
            yield item, env


def fields(block, env, game):
    return [(sub(n.key.text, p), n.value, p) for n, p in expanded(block.items, env, game)
            if isinstance(n, Assignment)]


def render(value, env, game):
    if isinstance(value, Block):
        return "{ " + " ".join(render(n, p, game) for n, p in expanded(value.items, env, game)) + " }"
    if isinstance(value, Assignment):
        return f"{sub(value.key.text, env)} {value.operator} {render(value.value, env, game)}"
    raw = sub(value.raw, env)
    return env.get(raw, raw) if raw.startswith("@") else raw


@cache
def leader_trait_fields(game):
    result = {}
    for path in sorted((game / "common/traits").glob("*.txt")):
        items = nodes(path)
        constants = {n.key.text: n.value.text for n in items if isinstance(n, Assignment)
                     and n.key.text.startswith("@") and isinstance(n.value, Scalar)}
        for n, env in expanded(items, constants, game):
            if not isinstance(n, Assignment) or not isinstance(n.value, Block):
                continue
            ordered = fields(n.value, env, game)
            data = {k: (v, p) for k, v, p in ordered}
            if "leader_class" not in data:
                continue
            key = sub(n.key.text, env)
            assert key not in result, key
            result[key] = ordered
    return result


def basic_traits(game):
    return {key: {k: (v, p) for k, v, p in ordered}
            for key, ordered in leader_trait_fields(game).items()
            if all(v.text == "basic" for k, v, _ in ordered if k == "leader_trait_type")}


def layers(definition, game):
    block, env = definition["icon"]
    result = []
    for key, value, params in fields(block, env, game):
        if key == "icon":
            result.append((sub(value.text, params), None, None))
        else:
            assert key == "layer", key
            data = {k: render(v, p, game) for k, v, p in fields(value, params, game)}
            assert set(data) <= {"visible", "icon", "color"}, data
            result.append((data["icon"].strip('"'), data.get("color", "").strip('"') or None,
                           data.get("visible")))
    assert result
    return result
