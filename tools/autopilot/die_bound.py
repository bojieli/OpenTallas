#!/usr/bin/env python3
"""lanes/DIE-BOUND.tsv writer (R84 I2 / K6): the one guarded way to pin a unit's counted database.

  die <tab> unit <tab> db sha256 (64 hex) <tab> evidence (text) <tab> record id (64 hex) <tab> author <tab> UTC time

A DIE-BOUND row is itself the explicit authorisation that moves a COUNTED unit to another database (stage1_tally, SWAP VIA DIE-BOUND PIN), and the reader is a
dict (the last row of a unit wins), so the writer keeps ONE row per unit: `add` refuses a unit that already has a row (remove it first, as its own guarded
step), and requires the record id of the pinned database, which must be the archive index record of that unit with that database sha.  Rows written before
the record / author / time columns existed (4 columns) still read.

  python3 die_bound.py add    --die KV --unit kv3_pv_v2e --db <64hex> --record <64hex> --evidence "<text, >= 20 chars>" [--coord DIR] [--index F] [--write]
  python3 die_bound.py remove --die KV --unit kv3_pv_v2e [--coord DIR] [--write]       (removes EVERY row of the unit, not one; dry run unless --write)

Dry run unless --write; flock on a lock file, the old file kept as DIE-BOUND.tsv.bak-<UTC>, the new file written beside it and renamed over it (atomic), a
torn last row refused.  A lane running under the same uid can still append a row by hand: detective control only (git history + the hourly COORD audit)."""
import argparse
import fcntl
import getpass
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path

HEX64 = re.compile(r"[0-9a-f]{64}\Z", re.ASCII)
PATHLIKE = re.compile(r"[\w.-]+/[\w./-]+")
NAME = "DIE-BOUND.tsv"
MIN_EVIDENCE = 20
sys.path.insert(0, str(Path(__file__).resolve().parent))
from swap_allowed import TALLY_TO_ARCHIVE  # noqa: E402


def rows_of(text):
    """-> [(line number, fields)] of the data rows"""
    return [(n, ln.split("\t")) for n, ln in enumerate(text.split("\n"), 1) if ln.strip() and not ln.startswith("#")]


def index_pairs(index):
    """-> {(archive die, element, record): db sha256} of the archive index"""
    a = json.loads(Path(index).read_text())
    lines = (a.get("agidock_index_tsv") or "").splitlines()
    head = lines[0].split("\t")
    out = {}
    for ln in lines[1:]:
        r = dict(zip(head, ln.split("\t")))
        out[(r.get("die"), r.get("element"), r.get("record"))] = r.get("sha256")
    return out


def evidence_path(coord, evidence):
    """-> (path relative to the coord tree, sha256 hex) of the FIRST path-like token of the evidence text: it must be an existing, non-empty regular file under the
    coord tree (R84 follow-up of #328: the evidence was free text)"""
    import hashlib
    root = Path(coord).resolve()
    toks = PATHLIKE.findall(evidence)
    if not toks:
        raise ValueError("the evidence text cites no path (a path with a '/')")
    tok = toks[0].rstrip(".,;:)")
    p = (root / tok).resolve()
    if root not in p.parents or not p.is_file():
        raise ValueError("the FIRST path the evidence cites (%s) does not exist as a file under the coord tree (%s)" % (tok, root))
    if len(p.relative_to(root).parts) == 2 and p.relative_to(root).parts[0] == "lanes":
        raise ValueError("%s is a ledger directly under lanes/, not evidence (evidence lives under lanes/evidence/ or lanes/posts/)" % tok)
    data = p.read_bytes()
    if not data:
        raise ValueError("the cited evidence file %s is empty" % tok)
    return str(p.relative_to(root)), hashlib.sha256(data).hexdigest()


def bak_path(lanes, now):
    """a backup name that never overwrites an earlier backup: second resolution plus a counter (a remove and an add within one second clobbered the first backup)"""
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime(now))
    p = lanes / ("%s.bak-%s" % (NAME, stamp))
    n = 1
    while p.exists():
        n += 1
        p = lanes / ("%s.bak-%s-%d" % (NAME, stamp, n))
    return p


def check_add(die, unit, db, record, evidence, index):
    die, unit, db, record, evidence = die.strip(), unit.strip(), db.strip(), record.strip(), " ".join(evidence.split())
    if die not in TALLY_TO_ARCHIVE:
        raise ValueError("the die is the tally's name (%s)" % "/".join(TALLY_TO_ARCHIVE))
    if not unit or "\t" in unit:
        raise ValueError("a unit is required")
    if not HEX64.match(db):
        raise ValueError("the database must be 64 lowercase hex")
    if not HEX64.match(record):
        raise ValueError("the record id (64 lowercase hex) of the pinned database is required")
    if len(evidence) < MIN_EVIDENCE:
        raise ValueError("the evidence must be >= %d chars" % MIN_EVIDENCE)
    if index is not None:
        got = index_pairs(index).get((TALLY_TO_ARCHIVE[die], unit, record))
        if got is None:
            raise ValueError("record %s is not in the archive index for %s %s" % (record[:12], die, unit))
        if got != db:
            raise ValueError("record %s of %s %s carries database %s, not the pinned %s" % (record[:12], die, unit, (got or "-")[:12], db[:12]))
    return die, unit, db, record, evidence


