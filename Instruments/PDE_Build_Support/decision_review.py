"""Compare evidence per editable PDE decision, independently of source line movement."""
from collections import defaultdict
import json

from review_facts import CLEARING, ECONOMY, EFFECTS, GRANTS, METADATA, PLACEMENT, group


def encoded(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def unit(deposit, aspect):
    return deposit + "/" + aspect


def suggestions(data, decisions, inventory, compare_effects=False):
    found = defaultdict(list)
    for use in data["uses"]:
        if use["operation"] not in GRANTS:
            continue
        for row in (use, *use.get("via", [])):
            file = row["file"]
            origin = (group(file) == "governments" and row["object"].startswith("origin_")) or "origin_events" in file
            anomaly = group(file) == "anomalies" or "anomaly_events" in file
            for match, section in ((anomaly, "cdpd_section_event_deposits_anomalies"), (origin, "cdpd_section_origins")):
                if match:
                    evidence = {k: row[k] for k in ("file", "object", "line", "path")}
                    evidence["operation"] = use["operation"]
                    if evidence not in found[section]:
                        found[section].append(evidence)
    fields = data["fields"]
    for match, section, reason in ((data["blocker"], "cdpd_section_blockers", "blocker category"),
                                  ("station" in fields, "cdpd_section_orbital_deposits", fields.get("station"))):
        if match:
            found[section].append(dict(**data["source"], reason=reason))
    # Exact matches offer precedents for an unclassified ID.
    effects = {k: v for k, v in fields.items() if k in EFFECTS}
    if effects and compare_effects:
        examples = defaultdict(list)
        for key, choice in decisions.items():
            other = inventory.get(key, {})
            if other.get("blocker") != data["blocker"] or other.get("source") == data["source"]:
                continue
            if {k: v for k, v in other.get("fields", {}).items() if k in EFFECTS} == effects:
                for section in choice["sections"]:
                    examples[section["screen"]].append(dict(deposit=key, **other["source"]))
        for section, matches in examples.items():
            if section:
                found[section].append(dict(matching_effects=effects, examples=matches))
    rows = [dict(section=section, evidence=evidence) for section, evidence in sorted(found.items())]
    if {"cdpd_section_event_deposits_anomalies", "cdpd_section_origins"} <= found.keys():
        for row in rows:
            if row["section"] == "cdpd_section_event_deposits_anomalies":
                row["priority"] = "Anomaly takes precedence for event deposits; retain origin as additional evidence."
    return rows


def identity(row, legacy):
    def site(r):
        path = tuple("?" if legacy and p.endswith("?") else p for p in r["path"])
        return r["file"], r["object"], path, r.get("helper")
    return row["operation"], site(row), tuple(site(edge) for edge in row.get("via", []))


def normalized(value, legacy):
    if isinstance(value, list):
        return [normalized(v, legacy) for v in value]
    if not isinstance(value, dict):
        return value
    skip = {"line", "conditions", "value", "unknown_requirements", "predicates"} if legacy else {"line", "adjacent"}
    result = {k: normalized(v, legacy) for k, v in value.items() if k not in skip}
    if legacy and "path" in result:
        result["path"] = ["?" if s.endswith("?") else s for s in result["path"]]
    return result


def changed_predicates(before, after):
    if "predicates" not in before:
        return {}
    old, new = before["predicates"], after["predicates"]
    delta = {k for k in old.keys() | new.keys() if old.get(k, {}).get("expression") != new.get(k, {}).get("expression")}
    parents = defaultdict(set)
    for graph in (old, new):
        for name, node in graph.items():
            for callee in node["calls"]:
                parents[callee].add(name)
    affected = defaultdict(set)
    for key in delta:
        pending = [key]
        while pending:
            name = pending.pop()
            if key not in affected[name]:
                affected[name].add(key)
                pending.extend(parents[name])
    return {name: {key: dict(before=old.get(key), after=new.get(key)) for key in sorted(keys)}
            for name, keys in affected.items()}


def use_changes(before, after, legacy, predicates):
    def indexed(rows):
        by_site = defaultdict(list)
        for row in rows:
            if legacy and row.get("indirect") and group(row["via"][-1]["file"]) not in ECONOMY:
                continue
            by_site[identity(row, legacy)].append(row)
        return by_site
    old, new = indexed(before), indexed(after)
    for site in sorted(old.keys() | new.keys()):
        left, right = old[site], new[site]
        def comparable(rows):
            return sorted(encoded(normalized(r, legacy)) for r in rows)
        deps = {}
        for row in left + right:
            for edge in (row, *row.get("via", ())):
                for symbol in edge.get("predicates", ()):
                    deps.update(predicates.get(symbol, {}))
        if deps or comparable(left) != comparable(right):
            yield left, right, deps


def classify_use(use):
    op = use["operation"]
    if op in GRANTS:
        return ("acquisition",)
    if op in ("terraforming_swap_types", "blocker_swap_types"):
        return ("placement",)
    if op == "remove_deposit":
        return ("removal",)
    return ("add_tip", "remove_tip")


def compare(before, after, decisions):
    old, new = before["review_facts"], after["review_facts"]
    predicates = changed_predicates(before, after)
    legacy = before.get("review_coverage") == "legacy-sibling-guards"
    result = {}
    def record(key, aspect, change):
        result.setdefault(unit(key, aspect), []).append(change)
    for key in sorted(old.keys() | new.keys()):
        prev, now = old.get(key), new.get(key)
        if prev is None or now is None:
            record(key, "inventory", dict(subject="deposit", before=prev, after=now,
                                          candidates=suggestions(now, decisions, new, compare_effects=True) if now else []))
        else:
            for field in sorted(prev["fields"].keys() | now["fields"].keys()):
                a, b = prev["fields"].get(field), now["fields"].get(field)
                if a == b or field in METADATA or field not in EFFECTS | PLACEMENT | CLEARING | {"category"}:
                    continue
                aspects = ("effects",) if field in EFFECTS else ("placement",) if field in PLACEMENT else ("removal",)
                if field == "category":
                    aspects = ("classification",)
                for aspect in aspects:
                    record(key, aspect, dict(subject=field, before=a, after=b, old_source=prev["source"], source=now["source"]))
            if prev["blocker"] != now["blocker"]:
                record(key, "action", dict(subject="category.blocker", before=prev["blocker"], after=now["blocker"],
                                           source=now["source"], old_source=prev["source"]))
            for a, b, deps in use_changes(prev["uses"], now["uses"], legacy, predicates):
                for aspect in classify_use((a or b)[0]):
                    if aspect == "add_tip" and key in decisions and decisions[key]["manual_placement"] is None:
                        continue
                    change = dict(subject="vanilla use", before=a, after=b)
                    if deps:
                        change["predicates"] = deps
                    if legacy and a and b:
                        change["coverage"] = "Only adjacent guards are comparable in 4.6.0."
                    record(key, aspect, change)
            if unit(key, "acquisition") in result:
                result[unit(key, "acquisition")].append(dict(subject="classification candidates",
                        before=suggestions(prev, decisions, old), after=suggestions(now, decisions, new)))
        if now and now["blocker"] is None and (not prev or prev["blocker"] is not None
                                               or prev["fields"].get("category") != now["fields"].get("category")):
            record(key, "action", dict(subject="category.blocker", before=prev and prev["blocker"], after=None,
                   source=now["source"], category=now["fields"].get("category"),
                   conclusion="The category definition is missing; the placement command is unknown."))
        for construct in sorted(set((prev or {}).get("unknown", {})) | set((now or {}).get("unknown", {}))):
            a = (prev or {}).get("unknown", {}).get(construct, [])
            b = (now or {}).get("unknown", {}).get(construct, [])
            if a != b:
                record(key, "unknown/" + construct, dict(subject=construct, before=a, after=b,
                       source=(now or prev)["source"], conclusion="Cannot determine the direct effect or its tooltip wording."))
        old_uses, new_uses = (prev or {}).get("unrecognized_uses", {}), (now or {}).get("unrecognized_uses", {})
        for op in sorted(old_uses.keys() | new_uses.keys()):
            a, b = old_uses.get(op, []), new_uses.get(op, [])
            if sorted(map(encoded, normalized(a, False))) != sorted(map(encoded, normalized(b, False))):
                record(key, "unrecognized_use/" + op, dict(subject=op, before=a, after=b,
                       conclusion="Cannot tell whether this operation grants, removes or tests the deposit."))
        old_gates, new_gates = (prev or {}).get("unknown_requirements", {}), (now or {}).get("unknown_requirements", {})
        for field in sorted(old_gates.keys() | new_gates.keys()):
            a, b = old_gates.get(field, []), new_gates.get(field, [])
            if sorted(map(encoded, normalized(a, False))) != sorted(map(encoded, normalized(b, False))):
                record(key, "unknown_requirement/" + field, dict(subject=field, before=a, after=b,
                       conclusion="Cannot determine how this field affects the consumer's availability."))
    return result


def questions(deltas, decisions, facts, bases):
    groups = {}
    for name, changes in sorted(deltas.items()):
        key, aspect = name.split("/", 1)
        # Merge the same question about both tooltips, or equivalent unsupported
        # expressions across deposits. Preserve individual review targets.
        if aspect.startswith("unknown/"):
            token = (aspect, bases[name], encoded([{k: v for k, v in c.items() if k != "source"} for c in changes]))
        elif aspect.startswith("unrecognized_use/"):
            def meaning(rows):
                return sorted({(group(row["file"]), tuple(row["path"][1:]),
                               tuple(s.replace(key, "$DEPOSIT$") for s in row["conditions"])) for row in rows})
            token = (aspect, bases[name], encoded([(meaning(c["before"]), meaning(c["after"])) for c in changes]))
        elif aspect.startswith("unknown_requirement/"):
            token = (aspect, bases[name], encoded([sorted({(group(r["file"]), r["expression"].replace(key, "$DEPOSIT$"))
                       for r in changes[0][side]}) for side in ("before", "after")]))
        else:
            token = (key, bases[name], "tooltips" if aspect in ("add_tip", "remove_tip") else aspect, encoded(changes))
        if token not in groups:
            groups[token] = dict(targets=[], basis=bases[name], changes=changes, current_decisions={}, sources={})
        q = groups[token]
        q["targets"].append(name)
        if aspect.startswith(("unrecognized_use/", "unknown_requirement/")):
            q.setdefault("occurrences", {})[key] = changes
        choice = decisions.get(key)
        q["current_decisions"][key] = choice
        if key in facts:
            q["sources"][key] = facts[key]["source"]
    return list(groups.values())
