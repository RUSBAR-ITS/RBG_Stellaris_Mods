"""Find actual occupation providers and their enclosing grant conditions in parser JSON."""
from collections import defaultdict
from decimal import Decimal, InvalidOperation
import re
from inputs import decode, literal

CONSTRUCTIBLE = {"buildings", "zones", "districts", "starbase_buildings", "starbase_modules"}
LOCATION = {"Colony feature": "deposits", "Colony modifier": "static_modifiers"}
GRANT = re.compile(r"job_(\w+?)_(add|per_[a-z_]+)$")
BRANCH = {"potential", "trigger", "limit", "mult", "multiplier", "exists"}
SKIP = {"ai_weight", "weight", "ai_resource_production", "custom_tooltip", "triggered_desc"}


def assignments(block):
    if isinstance(block, list) and block[0] == "{}":
        yield from (n for n in block[1] if isinstance(n, list) and n[0] == "=")


def collect(game, catalog, *, inventory=False):
    constants = {}
    for path in game.files("common/scripted_variables"):
        constants.update((n[1], n[3]) for n in game.entries(path) if n[0] == "=" and isinstance(n[3], str))
    grants = defaultdict(lambda: defaultdict(list))
    locations = defaultdict(list)
    diagnostics = []

    def visit(block, domain, obj, parents, tests):
        for _, key, _, value, file, line in assignments(block):
            match = GRANT.fullmatch(key)
            if match and match[1] in catalog and isinstance(value, str):
                job = match[1]
                try:
                    if Decimal(constants.get(value, value)) <= 0:
                        continue
                except InvalidOperation:
                    diagnostics.append((file, line, obj, "Unresolved job amount", value))
                if any(p not in {"triggered_planet_modifier", "triggered_district_planet_modifier",
                                 "planet_modifier", "modifier"} for p in parents):
                    diagnostics.append((file, line, obj, "Unclassified job grant scope", parents))
                row = {"Provider ID": obj, "Provider type": domain, "conditions": tests,
                       "source": [file, line], "grant": key, "amount": value}
                if domain in CONSTRUCTIBLE:
                    grants[job][obj].append(row)
                elif LOCATION.get(catalog[job]["Route"]) == domain:
                    locations[job].append(row)
                elif catalog[job]["Route"] in LOCATION:
                    diagnostics.append((file, line, job, "New occupation route", domain))
                elif inventory:
                    locations[job].append(row)
            if key in SKIP or not isinstance(value, list):
                continue
            gates = [(n[1], literal(decode(n[3]))) for n in assignments(value) if n[1] in BRANCH]
            visit(value, domain, obj, parents + [key], tests + gates)

    for domain in sorted(CONSTRUCTIBLE | set(LOCATION.values())):
        for path in game.files("common/" + domain):
            for entry in game.entries(path):
                if entry[0] == "=":
                    visit(entry[3], domain, entry[1], [], [])
    return grants, locations, diagnostics
