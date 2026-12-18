#!/usr/bin/env python3
"""lanes/SWAP-ALLOWED.tsv: the permission list for a COUNTED unit to change its record (COORD R83 (3)).

  die <tab> unit <tab> record sha256 (64 hex, the NEW record) <tab> gate result (text: the gate and its measured result that cleared it)

stage1_tally keeps the previously counted record of a unit whose pick would change the record or the database unless a row here names the new
record; the candidate is reported as 'candidate waiting'.  Absent file = no swap is allowed (every candidate waits): it can only keep a count
and its marks, never add credit.  A row with a short record, a non-hex record, or no gate text is malformed: never a permission.

Writer (guarded): python3 swap_allowed.py add --coord DIR --die KV --unit kv3_pv_v3n --record <64hex> --gate "<text>"   flock on the file itself,
append only, one row per (die, unit, record); prints the row it wrote or why it refused."""
import argparse
import fcntl
import re
import sys
from pathlib import Path

HEX64 = re.compile(r"[0-9a-f]{64}\Z", re.ASCII)
NAME = "SWAP-ALLOWED.tsv"
HEADER = "# die\tunit\trecord sha256 (new)\tgate result (the gate and its measured result)\n"


def read(lanes):
    """-> ({(die, unit, record)}, [malformed lines]); an unreadable or absent file allows nothing"""
    allowed, bad = set(), []
    try:
        text = (Path(lanes) / NAME).read_text()
    except OSError:
        return allowed, bad
    for n, ln in enumerate(text.split("\n"), 1):
        if not ln.strip() or ln.startswith("#"):
            continue
        f = ln.split("\t")
        if len(f) >= 4 and f[0].strip() and f[1].strip() and HEX64.match(f[2].strip()) and f[3].strip():
            allowed.add((f[0].strip(), f[1].strip(), f[2].strip()))
        else:
            bad.append("%s:%d" % (NAME, n))
    return allowed, bad


def append(lanes, die, unit, record, gate):
    """guarded append; -> the row written; raises ValueError on a malformed or duplicate request"""
    die, unit, record, gate = die.strip(), unit.strip(), record.strip(), " ".join(gate.split())
    if not (die and unit and HEX64.match(record) and gate) or "\t" in die + unit:
        raise ValueError("die, unit, a 64-hex record and a gate result are all required")
    p = Path(lanes) / NAME
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        old = f.read()
        if (die, unit, record) in read_text(old):
            raise ValueError("already allowed: %s %s %s" % (die, unit, record[:12]))
        if old and not old.endswith("\n"):
            raise ValueError("%s does not end with a newline: refusing to append to a torn last row" % NAME)
        row = "\t".join((die, unit, record, gate))
        f.write(("" if old else HEADER) + row + "\n")
        f.flush()
    return row


def read_text(text):
    out = set()
    for ln in text.split("\n"):
        f = ln.split("\t")
        if not ln.startswith("#") and len(f) >= 4 and HEX64.match(f[2].strip()) and f[3].strip():
            out.add((f[0].strip(), f[1].strip(), f[2].strip()))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("add", "list"))
    ap.add_argument("--coord", required=True, help="the coord tree (its lanes/ directory holds the ledger)")
    ap.add_argument("--die")
    ap.add_argument("--unit")
    ap.add_argument("--record")
    ap.add_argument("--gate")
    a = ap.parse_args(argv)
    lanes = Path(a.coord) / "lanes"
    if a.cmd == "list":
        allowed, bad = read(lanes)
        print("\n".join("\t".join(x) for x in sorted(allowed)), "malformed: %s" % bad if bad else "")
        return 0
    try:
        print(append(lanes, a.die or "", a.unit or "", a.record or "", a.gate or ""))
    except ValueError as e:
        print("swap_allowed: refused: %s" % e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
