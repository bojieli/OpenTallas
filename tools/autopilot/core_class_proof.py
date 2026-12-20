#!/usr/bin/env python3
"""core_class proof: would a station row built from a failing placed_scan path be APPLIED by the kit, or only reported?

tools/die_plan/kit_istations.core_stations() sends every internal_stations row whose conn is not 'bus:' through core_class(e).
A None class is appended to the receipt's core_unmapped list and the row is NOT applied (the docstring there: "plan stations
here are sites, the bound RTL holds the stages").  A row that lands in core_unmapped therefore adds nothing: the plan, the
latency price and the kit all look right while the kit builds no stage.  This module is the check that refuses such a row
before it is written.

    core_class_proof.py SCAN.json [--cls NEED-STATION] [--kit-istations PATH] [--json OUT]    exit 1 = a row would be unmapped

Rows are built from the scan's real failing groups ('core:<launch>|core:<capture>', flat bound names turned back into
u_lf.u_<module>.<rest> by NAME only, so the result is a design aid and an UPPER bound on what maps: the conn the plan really
carries may differ).  The classifier itself is the repo's (or a pinned release's) kit_istations.core_class, loaded by path.
Half (b) of the proof, the receipt of a generated kit naming the conn in core_unmapped, is check_receipt().
"""
import argparse
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_KIT_ISTATIONS = HERE.parent / "die_plan" / "kit_istations.py"
MODS = "vn|vs|vq|ve|vp|vsw|rxsf|rxsb"
FLAT = re.compile(r"(?:^|[._])(?:g|u)_u_lf\d*_u_(%s)(?:_(.*))?$" % MODS)
PLAIN = re.compile(r"(?:^|\.)u_lf\.u_(%s)(?:\.(.*))?$" % MODS)


class CoreUnmapped(Exception):
    def __init__(self, conns):
        self.conns = sorted(set(conns))
        super().__init__("core_unmapped: %d row(s) the kit would report and not apply: %s" % (len(self.conns), "; ".join(self.conns)))


def load_core_class(path=DEFAULT_KIT_ISTATIONS):
    """kit_istations.core_class loaded from PATH, plus the file's sha256 (for the pin the caller reports)"""
    path = Path(path)
    spec = importlib.util.spec_from_file_location("kit_istations_proof", str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(path.parent))
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.path.remove(str(path.parent))
    return mod.core_class, hashlib.sha256(path.read_bytes()).hexdigest()


def endpoint(name):
    """placed_scan endpoint -> 'u_lf.u_<mod>[.<rest>]' by name, else None.  u_bound. is the bound wrapper, not the design."""
    n = name.replace("\\", "")
    n = n[len("u_bound."):] if n.startswith("u_bound.") else n
    m = FLAT.search(n) or PLAIN.search(n)
    if not m:
        return None
    return "u_lf.u_%s%s" % (m.group(1), "." + m.group(2) if m.group(2) else "")


def row_from_group(g):
    """one placed_scan group -> an internal_stations-shaped row ('core:' launch|capture), or None when an end is not a leaf-core path"""
    a, b = endpoint(g["src"]), endpoint(g["end"])
    if not a or not b:
        return None
    return {"conn": "core:%s|core:%s" % (a, b), "launch": "core:" + a, "capture": b, "bits": g.get("bits", 1)}


def unmapped(rows, core_class):
    """conns of the rows core_stations() would send to core_unmapped (bus: rows never go through core_class)"""
    out = []
    for r in rows:
        if r["conn"].startswith("bus:"):
            continue
        if core_class(r)[0] is None:
            out.append(r["conn"])
    return out


def require_mapped(rows, core_class):
    bad = unmapped(rows, core_class)
    if bad:
        raise CoreUnmapped(bad)
    return len(rows)


def check_receipt(receipt, conns):
    """half (b): the kit receipt (list of dicts as kit_istations writes it) must not name any of CONNS in core_unmapped"""
    named = set()
    for ent in receipt:
        named.update(ent.get("core_unmapped", []))
    hit = sorted(set(conns) & named)
    if hit:
        raise CoreUnmapped(hit)
    return True


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("scan")
    ap.add_argument("--cls", default="NEED-STATION")
    ap.add_argument("--kit-istations", default=str(DEFAULT_KIT_ISTATIONS))
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    scan = json.loads(Path(a.scan).read_text())
    groups = [g for g in scan["groups"] if a.cls == "ALL" or g["cls"] == a.cls]
    cc, sha = load_core_class(a.kit_istations)
    rows, skipped, bad = [], 0, []
    for g in groups:
        r = row_from_group(g)
        if r is None:
            skipped += 1
            continue
        rows.append(r)
        if cc(r)[0] is None:
            bad.append(r["conn"])
    print("scan %s: %d groups (%s), %d leaf-core rows built, %d not leaf-core paths; kit_istations sha256 %s" % (a.scan, len(groups), a.cls, len(rows), skipped, sha))
    for c in sorted(set(bad)):
        print("  UNMAPPED (reported, not applied): " + c)
    print("RESULT: %d of %d rows map through core_class" % (len(rows) - len(bad), len(rows)))
    if a.json:
        Path(a.json).write_text(json.dumps(dict(scan=a.scan, kit_istations_sha256=sha, groups=len(groups), rows=len(rows), skipped=skipped, unmapped=sorted(set(bad))), indent=1))
    if not rows:
        # a zero must carry the size examined: nothing was judged, so this is not a pass
        print("NOT JUDGED: 0 leaf-core rows from %d groups of class %s (%d skipped)" % (len(groups), a.cls, skipped))
        return 2
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
