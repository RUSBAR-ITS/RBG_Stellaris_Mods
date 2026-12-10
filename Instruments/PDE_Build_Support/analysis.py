"""Join prepared parser documents by object ID, retaining scopes and evidence."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
import json
import re
from pathlib import PurePosixPath
from prepare import read_json


def digest(value):
    return sha256(json.dumps(value, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def compact(node):
    kind = node["kind"]
    if kind in ("formula", "scalar"):
        return node["raw"]
    if kind in ("assignment", "logical_operation"):
        key = node.get("key", node.get("name"))["raw"]
        op = node.get("assignment_operator", node.get("operator"))
        return f"{key} {op} {compact(node.get('value', node.get('body')))}"
    if kind == "script_value":
        return {"script_value_scope": node["scope"], "expression": compact(node["body"])}
    if kind == "scripted_trigger_test":
        return compact(node["body"])
    if kind == "block":
        parts = [compact(item) for item in node["items"]]
        return "{ " + " ".join(p if isinstance(p, str) else json.dumps(p) for p in parts) + " }"
    raise ValueError(f"Unknown resolved definition node: {kind}")


@dataclass
class Field:
    k: str
    v: str | None
    children: list
    operator: str = "="


def symbolic(node):
    key = node.get("key", node.get("name", {})).get("text", "").removesuffix("?")
    val = node.get("value", node.get("body", node))
    operator = node.get("assignment_operator", node.get("operator", "="))
    if "items" in val:
        return Field(key, None, [symbolic(item) for item in val["items"]], operator)
    return Field(key, val.get("text", val.get("raw")), [], operator)


def definitions(parsed, group, folder="definitions"):
    for path in sorted((parsed / folder / "common" / group).glob("**/*.json.gz")):
        doc = read_json(path)
        for node in doc["items"]:
            yield doc["source"]["file"], node["key"]["text"], node


def game_data(parsed):
    fields, locations, local, shared, classes = {}, {}, defaultdict(dict), {}, set()
    for file, key, node in definitions(parsed, "deposits"):
        if key.startswith("@"):
            local[file][key] = node["value"]["text"]
        else:
            if key in fields:
                raise ValueError(f"Duplicate deposit {key} in {file}")
            fields[key] = symbolic(node).children
            locations[key] = {"file": file, "line": node["origin"]["span"]["line"]}
    for _, key, node in definitions(parsed, "scripted_variables"):
        shared[key] = node["value"].get("text", node["value"].get("raw"))
    for _, key, _ in definitions(parsed, "planet_classes"):
        if not key.startswith("@"):
            classes.add(key)
    categories = {key: any(f.k == "blocker" and f.v == "yes" for f in symbolic(n).children)
                  for _, key, n in definitions(parsed, "deposit_categories", "resolved")}
    values = {}
    for _, key, node in definitions(parsed, "deposits", "resolved"):
        if key.startswith("@"):
            continue
        parts = defaultdict(list)
        for item in node["value"]["items"]:
            parts[item["key"]["text"]].append(compact(item["value"]))
        values[key] = dict(parts)
    if set(values) != set(fields):
        raise ValueError("Symbolic and resolved deposit inventories disagree")
    return fields, locations, {k: local[v["file"]] for k, v in locations.items()}, shared, classes, categories, values


OPERATIONS = {"has_deposit", "is_deposit_type", "count_deposits", "add_deposit", "add_blocker",
              "set_deposit", "remove_deposit", "init_effect_add_deposit", "terraforming_swap_types", "blocker_swap_types"}
GUARDS = {"potential", "limit", "allow", "possible", "trigger", "unlock", "prerequisites", "pre_triggers",
          "can_spawn", "allow_potential", "can_be_cleared", "can_be_cleared_potential", "weight_modifier"}
CONCORDANCE_GUARDS = GUARDS - {"unlock", "prerequisites"} | {"spawn_chance", "modifier"}
GUARDS |= CONCORDANCE_GUARDS
HELPERS = {"scripted_effects", "scripted_triggers", "inline_scripts"}


def children(node):
    return node[2] if isinstance(node[2], list) else []


def walk(nodes, path=()):
    for node in nodes:
        yield node, path
        yield from walk(children(node), (*path, node))


def expressions(nodes):
    return [[k, op, expressions(v) if isinstance(v, list) else v] for k, op, v, _ in nodes]


ECONOMIC_GROUPS = {"buildings", "zones", "districts"}
# Construction and eligibility fields supplement the common enclosing guards.
ECONOMIC_GATES = {"can_build", "owner_type", "planet_limit", "empire_limit", "district_limit",
                  "min_for_deposits_on_planet", "max_for_deposits_on_planet", "destroy_trigger"}
ECONOMIC_OTHER = set("""
additional_ai_weight ai_estimate_without_unemployment ai_resource_production ai_weight ai_weight_coefficient
auto_generate_description base_buildtime base_cap_amount building_sets can_be_disabled can_be_ruined can_demolish
capital capital_tier category convert_to country_modifier custom_storm_ai_weight custom_tooltip desc
exempt_from_ai_planet_specialization icon inline_script is_essential on_built on_destroy on_enabled on_queued
on_repaired on_unqueued planet_modifier planetary_ftl_inhibitor position_priority resources ruined_icon show_in_tech
show_tech_unlock_if skip_automation_upgrading system_modifier triggered_country_modifier triggered_desc
triggered_planet_modifier triggered_planet_pop_group_modifier_for_species upgrades ai_priority excluded_building_sets
included_building_sets included_buildings max_buildings max_buildings_planet_class swap_type swap_type_weight
triggered_buildings triggered_district_planet_modifier zone_sets conversion_ratio default_starting_district
expansion_planner expansion_planner_type gridbox is_uncapped overlay_icon shared_capacity_modifier show_on_uncolonized
triggered_flavor_desc triggered_name zone_slots
""".split())
ECONOMIC_KNOWN = GUARDS | ECONOMIC_GATES | ECONOMIC_OTHER


def refs(parsed, manifest, ids, interested_calls=None, caller_files=None, event_sources=None):
    references = defaultdict(list)
    calls = defaultdict(list)
    conditions, parameterized = {}, []
    symbols = set()
    for file in manifest["sources"]:
        parts = PurePosixPath(file).parts
        if parts[0] == "common" and parts[1] in HELPERS:
            if parts[1] == "inline_scripts":
                symbols.add(file[len("common/inline_scripts/"):-4])
            else:
                symbols.update(n[0] for n in read_json(parsed / "sources" / (file + ".json.gz")))
    for file in manifest["sources"]:
        if caller_files is not None and file not in caller_files:
            continue
        parts = PurePosixPath(file).parts
        group = parts[1] if parts[0] == "common" else parts[0]
        items = read_json(parsed / "sources" / (file + ".json.gz"))
        if group == "inline_scripts":
            items = [[file[len("common/inline_scripts/"):-4], "=", items, 1]]
        for obj in items:
            name = obj[0]
            identity = {"events": "id", "anomalies": "name", "special_projects": "key"}.get(group)
            if identity:
                name = next((c[2] for c in children(obj) if c[0] == identity and isinstance(c[2], str)), name)
            def evidence(n, ancestors):
                guards = []
                adjacent = []
                uncertain = []
                if group == "scripted_triggers":
                    address = f"{file}:{obj[3]}:predicate"
                    if address not in conditions:
                        conditions[address] = expressions([obj])
                    guards.append(address)
                for level, ancestor in enumerate(ancestors):
                    following = ancestors[level + 1] if level + 1 < len(ancestors) else None
                    # An else branch inherits the negation of the preceding if/else_if limits.
                    previous = []
                    if following and following[0] in ("else", "else_if"):
                        for sibling in children(ancestor):
                            if sibling is following:
                                break
                            if sibling[0] == "if":
                                previous = []
                            if sibling[0] in ("if", "else_if"):
                                previous.extend(c for c in children(sibling) if c[0] == "limit")
                            else:
                                previous = []
                    if previous:
                        address = f"{file}:{following[3]}:prior_limits_false"
                        conditions[address] = [["NOT", "=", expressions([limit])] for limit in previous]
                        if address not in guards:
                            guards.append(address)
                    for guard in children(ancestor):
                        economic = level == 0 and group in ECONOMIC_GROUPS
                        unknown_field = economic and guard[0] not in ECONOMIC_KNOWN
                        if guard[0] in GUARDS or economic and guard[0] in ECONOMIC_GATES or unknown_field:
                            address = f"{file}:{guard[3]}:{guard[0]}"
                            body = expressions([guard])
                            if address in conditions and conditions[address] != body:
                                address += ":" + digest(body)[:12]
                            conditions[address] = body
                            if address not in guards:
                                guards.append(address)
                            if unknown_field:
                                uncertain.append((guard[0], address, guard[3]))
                            if (guard[0] in CONCORDANCE_GUARDS and isinstance(guard[2], list)
                                    and guard is not following and guard is not n):
                                adjacent.append(address)
                return dict(file=file, object=name, line=n[3], path=[a[0] for a in ancestors],
                            conditions=guards, adjacent=adjacent, unknown_requirements=uncertain)
            for node, ancestors in walk(children(obj), (obj,)):
                key, _, val, line = node
                parent = ancestors[-1][0]
                if event_sources is not None and isinstance(val, str) and re.fullmatch(r"[\w]+\.\d+", val):
                    # Weighted anomaly outcomes, event dispatch and origin callbacks.
                    is_dispatch = key == "id" and len(ancestors) > 1 and parent.endswith("_event")
                    outcome = group == "anomalies" and any(a[0] == "on_success" for a in ancestors)
                    if is_dispatch or outcome:
                        event_sources[val].append(dict(operation=key, **evidence(node, ancestors)))
                operation = parent if key == "type" and parent in ("add_blocker", "count_deposits") or not key else key
                if isinstance(val, str) and val in ids:
                    references[val].append(dict(operation=operation, **evidence(node, ancestors)))
                elif operation in OPERATIONS and isinstance(val, str) and "$" in val:
                    parameterized.append(dict(operation=operation, parameter=val, **evidence(node, ancestors)))
                if key == "inline_script" or key in symbols:
                    inline = key == "inline_script"
                    target = next((c[2] for c in children(node) if c[0] == "script"), val) if inline else key
                    if isinstance(target, str) and target in symbols:
                        args = {c[0]: c[2] for c in children(node) if c[0] != "script" and isinstance(c[2], str)}
                        calls[target].append((group, name, file, line, tuple(a[0] for a in ancestors), args,
                                              val if isinstance(val, str) else None))
                        if interested_calls is not None and target in interested_calls:
                            interested_calls[target].append(evidence(node, ancestors))
    return references, calls, conditions, parameterized


PARAMETER = re.compile(r"\$([\w]+)(?:\|([^$]*))?\$")


def bind_operations(operations, calls, ids):
    resolved, unknown = defaultdict(list), []
    for op in operations:
        pending = [(op["object"], op["parameter"], [], frozenset())]
        while pending:
            target, template, path, seen = pending.pop()
            callers = calls.get(target, [])
            if not callers or (target, template) in seen:
                unknown.append(dict(**op, argument=template, callers=path))
                continue
            for _, caller, file, line, scope, args, _ in callers:
                value = PARAMETER.sub(lambda m: args.get(m[1], m[2] if m[2] is not None else m[0]), template)
                trace = [*path, dict(file=file, object=caller, line=line, path=scope, arguments=args)]
                missing = any(m[1] not in args and m[2] is None for m in PARAMETER.finditer(template))
                if missing:
                    unknown.append(dict(**op, argument=value, callers=trace))
                elif value in ids:
                    resolved[value].append(dict(**op, callers=trace))
                elif PARAMETER.search(value):
                    pending.append((caller, value, trace, seen | {(target, template)}))
                else:
                    unknown.append(dict(**op, argument=value, callers=trace))
    return resolved, unknown


def consumers(obj, calls):
    """Trace helper use up to its terminal building, district or specialization."""
    found = []
    queue = [(obj, (), frozenset({obj}))]
    while queue:
        symbol, chain, seen = queue.pop()
        for group, name, file, line, path, args, value in calls.get(symbol, []):
            edge = dict(object=name, file=file, line=line, path=path, value=value)
            if args:
                edge["inline"] = args
            trace = (*chain, edge)
            if group in ("buildings", "districts", "zones"):
                found.append(trace)
            elif group in HELPERS and name not in seen:
                queue.append((name, trace, seen | {name}))
    return found


def economic_uses(references, calls):
    """Propagate deposit tests through helper names to actual economic callers."""
    result = {}
    for key, rows in references.items():
        seeds = {r["object"] for r in rows if r["operation"] in ("has_deposit", "is_deposit_type", "count_deposits")}
        pending, seen, edges = list(seeds), set(seeds), set()
        while pending:
            symbol = pending.pop()
            for group, name, file, _, path, args, value in calls.get(symbol, []):
                if group in ("buildings", "districts", "zones"):
                    edges.add((file, name, symbol, path, value or "", tuple(sorted(args.items()))))
                elif group in HELPERS and name not in seen:
                    seen.add(name)
                    pending.append(name)
        if edges:
            result[key] = sorted(edges)
    return result


def ref_index(references):
    counts = Counter((key, r["file"], r["object"], r["operation"], tuple(r["path"])) for key, rows in references.items()
                     for r in rows if r["operation"] in OPERATIONS)
    return [list(k[:-1]) + [list(k[-1]), n] for k, n in sorted(counts.items())]

