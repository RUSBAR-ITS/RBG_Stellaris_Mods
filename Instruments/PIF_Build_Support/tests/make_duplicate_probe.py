"""Stage four optional in-game controls for the Stellaris 4.6.1 repeated-field checks."""

import argparse
import json
from pathlib import Path
import re
from tempfile import mkdtemp


PROJECT = Path(__file__).resolve().parents[1]
WORK = PROJECT.parents[1] / "TMP" / "PIF_Build_Support"
OWNER_JOBS = "owner.value:hab_void_dweller_jobs"
CASES = {
    "a": (("yes", "no"), (2, 3), (10, 20, 40), (OWNER_JOBS, "0.2")),
    "b": (("no", "yes"), (3, 2), (40, 20, 10), ("0.2", OWNER_JOBS)),
    "control_a": (("no",), (3,), (70,), (OWNER_JOBS,)),
    "control_b": (("yes",), (2,), (70,), ("0.2",)),
}


def probe_block(carrier, flag, fields):
    lines = [f"\t{carrier} = {{", f"\t\tpotential = {{ has_planet_flag = pif_probe_{flag} }}"]
    return "\n".join([*lines, *(f"\t\t{key} = {value}" for key, value in fields), "\t}"])


def make_probe(game):
    metadata = json.loads((game / "launcher-settings.json").read_text(encoding="utf-8-sig"))
    if metadata["rawVersion"] != "v4.6.1":
        raise ValueError("These controls target Stellaris v4.6.1")
    sources = {
        "zone_urban": Path("common/zones/00_zones.txt"),
        "building_research_lab_1": Path("common/buildings/05_research_buildings.txt"),
        "clerk": Path("common/pop_jobs/03_worker_jobs.txt"),
    }
    originals = {key: (game / path).read_bytes() for key, path in sources.items()}
    WORK.mkdir(parents=True, exist_ok=True)
    run = Path(mkdtemp(prefix="duplicate-probe-", dir=WORK))
    for case, (flags, multipliers, amounts, scoped_multipliers) in CASES.items():
        folder = run / case
        jobs = [("job_fe_archivist_add", n) for n in amounts]
        mult = [("job_fe_archivist_add", 100), *(("mult", n) for n in multipliers)]
        scoped = [("job_fe_archivist_add", 100), *(("mult", v) for v in scoped_multipliers)]
        zone = "triggered_district_planet_modifier"
        additions = {
            "zone_urban": "\n".join([probe_block(zone, "mult", mult), probe_block(zone, "zone_jobs", jobs),
                                     probe_block(zone, "scoped_mult", scoped)]),
            "building_research_lab_1": probe_block("triggered_planet_modifier", "building_jobs", jobs),
            "clerk": "\n".join(f"\tauto_generate_description = {flag}" for flag in flags),
        }
        for key, relative in sources.items():
            data = originals[key]
            pattern = rb"(?m)^" + key.encode() + rb"[ \t]*=[ \t]*\{"
            matches = list(re.finditer(pattern, data))
            if len(matches) != 1:
                raise ValueError(f"Expected exactly one {key} in {relative}")
            pos = matches[0].end()
            newline = b"\r\n" if b"\r\n" in data else b"\n"
            insert = newline + additions[key].encode().replace(b"\n", newline) + newline
            target = folder / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data[:pos] + insert + data[pos:])
        descriptor = f'name="PIF duplicate probe {case}"\nversion="0.0.1"\nsupported_version="v4.6.1"\n'
        (folder / "descriptor.mod").write_text(descriptor, encoding="utf-8")
        (run / f"pif_probe_{case}.mod").write_text(descriptor + f'path="{folder.as_posix()}"\n', encoding="utf-8")
    return run


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, default=Path("E:/SteamLibrary/steamapps/common/Stellaris"))
    print(make_probe(parser.parse_args().game))
