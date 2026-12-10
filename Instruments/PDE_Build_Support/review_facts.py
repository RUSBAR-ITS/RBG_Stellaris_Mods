"""Readable vanilla evidence and the editorial choices that depend on it."""
from collections import defaultdict
from pathlib import PurePosixPath

from analysis import ECONOMIC_GROUPS, HELPERS, OPERATIONS, expressions, refs
from prepare import read_json


EFFECTS = {"resources", "custom_tooltip", "planet_modifier", "habitat_modifier", "country_modifier",
           "triggered_planet_modifier", "triggered_planet_pop_group_modifier_for_species"}
PLACEMENT = {"is_for_colonizable", "potential", "station", "should_swap_deposit_on_terraforming",
             "terraforming_swap_types", "blocker_swap_types", "all_blocker_swap_types",
             "use_weights_for_blocker_swap_types", "use_weights_for_terraforming_swap_types", "drop_weight"}
CLEARING = {"on_cleared", "prerequisites", "time", "can_be_cleared", "can_be_cleared_potential"}
METADATA = {"ai_weight", "icon", "custom_tooltip_short", "is_null", "use_for_min_max_adjustments"}
GRANTS = {"add_deposit", "add_blocker", "set_deposit", "init_effect_add_deposit"}
ECONOMY = ECONOMIC_GROUPS


def expression(nodes):
    parts = []
    for key, operator, value, *_ in nodes:
        body = "{ " + expression(value) + " }" if isinstance(value, list) else value
        parts.append(" ".join(part for part in (key, operator, body) if part))
    return " ".join(parts)


def group(file):
    parts = PurePosixPath(file).parts
    return parts[1] if parts[0] == "common" else parts[0]


def attach_predicates(parsed, manifest, facts, guards):
    """Index the actual scripted predicates referenced by requirements, including nested calls."""
    bodies, predicates = {}, {}
    for file in manifest["sources"]:
        if group(file) == "scripted_triggers":
            for node in read_json(parsed / "sources" / (file + ".json.gz")):
                if isinstance(node[2], list):
                    bodies[node[0]] = expressions(node[2])
                    predicates[node[0]] = dict(file=file, line=node[3])

    def symbols(nodes):
        result = set()
        for key, _, value in nodes:
            if key in predicates:
                result.add(key)
            if isinstance(value, list):
                result.update(symbols(value))
        return result

    used_by_expression = {}
    for nodes in guards.values():
        names = symbols(nodes)
        if names:
            used_by_expression[expression(nodes)] = names
    used = set()
    for data in facts.values():
        for use in data["uses"]:
            for row in (use, *use.get("via", ())):
                names = set()
                for guard in row.get("conditions", ()):
                    names.update(used_by_expression.get(guard, ()))
                if names:
                    row["predicates"] = sorted(names)
                    used.update(names)
    result = {}
    while used:
        name = used.pop()
        body = bodies[name]
        calls = symbols(body)
        result[name] = dict(**predicates[name], expression=expression(body), calls=sorted(calls))
        used.update(calls - result.keys())
    return dict(sorted(result.items()))


def readable(row, guards):
    result = {k: row[k] for k in ("file", "object", "line", "path")}
    for name in ("conditions", "adjacent"):
        result[name] = [expression(guards[a]) for a in row[name]]
    if row.get("unknown_requirements"):
        result["unknown_requirements"] = [dict(field=k, expression=expression(guards[a]), line=line)
                                          for k, a, line in row["unknown_requirements"]]
    return result


def helper_chains(symbol, calls, seen=frozenset()):
    if symbol in seen:
        return
    for kind, name, file, line, scope, args, value in calls.get(symbol, ()):
        edge = dict(file=file, object=name, line=line, path=list(scope), helper=symbol, arguments=args, value=value)
        if kind in HELPERS:
            for rest in helper_chains(name, calls, seen | {symbol}):
                yield [edge, *rest]
        else:
            yield [edge]


def event_provenance(start, incoming, guards):
    # Walk upstream once per event. Keep one witness chain for each actual source.
    pending = [(start, [])]
    seen = {start}
    while pending:
        name, trail = pending.pop()
        for row in incoming.get(name, ()):
            edge = dict(helper=name, **readable(row, guards))
            chain = [*trail, edge]
            if group(row["file"]) == "anomalies" or row["object"].startswith("origin_"):
                yield chain
            elif group(row["file"]) == "events" and row["object"] not in seen:
                seen.add(row["object"])
                pending.append((row["object"], chain))


