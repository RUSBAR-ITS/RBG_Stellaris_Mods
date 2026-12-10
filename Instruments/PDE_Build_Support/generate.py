"""Generate PDE from the current parser snapshot and persistent editorial rules."""
from collections import Counter, defaultdict
from decimal import InvalidOperation
import json
from hashlib import sha256
import re
import shutil

from analysis import OPERATIONS, bind_operations, consumers, digest, economic_uses, game_data, ref_index, refs
from menu import menus, records, write
from prepare import HERE, ROOT, read_json, write_json
from properties import formatter
from review import INITIAL, STATE, build_review, read_state, snapshot_path
from review_facts import EFFECTS, checked_removal_suffixes, choices, collect, field_expression, unsupported
from review_report import write_views

RULES = HERE / "rules"
BASELINE = HERE / INITIAL
PROPERTY_FIELDS = EFFECTS
APPROVED_RELEASE = (2, 2, 1)


def rule(name):
    return read_json(RULES / (name + ".json"))


def authored_assets(candidate):
    mod = ROOT / "PDE"
    for folder in ("gfx", "interface", "common/decisions", "common/inline_scripts/cdpd/menu", "common/scripted_loc"):
        shutil.copytree(mod / folder, candidate / folder)
    for file in ("thumbnail.png", "common/scripted_triggers/cdpd_access_triggers.txt"):
        dest = candidate / file
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(mod / file, dest)
    descriptor = (mod / "descriptor.mod").read_text("utf8")
    pattern = r'(?m)^version="(\d+)\.(\d+)\.(\d+)"$'
    def next_version(match):
        major, minor, patch = map(int, match.groups())
        version = max(APPROVED_RELEASE, (major, minor, patch + 1))
        return 'version="{}.{}.{}"'.format(*version)

    updated, count = re.subn(pattern, next_version, descriptor)
    if count != 1:
        raise ValueError("Expected a single X.Y.Z release version in PDE/descriptor.mod")
    write(candidate / "descriptor.mod", updated)


def reference_map(rows):
    return {(i, f, obj, op, tuple(scope)): value for i, f, obj, op, scope, value in rows}


def align_legacy_scopes(before, after):
    # The old concordance retained only "?" for nullable scopes. Recover a name only on a unique match.
    for key in list(before):
        if "?" not in key[-1]:
            continue
        candidates = [other for other in after if other[:4] == key[:4] and len(other[-1]) == len(key[-1])
                      and all(a == b or a == "?" and b.endswith("?") for a, b in zip(key[-1], other[-1]))]
        if len(candidates) == 1 and candidates[0] not in before:
            before[candidates[0]] = before.pop(key)


def changes(old, new):
    before, after = Counter(reference_map(old)), Counter(reference_map(new))
    align_legacy_scopes(before, after)
    def rows(diff):
        return [dict(id=k[0], file=k[1], object=k[2], operation=k[3], path=k[4], count=v) for k, v in sorted(diff.items())]
    return {"added": rows(after - before), "removed": rows(before - after)}


def condition_index(references, guards, field):
    values = defaultdict(set)
    for key, rows in references.items():
        for r in rows:
            if r["operation"] in OPERATIONS:
                identity = key, r["file"], r["object"], r["operation"], tuple(r["path"])
                values[identity].add(digest([guards[a] for a in r[field]]))
    return [[*key[:-1], list(key[-1]), sorted(value)] for key, value in sorted(values.items())]


def condition_changes(before, after):
    old, new = reference_map(before), reference_map(after)
    align_legacy_scopes(old, new)
    return [dict(id=k[0], file=k[1], object=k[2], operation=k[3], path=k[4],
                 before=old[k], after=new[k]) for k in sorted(old.keys() & new.keys()) if old[k] != new[k]]


