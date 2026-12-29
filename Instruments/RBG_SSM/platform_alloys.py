"""Compile standard platform alloy rates for a standalone REF experiment."""
from bisect import bisect_left
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations_with_replacement, product
import json

import equipment
from platform_parts import RATES, read
from sources import ROOT

OUT = ROOT / "TMP/RBG_SSM_4K_REF/alloys"
PREFIX = "rbg_ssm_4k_ref_"
EFFECT = PREFIX + "alloys"
VARIABLE = PREFIX + "alloy_price"
STEP = RATES["alloys"]


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def subsets(mask):
    """Strict subsets, including the empty one for a nonempty mask."""
    sub = mask
    while sub:
        sub = (sub-1) & mask
        yield sub


def requirements(tree, op="AND"):
    """Expand only the section's prerequisite expression into alternative sets."""
    terms = [{frozenset([tech])} for tech in tree.get("_", [])]
    for key, children in tree.items():
        if key == "_":
            continue
        if key not in ("AND", "OR"):
            raise ValueError("Review section condition " + key)
        terms.extend(requirements(child, key) for child in children)
    if op == "OR":
        return set().union(*terms)
    return {frozenset().union(*choice) for choice in product(*terms)}


def alloys(cost):
    # This snapshot has integral alloy prices. Retain fixed precision for power.
    value, remainder = divmod(cost.get("alloys", 0), 1000)
    if remainder or value < 0:
        raise ValueError("Review alloy precision")
    return value


def technologies(parts, sections):
    """Group interchangeable unlocks. Keep section and joint prerequisites distinct."""
    separate = set()
    for _, _, tree in sections.values():
        separate.update(*requirements(tree))
    signature = defaultdict(set)
    for part in parts:
        if len(part.tech) > 1:
            separate.update(part.tech)
        for tech in part.tech:
            signature[tech].add((part.slot, alloys(part.cost), part.draw, part.boost))
    families = defaultdict(list)
    for tech in sorted(signature.keys() | separate):
        key = tech if tech in separate else frozenset(signature[tech])
        families[key].append(tech)
    return {1 << i: names for i, names in enumerate(families.values())}


def prune(states):
    """Keep (cost, draw, requirements) unless a subset is as good on both axes."""
    best = {}
    result = []
    for cost, draw, mask in sorted(set(states), key=lambda r: (-r[0], r[1], r[2])):
        if mask in best and best[mask] <= draw:
            continue
        if any(s in best and best[s] <= draw for s in subsets(mask)):
            continue
        best[mask] = draw
        result.append((cost, draw, mask))
    return result


def combine(left, right):
    pairs = combinations_with_replacement(left, 2) if left is right else product(left, right)
    return prune((a+b, x+y, m | n) for (a, x, m), (b, y, n) in pairs)


def repeat(options, count):
    if count < 1:
        raise ValueError("Empty slot family")
    rows = options
    for _ in range(count-1):
        rows = combine(rows, options)
    return rows


def halves(parts, sections, groups):
    """Split heavy combinatorics between weapons/systems and reactor/utilities."""
    ids = {tech: bit for bit, names in groups.items() for tech in names}

    def mask(techs):
        return sum({ids[t] for t in techs})

    def options(slot, supply=0):
        rows = [] if slot in ("R", "C", "T") else [(0, 0, 0)]
        for p in parts:
            if p.slot != slot:
                continue
            bonus, remainder = divmod(supply*p.boost, 1000)
            if remainder or (p.boost and slot != "A"):
                raise ValueError("Review reactor boost " + p.name)
            rows.append((alloys(p.cost), p.draw-bonus, mask(p.tech)))
        return prune(rows)

    weapons = []
    for slot, (count, cost, tree) in sections.items():
        choices = repeat(options(slot), count)
        for required in requirements(tree):
            unlock = mask(required)
            weapons.extend((c+alloys(cost), d, m | unlock) for c, d, m in choices)
    weapons = prune(weapons)
    systems = combine(options("C"), options("T"))
    left = combine(combine(weapons, weapons), systems)
    reactor = []
    for cost, draw, unlock in options("R"):
        if draw < 0:
            reactor.extend((c+cost, d+draw, m | unlock)
                           for c, d, m in repeat(options("A", -draw), 2))
    right = combine(prune(reactor), repeat(options("U"), 6))
    lo, hi = min(d for _, d, _ in left), max(d for _, d, _ in left)
    # No left state can consume more than hi or less than lo.
    right = prune((c, max(d, -hi), m) for c, d, m in right if -d >= lo)
    if union(left) & union(right):
        raise ValueError("Review overlapping technology groups between halves")
    return left, right


def union(rows):
    result = 0
    for _, _, mask in rows:
        result |= mask
    return result


