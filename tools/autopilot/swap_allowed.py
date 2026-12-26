#!/usr/bin/env python3
"""lanes/SWAP-ALLOWED.tsv: the permission list for a COUNTED unit to change its record (COORD R83 (3)).

  die <tab> unit <tab> record sha256 (64 hex, the NEW record) <tab> gate result (text citing the gate and its evidence path) <tab> author <tab> UTC time

stage1_tally keeps the previously counted record of a unit whose pick would change the record unless a row here names the new record (or a DIE-BOUND
row pins the unit to another database: that row is itself the explicit, guarded COORD authorisation); the candidate is reported as 'candidate waiting'.
Absent file = no swap is allowed (every candidate waits): it can only keep a count and its marks, never add credit.  A row with a short record, a
non-hex record, or no gate text is malformed: never a permission.  Rows written before the author / time columns existed (4 columns) still read.

Writer (guarded; DRY RUN unless --write):
  python3 swap_allowed.py add --die KV --unit kv3_pv_v3n --record <64hex> --gate "<text, >= 20 chars, citing a gate / evidence path>" [--coord DIR] [--index F] [--write]
  * the coord tree resolves through hub_coord like every other writer (the hub unless COUNT_COORD / --coord names another tree on a non-hub host);
  * the unit and the candidate record must be in the archive index (die + element, record id).  OWNER 12-06: the archive never blocks; so when AGIdock has no space,
    the newest lanes/ARCHIVE-PENDING.tsv row of exactly this die, unit and record takes the place of the record's index row, by the rule of archive_pending.row_state
    (two different hosts named, both full read-back shas = the database, older read-back < 72 h); it is named in the row.  The unit itself must still be indexed;
  * one row per (die, unit, record); a torn last row is refused; flock on a lock file, the old file is kept as SWAP-ALLOWED.tsv.bak-<UTC>, the new file is
    written beside it and renamed over it (atomic).
A lane running under the same uid can still append a row by hand: this is a detective control (git history of the ledger + the hourly COORD audit), not a
preventive one."""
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

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "fleet"))
import archive_pending  # noqa: E402  (tools/fleet: the host-held archive marker, stdlib only)

# the die names the tally, the reader and this ledger use -> the die names of the archive index (stage1_tally.DIES)
TALLY_TO_ARCHIVE = {"S81": "s81", "HEAD": "s81_head", "QC": "qwen_compute", "KV": "qwen_kvsys", "HBM": "hbm"}
HEX64 = re.compile(r"[0-9a-f]{64}\Z", re.ASCII)
PATHLIKE = re.compile(r"[\w.-]+/[\w./-]+")
NAME = "SWAP-ALLOWED.tsv"
HEADER = "# die\tunit\trecord sha256 (new)\tgate result (the gate and its evidence path)\tauthor\tUTC time\tsha256 of the cited evidence file\tcited path (first path of the gate text)\n"
WAITING = "CANDIDATES-WAITING.tsv"     # written by every publish (stage1_tally): the candidates that wait for a row here
MIN_GATE = 20


def read_text(text):
    allowed, bad = set(), []
    for n, ln in enumerate(text.split("\n"), 1):
        if not ln.strip() or ln.startswith("#"):
            continue
        f = ln.split("\t")
        if len(f) >= 4 and f[0].strip() and f[1].strip() and HEX64.match(f[2].strip()) and f[3].strip():
            allowed.add((f[0].strip(), f[1].strip(), f[2].strip()))
        else:
            bad.append("%s:%d" % (NAME, n))
    return allowed, bad


def read(lanes):
    """-> ({(die, unit, record)}, [malformed lines]); an unreadable or absent file allows nothing"""
    try:
        return read_text((Path(lanes) / NAME).read_text())
    except OSError:
        return set(), []


def index_rows(index):
    """-> {(die, element)} and {(die, element, record)} of the archive index"""
    a = json.loads(Path(index).read_text())
    lines = (a.get("agidock_index_tsv") or "").splitlines()
    head = lines[0].split("\t")
    names, recs = set(), set()
    for ln in lines[1:]:
        r = dict(zip(head, ln.split("\t")))
        names.add((r.get("die"), r.get("element")))
        recs.add((r.get("die"), r.get("element"), r.get("record")))
    return names, recs


EVIDENCE_DIRS = ("evidence", "posts")        # the only places under lanes/ a cited file may live


