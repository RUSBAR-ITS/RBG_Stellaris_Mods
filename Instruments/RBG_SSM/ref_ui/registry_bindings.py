"""Literal registry addresses for the REF editor. Shared rules live in the mod."""

from dictionary import NS
from editor_bindings import shared_template

SLOTS = range(1, 31)
RESOURCES = ("alloys", "minerals", "rare_crystals", "volatile_motes", "exotic_gases",
             "sr_dark_matter", "sr_living_metal", "sr_zro", "nanites", "minor_artifacts")


def registry_bindings():
    """Keep N as a shared parameter rather than expanding a tree of N × J × H."""
    lines = []

    def group(name, *batches):
        lines.append(shared_template(name))
        for batch in batches:
            lines.extend("\t" + NS + line for line in batch)
        lines.append("}")

    def numbered(action, args):
        return (action + " = { " + args.replace("#", str(n)).replace("@", str(30+n)) + " }"
                for n in SLOTS)

    def prices(action, args):
        return (action + " = { " + args + " U = " + resource + " }" for resource in RESOURCES)

    group("load_arms", ["start_arms = { N = $N$ }"], numbered("load_arm", "N = $N$ J = #"))
    group("compare_arms", numbered("compare_arm", "J = #"),
          numbered("compare_proposal", "R = # H = @"))
    group("registry_entries", numbered("read_record", "R = #"),
          numbered("read_catalog", "K = # H = @"), numbered("check_replacement", "R = #"))
    group("read_prices", prices("read_price", "H = $H$"))
    start = len(lines)
    group("registry_slot", ["start_slot = { N = $N$ }"],
          numbered("source_arm", "N = $N$ J = #"), numbered("final_arm", "N = $N$ J = #"),
          ["finish_slot = { N = $N$ }"])
    lines[start+1:-1] = [f"\tif = {{ limit = {{ {NS}scan_slot = {{ N = $N$ }} }}",
                         *("\t"+line for line in lines[start+1:-1]), "\t}"]
    group("assign_registry", numbered("keep_record", "R = #"),
          numbered("prefer_record", "R = #"), numbered("queue_free", "R = #"),
          numbered("assign_record", "H = @"), numbered("check_destination", "H = #"),
          numbered("check_destination", "H = @"))
    group("commit_registry", numbered("commit_record", "R = #"),
          numbered("commit_catalog", "K = # H = @"))
    group("commit_slot", ["start_commit = { N = $N$ }"], numbered("commit_arm", "N = $N$ J = #"))
    group("update_prices", prices("update_price", "R = $R$"))
    group("capture_prices", prices("capture_price", "H = $H$"))
    yield f"common/scripted_effects/{NS}registry_bindings.txt", "\n".join(lines)

    scan = [NS + "start_registry = yes", NS + "registry_entries = yes"]
    commit = [NS + "commit_registry = yes"]
    for n in SLOTS:
        scan.append(f"{NS}registry_slot = {{ N = {n} }}")
        commit.append(f"""if = {{
    limit = {{ is_variable_set = {NS}save{n}_touch }}
    {NS}commit_slot = {{ N = {n} }}
}}""")
    yield "common/inline_scripts/" + NS + "commands/registry_plan.txt", "\n".join(scan)
    yield "common/inline_scripts/" + NS + "commands/registry_commit.txt", "\n".join(commit)
