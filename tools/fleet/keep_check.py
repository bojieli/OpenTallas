#!/usr/bin/env python3
"""keep_check.py (FLEET R40, COORD): which kept dirs would ot-sweep STILL delete, and which .ot-keep-until markers sit at the wrong level.

ot-sweep scans each scratch root <root>/claude/<lane>/<entry> and deletes every <entry> (>= 2 GB, no live process, no write for 15 min) that the delete guard
does not refuse.  The sweep reads <lane>/.ot-keep-until for a whole lane (7 days); the guard reads <entry>/.ot-keep-until and, since DISK-EPYC10 12-16, also a
marker deeper in the entry (<lane>/<entry>/<sub>/.ot-keep-until holds <sub>, everything below it and the entry above it, 48 h cap).  keep_renew.py renews only
the <lane>/ and <lane>/<entry>/ levels, so a deeper marker is still reported here as WRONG-LEVEL: it lapses unrenewed.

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
                if depth == 0:
                    print("WRONG-LEVEL %s -> protects nothing (above every lane dir)" % os.path.join(dp, ".ot-keep-until"))
                    rc = 1
                    continue
                print("WRONG-LEVEL %s -> not renewed by keep_renew; the entry %s is: %s" % (os.path.join(dp, ".ot-keep-until"), entry, verdict(entry)))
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
