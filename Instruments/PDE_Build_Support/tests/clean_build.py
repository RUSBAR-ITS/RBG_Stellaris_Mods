"""Run the normal CLI while denying all access to other TMP projects and runs."""
import os
from pathlib import Path
import sys

TOOL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOL))
from build import main

if __name__ == "__main__":
    work = Path(sys.argv[sys.argv.index("--run") + 1]).resolve()
    tmp = TOOL.parents[1] / "TMP"
    def isolate(event, args):
        if event not in {"open", "os.listdir", "os.scandir"} or not isinstance(args[0], (str, bytes)):
            return
        path = Path(os.fsdecode(args[0])).resolve()
        if path.is_relative_to(tmp) and not path.is_relative_to(work):
            raise PermissionError(f"Historical input unavailable: {path}")
    sys.addaudithook(isolate)
    sys.argv.extend(["--workers", "1"])
    main()