def windows(rows):
    """Bound the rounding slack and partner draw of a minimal winning pair."""
    best = {}
    width = {}
    for cost, draw, mask in sorted(rows, key=lambda r: (r[1], -r[0], r[2])):
        # A strict subset at the same or lower draw must miss the rounded tier.
        previous = max((best.get(s, -STEP) for s in subsets(mask)), default=-STEP)
        width[cost, draw, mask] = min(STEP, cost-previous)
        best[mask] = cost

    result = []
    best.clear()
    infinity = float("inf")
    for cost, draw, mask in rows:  # Descending cost after prune().
        # A strictly more expensive choice on a subset must not fit.
        bound = min((best.get(s, infinity) for s in subsets(mask)), default=infinity)
        bound = min(bound, best.get(mask, infinity))
        assert bound > draw and width[cost, draw, mask] > 0
        result.append((cost, draw, mask, width[cost, draw, mask], bound))
        best[mask] = draw
    return result


def candidates(left, right):
    """Index on cost residue and available power instead of scanning every pair."""
    buckets = [defaultdict(list) for _ in range(STEP)]
    for c, d, m, width, bound in windows(right):
        for slack in range(width):
            buckets[(1+slack-c) % STEP][-d].append((slack, c, m, bound))
    powers = [sorted(bucket) for bucket in buckets]
    for c, d, m, width, bound in windows(left):
        index = c % STEP
        keys = powers[index]
        for power in keys[bisect_left(keys, d):bisect_left(keys, bound)]:
            for slack, cost, mask, ceiling in buckets[index][power]:
                if slack < width and -d < ceiling:
                    yield c+cost, slack, m, mask


def frontier(states):
    """Highest cost at each draw, retaining only strict improvements."""
    result = []
    for draw, cost in sorted(states, key=lambda r: (r[0], -r[1])):
        if not result or result[-1][1] < cost:
            result.append((draw, cost))
    return result


def alternatives(rows):
    """For each mask, compare its best options with and without a required bit."""
    by_mask = defaultdict(list)
    for cost, draw, mask in rows:
        by_mask[mask].append((draw, cost))
    result = {}
    for mask, exact in by_mask.items():
        smaller = frontier(item for s in subsets(mask) for item in by_mask.get(s, ()))
        result[mask] = smaller, frontier(smaller + exact)
    return result


def reaches(left, right, target):
    j = len(right)-1
    if j < 0:
        return False
    for draw, cost in left:
        if cost + right[j][1] < target:
            continue
        while draw + right[j][0] > 0:
            j -= 1
            if j < 0:
                return False
        if cost + right[j][1] >= target:
            return True
    return False


def price_table(left, right, stats):
    """Each row needs only minimal unlock sets whose own optimum rounds to it."""
    a, b = alternatives(left), alternatives(right)
    table = defaultdict(set)
    count = 0
    for total, slack, m, n in candidates(left, right):
        count += 1
        threshold = total-slack
        smaller_l, all_l = a[m]
        smaller_r, all_r = b[n]
        if reaches(smaller_l, all_r, threshold) or reaches(smaller_r, all_l, threshold):
            continue
        if reaches(all_l, all_r, total+1):
            continue
        price = threshold+STEP-1
        assert price % STEP == 0
        table[price].add(m | n)
    stats.update(left=len(left), right=len(right), candidates=count,
                 clauses=sum(map(len, table.values())))
    return {price: sorted(table[price]) for price in sorted(table, reverse=True)}


def priorities(parts, sections, groups):
    """Heuristic for ordering checks only. Never supplies a platform price."""
    copies = {"U": 6, "A": 2, "C": 1, "T": 1, "R": 1}
    copies.update({slot: 2*n for slot, (n, _, _) in sections.items()})
    scores = Counter()
    for p in parts:
        for tech in p.tech:
            scores[tech] = max(scores[tech], copies[p.slot]*alloys(p.cost))
    for slot, (_, _, tree) in sections.items():
        alternatives = requirements(tree)
        counts = Counter(t for terms in alternatives for t in terms)
        for tech in counts:
            if counts[tech] > 1 or {tech} in alternatives:
                ceiling = max(alloys(p.cost) for p in parts if p.slot == slot)
                scores[tech] = max(scores[tech], copies[slot]*ceiling)
    return {bit: max(scores[t] for t in names) for bit, names in groups.items()}


