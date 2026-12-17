"""Archive the workspace: move app/ and output/ into runs/run-<timestamp>/, then create an empty output/.

Called by the /archive skill after the user confirms, never by /entry. Stdlib only, Python 3.9-safe (runs
under the system python3).

    python3 harness/clean.py

Prints one status line.
"""
import glob
import os
import shutil
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    os.chdir(ROOT)
    # Archives from before runs/ existed sit in the root: file them under runs/ too.
    for d in sorted(glob.glob("run-*/")):
        os.makedirs("runs", exist_ok=True)
        shutil.move(d.rstrip("/"), "runs")
    present = [d for d in ("app", "output") if os.path.exists(d)]
    dest = None
    if present:
        base = dest = os.path.join("runs", "run-" + time.strftime("%Y%m%d-%H%M%S"))
        n = 1
        while os.path.exists(dest):
            n += 1
            dest = "{}-{}".format(base, n)
        os.makedirs(dest)
        for d in present:
            shutil.move(d, os.path.join(dest, d))
    os.makedirs("output")
    print("clean: moved {} to {}".format(", ".join(present), dest) if present else "clean: nothing to move")
    return 0


if __name__ == "__main__":
    sys.exit(main())
