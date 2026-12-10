"""Compare semantic facts with the last accepted inputs and retain evidence for decisions."""
from collections import defaultdict
from hashlib import sha256
import json
import re
from zipfile import ZipFile
from zlib import crc32
from inputs import HERE, decode, literal, load, rule, save
from job_sources import assignments, collect


def values(block, name):
    return [n[3] for n in assignments(block) if n[1] == name]


def words(items):
    return [word.strip('"') for value in items for word in
            ([value] if isinstance(value, str) else value[1]) if isinstance(word, str)]


def semantic(node):
    if isinstance(node, str):
        return node
    if node[0] == "=":
        return [node[1], node[2], semantic(node[3])]
    if node[0] == "tag":
        return [node[1], semantic(node[2])]
    return [semantic(n) for n in node[1]]


def asset_paths(node):
    if isinstance(node, str):
        path = node.strip('"')
        if path.lower().endswith(".dds"):
            yield path
    elif node[0] == "=":
        yield from asset_paths(node[1])
        yield from asset_paths(node[3])
    elif node[0] == "tag":
        yield from asset_paths(node[2])
    elif node[0] == "{}":
        for child in node[1]:
            yield from asset_paths(child)


def signature(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def inventory(game):
    facts, issues, assets, seen_selectors = defaultdict(dict), [], defaultdict(set), defaultdict(set)
    policy = rule("portraits")
    vocabulary = rule("review")

    def record(group, key, value, source):
        facts[group][key] = {"value": value, "source": source}

    def finding(reason, subject, previous, current, source):
        issues.append({"rule": reason, "id": subject, "before": previous, "after": current, "source": source})

    def entries(folder):
        for path in game.files(folder):
            for n in game.entries(path):
                if n[0] == "=" and isinstance(n[3], list):
                    yield n[1], n[3], f"{n[4]}:{n[5]}"

    for key, block, src in entries("common/traits"):
        classes = words(values(block, "leader_class"))
        if not classes:
            continue
        kind = next(iter(words(values(block, "leader_trait_type"))), "basic")
        record("traits", key, [kind, classes, list(dict.fromkeys(words(values(block, "replace_traits")))),
                               list(dict.fromkeys(words(values(block, "opposites"))))], src)
        for n in assignments(block):
            if n[1] not in vocabulary["trait_fields"]:
                finding("Unclassified leader trait field", key, None, n[1], f"{n[4]}:{n[5]}")
        record("trait rules", key, [semantic(n) for n in assignments(block)
                                    if n[1] not in vocabulary["informational_trait_fields"]], src)
    jobs = rule("jobs")["jobs"]
    for key, block, src in entries("common/pop_jobs"):
        record("jobs", key, True, src)
        if key in jobs or values(block, "leader_background_weight"):
            record("occupation rules", key, [semantic(n) for n in assignments(block) if n[1].startswith(
                ("leader_background", "possible", "is_capped_by_modifier"))], src)
    grants, locations, warnings = collect(game, jobs, inventory=True)
    for path, line, key, why, evidence in warnings:
        finding(why, key, None, evidence, f"{path}:{line}")
    for job in jobs:
        rows = [r for group in grants[job].values() for r in group] + locations[job]
        for row in rows:
            key = job + " / " + row["Provider ID"]
            src = "{}:{}".format(*row["source"])
            record("providers", key, row["Provider type"], src)
            group = facts["grant conditions"].setdefault(key, {"value": [], "source": src})
            branch = [row["grant"], row["amount"], row["conditions"]]
            if branch not in group["value"]:
                group["value"].append(branch)
    for domain in ("buildings", "districts", "zones", "starbase_modules", "starbase_buildings", "zone_slots", "starbase_levels"):
        for key, block, src in entries("common/" + domain):
            relevant = [semantic(n) for n in assignments(block) if n[1] in vocabulary["provider_fields"]]
            if relevant:
                record("provider gates", domain + "/" + key, relevant, src)

    for key, block, src in entries("common/portrait_sets"):
        pools = [block, *values(block, "conditional_portraits")]
        record("sets", key, [p for pool in pools for p in dict.fromkeys(words(values(pool, "portraits")))]
               + words(values(block, "uplifted_portraits")), src)
        record("set conditions", key, semantic(block), src)
    for key, block, src in entries("common/portrait_categories"):
        record("portrait categories", key, semantic(block), src)
    for section, block, src in entries("gfx/portraits/portraits"):
        for _, key, _, data, path, line in assignments(block):
            src = f"{path}:{line}"
            if section == "portrait_groups":
                if values(data, "default"):
                    record("phenotype pools", key, semantic(data), src)
                continue
            if section != "portraits":
                continue
            selectors = words(values(data, "attachment_selector")) + words(values(data, "clothes_selector"))
            record("portrait", key, selectors, src)
            record("appearance", key, semantic(data), src)
            for selector in selectors:
                if selector != "no_texture":
                    seen_selectors[selector].add(key)
            for n in assignments(data):
                if n[1] not in vocabulary["portrait_fields"]:
                    finding("Unclassified portrait layer or property", key, None, n[1], src)
            for asset in asset_paths(data):
                assets[asset].add(key)
    for key, data, src in entries("gfx/portraits/asset_selectors"):
        if key != "no_texture" and key not in seen_selectors:
            continue
        paths = list(dict.fromkeys(asset_paths(data)))
        record("layers", key, paths, src)
        record("selector conditions", key, semantic(data), src)
        for n in assignments(data):
            if n[1] not in vocabulary["selector_roles"]:
                finding("Unclassified selector role", key, None, n[1], src)
        for asset in paths:
            assets[asset].add(key)
    for key, users in seen_selectors.items():
        if key not in facts["layers"] and sorted(users) != policy["missing_selectors"].get(key):
            finding("Missing selector", key, policy["missing_selectors"].get(key), sorted(users),
                    facts["portrait"][min(users)]["source"])
    packed = {}
    for archive in sorted((game.assets / "dlc").rglob("*.zip")):
        with ZipFile(archive) as pack:
            for info in pack.infolist():
                if info.filename.lower().endswith(".dds"):
                    packed[info.filename.lower()] = [info.CRC, info.file_size, archive.relative_to(game.assets).as_posix()]
    for path, owners in sorted(assets.items()):
        loose = game.assets / path
        if loose.is_file():
            content = loose.read_bytes()
            digest = [crc32(content), len(content)]
            source = path
        elif path.lower() in packed:
            checksum, size, archive = packed[path.lower()]
            digest, source = [checksum, size], archive + " / " + path
        else:
            digest, source = None, path
            if any(path not in policy["missing_stage_assets"].get(owner, []) for owner in owners):
                finding("Missing portrait asset", path, None, sorted(owners), path)
        record("portrait assets", path, digest, source)
    native = load(game.directory / "grant_sites.json.gz")
    for path, error in (game.manifest["errors"] | native["errors"]).items():
        finding("Unparsed source", path, None, error, path)
    for path, sites in native["sites"].items():
        for operation, operand, route, guards, line in sites:
            if operand not in facts["traits"] and operation not in ("background_job", "change_background_job"):
                continue
            key = f"{operand} / {path} / {' > '.join(route)} / {operation}"
            item = facts["scripted grants"].setdefault(key, {"source": f"{path}:{line}", "value": []})
            if guards not in item["value"]:
                item["value"].append(guards)
    libraries = native["libraries"]
    def dependencies(value):
        return libraries.keys() & set(re.findall(r"[A-Za-z_]\w*", json.dumps(value, ensure_ascii=False)))
    pending = set()
    for group in ("scripted grants", "trait rules", "grant conditions", "occupation rules", "provider gates",
                  "set conditions", "selector conditions"):
        for row in facts[group].values():
            pending.update(dependencies(row["value"]))
    while pending:
        key = pending.pop()
        if key in facts["referenced scripts"]:
            continue
        definitions = libraries[key]
        body = [definition for file, line, definition in definitions]
        record("referenced scripts", key, body, f"{definitions[0][0]}:{definitions[0][1]}")
        pending.update(dependencies(body) - facts["referenced scripts"].keys())
    return {"version": game.manifest["version"], "facts": facts}, issues


def selector_extension(before, after):
    """Recognize extra DDS choices inside existing roles without changing older choices or guards."""
    def strip_additions(old, new):
        if old == new:
            return True
        if not isinstance(old, list) or not isinstance(new, list):
            return False
        position = 0
        for child in new:
            if position < len(old) and strip_additions(old[position], child):
                position += 1
                continue
            path = child if isinstance(child, str) else child[0] if isinstance(child, list) and child else None
            if not isinstance(path, str) or not path.strip('"').lower().endswith(".dds"):
                return False
            # A new image may reuse an existing gate. A new restriction needs interpretation.
            if isinstance(child, list) and child[1:] != ["=", []] and not any(
                    isinstance(previous, list) and previous[1:] == child[1:] for previous in old):
                return False
        return position == len(old)
    return strip_additions(before, after)


def portrait_pool_extension(before, after):
    """Extra members in a known pool retain prior order, scope and conditions."""
    if before == after:
        return True
    if not isinstance(before, list) or not isinstance(after, list) or len(before) != len(after):
        return False
    if len(before) == 3 and before[0] in ("portraits", "uplifted_portraits", "sets") and before[:2] == after[:2]:
        if not isinstance(before[2], list) or not isinstance(after[2], list) or not all(isinstance(v, str) for v in after[2]):
            return False
        previous = iter(after[2])
        return all(member in previous for member in before[2])
    return all(portrait_pool_extension(left, right) for left, right in zip(before, after))


def changed_trait_policy(before, after):
    """Numeric changes to known modifier amounts feed the tooltip automatically."""
    def shape(fields):
        result = []
        for name, op, value in fields:
            scope = name.removeprefix("triggered_")
            if scope in rule("tooltips")["headings"] and isinstance(value, list):
                value = [[*item[:2], "#number"] if isinstance(item, list) and len(item) == 3
                         and isinstance(item[2], str) and re.fullmatch(r"-?\d+(?:\.\d+)?", item[2]) else item
                         for item in value]
            result.append([name, op, value])
        return result
    return shape(before) != shape(after)


def compare(old, new, issues, decisions):
    changes = []
    gaps = sorted(new["facts"].keys() - old["facts"].keys())
    for group, former in old["facts"].items():
        current = new["facts"].get(group, {})
        for key in sorted(former.keys() | current.keys()):
            left, right = former.get(key), current.get(key)
            before = left and left["value"]
            after = right and right["value"]
            if left and right and before == after:
                continue
            entry = {"rule": group, "id": key, "before": before, "after": after,
                     "source": (right or left)["source"]}
            if group == "selector conditions" and (not left or right and selector_extension(before, after)):
                changes.append(entry)
            elif group in ("set conditions", "phenotype pools", "portrait categories") and left and right and portrait_pool_extension(before, after):
                changes.append(entry)
            elif group == "trait rules" and left and right and changed_trait_policy(before, after):
                issues.append(entry)
            elif group in ("traits", "jobs", "scripted grants", "occupation rules", "selector conditions", "portrait categories",
                           "set conditions", "phenotype pools", "grant conditions", "referenced scripts",
                           "provider gates") and (left or group not in
                           ("phenotype pools", "set conditions", "portrait categories", "grant conditions", "provider gates", "referenced scripts")):
                if group == "traits" and not left and after[2] and all(p in former for p in after[2]):
                    changes.append(entry)
                else:
                    issues.append(entry)
            elif not right and group in ("portrait", "sets", "providers", "layers"):
                issues.append(entry)
            else:
                changes.append(entry)
    grouped = {}
    for item in issues:
        token = signature([item[k] for k in ("rule", "id", "before", "after")])
        if token in decisions:
            changes.append({**item, "decision": decisions[token]})
            continue
        row = grouped.setdefault((item["rule"], item["source"].rsplit(":", 1)[0]), [])
        row.append({**item, "evidence": token})
    questions = []
    for (reason, src), items in sorted(grouped.items()):
        if "portrait" in reason.lower() or "selector" in reason.lower() or reason in ("layers", "sets", "phenotype pools", "set conditions"):
            component, question = "portraits", "Which appearances and choices should the editor expose for these records?"
        elif "job" in reason.lower() or "occupation" in reason.lower() or reason in ("providers", "provider gates", "grant conditions"):
            component, question = "occupations", "Which availability and scope should the occupation use for these sources?"
        elif "trait" in reason.lower():
            component, question = "traits", "Which menu placement, recipients and tooltip should apply to the affected traits?"
        else:
            component, question = "shared sources", "How should the editor handle the changed source and its dependants?"
        questions.append({"reason": reason, "source": src, "component": component, "question": question, "items": items})
    return {"baseline": old["version"], "current": new["version"], "coverage_gaps": gaps,
            "changes": changes, "review": questions}


def portrait_counts(game, target):
    from collections import Counter
    shapes = target / "gfx/portraits/portraits/rb_le_appearances.txt"
    if not shapes.is_file():
        return {}
    compiled = Counter(re.findall(r"^\s*rb_le_vis_(\w+?)_t\d+_s\d+(?:_h\d+_o\d+)? = \{",
                                  shapes.read_text("utf-8"), re.M))
    concrete, groups = set(), {}
    for path in game.files("gfx/portraits/portraits"):
        for row in game.entries(path):
            if row[1] == "portraits":
                concrete.update(n[1] for n in assignments(row[3]))
            elif row[1] == "portrait_groups":
                for _, key, _, block, *_ in assignments(row[3]):
                    if values(block, "default"):
                        pool = set(words(values(block, "default")))
                        for role in ("leader", "ruler"):
                            for scope in values(block, role):
                                for operation in assignments(scope):
                                    pool.update(words(values(operation[3], "portraits")))
                        groups[key] = pool
    classes = defaultdict(set)
    for path in game.files("common/portrait_sets"):
        for _, key, _, block, *_ in game.entries(path):
            pools = [block, *values(block, "conditional_portraits")]
            links = [p for pool in pools for p in words(values(pool, "portraits"))] + words(values(block, "uplifted_portraits"))
            for cls in words(values(block, "species_class")) or [key]:
                for member in links:
                    classes[cls].update(groups.get(member, {member}) & concrete)
    prior = load(HERE / "tests/fixtures/portrait_counts_1_0_0.json")
    return {cls: {"before": prior.get(cls, [0, 0]), "after": [len(classes[cls]), sum(compiled[k] for k in classes[cls])]}
            for cls in sorted(prior.keys() | classes.keys())}
