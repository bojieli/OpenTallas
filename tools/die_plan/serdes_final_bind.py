#!/usr/bin/env python3
"""serdes_final_bind.py: one database per serdes record (SERDES-ECO 12-05, COORD: "the record must bind ONE database").

  swap   --base DIR --antenna J --out J     move 6_final.{odb,v,def}.bind over the ORFS finish files (only when serdes_final_bind.tcl
                                            wrote them, i.e. a net was renamed), then record sha256 of odb/def/v + renamed + antenna nets
  verify --base DIR --bind J --short J --drc RPT --merged J --out J
                                            the merged-DRC parent DEF sha and the final 6_final.odb/.def/.v must be the files recorded by
                                            swap (sha256); fresh check_drc marker count and short scan recorded.
                                            exit 0 = bound, 3 = a result was measured on another database (mismatch).
Report-only for counts: the sign-off gates (DRC / shorts) stay with signoff.py; this tool only proves WHICH database every result is for."""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

FILES = ("6_final.odb", "6_final.def", "6_final.v")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


def swap(base, antenna, out):
    base = Path(base)
    moved = []
    for f in FILES:
        b = base / (f + ".bind")
        if b.is_file():
            os.replace(b, base / f)
            moved.append(f)
    if moved and sorted(moved) != sorted(FILES):
        raise SystemExit("serdes_final_bind: partial rewrite %s: refuse (odb/def/v must come from one database)" % moved)
    ant = json.loads(Path(antenna).read_text()) if Path(antenna).is_file() else {}
    rec = dict(schema="opentallas.serdes_final_bind.v1", rewritten=bool(moved), renamed=ant.get("renamed"),
               antenna_nets=ant.get("antenna_nets"), sha256={f: sha(base / f) for f in FILES if (base / f).is_file()})
    Path(out).write_text(json.dumps(rec, indent=1) + "\n")
    return rec


def count_markers(rpt):
    n = 0
    with open(rpt, errors="replace") as f:
        for ln in f:
            if ln.lstrip().startswith("violation type"):
                n += 1
    return n


def verify(base, bind, short, drc, merged, out):
    base = Path(base)
    rec = json.loads(Path(bind).read_text())
    want = rec["sha256"]
    problems = []
    have = {f: sha(base / f) for f in FILES if (base / f).is_file()}
    for f, s in want.items():
        if have.get(f) != s:
            problems.append("%s changed since the bind (%s != %s)" % (f, have.get(f), s))
    try:
        mv = json.loads(Path(merged).read_text())
        rec["merged_drc"] = dict(verdict=mv.get("verdict"), parent_def_sha256=mv.get("parent_def_sha256"),
                                 empty_allowed=mv.get("empty_allowed"), new_hardcore=mv.get("new_hardcore"))
        if mv.get("parent_def_sha256") and mv["parent_def_sha256"] != want.get("6_final.def"):
            problems.append("merged DRC judged another 6_final.def (%s)" % mv["parent_def_sha256"])
    except (OSError, ValueError):
        rec["merged_drc"] = dict(verdict="MISSING")
    try:
        sc = json.loads(Path(short).read_text())
        rec["short_scan"] = dict(shorts=sc.get("shorts"), short_pairs=sc.get("short_pairs"), macro_overlaps=sc.get("macro_overlaps"),
                                 db=sc.get("db"))
    except (OSError, ValueError):
        rec["short_scan"] = dict(shorts=None)
    rec["check_drc_markers"] = count_markers(drc) if Path(drc).is_file() else None
    rec["verified_sha256"] = have
    rec["problems"] = problems
    rec["bound"] = not problems
    Path(out).write_text(json.dumps(rec, indent=1) + "\n")
    return 0 if not problems else 3


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("swap")
    s.add_argument("--base", required=True)
    s.add_argument("--antenna", required=True)
    s.add_argument("--out", required=True)
    v = sub.add_parser("verify")
    for k in ("base", "bind", "short", "drc", "merged", "out"):
        v.add_argument("--" + k, required=True)
    a = ap.parse_args(argv)
    if a.cmd == "swap":
        swap(a.base, a.antenna, a.out)
        return 0
    return verify(a.base, a.bind, a.short, a.drc, a.merged, a.out)


if __name__ == "__main__":
    sys.exit(main())