def factor(table, groups, scores):
    """Factor positive clauses. Reuse identical subexpressions across price tiers."""
    nodes = []

    @cache
    def make(op, children):
        assert children
        if len(children) == 1:
            return children[0]
        nodes.append((op, children))
        return len(nodes)-1

    leaves = {bit: make("OR", tuple(names)) for bit, names in groups.items()}

    @cache
    def split(terms):
        if len(terms) == 1:
            order = sorted(bits(terms[0]), key=lambda b: -scores[b])
            return make("AND", tuple(leaves[b] for b in order))
        common = terms[0]
        for term in terms:
            common &= term
        if common:
            return make("AND", (split((common,)), split(tuple(m ^ common for m in terms))))

        # Weight frequency by contribution. Four rounding steps keep common
        # low-cost requirements competitive. Only the expression order changes.
        buckets = defaultdict(list)
        remaining = list(terms)
        while remaining:
            counts = Counter(b for m in remaining for b in bits(m))
            if max(counts.values()) == 1:
                buckets[None].extend(split((m,)) for m in remaining)
                break
            bit = max((b for b in counts if counts[b] > 1), key=lambda b: counts[b]*(4*STEP+scores[b]))
            tail = tuple(m ^ bit for m in remaining if m & bit)
            buckets[split(tail)].append(leaves[bit])
            remaining = [m for m in remaining if not m & bit]

        branches = []
        for tail, heads in buckets.items():
            if tail is None:
                branches.extend(heads)
            else:
                branches.append(make("AND", (make("OR", tuple(heads)), tail)))
        return make("OR", tuple(branches))

    roots = {price: split(tuple(terms)) for price, terms in table.items()}
    # A singleton witness guarantees feasibility. The common guard is valid
    # only if these witnesses cover every clause, including direct grants.
    singles = sorted({m for ms in table.values() for m in ms if m.bit_count() == 1},
                     key=scores.get)
    cover = sum(singles)
    assert singles and all(mask & cover for ms in table.values() for mask in ms)
    ready = make("OR", tuple(leaves[b] for b in singles))
    split.cache_clear()
    make.cache_clear()
    return nodes, roots, ready


def render(nodes, roots, ready):
    """Only shared boolean predicates, descending first-match rows and constants."""
    uses = Counter(roots.values())
    uses[ready] += 1
    for _, children in nodes:
        uses.update(children)
    names = {i: PREFIX+"a"+str(i) for i in range(len(nodes)) if uses[i] > 1}
    names.update({i: PREFIX+"alloys_"+str(price) for price, i in roots.items()})
    header = "# REF trial only. Generated by Instruments/RBG_SSM/platform_alloys.py.\n"

    def emit(i, parent=None, definition=False):
        if isinstance(i, str):
            return "has_technology = " + i
        if i in names and not definition:
            return names[i]+" = yes"
        op, children = nodes[i]
        text = " ".join(emit(child, op) for child in children)
        return text if parent == op else op+" = { "+text+" }"

    predicates = [header]
    for i, key in sorted(names.items()):
        predicates.append(key+" = { optimize_memory ")
        body = emit(i, "AND", True)
        # Wrap at condition boundaries so large predicates remain inspectable.
        start = 0
        while len(body)-start > 160:
            end = body.find(" = ", start+130)
            if end < 0:
                break
            split = body.rfind(" ", start, end)
            if split <= start:
                break
            predicates.append(body[start:split]+"\n\t")
            start = split+1
        predicates.append(body[start:]+" }\n")
    effect = [header, EFFECT+" = {\n\toptimize_memory\n\tif = {\n\t\tlimit = { "+emit(ready)+" }\n"]
    for index, (price, root) in enumerate(roots.items()):
        branch = "else_if" if index else "if"
        effect.append("\t\t"+branch+" = {\n\t\t\tlimit = { "+emit(root, "AND")+" }\n"
                      "\t\t\tset_variable = { which = "+VARIABLE+" value = "+str(price)+" }\n\t\t}\n")
    effect.append("\t}\n\telse = { clear_variable = "+VARIABLE+" }\n}\n")
    return {"scripted_triggers": "".join(predicates), "scripted_effects": "".join(effect)}


def write_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")


def script_path(out, kind):
    return out / "trial/common" / kind / (EFFECT+".txt")


def generate(out=OUT):
    previous = equipment.WORK_4K
    try:
        equipment.WORK_4K = out
        parts, sections = read()
    finally:
        equipment.WORK_4K = previous
    groups = technologies(parts, sections)
    stats = dict(components=len(parts), sections=len(sections), groups=len(groups),
                 technologies=sum(map(len, groups.values())), step=STEP)
    print("Computing platform requirements", stats, flush=True)
    table = price_table(*halves(parts, sections, groups), stats)
    print("Factoring", stats["clauses"], "clauses for", len(table), "rates", flush=True)
    expressions = render(*factor(table, groups, priorities(parts, sections, groups)))
    for kind, text in expressions.items():
        path = script_path(out, kind)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
    write_json(out / "table.json", dict(groups={hex(b): names for b, names in groups.items()},
                                        rows={p: [hex(m) for m in rows] for p, rows in table.items()}))
    stats["prices"] = {p: len(terms) for p, terms in table.items()}
    stats["bytes"] = {kind: len(text.encode("utf-8")) for kind, text in expressions.items()}
    stats["has_technology"] = sum(t.count("has_technology = ") for t in expressions.values())
    write_json(out / "generation.json", stats)
    print("Trial script sizes", stats["bytes"], flush=True)
    return parts, sections, groups, table


if __name__ == "__main__":
    generate()