def external_notes(parsed, references, calls, conditions, report):
    notes = {k: [v] for k, v in rule("external_wording").items()}
    checks = []
    for policy in rule("external_checks"):
        key, obj = policy["deposit"], policy["object"]
        owners = {obj, *policy.get("also", [])}
        operation = policy.get("operation", "has_deposit")
        evidence = [r for r in references.get(key, []) if r["object"] in owners and r["operation"] == operation
                    and r["path"][1:] in policy["paths"]]
        def has_path(nodes, path):
            return any(k == path[0] and op == ("=" if k else "") and (v == path[1] if len(path) == 2 else
                       isinstance(v, list) and has_path(v, path[1:])) for k, op, v, _ in nodes)
        for required in policy.get("requires", []):
            matched = []
            for e in evidence:
                document = read_json(parsed / "sources" / (e["file"] + ".json.gz"))
                body = next(n[2] for n in document if n[0] == e["object"])
                if has_path(body, required):
                    matched.append(e)
            evidence = matched
        if owners != {e["object"] for e in evidence}:
            evidence = []
        if evidence and "consumers" in policy:
            paths = consumers(obj, calls)
            scope = tuple(policy.get("consumer_path", ["potential"]))
            paths = [p for p in paths if p[0]["value"] == "yes" and p[0]["path"][1:] == scope]
            if not set(policy["consumers"]) <= {edge["object"] for path in paths for edge in path}:
                evidence = []
            else:
                evidence = [dict(e, consumers=paths) for e in evidence]
        if evidence:
            notes.setdefault(key, []).append(policy["wording"])
        if not evidence:
            report["decisions"].append(dict(id=key, object=obj, decision="Review changed external requirement"))
        checks.append(dict(id=key, object=obj, evidence=evidence))
    report["external_checks"] = checks
    return notes


def localization(candidate, parsed, fields, local, shared, notes, all_ids, addable, screens, problems, unknown):
    removal_suffixes = checked_removal_suffixes(rule, notes)
    dictionaries = {lang: read_json(parsed / (lang + ".json.gz")) for lang in ("english", "russian")}
    keys = set.intersection(*(set(entries) for entries in dictionaries.values()))
    orbital = {key for key, value in fields.items() if any(f.k == "station" for f in value)}
    previews = {}
    missing = {}
    renderers = {lang: formatter(keys, shared, local, orbital, notes,
                                 rule("phrases_russian") if lang == "russian" else {}, rule("tooltip_terms"))
                 for lang in dictionaries}
    for render in renderers.values():
        for key, items in fields.items():
            if key in ("d_buzzing_plains", "d_deep_sinkhole", "d_titanic_life_blocker"):
                continue
            for node in items:
                if node.k not in PROPERTY_FIELDS:
                    continue
                try:
                    render(key, [node])
                except (KeyError, ValueError, InvalidOperation, TypeError) as exc:
                    fact = (f"{node.k}/{exc}", field_expression(node))
                    if fact not in unknown[key]:
                        unknown[key].append(fact)
    for lang, dictionary in dictionaries.items():
        loc = rule("localization_" + lang)
        render = renderers[lang]
        deposits = dict(loc["fixed"])
        properties = {}
        lang_previews = {}
        variants = {key: {i: pat["text"] for pat in template["exceptions"] for i in pat["members"]}
                    for key, template in loc["templates"].items()}
        for slug in sorted(all_ids):
            key = "d_" + slug
            for mode in (("add", "remove") if slug in addable else ("remove",)):
                for kind in ("label", "tip"):
                    name = mode + "_" + kind
                    value = variants[name].get(slug, loc["templates"][name]["default"]).replace("{id}", slug)
                    if name == "remove_tip":
                        value += removal_suffixes.get(slug, "")
                    deposits["cdpd_" + mode + "_" + slug + "_" + kind] = value
            pilots = {"buzzing_plains": None, "deep_sinkhole": "cdpd_deep_sinkhole_properties",
                      "titanic_life_blocker": "cdpd_titanic_life_shared"}
            if slug in pilots:
                lang_previews[slug] = pilots[slug]
                continue
            if unknown.get(key):
                continue
            nodes = [f for f in fields[key] if f.k in PROPERTY_FIELDS]
            sections, extra = render(key, nodes)
            prefix = "cdpd_" + slug
            name = prefix + "_properties"
            properties[name] = r"\n".join(sections)
            if slug in addable and extra:
                if extra != sections:
                    name = prefix + "_additional"
                    properties[name] = r"\n".join(extra)
                lang_previews[slug] = name
        if previews and previews != lang_previews:
            raise ValueError("Languages disagree on the placement preview structure")
        previews = lang_previews
        deposits.update(sorted(properties.items()))
        panel = dict(loc["panel"])
        for template, members in loc["panel_formats"].items():
            for member in members:
                if member in screens:
                    panel[member + "_panel"] = template.replace("{label}", member + "_label")
        groups = {"deposits": deposits, "menu": loc["menu"], "panel": panel}
        provided = set(dictionary).union(*(items.keys() for items in groups.values()))
        missing[lang] = {}
        for group, entries in groups.items():
            for key, value in entries.items():
                for ref in re.findall(r"\$([\w.-]+)\$", value):
                    if ref not in provided:
                        missing[lang].setdefault(ref, []).append(key)
                for variable in re.findall(r"\$(@\w+)\|[^$]+\$", value):
                    if variable not in shared:
                        missing[lang].setdefault(variable, []).append(key)
            lines = [f"l_{lang}:", *(f' {k}: "{v}"' for k, v in entries.items())]
            write(candidate / f"localisation/{lang}/cdpd_{group}_l_{lang}.yml", "\n".join(lines), bom=True)
    problems["missing_localization_references"] = missing
    return previews


