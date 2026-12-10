"""Validate vanilla semantics and exercise the emitted extension interface."""

from collections import Counter, defaultdict
from dataclasses import replace
from decimal import Decimal
from stellaris_parser.script.parser import parse_text
from pif_source import Field, Formula, NUMBER, Reader, render, source_objects, substitute, tree
from pif_rules import ROOT, define


def grouped(items):
    groups = defaultdict(list)
    for item in items:
        # The GUI layout depends on the order of icon and gridbox.
        key = "icon + gridbox" if item.key in ("icon", "gridbox") else item.key
        groups[key].append(item)
    return groups


def compare(expected, actual, path, report):
    if expected == actual:
        return
    if isinstance(expected, Field) and isinstance(actual, Field) and (expected.key, expected.op) == (actual.key, actual.op):
        compare(expected.value, actual.value, path + "/" + expected.key, report)
    elif isinstance(expected, (tuple, list)) and isinstance(actual, (tuple, list)):
        for index, (left, right) in enumerate(zip(expected, actual)):
            compare(left, right, f"{path}[{index}]", report)
        if len(expected) != len(actual):
            report.append(dict(path=path, expected_count=len(expected), actual_count=len(actual)))
    else:
        report.append(dict(path=path, expected=render(expected), actual=render(actual)))


def symbol_tree(node, addresses, probes, address=()):
    if isinstance(node, Field):
        return replace(node, value=symbol_tree(node.value, addresses, probes, address))
    if isinstance(node, tuple):
        return tuple(symbol_tree(n, addresses, probes, (*address, i)) for i, n in enumerate(node))
    return probes[addresses[address]] if address in addresses else node


def expected_body(plan, profile, common):
    # Start with every untouched source field, including unknown fields in masks.
    items = plan.reference
    for binding in profile.get("bindings", []):
        default = binding.get("materialize")
        if not default or any(i.key == default["field"] for i in items):
            continue
        parent, child = default["when"].split("/")
        for entry in items:
            if entry.key == parent and isinstance(entry.value, tuple):
                if any(isinstance(f, Field) and f.key == child for f in entry.value):
                    return items + (Field(default["field"], "=", define(common / default["file"], default["define"])),)
    return items


def reference_repeats(block, parent, rules):
    """Derive the expected sequence from resolved vanilla fields, independently of the build plan."""
    counts = Counter(item.key for item in block if isinstance(item, Field))
    policies = {key: rules.repeat_mode(parent + "/" + key) for key, count in counts.items() if count > 1}
    for item in block:
        if isinstance(item, Field) and policies.get(item.key):
            is_flag = policies[item.key] == "last_boolean"
            if (item.op != "=" or not isinstance(item.value, str) or
                    not (item.value in ("yes", "no") if is_flag else NUMBER.fullmatch(item.value))):
                del policies[item.key]
    expected = []
    previous = {}
    for item in block:
        if isinstance(item, Field):
            mode = policies.get(item.key)
            if isinstance(item.value, tuple):
                item = replace(item, value=reference_repeats(item.value, parent + "/" + item.key, rules))
            if mode:
                if item.key in previous:
                    index = previous[item.key]
                    if mode == "sum":
                        total = Decimal(expected[index].value) + Decimal(item.value)
                        expected[index] = replace(expected[index], value=format(total.normalize(), "f"))
                        continue
                    expected[index] = None
                previous[item.key] = len(expected)
        expected.append(item)
    return tuple(item for item in expected if item is not None)


def compare_object(wanted, actual, key, findings):
    left, right = grouped(wanted), grouped(actual)
    for field in sorted(left.keys() | right.keys()):
        compare(left[field], right[field], key + "/" + field, findings)


def declarations(reader, findings):
    found = {}
    for path in sorted((reader.common / "scripted_variables").glob("*.txt")):
        for item in reader.read(path):
            if not isinstance(item, Field) or item.op != "=" or not item.key.startswith("@pif_") or not isinstance(item.value, str):
                findings.append(dict(path=str(path), reason="unexpected variable declaration"))
                continue
            if item.key in found:
                findings.append(dict(path=str(path), reason="duplicate declaration", variable=item.key))
            found[item.key] = item.value
    return found


def check_hook_formulas(items, globals_, path, findings):
    for item in items:
        value = item.value if isinstance(item, Field) else item
        field_path = path + "/" + item.key if isinstance(item, Field) else path
        if isinstance(value, tuple):
            check_hook_formulas(value, globals_, field_path, findings)
        elif isinstance(value, Formula):
            try:
                value.bind_locals({}, globals_)
            except ValueError as exc:
                findings.append(dict(path=field_path, reason=str(exc), value=str(value)))