def cited_file(coord, text, what="gate text"):
    """-> (path relative to the coord tree, sha256 hex) of the file `text` cites.  The cited file is the FIRST path-like token of the text (a later token never
    stands in for it).  It must: (1) lie under the coord tree (a real file above it is refused as OUTSIDE, not as missing); (2) be an existing regular file;
    (3) live under lanes/evidence/ or lanes/posts/ (an ALLOW-LIST: a ledger at lanes/ top level, lanes/sub/X, './DIE-BOUND.tsv' at the coord root and every other
    place are refused); (4) be non-empty; (5) not be a byte copy of a ledger at lanes/ top level (a ledger copied under evidence/ is still the ledger).
    The writers open it and store its path AND sha."""
    import hashlib
    root = Path(coord).resolve()
    toks = PATHLIKE.findall(text)
    if not toks:
        raise ValueError("the %s cites no path (a path with a '/')" % what)
    tok = toks[0].rstrip(".,;:)")
    p = (root / tok).resolve()
    if root not in p.parents:
        raise ValueError("the FIRST path the %s cites (%s) is outside the coord tree (%s)" % (what, tok, root))
    if not p.is_file():
        raise ValueError("the FIRST path the %s cites (%s) does not exist as a file under the coord tree (%s): the writer opens the evidence file" % (what, tok, root))
    rel = p.relative_to(root)
    if not (len(rel.parts) >= 3 and rel.parts[0] == "lanes" and rel.parts[1] in EVIDENCE_DIRS):
        raise ValueError("%s is not evidence: a cited file must live under lanes/evidence/ or lanes/posts/ (a ledger, lanes/sub/X or a file at the coord root is refused)" % tok)
    data = p.read_bytes()
    if not data:
        raise ValueError("the cited evidence file %s is empty" % tok)
    sha = hashlib.sha256(data).hexdigest()
    for led in (root / "lanes").glob("*.tsv"):
        try:
            if led.is_file() and hashlib.sha256(led.read_bytes()).hexdigest() == sha:
                raise ValueError("%s is a byte copy of the ledger %s: a copied ledger is not evidence" % (tok, led.name))
        except OSError:
            continue
    return str(rel), sha


def evidence_file(coord, gate):
    """the swap row's cited evidence (see cited_file); the writer opens the file and stores its path AND sha"""
    return cited_file(coord, gate, "gate text")


def host_held(rows, die, unit, record, now=None):
    """the ARCHIVE-PENDING marker of exactly this die, unit and record -> (basis text, "") or (None, why).  The newest row of the record decides: a bad or expired
    refresh never falls back to an older good row"""
    mine = [r for r in rows or () if (r.get("die"), r.get("unit"), r.get("record_sha256")) == (die, unit, record)]
    if not mine:
        return None, "no ARCHIVE-PENDING row for it"
    basis, why = archive_pending.for_record(mine, record, mine[-1].get("db_sha256"), time.time() if now is None else now)
    return (basis, "") if basis else (None, "ARCHIVE-PENDING " + (why or "row not usable"))


def check(die, unit, record, gate, index, pending=None, now=None):
    """-> the cleaned (die, unit, record, gate); ValueError says why a row is refused.  pending = rows of ARCHIVE-PENDING.tsv (archive_pending.read_rows)"""
    die, unit, record, gate = die.strip(), unit.strip(), record.strip(), " ".join(gate.split())
    if not (die and unit) or "\t" in die + unit:
        raise ValueError("die and unit are required")
    if die not in TALLY_TO_ARCHIVE:
        by_archive = {v: k for k, v in TALLY_TO_ARCHIVE.items()}
        raise ValueError("the die is the tally's name (%s)%s" % ("/".join(TALLY_TO_ARCHIVE), "; use %s, not the archive name %s" % (by_archive[die], die) if die in by_archive else ""))
    if not HEX64.match(record):
        raise ValueError("the record must be 64 lowercase hex")
    if len(gate) < MIN_GATE or not PATHLIKE.search(gate):
        raise ValueError("the gate result must be >= %d chars and cite the gate / evidence path (a path with a '/')" % MIN_GATE)
    if index is not None:
        names, recs = index_rows(index)
        adie = TALLY_TO_ARCHIVE[die]
        if (adie, unit) not in names:
            raise ValueError("%s %s is not a unit of the archive index (die %s)" % (die, unit, adie))
        if (adie, unit, record) not in recs:
            basis, why = host_held(pending, die, unit, record, now)
            if not basis:
                raise ValueError("record %s is not in the archive index for %s %s (die %s), and %s" % (record[:12], die, unit, adie, why))
            gate += " [not in the archive index; %s]" % basis
    return die, unit, record, gate


