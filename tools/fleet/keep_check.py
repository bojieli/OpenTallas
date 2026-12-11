#!/usr/bin/env python3
"""keep_check.py (FLEET R40, COORD): which kept dirs would ot-sweep STILL delete, and which .ot-keep-until markers sit at the wrong level.

ot-sweep scans each scratch root <root>/claude/<lane>/<entry> and deletes every <entry> (>= 2 GB, no live process, no write for 15 min) that the delete guard
does not refuse.  The guard reads ONE marker: <entry>/.ot-keep-until (the entry directly below the lane dir), or <lane>/.ot-keep-until for a whole lane (7 days).
A marker on a file, or deeper (<lane>/<entry>/<sub>/.ot-keep-until), protects NOTHING.

  keep_check.py [--root /srv/opentallas-scratch2/claude] [--lane L ...] [--paths P ...]
prints: WRONG-LEVEL markers with the entry they fail to protect (and whether that entry is protected anyway), and, for --paths / --lane, refused / NOT-REFUSED per entry."""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as G

def verdict(p):
    why = G.refuse(p)
    return ("REFUSED " + why[:70]) if why else "NOT-REFUSED (ot-sweep may delete it when idle)"

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="/srv/opentallas-scratch2/claude")
    ap.add_argument("--lane", action="append", default=[])
    ap.add_argument("--paths", nargs="*", default=[])
    ap.add_argument("--markers", action="store_true", help="scan for wrong-level markers (slow on big trees: depth 5)")
    a = ap.parse_args(argv)
    root = a.root
    rc = 0
    if a.markers:
        for dp, dns, fns in os.walk(root):
            depth = dp[len(root):].count(os.sep)
            if depth > 5:
                dns[:] = []
                continue
            if ".ot-keep-until" in fns:
                if depth in (1, 2):
                    continue                      # <lane>/ or <lane>/<entry>/ : read by the sweep
                parts = dp[len(root):].strip(os.sep).split(os.sep)
                entry = os.path.join(root, parts[0], parts[1]) if len(parts) > 1 else dp
                print("WRONG-LEVEL %s -> protects nothing; the entry %s is: %s" % (os.path.join(dp, ".ot-keep-until"), entry, verdict(entry)))
                rc = 1
    for lane in a.lane:
        lp = os.path.join(root, lane)
        for e in sorted(os.listdir(lp)):
            ep = os.path.join(lp, e)
            if os.path.isdir(ep) and not os.path.islink(ep):
                print("%-60s %s" % (os.path.relpath(ep, root), verdict(ep)))
    for p in a.paths:
        ep = p if os.path.isabs(p) else os.path.join(root, p)
        print("%-60s %s" % (os.path.relpath(ep, root), verdict(ep) if os.path.isdir(ep) else "MISSING"))
    return rc

if __name__ == "__main__":
    sys.exit(main())