def verify(plans, profiles, mod, vanilla, shared, scalar):
    findings = []
    by_family = defaultdict(dict)
    hooks = {}
    settings = {}
    for plan in plans:
        by_family[plan.family][plan.key] = plan
        for name, value in plan.variables.items():
            if name in settings:
                findings.append(dict(path=name, reason="variable shared across objects"))
            settings[name] = value
        for category in plan.hooks:
            hooks[plan.hook(category)] = (plan, category)

    base = Reader(mod / "common")
    actual_vars = declarations(base, findings)
    hook_globals = shared | actual_vars
    for name in sorted(actual_vars.keys() | settings.keys()):
        if actual_vars.get(name) != settings.get(name):
            findings.append(dict(path=name, expected=settings.get(name), actual=actual_vars.get(name)))

    prefix = base.common / "inline_scripts"
    existing = {p.relative_to(prefix).with_suffix("").as_posix() for p in prefix.rglob("*.txt")}
    for name in sorted(existing ^ hooks.keys()):
        findings.append(dict(path=name, reason="missing or unexpected hook file"))
    # An overlay supplies a unique token in each file and a distinct symbolic value per setting.
    # Distinct symbols detect cross-wiring even where several vanilla defaults happen to match.
    base_text = {}
    overlay = {}
    markers = {}
    for index, (name, (plan, category)) in enumerate(sorted(hooks.items())):
        if name not in existing:
            continue
        file = prefix / (name + ".txt")
        contents = file.read_text(encoding="utf-8-sig")
        base_text[name] = contents
        expected = tuple(plan.buckets[category])
        # Parse actual hook contents separately. Swapping the contents of two hooks
        # can preserve vanilla behavior and still break independently installed add-ons.
        parsed = parse_text(contents, base.syntax, name, role="template")
        items = tuple(tree(i) for i in parsed.items)
        check_hook_formulas(items, hook_globals, "common/inline_scripts/" + name + ".txt", findings)
        compare(expected, items, name, findings)
        marker = f"pif_probe_hook_{index}"
        markers[marker] = name
        overlay[name] = contents + f"\n{marker} = yes\n"
    if existing ^ hooks.keys():
        return dict(objects=len(plans), hooks=len(hooks), variables=len(settings), findings=findings)
    probes = {name: f"pif_probe_setting_{i}" for i, name in enumerate(sorted(settings))}
    for probing, texts in [(False, base_text), (True, overlay)]:
        reader = Reader(base.common, texts)
        for family, profile in profiles.items():
            seen = Counter()
            for file, key, body, local in source_objects(reader, profile):
                seen[key] += 1
                plan = by_family[family].get(key)
                if not plan:
                    continue
                try:
                    wanted = substitute(expected_body(plan, profile, vanilla), shared | plan.locals, plan.locals, plan.source)
                    actual_vars_in_file = (hook_globals | probes if probing else hook_globals) | local
                    actual = substitute(body, actual_vars_in_file, local, file.relative_to(base.common).as_posix())
                except ValueError as exc:
                    findings.append(dict(path=family + "/" + key, reason=str(exc)))
                    continue
                wanted = reference_repeats(wanted, family, scalar)
                if probing:
                    marker_order = [markers[i.key] for i in body if i.key in markers]
                    if marker_order != [plan.hook(c) for c in plan.hooks]:
                        findings.append(dict(path=key, reason="hook owner, order or call count differs", actual=marker_order))
                    actual = tuple(i for i in actual if i.key not in markers)
                    wanted = symbol_tree(wanted, plan.expected_symbols, probes)
                compare_object(wanted, actual, family + "/" + key, findings)
                order = [ROOT, *plan.hooks]
                sequence = sorted(range(len(plan.routes)), key=lambda i: order.index(plan.routes[i]))
                if len(sequence) != len(wanted) or [wanted[i].key for i in sequence] != [item.key for item in actual]:
                    findings.append(dict(path=family + "/" + key, reason="field sequence differs"))
            for key in sorted(seen.keys() | by_family[family].keys()):
                if seen[key] != int(key in by_family[family]):
                    findings.append(dict(path=family + "/" + key, reason="object count differs", actual=seen[key]))
    return dict(objects=len(plans), hooks=len(hooks), variables=len(settings), findings=findings)
