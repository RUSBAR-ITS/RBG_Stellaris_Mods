"""Display order within each basic grant menu. Each line lists first-rank families."""

# A leading ! keeps visible alternatives on the same page. Short IDs omit leader_trait_.
from vanilla import rule

THEMES = rule("basic")["themes"]


def display_groups(name, entries, parents):
    families = {}
    for key in entries:
        root = key
        rank = 1
        while root in parents:
            root = parents[root]
            rank += 1
        families.setdefault(root, []).append((rank, key))
    if name in THEMES:
        lines = THEMES[name]
        groups = []
        for line in lines:
            roots = [word if word in families else "leader_trait_" + word for word in line.lstrip("!").split()]
            groups.append((roots, line.startswith("!")))
    else:
        groups = [(list(families), False)]
    ordered = [([key for root in roots for _, key in sorted(families[root])], tight) for roots, tight in groups]
    all_keys = [key for keys, _ in ordered for key in keys]
    assert len(all_keys) == len(entries) and set(all_keys) == set(entries), name
    return ordered