def generate(parsed, run, baseline=None, state=STATE):
    manifest = read_json(parsed / "manifest.json")
    fields, locations, local, shared, classes, categories, values = game_data(parsed)
    summary = {key: {k: digest(v) for k, v in item.items()} for key, item in values.items()}
    event_sources = defaultdict(list)
    references, calls, guards, dynamic = refs(parsed, manifest, set(fields), event_sources=event_sources)
    bound, unknown = bind_operations(dynamic, calls, set(fields))
    index = ref_index(references)
    ledger = read_state(state)
    previous = read_json(baseline or snapshot_path(state, ledger["accepted"]))
    if "review_facts" not in previous:
        if previous == read_json(HERE / "tests/fixtures/pde_2.1.2_game_4.6.0.json.gz"):
            previous = read_json(BASELINE)
        else:
            raise ValueError("This diagnostic snapshot lacks readable evidence. Replay its parser JSON first.")
    original = previous["definitions"]
    report = dict(game=manifest["version"], baseline=previous["version"], parser_limitations=manifest["limitations"],
                  added=sorted(fields.keys() - original.keys()), removed=sorted(original.keys() - fields.keys()),
                  changed_definitions={}, changed_references=changes(previous["references"], index), decisions=[])
    for key in sorted(original.keys() & fields.keys()):
        changed = sorted(k for k in original[key].keys() | summary[key].keys() if original[key].get(k) != summary[key].get(k))
        if changed:
            report["changed_definitions"][key] = dict(**locations[key], fields=changed)
    catalogs = rule("catalog")
    ruled = {"d_" + slug for members in catalogs.values() for slug in members}
    for key in sorted(fields.keys() - ruled - {"d_null_deposit"}):
        report["decisions"].append(dict(id=key, **locations[key], decision="Classify, assign menu and placement/removal rules"))
    catalogs = {part: [s for s in members if "d_" + s in fields] for part, members in catalogs.items()}
    all_ids = {s for members in catalogs.values() for s in members}
    policies = rule("placement")
    placement = {s: policies["conditions"][i] for s, i in policies["assignments"].items() if s in all_ids}
    for s, expr in placement.items():
        for world in re.findall(r"\bis_planet_class = (pc_\w+)", expr):
            if world not in classes:
                report["decisions"].append(dict(id="d_" + s, **locations["d_" + s], decision="Review missing body class " + world))
    candidate = run / "building" / "PDE"
    authored_assets(candidate)
    screens = rule("screens")
    notes = external_notes(parsed, references, calls, guards, report)
    limitations = unsupported(fields, values)
    previews = localization(candidate, parsed, fields, local, shared, notes, all_ids, placement, screens, report, limitations)
    actions, effects = {}, [(RULES / "action_header.txt").read_text("utf8").strip()]
    exceptions = rule("actions")
    visibility = [(RULES / "placement_header.txt").read_text("utf8").strip()]
    missing_categories = []
    for slug, condition in placement.items():
        visibility.append(f"cdpd_add_{slug}_visible = {{\n{condition}\n}}")
    for slug in sorted(all_ids):
        key = "d_" + slug
        if slug in placement:
            category = next((f.v for f in fields[key] if f.k == "category"), None)
            if category is not None and category not in categories:
                missing_categories.append(dict(id=key, category=category, **locations[key]))
            actions[slug] = "add_blocker = { type = " + key + " blocked_deposit = none }" if categories.get(category) else "add_deposit = " + key
            body = exceptions.get("add_" + slug, "\t{PLACE}").replace("{PLACE}", actions[slug])
            effects.append(f"cdpd_add_{slug} = {{\n{body}\n}}")
        remove = "cdpd_remove_instance = { DEPOSIT = " + key + " }"
        body = exceptions.get("remove_" + slug, "\t{REMOVE}").replace("{REMOVE}", remove)
        effects.append(f"cdpd_remove_{slug} = {{\n{body}\n}}")
        visibility.append(f"cdpd_remove_{slug}_visible = {{\n\thas_deposit = {key}\n}}")
    write(candidate / "common/scripted_effects/cdpd_deposit_effects.txt", "\n\n".join(effects))
    write(candidate / "common/scripted_triggers/cdpd_placement_triggers.txt", "\n\n".join(visibility))
    records(candidate, catalogs, actions, previews)
    menus(candidate, screens, catalogs, placement, all_ids, RULES)
    report["counts"] = dict(definitions=len(fields), add=len(actions), remove=len(all_ids), screens=len(screens))
    report["parameterized_operations"] = dict(templates=len(dynamic), resolved=sum(map(len, bound.values())),
                                              unresolved=len(unknown), examples=unknown[:3])
    guarded = condition_index(references, guards, "conditions")
    if "guarded" in previous:
        changed_guards = condition_changes(previous["guarded"], guarded)
    else:
        changed_guards = condition_changes(previous["adjacent"], condition_index(references, guards, "adjacent"))
        report["baseline_limitations"] = ["The 4.6.0 concordance retained sibling guards and shortened optional scopes "
            "such as colony? to '?'. Full enclosing conditions and prerequisites are available from this snapshot onward."]
    report["changed_condition_details"] = changed_guards
    report["changed_reference_conditions"] = sorted({r["id"] for r in changed_guards})
    reviewed = {(entry["id"], row["object"]) for entry in report["external_checks"] for row in entry["evidence"]}
    seen = set()
    for row in report["changed_references"]["added"] + report["changed_references"]["removed"] + changed_guards:
        key = row["id"], row["object"], row["file"]
        if key[:2] not in reviewed and key not in seen:
            report["decisions"].append(dict(id=key[0], object=key[1], file=key[2],
                                           decision="Review whether the changed vanilla use needs editorial wording"))
            seen.add(key)
    write_json(run / "evidence.json.gz", dict(references=references, conditions=guards, bound=bound, unresolved=unknown))
    economic = economic_uses(references, calls)
    if "economic_consumers" in previous:
        report["changed_economic_consumers"] = [key for key in sorted(previous["economic_consumers"].keys() | economic.keys())
                if digest(previous["economic_consumers"].get(key)) != digest(economic.get(key))]
    snapshot = dict(version=manifest["version"], definitions=summary, references=index,
                    guarded=guarded, economic_consumers=economic)
    facts, predicates = collect(parsed, manifest, values, locations, categories, references, calls, guards, bound, event_sources)
    for key, problems in limitations.items():
        for construct, expr in problems:
            facts[key].setdefault("unknown", {}).setdefault(construct, []).append(expr)
    snapshot["review_facts"] = facts
    snapshot["predicates"] = predicates
    write_json(run / "snapshot.json.gz", snapshot)
    review = build_review(snapshot, previous, choices(rule, notes, actions), state, ledger, override=baseline is not None)
    review["parser_limitations"] = manifest["limitations"]
    review["unresolved_parameters"] = [dict(file=r["file"], line=r["line"], object=r["object"],
        operation=r["operation"], argument=r["argument"], scope=r["path"], callers=r["callers"],
        conclusion="The deposit ID cannot be determined for this call.") for r in unknown]
    review["snapshot"] = sha256((run / "snapshot.json.gz").read_bytes()).hexdigest()
    (run / "decision_review.json").write_text(json.dumps(review, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
    write_views(run, review, rule)
    report["decision_review"] = dict(file="decision_review.json", open_questions=len(review["questions"]))
    report["missing_categories"] = missing_categories
    write_report(run, report)
    if missing_categories:
        raise ValueError("Unknown placement category. See decision_review.json; the candidate was not published.")
    if any(key.removeprefix("d_") in all_ids and items for key, items in limitations.items()):
        raise ValueError("Incomplete tooltip evidence. See decision_review.json; the candidate was not published.")
    candidate.rename(run / "PDE")
    candidate.parent.rmdir()
    print(report["game"], report["counts"], flush=True)


def write_report(run, report):
    (run / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf8")