def append(lanes, die, unit, record, gate, index=None, author=None, write=True, now=None, coord=None):
    """-> (the row, the .bak path or None).  Guarded: validates, takes the lock, refuses a duplicate or a torn last row; with write=False nothing is touched"""
    lanes = Path(lanes)
    die, unit, record, gate = check(die, unit, record, gate, index, pending=archive_pending.read_rows(lanes / "ARCHIVE-PENDING.tsv"), now=now)
    epath, esha = evidence_file(coord or lanes.parent, gate)
    row = "\t".join((die, unit, record, gate, author or getpass.getuser(), time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now)), esha, epath))
    p = lanes / NAME
    if not write:                       # a dry run creates no directory and no lock file: it only reads (credit_repair plans through it)
        old = p.read_text() if p.exists() else ""
        if (die, unit, record) in read_text(old)[0]:
            raise ValueError("already allowed: %s %s %s" % (die, unit, record[:12]))
        if old and not old.endswith("\n"):
            raise ValueError("%s does not end with a newline: refusing to append to a torn last row" % NAME)
        return row, None
    lanes.mkdir(parents=True, exist_ok=True)
    with open(lanes / (".swap-allowed.lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        old = p.read_text() if p.exists() else ""
        if (die, unit, record) in read_text(old)[0]:
            raise ValueError("already allowed: %s %s %s" % (die, unit, record[:12]))
        if old and not old.endswith("\n"):
            raise ValueError("%s does not end with a newline: refusing to append to a torn last row" % NAME)
        if not write:
            return row, None
        bak = None
        if p.exists():
            bak = lanes / ("%s.bak-%s" % (NAME, time.strftime("%Y%m%dT%H%M%SZ", time.gmtime(now))))
            shutil.copy2(p, bak)
        tmp = lanes / (".%s.tmp" % NAME)
        tmp.write_text((old or HEADER) + row + "\n")
        os.replace(tmp, p)
    return row, bak


def waiting_text(lanes):
    """the candidates the last publish held back (lanes/CANDIDATES-WAITING.tsv): unit, counted record, candidate record / database, tier flags, generated time,
    and whether a row here already names the candidate (then it only waits for the pick)"""
    try:
        lines = [ln for ln in (Path(lanes) / WAITING).read_text().split("\n") if ln.strip()]
    except OSError:
        return "no %s (no publish has written it yet)" % WAITING
    allowed = read(lanes)[0]
    out = [lines[0]] if lines and lines[0].startswith("#") else []
    for ln in lines[len(out):]:
        f = ln.split("\t")
        named = len(f) > 3 and (f[0], f[1], f[3]) in allowed
        out.append(ln + "\t" + ("ROW-EXISTS" if named else "NO-ROW"))
    return "\n".join(out) if len(out) > 1 else "\n".join(out + ["no candidate is waiting"])


def default_index():
    return Path(os.environ.get("COUNT_INDEX") or (Path.home() / ".local/state/fleet-viz/agidock_archive_index.json"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("add", "list", "list-waiting"))
    ap.add_argument("--coord", default=None, help="coord tree (default: $COUNT_COORD, else the hub, through hub_coord.resolve)")
    ap.add_argument("--index", default=None, help="archive index json (default: $COUNT_INDEX, else the fleet-viz state copy)")
    ap.add_argument("--die")
    ap.add_argument("--unit")
    ap.add_argument("--record")
    ap.add_argument("--gate")
    ap.add_argument("--write", action="store_true", help="really write; without it the row is validated and printed only")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import hub_coord
    lanes = hub_coord.lanes(hub_coord.resolve(a.coord))
    if a.cmd == "list-waiting":
        print(waiting_text(lanes))
        return 0
    if a.cmd == "list":
        allowed, bad = read(lanes)
        print("\n".join("\t".join(x) for x in sorted(allowed)), "malformed: %s" % bad if bad else "")
        return 0
    try:
        row, bak = append(lanes, a.die or "", a.unit or "", a.record or "", a.gate or "", index=Path(a.index) if a.index else default_index(), write=a.write)
    except (ValueError, OSError) as e:
        print("swap_allowed: refused: %s" % e, file=sys.stderr)
        return 2
    print(("WROTE" if a.write else "DRY RUN (add --write to append)") + ": " + row + ("   (backup %s)" % bak if bak else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
