#!/usr/bin/env python3
"""generated_tables: OWNER RULING 12-05 (yes): generated audit / census / listing tables do not protect trees from cleanup.
A name in KIT-WAVE.md, SMELL-WATCH.md, GATE-HOLES audit tables, census-*, *.tsv listings is not a reference.  Real handoffs, a lane post naming
the path as its own work dir, leases, .keep, protect.d and live processes still protect (those paths do not go through this filter).

usage: generated_tables.py filter     (stdin: file paths, one per line -> stdout: the paths that are NOT generated tables)"""
import os, re, sys

GENERATED_RX = re.compile(
    r"^(KIT-WAVE|SMELL-WATCH|AUTO-EXPORT|PROGRESS-WATCH|ORPHAN-WATCH|FLEET-WATCH|HOURLY-WRITEUP|OPS-WRITEUP|MILESTONES|PLATEAU-ACT|NOPROG-ACTIONS|PRECHECK|FAIL-ROUTE|CLASS-TRACK|COORD-SNAPSHOT)"
    r"|census|audit|listing|GATE-HOLES|TYPE-STATUS|OWNERS|SIGN-RATE|COUNT-|PLACE-CAUSES|CLASSES|CLOSED|closed-list|STATUS\.tsv"
    r"|\.tsv$|\.tsv\.|\.log$|\.jsonl$", re.I)


def is_generated(path):
    """True for a bulk generated table / listing by file name, or any path under a GATE-HOLES / census / audit directory"""
    parts = [p for p in path.split("/") if p]
    return any(GENERATED_RX.search(p) for p in parts[-4:]) if parts else False


def real_files(paths):
    return [p for p in paths if not is_generated(p)]


if __name__ == "__main__":
    if sys.argv[1:] == ["filter"]:
        for ln in sys.stdin:
            p = ln.rstrip("\n")
            if p and not is_generated(p):
                print(p)
    else:
        sys.exit(__doc__)
