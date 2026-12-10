"""Apply the external PIF profiles and retain independent vanilla reference trees."""

from collections import Counter, defaultdict
from dataclasses import dataclass, field, replace
from decimal import Decimal
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import re

from pif_source import Field, Formula, NUMBER, render, resolved


CONFIG_DIR = Path(__file__).resolve().parents[1] / "config"
SCRIPT_VALUE = re.compile(r"(?:[\w:]+\.)*value:\w+(?:\|[^\s{}]+)?")
ROOT = "root"


def load_rules(directory=CONFIG_DIR):
    configs = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(Path(directory).glob("*.json"))}
    scalar = configs.pop("scalars")
    for name, profile in configs.items():
        for variant in [profile, *profile.get("subtypes", [])]:
            hooks = variant["hooks"]
            if len(set(hooks)) != len(hooks) or ROOT in hooks or set(variant["fields"]) - {ROOT, *hooks}:
                raise ValueError(f"Invalid hook declarations for {name}")
    return configs, ScalarRules(scalar)


class ScalarRules:
    def __init__(self, data):
        self.block_name_fields = set(data["block_name_fields"])
        self.number_indistinguishable_blocks = data["number_indistinguishable_blocks"]
        self.repeated_fields = {mode: re.compile(pattern) for mode, pattern in data["repeated_fields"].items()}
        if self.repeated_fields.keys() - {"sum", "last_number", "last_boolean"}:
            raise ValueError("Unknown repeated-field operation in scalars.json")
        self.selectors = set(data["selectors"])
        self.predicates = [(re.compile(path), set(exclude)) for path, exclude in data["predicate_blocks"].items()]
        self.patterns = [(decision, re.compile(expr)) for decision in ("settings", "literals")
                         for expr in data[decision]]

    @lru_cache(maxsize=8192)
    def decide(self, path):
        matches = [decision for decision, regex in self.patterns if regex.fullmatch(path)]
        if len(matches) == 1:
            return matches[0]
        return "ambiguous numeric rule" if matches else "unclassified numeric value"

    @lru_cache(maxsize=8192)
    def repeat_mode(self, path):
        matches = [mode for mode, pattern in self.repeated_fields.items() if pattern.fullmatch(path)]
        if len(matches) > 1:
            raise ValueError(f"Overlapping repeated-field rules for {path}")
        return matches[0] if matches else None


def matching_subtypes(profile, body):
    variants = []
    for variant in profile.get("subtypes", []):
        def match(item, expected):
            return isinstance(item.value, tuple) and " ".join(render(x) for x in item.value) == expected
        if all(any(item.key == k and match(item, v) for item in body) for k, v in variant["where"].items()):
            variants.append(variant)
    return variants


def modifier_destination(rule, item):
    if item.key in rule.get("fixed", {}):
        return rule["fixed"][item.key]
    def keys(block):
        for child in block:
            if isinstance(child, Field):
                if child.key == "modifier" and isinstance(child.value, tuple):
                    yield from keys(child.value)
                elif child.key not in rule["ignore"]:
                    yield child.key
    classes = set()
    for key in keys(item.value):
        # Ordered patterns implement the declared priority for compound modifier names.
        category = next((cat for cat, pattern in rule["patterns"].items() if re.fullmatch(pattern, key)), "tpm")
        if category == "jobs":
            category = rule.get("job_carriers", {}).get(item.key, category)
        classes.add(category)
    return next(iter(classes)) if len(classes) == 1 else "tpm"


def materialize(body, profile, common):
    for binding in profile.get("bindings", []):
        rule = binding.get("materialize")
        if not rule or any(item.key == rule["field"] for item in body):
            continue
        parent, leaf = rule["when"].split("/")
        if any(i.key == parent and isinstance(i.value, tuple) and
               any(isinstance(s, Field) and s.key == leaf for s in i.value) for i in body):
            value = define(common / rule["file"], rule["define"])
            body = body + (Field(rule["field"], "=", value),)
    return body


@lru_cache
def define(file, key):
    matches = re.findall(r"(?m)^\s*" + re.escape(key) + r"\s*=\s*([0-9.-]+)\b", file.read_text(encoding="utf-8-sig"))
    if len(matches) != 1:
        raise ValueError(f"Expected one definition of {key} in {file}")
    return matches[0]


@dataclass
class Plan:
    family: str
    key: str
    source: str
    reference: tuple
    hooks: list
    buckets: dict = field(default_factory=dict)
    variables: dict = field(default_factory=dict)
    uses: dict = field(default_factory=lambda: defaultdict(list))
    issues: list = field(default_factory=list)
    expected_symbols: dict = field(default_factory=dict)
    locals: dict = field(default_factory=dict)
    routes: list = field(default_factory=list)
    repeat_counts: Counter = field(default_factory=Counter)

    def issue(self, reason, path, value):
        self.issues.append(dict(reason=reason, source=self.source, object=self.key, path=path, value=value))

    def hook(self, category):
        return f"pif/{self.family}/{self.key}/{category}"