def _write(lanes, new_text, write, now):
    p = lanes / NAME
    bak = None
    if not write:
        return None
    if p.exists():
        bak = bak_path(lanes, now)
        shutil.copy2(p, bak)
    tmp = lanes / (".%s.tmp" % NAME)
    tmp.write_text(new_text)
    os.replace(tmp, p)
    return bak


def add(lanes, die, unit, db, record, evidence, index=None, author=None, write=True, now=None, coord=None):
    """-> (row, bak).  Refuses a unit that already has a row, a record that is not the unit's with that database, a torn last row; write=False touches nothing"""
    die, unit, db, record, evidence = check_add(die, unit, db, record, evidence, index)
    lanes = Path(lanes)
    epath, esha = evidence_path(coord or lanes.parent, evidence)
    row = "\t".join((die, unit, db, evidence, record, author or getpass.getuser(), time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now)), esha, epath))
    if write:
        lanes.mkdir(parents=True, exist_ok=True)
    else:                                  # a dry run only reads
        p = lanes / NAME
        old = p.read_text() if p.exists() else ""
        if old and not old.endswith("\n"):
            raise ValueError("%s does not end with a newline: refusing to append to a torn last row" % NAME)
        if [f for _n, f in rows_of(old) if len(f) >= 2 and (f[0], f[1]) == (die, unit)]:
            raise ValueError("%s %s already has a row: remove it first, as its own guarded step" % (die, unit))
        return row, None
    with open(lanes / ".die-bound.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        p = lanes / NAME
        old = p.read_text() if p.exists() else ""
        if old and not old.endswith("\n"):
            raise ValueError("%s does not end with a newline: refusing to append to a torn last row" % NAME)
        dup = [f for _n, f in rows_of(old) if len(f) >= 2 and (f[0], f[1]) == (die, unit)]
        if dup:
            raise ValueError("%s %s already has %d row(s) (database %s): remove it first, as its own guarded step" % (die, unit, len(dup), dup[-1][2][:12] if len(dup[-1]) > 2 else "-"))
        bak = _write(lanes, old + row + "\n", write, now)
    return row, bak


def remove(lanes, die, unit, write=True, now=None):
    """-> (removed rows, bak); refuses a unit with no row"""
    lanes = Path(lanes)
    die, unit = die.strip(), unit.strip()
    if not write:                       # a dry run only reads: no lock file is created
        return _remove_locked(lanes, die, unit, write, now)
    with open(lanes / ".die-bound.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return _remove_locked(lanes, die, unit, write, now)


def _remove_locked(lanes, die, unit, write, now):
    if True:
        p = lanes / NAME
        old = p.read_text() if p.exists() else ""
        if old and not old.endswith("\n"):
            raise ValueError("%s does not end with a newline: refusing to rewrite a torn last row" % NAME)
        keep, gone = [], []
        for ln in old.split("\n"):
            f = ln.split("\t")
            (gone if (ln.strip() and not ln.startswith("#") and len(f) >= 2 and (f[0], f[1]) == (die, unit)) else keep).append(ln)
        if not gone:
            raise ValueError("%s %s has no row" % (die, unit))
        bak = _write(lanes, "\n".join(keep), write, now)
    return gone, bak


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("add", "remove"), help="add: one new row for a unit that has none; remove: removes ALL rows of the unit (dry run unless --write)")
    ap.add_argument("--coord", default=None)
    ap.add_argument("--index", default=None)
    for k in ("die", "unit", "db", "record", "evidence"):
        ap.add_argument("--" + k)
    ap.add_argument("--write", action="store_true", help="really write; without it the row is validated and printed only")
    a = ap.parse_args(argv)
    import hub_coord
    lanes = hub_coord.lanes(hub_coord.resolve(a.coord))
    try:
        if a.cmd == "add":
            index = Path(a.index or os.environ.get("COUNT_INDEX") or (Path.home() / ".local/state/fleet-viz/agidock_archive_index.json"))
            row, bak = add(lanes, a.die or "", a.unit or "", a.db or "", a.record or "", a.evidence or "", index=index, write=a.write, coord=lanes.parent)
            print(("WROTE" if a.write else "DRY RUN (add --write to append)") + ": " + row + ("   (backup %s)" % bak if bak else ""))
        else:
            gone, bak = remove(lanes, a.die or "", a.unit or "", write=a.write)
            print(("REMOVED" if a.write else "DRY RUN (add --write to remove)") + ":\n" + "\n".join("-" + "\t".join(g)[:200] for g in gone) + ("\n(backup %s)" % bak if bak else ""))
    except (ValueError, OSError) as e:
        print("die_bound: refused: %s" % e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
