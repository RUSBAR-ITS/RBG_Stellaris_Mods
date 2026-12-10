"""Record the reviewed inputs of a verified candidate as the reference for the next update."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from inputs import HERE, load
from build import path_hashes


def accept(work):
    report = load(work / "review.json")
    if report["status"] != "verified candidate" or report["review"]:
        raise ValueError("Resolve the open review items and verify the candidate before accepting its inputs")
    if path_hashes(work / "candidate") != load(work / "package.json")["files"]:
        raise ValueError("The verified package has changed")
    data = (work / "snapshot.json.gz").read_bytes()
    digest = sha256(data).hexdigest()
    if digest != report["snapshot_sha256"]:
        raise ValueError("The reviewed inputs have changed")
    dest = HERE / "snapshots" / (digest + ".json.gz")
    dest.parent.mkdir(exist_ok=True)
    if not dest.exists():
        with dest.open("xb") as stream:
            stream.write(data)
    if dest.read_bytes() != data:
        raise ValueError(f"Invalid snapshot at {dest}")
    pointer = HERE / "rules/baseline.json"
    with NamedTemporaryFile(dir=pointer.parent, mode="w", encoding="utf-8", delete=False) as tmp:
        json.dump({"snapshot": dest.relative_to(HERE).as_posix()}, tmp, indent=2)
        tmp.write("\n")
    Path(tmp.name).replace(pointer)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("work", type=Path)
    accept(cli.parse_args().work)