def discriminator(block, rules, words):
    pairs = []
    ignored = next((excluded for pattern, excluded in rules.predicates
                    if pattern.fullmatch("/".join(words))), None)
    for child in block:
        if not isinstance(child, Field):
            continue
        if child.key == "modifier" and isinstance(child.value, tuple):
            continue
        if child.key == "mult" and (not isinstance(child.value, str) or not child.value.startswith("value:")):
            continue
        if child.key in rules.selectors or (ignored is not None and child.key not in ignored):
            pairs.append(render(child))
    return tuple(sorted(pairs))


def short_hash(data):
    return sha256(repr(data).encode("utf-8")).hexdigest()[:16]


def block_labels(block, words, scalar, references, plan):
    labels = []
    for child in block:
        if isinstance(child, Field) and child.key in scalar.block_name_fields and isinstance(child.value, str):
            value = child.value.strip('"')
            if re.fullmatch(r"[a-zA-Z_][a-zA-Z0-9_]*", value):
                labels.append(value)
    reference = references.get("/".join(words))
    if reference:
        values = [block]
        for key in reference.split("/"):
            values = [child.value for parent in values if isinstance(parent, tuple)
                      for child in parent if isinstance(child, Field) and child.key == key]
        for value in values:
            if isinstance(value, str) and re.fullmatch(r"@[a-zA-Z_][a-zA-Z0-9_]*", value):
                labels.append(value[1:])
            else:
                plan.issue("missing block name reference", "/".join((*words, reference)), render(value))
    return tuple(sorted(set(labels)))


def reduce_block(block, words, rules, variables, plan):
    positions = defaultdict(list)
    for i, item in enumerate(block):
        if isinstance(item, Field):
            positions[item.key].append(i)
    removed = set()
    replacements = {}
    for key, indices in positions.items():
        if len(indices) < 2:
            continue
        path = "/".join((*words, key))
        mode = rules.repeat_mode(f"{plan.family}/{path}")
        if not mode:
            continue
        fields = [block[i] for i in indices]
        values = [resolved(item.value, variables) for item in fields]
        supported = all(item.op == "=" and isinstance(value, str) for item, value in zip(fields, values))
        if supported and mode == "last_boolean":
            supported = all(value in ("yes", "no") for value in values)
        elif supported:
            nonnumeric = [value for value in values if not NUMBER.fullmatch(value)]
            if nonnumeric and mode == "last_number" and all(SCRIPT_VALUE.fullmatch(v) for v in nonnumeric):
                # A numeric write does not clear a previously parsed script-value expression.
                plan.repeat_counts["preserved_script_mult"] += 1
                continue
            supported = not nonnumeric
        if not supported:
            plan.issue("unsupported repeated field", path,
                       [dict(source=f.source or plan.source, index=i, field=render(f)) for i, f in zip(indices, fields)])
            continue
        # Keep the variable identity stable when contributions from different templates are reordered.
        source = fields[0].source if all(f.source == fields[0].source for f in fields) else plan.source
        if mode == "sum":
            total = sum(map(Decimal, values))
            replacements[indices[0]] = replace(fields[0], value=format(total.normalize(), "f"), source=source)
            removed.update(indices[1:])
        else:
            replacements[indices[-1]] = replace(fields[-1], source=source)
            removed.update(indices[:-1])
        plan.repeat_counts[mode] += 1
    if not removed:
        return block
    return tuple(replacements.get(i, item) for i, item in enumerate(block) if i not in removed)


def replace_setting(node, address, name):
    if isinstance(node, Field):
        return replace(node, value=replace_setting(node.value, address, name))
    if not address:
        return name
    index = address[0]
    return node[:index] + (replace_setting(node[index], address[1:], name),) + node[index + 1:]


def number_block_settings(plan, items, name, blocks, original_uses):
    # The source walk inserts each parent when it first encounters this setting.
    for index in range(1, len(blocks) + 1):
        numbered = f"{name}_{index}"
        if numbered in original_uses:
            plan.issue("conflicting setting names", numbered, [*original_uses[name], *original_uses[numbered]])
            return

    del plan.variables[name], plan.uses[name]
    for index, sites in enumerate(blocks.values(), start=1):
        numbered = f"{name}_{index}"
        plan.variables[numbered] = sites[0]["value"]
        plan.uses[numbered] = sites
        for site in sites:
            address = site["address"]
            items[address[0]] = replace_setting(items[address[0]], address[1:], numbered)
            plan.expected_symbols[address] = numbered
        if len(sites) > 1:
            plan.issue("repeated field in one block", numbered, sites)


