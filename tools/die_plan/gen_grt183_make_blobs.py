#!/usr/bin/env python3
"""Write tools/die_plan/grt183_make_blobs.txt: the git blob ids (12 hex) of every committed version of physical/common_flow/grt183_make.sh (git log over the path) plus the
working-tree file (so a PR that changes the wrapper lists its own new version).  Run it in a checkout of main with your change applied; `--check` only compares.
m11_exception.known_wrapper_blobs reads the table: a kit wrapper that is not in it never gets the M9 fallback label."""
import hashlib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PATH = "physical/common_flow/grt183_make.sh"
TABLE = os.path.join(HERE, "grt183_make_blobs.txt")


def blob12(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()[:12]


def history_ids(root=ROOT):
    """-> set of blob ids of the wrapper at every commit that touched it, plus the working-tree file; raises when there is no git history"""
    log = subprocess.run(["git", "log", "--format=%H", "--", PATH], cwd=root, capture_output=True, text=True, check=True).stdout.split()
    if not log:
        raise RuntimeError("no git history for %s" % PATH)
    ids = set()
    for c in log:
        ids.add(subprocess.run(["git", "rev-parse", "%s:%s" % (c, PATH)], cwd=root, capture_output=True, text=True, check=True).stdout.strip()[:12])
    with open(os.path.join(root, PATH), "rb") as fh:
        ids.add(blob12(fh.read()))
    return ids


def table_text(ids):
    return "".join(i + "\n" for i in sorted(ids))


def main(argv):
    text = table_text(history_ids())
    if "--check" in argv:
        have = open(TABLE).read() if os.path.exists(TABLE) else ""
        print("table is current" if have == text else "table differs from git history")
        return 0 if have == text else 1
    with open(TABLE, "w") as fh:
        fh.write(text)
    print("wrote %d ids to %s" % (len(text.split()), TABLE))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
