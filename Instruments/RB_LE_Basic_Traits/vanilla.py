"""Read installed trait definitions and format Stellaris script blocks."""
import json
import sys
from functools import cache
from pathlib import Path
from types import SimpleNamespace

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO / "Instruments" / name) for name in ("Stellaris_Parser", "Document_Package")]
sys.path.append(str(REPO / "Instruments/RB_LE_Build_Support"))
from inputs import rule
from stellaris_parser.script.nodes import Assignment, Block, Scalar, Source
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


def fields(block, env, game):
    return [(item.key.text, item.value, env) for item in block.items if isinstance(item, Assignment)]


def render(value, env, game):
    if isinstance(value, Block):
        return "{ " + " ".join(render(n, env, game) for n in value.items) + " }"
    if isinstance(value, Assignment):
        return f"{value.key.text} {value.operator} {render(value.value, env, game)}"
    raw = value.raw
    return env.get(raw, raw) if raw.startswith("@") else raw


@cache
def leader_trait_fields(game):
    result = {}
    for path in game.files("common/traits"):
        items = game.nodes(path)
        constants = {n.key.text: n.value.text for n in items if isinstance(n, Assignment)
                     and n.key.text.startswith("@") and isinstance(n.value, Scalar)}
        for n in items:
            env = constants
            if not isinstance(n, Assignment) or not isinstance(n.value, Block):
                continue
            ordered = fields(n.value, env, game)
            data = {k: (v, p) for k, v, p in ordered}
            if "leader_class" not in data:
                continue
            key = n.key.text
            assert key not in result, key
            result[key] = ordered
    parents = {key: list(dict.fromkeys(child.text for field, value, _ in ordered if field == "replace_traits"
                                      for child in value.items)) for key, ordered in result.items()}
    for key in parents:
        seen = {key}
        current = parents[key]
        while current:
            if len(current) != 1 or current[0] not in parents or current[0] in seen:
                raise ValueError(f"Invalid rank chain for {key}: {current}")
            seen.add(current[0])
            current = parents[current[0]]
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
            result.append((value.text, None, None))
        else:
            assert key == "layer", key
            data = {k: render(v, p, game) for k, v, p in fields(value, params, game)}
            assert set(data) <= {"visible", "icon", "color"}, data
            result.append((data["icon"].strip('"'), data.get("color", "").strip('"') or None,
                           data.get("visible")))
    assert result
    return result