def plan_object(family, profile, scalar, path, key, original, common, shared=None, local=None):
    shared = shared or {}
    local = local or {}
    variables = shared | local
    variants = matching_subtypes(profile, original)
    if len(variants) == 1:
        profile = profile | variants[0]
    body = materialize(original, profile, common)
    source = path.relative_to(common).as_posix()
    result = Plan(family, key, source, original, profile["hooks"])
    body = reduce_block(body, (), scalar, variables, result)
    if len(variants) > 1:
        result.issue("ambiguous subtype", key, [v["name"] for v in variants])
    result.locals = local
    result.buckets = {name: [] for name in [ROOT, *result.hooks]}
    bindings = defaultdict(list)
    for binding in profile.get("bindings", []):
        for bound_path in binding["paths"]:
            bindings[bound_path].append(binding["name"])
    routes = []
    routing = profile.get("modifier_routing", {})
    for item in body:
        choices = [name for name, keys in profile["fields"].items() if item.key in keys]
        if len(choices) != 1:
            result.issue("ambiguous placement" if choices else "unknown field", item.key, render(item.value))
            routes.append(ROOT)
            continue
        dest = choices[0]
        if item.key in routing.get("carriers", []) and isinstance(item.value, tuple):
            dest = modifier_destination(routing, item)
        routes.append(dest)

    # Keep the relative order of repeated carriers when semantic routing would invert it.
    order = [ROOT, *result.hooks]
    for carrier in routing.get("carriers", []):
        positions = [i for i, node in enumerate(body) if node.key == carrier]
        ranks = [order.index(routes[i]) for i in positions]
        if ranks != sorted(ranks):
            for i in positions:
                routes[i] = "tpm"

    references = profile.get("block_name_references", {})

    def replace_node(node, words, context, address, labels=(), provenance=""):
        if isinstance(node, Field):
            return Field(node.key, node.op, replace_node(node.value, (*words, node.key), context, address, labels, node.source))
        if isinstance(node, tuple):
            selected = discriminator(node, scalar, words) if words else ()
            extended = (*context, (words, selected)) if selected else context
            names = labels + block_labels(node, words, scalar, references, result)
            block = reduce_block(node, words, scalar, variables, result)
            return tuple(replace_node(item, words, extended, (*address, i), names, provenance) for i, item in enumerate(block))
        path_text = "/".join(words)
        spelling = node
        node = resolved(node, variables)
        linked = bindings.get(path_text, [])
        if isinstance(node, Formula):
            exported = spelling
            while exported in local:
                exported = local[exported]
            if isinstance(exported, Formula):
                try:
                    exported = exported.bind_locals(local if exported.source == source else {}, shared)
                except ValueError as exc:
                    result.issue(str(exc), path_text, spelling)
                    return spelling
            if routes[address[0]] != ROOT:
                spelling = exported
        is_flag = path_text in profile.get("boolean_settings", []) and node in ("yes", "no")
        if not linked and not is_flag and not NUMBER.fullmatch(node):
            return spelling
        if len(linked) > 1:
            result.issue("ambiguous variable binding", path_text, linked)
            return node
        if linked and not NUMBER.fullmatch(node):
            result.issue("non-numeric bound setting", path_text, node)
            return node
        decision = "settings" if linked or is_flag else scalar.decide(path_text)
        if decision == "literals":
            return spelling
        if decision != "settings":
            result.issue(decision, path_text, node)
            return node
        if linked:
            name = f"@pif_{key}_{linked[0]}"
        else:
            suffix = re.sub(r"[^a-z0-9_]+", "_", path_text.lower()).strip("_")
            identity = (context, provenance if provenance != source else "", path_text)
            if context or identity[1] or len(suffix) > 72:
                suffix = suffix[:64] + "_" + short_hash(identity)
            if labels:
                suffix += "_" + "_".join(labels)
            name = f"@pif_{family}_{key}_{suffix}"
        location = dict(path=path_text, address=address, value=node, source=provenance or source)
        result.variables.setdefault(name, node)
        result.uses[name].append(location)
        result.expected_symbols[address] = name
        return name

    items = [replace_node(item, (), (), (index,)) for index, item in enumerate(body)]
    result.routes = routes
    original_uses = dict(result.uses)
    for name, sites in original_uses.items():
        if len(sites) <= 1:
            continue
        if bindings.get(sites[0]["path"]):
            if len({site["value"] for site in sites}) > 1:
                result.issue("linked fields differ", name, sites)
            continue
        if len({site["path"] for site in sites}) != 1:
            result.issue("conflicting setting names", name, sites)
            continue
        blocks = defaultdict(list)
        for site in sites:
            blocks[site["address"][:-1]].append(site)
        if len(blocks) == 1:
            result.issue("repeated field in one block", name, sites)
        elif scalar.number_indistinguishable_blocks:
            number_block_settings(result, items, name, blocks, original_uses)
        else:
            result.issue("indistinguishable blocks", name, sites)
    for item, category in zip(items, routes):
        result.buckets[category].append(item)
    return result