def collect(parsed, manifest, values, locations, categories, references, calls, guards, bound, event_sources):
    facts = {}
    traces = {}
    interested = defaultdict(list)
    files = set()
    event_chains = {}
    argument_sites = {(file, caller, arg) for edges in calls.values() for _, caller, file, _, _, args, _ in edges
                      for arg in args}
    for key, fields in values.items():
        uses = []
        unrecognized = defaultdict(list)
        for row in [*references.get(key, ()), *bound.get(key, ())]:
            op = row["operation"]
            if op not in OPERATIONS:
                if (op != "icon" and not op.endswith("_flag") and not (op == "type" and row["path"][-1] == "parameters")
                        and (row["file"], row["object"], op) not in argument_sites):
                    unrecognized[op].append(dict(expression=f"{op} = {key}", **readable(row, guards)))
                continue
            use = dict(operation=op, **readable(row, guards))
            trail = []
            for caller in row.get("callers", ()):
                symbol = row["object"] if not trail else trail[-1]["object"]
                edge = dict(caller, path=list(caller["path"]), helper=symbol)
                trail.append(edge)
                interested[symbol]
                files.add(edge["file"])
            if trail:
                use["via"] = trail
            uses.append(use)
            pivot = trail[-1] if trail else row
            if group(pivot["file"]) not in HELPERS:
                continue
            name = pivot["object"]
            if name not in traces:
                traces[name] = list(helper_chains(name, calls))
            for chain in traces[name]:
                for edge in chain:
                    interested[edge["helper"]]
                    files.add(edge["file"])
                uses.append(dict(use, via=[*trail, *chain], indirect=True))
        for use in uses.copy():
            terminal = use.get("via", [use])[-1]
            if use["operation"] in GRANTS and group(terminal["file"]) == "events":
                event = terminal["object"]
                if event not in event_chains:
                    event_chains[event] = list(event_provenance(event, event_sources, guards))
                for chain in event_chains[event]:
                    uses.append(dict(use, via=[*use.get("via", []), *chain], indirect=True))
        cat = fields.get("category", [None])[0]
        facts[key] = dict(source=locations[key], fields=fields, blocker=False if cat is None else categories.get(cat),
                          uses=uses)
        if unrecognized:
            facts[key]["unrecognized_uses"] = dict(unrecognized)
    if interested:
        _, _, extra_guards, _ = refs(parsed, manifest, set(), interested, files)
        guards = {**guards, **extra_guards}
        lookup = {(symbol, row["file"], row["object"], row["line"], tuple(row["path"])): readable(row, extra_guards)
                  for symbol, rows in interested.items() for row in rows}
        for data in facts.values():
            for use in data["uses"]:
                for edge in use.get("via", ()):
                    item = lookup.get((edge["helper"], edge["file"], edge["object"], edge["line"], tuple(edge["path"])))
                    if item:
                        edge.update(item)
    for data in facts.values():
        unknown = defaultdict(list)
        for use in data["uses"]:
            for row in (use, *use.get("via", ())):
                for field in row.get("unknown_requirements", ()):
                    entry = dict(file=row["file"], object=row["object"], line=field["line"],
                                 path=[row["object"], field["field"]], expression=field["expression"])
                    if entry not in unknown[field["field"]]:
                        unknown[field["field"]].append(entry)
        if unknown:
            data["unknown_requirements"] = dict(unknown)
    return facts, attach_predicates(parsed, manifest, facts, guards)


def checked_removal_suffixes(rule, notes):
    return {p["deposit"].removeprefix("d_"): r"\n$" + p["removal_note"] + "$"
            for p in rule("external_checks")
            if "removal_note" in p and p["wording"] in notes.get(p["deposit"], ())}


def choices(rule, notes=None, placements=None):
    policies = rule("placement")
    actions = rule("actions")
    loc = rule("localization_russian")
    removal_suffixes = checked_removal_suffixes(rule, notes or {})
    screens = rule("screens")
    menu = loc["menu"]
    by_catalog = {catalog: screen for screen, definition in screens.items() for catalog in definition["catalogs"]}
    result = {}
    for catalog, members in rule("catalog").items():
        screen = by_catalog.get(catalog)
        for slug in members:
            info = result.setdefault("d_" + slug, {"sections": []})
            info["sections"].append(dict(catalog=catalog, screen=screen, label=menu.get(str(screen) + "_label")))
            index = policies["assignments"].get(slug)
            info["manual_placement"] = policies["conditions"][index].strip() if index is not None else None
            info["external_notes"] = (notes or {}).get("d_" + slug, [])
            for mode in ("add", "remove"):
                if mode == "add" and index is None:
                    info["add_action"] = None
                    continue
                token = "{PLACE}" if mode == "add" else "{REMOVE}"
                command = ((placements or {}).get(slug, token) if mode == "add"
                           else "cdpd_remove_instance = { DEPOSIT = d_" + slug + " }")
                info[mode + "_action"] = actions.get(mode + "_" + slug, token).replace(token, command).strip()
                template = loc["templates"][mode + "_tip"]
                tip = next((t["text"] for t in template["exceptions"] if slug in t["members"]), template["default"])
                tip = tip.replace("{id}", slug)
                if mode == "remove":
                    tip += removal_suffixes.get(slug, "")
                info[mode + "_tip"] = dict(key=f"cdpd_{mode}_{slug}_tip", template=tip,
                                          warnings={k: v for k, v in loc["fixed"].items()
                                                    if k.endswith("_warning") and "$" + k + "$" in tip})
    return result


def unsupported(fields, values):
    issues = defaultdict(list)
    for key, items in fields.items():
        for field in items:
            if field.k not in EFFECTS | PLACEMENT | CLEARING | METADATA | {"category"}:
                exprs = values[key].get(field.k)
                if exprs:
                    for expr in exprs:
                        fact = (field.k, f"{field.k} {field.operator} {expr}")
                        if fact not in issues[key]:
                            issues[key].append(fact)
                else:
                    issues[key].append((field.k, field_expression(field)))
            if field.k == "resources":
                for child in field.children:
                    if child.k not in {"category", "cost", "upkeep", "produces"}:
                        issues[key].append(("resources/" + child.k, field_expression(child)))
    return issues


def field_expression(field):
    value = field.v if field.v is not None else "{ " + " ".join(map(field_expression, field.children)) + " }"
    return f"{field.k} {field.operator} {value}" if field.k else str(value)
