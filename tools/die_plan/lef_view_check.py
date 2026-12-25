#!/usr/bin/env python3
"""lef_view_check.py: did a generated kit take the corrected child core views?  Read-only.  (COORD 12-25, S81-LEAF / S81-SLICE)

  lef_view_check.py KIT [KIT ...]                 one line per child view with a pinned correction; exit 1 when a kit holds a wrong one
  lef_view_check.py --scan ROOT [--since DATE]    find the kits (config.mk + macros/) created or changed since DATE under ROOT; one TSV line per kit:
                                                  verdict, name, newest database, wrong/checked, generated + receipt, wrong views ('?' = unknown), folder

lef_overrides/map.json names, per child LEF, the uncorrected plan view (base_sha256) and the corrected view of the bound core (sha256).
Until 12-25 the sandbox of the action cache hid the view store, so kits generated on hosts with bwrap kept the plan view and only said so in lef_override.json.
Verdicts:
  OK        the staged LEF is the corrected view, or was made from it (the receipt lists it as applied and a later step rewrote the file)
  WRONG     the staged LEF is the uncorrected view, or was made from it (the receipt lists it as NOT APPLIED and the file is not the corrected view)
  UNKNOWN   neither sha and no receipt: another view of the core, look at it by hand
The check covers only views named in map.json.  Exit: 0 no wrong view, 1 a wrong or unknown view, 2 nothing could be checked."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

MAPS = (Path(__file__).resolve().parent / "lef_overrides/map.json", Path("/srv/opentallas-scratch2/claude/rt/current/tools/die_plan/lef_overrides/map.json"))
PRUNE = ("rt", "rt-data", "admission_tools", ".git", "results", "logs", "objects", "reports", "macros", "lef_view_store", "tree_mat")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def load_map(path=None):
    for f in ([Path(path)] if path else MAPS):
        if f.is_file():
            return json.loads(f.read_text())
    raise SystemExit("lef_view_check: no lef_overrides/map.json (give --map)")


def stage(kit):
    """the newest routed-flow database of the kit ('-' = none yet)"""
    try:
        dbs = [f for f in Path(kit).glob("run/results/*/*/base/*.odb")] + list(Path(kit).glob("results/*/*/base/*.odb"))
    except OSError:
        dbs = []
    names = sorted({f.name for f in dbs if re.match(r"[1-6]_", f.name)})
    return names[-1][:-4] if names else "-"


def made(kit):
    """when the kit was generated and what its own receipt says: 'MM-DD HH:MM fell N' = N views were reported NOT APPLIED, 'none' = no receipt (before the corrections, or no child with one)"""
    t = time.strftime("%Y-%m-%d %H:%M", time.localtime(os.stat(Path(kit) / "config.mk").st_mtime))
    f = Path(kit) / "lef_override.json"
    return t + (" fell %d" % len(json.loads(f.read_text()).get("fallbacks", [])) if f.is_file() else " none")


def check(kit, rows):
    """-> [(lef name, verdict, staged sha, expected sha, why)] of one kit"""
    kit = Path(kit)
    applied, fell = set(), set()
    f = kit / "lef_override.json"
    if f.is_file():
        rec = json.loads(f.read_text())
        applied = {(r.get("lef"), r.get("sha256")) for r in rec.get("rows", [])}
        fell = {r.get("lef") for r in rec.get("fallbacks", [])}
    out = []
    for lef in sorted((kit / "macros").glob("*.lef")):
        row = rows.get(lef.name)
        if not row:
            continue
        have = sha256(lef)
        if have == row["sha256"]:
            v = "OK", "corrected view"
        elif have == row["base_sha256"]:
            v = "WRONG", "uncorrected plan view"
        elif (lef.name, row["sha256"]) in applied:
            v = "OK", "made from the corrected view (receipt)"
        elif lef.name in fell:
            v = "WRONG", "made from the uncorrected plan view (receipt: NOT APPLIED)"
        else:
            v = "UNKNOWN", "neither view, no receipt"
        out.append((lef.name, v[0], have, row["sha256"], v[1]))
    return out


def kits_below(root, since):
    """kit folders below root whose config.mk was created, copied or changed since the date"""
    prune = [x for n in PRUNE for x in ("-name", n, "-o")][:-1]
    r = subprocess.run(["find", str(root), "-xdev", "-type", "d", "("] + prune + [")", "-prune", "-o", "-type", "f", "-name", "config.mk", "-newerct", since, "-print"],
                       capture_output=True, text=True)
    return sorted({os.path.dirname(x) for x in r.stdout.splitlines() if os.path.isdir(os.path.join(os.path.dirname(x), "macros"))}), r.stderr.count("\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("kit", nargs="*")
    ap.add_argument("--scan")
    ap.add_argument("--since", default="2026-12-20")
    ap.add_argument("--map")
    a = ap.parse_args(argv)
    rows = load_map(a.map)
    if bool(a.kit) == bool(a.scan):
        ap.error("give kit folders or --scan ROOT")
    kits, unread = kits_below(a.scan, a.since) if a.scan else (a.kit, 0)
    bad = seen = 0
    for k in kits:
        if not (Path(k) / "macros").is_dir():
            print(f"lef_view_check: {k} has no macros folder: not a kit", file=sys.stderr)
            bad += 1
            continue
        try:
            got = check(k, rows)
        except (OSError, ValueError) as e:
            print(f"UNREADABLE\t{k}\t{type(e).__name__}: {e}")
            bad += 1
            continue
        seen += len(got)
        wrong = [g for g in got if g[1] != "OK"]
        bad += len(wrong)
        if a.scan:
            if got:
                print("\t".join(["WRONG" if any(g[1] == "WRONG" for g in got) else "UNKNOWN" if wrong else "OK", Path(k).name, stage(k), "%d/%d" % (len(wrong), len(got)), made(k),
                                 ",".join(g[0][:-4] + ("?" if g[1] == "UNKNOWN" else "") for g in wrong) or "-", str(k)]), flush=True)
        else:
            for n, v, have, want, why in got:
                print(f"{v} {n} staged {have[:16]} expected {want[:16]}: {why}")
            print(f"KIT {k} stage {stage(k)}: {len(got)} views with a correction, {len(wrong)} wrong or unknown")
    if a.scan:
        print(f"END kits {len(kits)} views {seen} bad {bad} unreadable folders {unread}", flush=True)
    return 1 if bad else 0 if seen or a.scan else 2


if __name__ == "__main__":
    sys.exit(main())
