#!/usr/bin/env python3
"""repair_ledger: repaired databases that are CLEAN (drc_truth real 0, short scan 0) but NOT CREDITED (CLOSURE-DRC 12-19, tooling d).

credit_repair.py cannot list them: its wave file needs a signoff.json and a record sha, which exist only after the re-sign.  This tool keeps ONE append-only
file, lanes/REPAIRED-CANDIDATES.tsv, written only by `add`; every other command, and the stage1_tally line, only READS.  It never writes the tally, SWAP-ALLOWED,
the sweep results or the archive index, and it credits nothing.

  repair_ledger.py add --die D --unit U --db SHA256 --base SHA256 --host H --path P --truth RESULT.json --short SHORT.json --short-odb-sha SHA256 [--image ID] --lane L [--coord DIR]
      refuses unless RESULT.json names odb_sha256 == --db and real_candidates == 0 (an int, not a bool), SHORT.json has shorts == 0 (top level, an int), and
      --base equals the unit's counted sha (column odb_sha256, the 9th) in lanes/STAGE1-TALLY.tsv at that moment.  Stores the sha256 of both evidence files and
      --short-odb-sha (REQUIRED, must equal --db: the short scan names no database itself) and the image id (--image; "image-unrecorded" when not given).  One row per (die, unit, db); a torn last row is refused; flock; the file is only appended.
  repair_ledger.py list [--older-than 2d] [--coord DIR] [--receipts DIR ...] [--index F]
      WAITING: the unit is still counted on --base (unit, db, age in days, furthest step proven from FILES).  CREDITED (the tally counts --db) rows drop out.
      STALE (the tally counts a third sha: the unit moved on) rows are shown apart, never dropped.  --older-than Nd exits 1 when any WAITING row is that old.
Steps proven from files, in order: drc_truth, short (the ledger row), route_bind (a route_binding.json entry with odb_sha256 == db beside the row's path /
evidence, or in --receipts), signoff (a signoff.json whose inputs.odb_sha256 == db, same places), exported (an archive index row whose sha256 == db), sweep (a
judged OK real-0 row of the database in the sweep results), swap-allowed (a SWAP-ALLOWED row of the unit and the indexed record)."""
import argparse
import fcntl
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import credit_repair  # noqa: E402
import swap_allowed  # noqa: E402

HEX64 = re.compile(r"[0-9a-f]{64}\Z", re.ASCII)
NAME = "REPAIRED-CANDIDATES.tsv"
COLS = ("time", "die", "unit", "db", "base", "host", "path", "truth", "truth_sha256", "short", "short_sha256", "short_odb_sha256", "image_id", "lane")
HEADER = "# " + "\t".join(COLS) + "\n"
STEPS = ("drc_truth", "short", "route_bind", "signoff", "exported", "sweep", "swap-allowed")
STAMP = "%Y-%m-%dT%H:%M:%SZ"


def sha_of(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def counted_sha(coord, die, unit):
    """-> the unit's counted odb_sha256 (the 9th column of the tally) or ''"""
    try:
        text = (Path(coord) / "lanes" / "STAGE1-TALLY.tsv").read_text()
    except OSError:
        return ""
    head = None
    for ln in text.split("\n"):
        if not ln.strip() or ln.startswith("#"):
            continue
        f = ln.split("\t")
        if head is None:
            head = f
        elif len(f) >= 9 and f[0] == die and f[1] == unit:
            return f[8]
    return ""


def _json(path):
    try:
        got = json.loads(Path(path).read_text())
    except (OSError, ValueError) as e:
        raise ValueError("%s: not readable json (%s)" % (path, e))
    if not isinstance(got, dict):
        raise ValueError("%s: not a json object" % path)
    return got


def _int(v):
    return isinstance(v, int) and not isinstance(v, bool)


IMAGE_UNRECORDED = "image-unrecorded"


def check_add(coord, die, unit, db, base, truth, short, short_odb):
    """ValueError names the refusal.  A short scan names no database itself, so --short-odb-sha (the database the scan was run on, from its own log / receipt)
    must be given and equal --db"""
    for name, v in (("--db", db), ("--base", base), ("--short-odb-sha", short_odb)):
        if not HEX64.match(v or ""):
            raise ValueError("%s must be 64 hex" % name)
    if die not in swap_allowed.TALLY_TO_ARCHIVE:
        raise ValueError("unknown die %r" % die)
    t = _json(truth)
    if t.get("odb_sha256") != db:
        raise ValueError("%s names database %s, not %s: the evidence is of another database" % (truth, str(t.get("odb_sha256"))[:12], db[:12]))
    if not _int(t.get("real_candidates")) or t["real_candidates"] != 0:
        raise ValueError("%s: real_candidates is %r, not 0: the database is not clean" % (truth, t.get("real_candidates")))
    if short_odb != db:
        raise ValueError("--short-odb-sha %s is not --db %s: the short scan was run on another database" % (short_odb[:12], db[:12]))
    s = _json(short)
    if not _int(s.get("shorts")) or s["shorts"] != 0:
        raise ValueError("%s: shorts is %r, not 0: the short scan is not clean" % (short, s.get("shorts")))
    now = counted_sha(coord, die, unit)
    if base != now:
        raise ValueError("--base %s is not the counted sha of %s %s (%s now): the unit moved on or the base is wrong" % (base[:12], die, unit, now[:12] or "not counted"))


def read_rows(coord):
    """-> [dict] of the ledger; a malformed row is an error, never skipped"""
    p = Path(coord) / "lanes" / NAME
    try:
        text = p.read_text()
    except FileNotFoundError:
        return []                                # no ledger yet; any other read error (a directory, permissions) is raised, never read as empty
    out = []
    for n, ln in enumerate(text.split("\n"), 1):
        if not ln.strip() or ln.startswith("#"):
            continue
        f = ln.split("\t")
        if len(f) != len(COLS) or not HEX64.match(f[3]) or not HEX64.match(f[4]):
            raise ValueError("%s:%d: malformed row" % (NAME, n))
        try:
            time.strptime(f[0], STAMP)
        except ValueError:
            raise ValueError("%s:%d: bad time column %r" % (NAME, n, f[0][:30]))
        out.append(dict(zip(COLS, f)))
    return out


def add(coord, die, unit, db, base, host, path, truth, short, lane, short_odb=None, image=None, now=None):
    check_add(coord, die, unit, db, base, truth, short, short_odb)
    img = image or IMAGE_UNRECORDED          # drc_truth result.json carries no image id: said in the row, never silently blank
    lanes = Path(coord) / "lanes"
    lanes.mkdir(parents=True, exist_ok=True)
    row = dict(time=time.strftime(STAMP, time.gmtime(now)), die=die, unit=unit, db=db, base=base, host=host, path=path, truth=str(truth),
               truth_sha256=sha_of(truth), short=str(short), short_sha256=sha_of(short), short_odb_sha256=short_odb, image_id=img, lane=lane)
    for k, v in row.items():
        if "\t" in v or "\n" in v:
            raise ValueError("%s has a tab or newline" % k)
    with open(lanes / (NAME + ".lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        p = lanes / NAME
        old = p.read_text() if p.exists() else ""
        if old and not old.endswith("\n"):
            raise ValueError("%s ends in a torn row: refusing to append" % NAME)
        if any((r["die"], r["unit"], r["db"]) == (die, unit, db) for r in read_rows(coord)):
            raise ValueError("a row of %s %s on %s exists already" % (die, unit, db[:12]))
        with open(p, "a") as fh:
            if not old:
                fh.write(HEADER)
            fh.write("\t".join(row[c] for c in COLS) + "\n")
    return row


def _age_days(stamp, now):
    import calendar
    return max(0.0, (now - calendar.timegm(time.strptime(stamp, STAMP))) / 86400.0)


def _has_entry(path, key, db):
    try:
        doc = json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return False
    if not isinstance(doc, dict):
        return False
    items = doc.get("entries") if key == "entries" else [doc.get("inputs") or {}]
    return isinstance(items, list) and any(isinstance(e, dict) and e.get("odb_sha256") == db for e in items)


def steps_of(coord, r, receipts=(), index=None):
    """-> the list of STEPS proven from files for this row"""
    db, done = r["db"], ["drc_truth", "short"]
    dirs = {Path(x) for x in receipts}
    for p in (r["path"], r["truth"], r["short"]):
        dirs.add(Path(p) if Path(p).is_dir() else Path(p).parent)
    if any(_has_entry(d / "route_binding.json", "entries", db) for d in dirs):
        done.append("route_bind")
    if any(_has_entry(d / "signoff.json", "inputs", db) for d in dirs):
        done.append("signoff")
    rec = None
    if index and Path(index).is_file():
        lines = (json.loads(Path(index).read_text()).get("agidock_index_tsv") or "").splitlines()
        head = lines[0].split("\t") if lines else []
        for ln in lines[1:]:
            x = dict(zip(head, ln.split("\t")))
            if x.get("sha256") == db:
                rec = x.get("record")
                done.append("exported")
                break
    sweeps, _ = credit_repair.sweep_rows(coord)
    if db in sweeps and sweeps[db][0] == 0:
        done.append("sweep")
    if rec and (r["die"], r["unit"], rec) in swap_allowed.read(Path(coord) / "lanes")[0]:
        done.append("swap-allowed")
    return done


def classify(coord, rows):
    """-> (waiting, stale, credited): the rows split by the tally's counted sha (column odb_sha256) of the unit"""
    waiting, stale, credited = [], [], []
    for r in rows:
        now = counted_sha(coord, r["die"], r["unit"])
        (credited if now == r["db"] else waiting if now == r["base"] else stale).append(r)
    return waiting, stale, credited


def list_text(coord, now=None, receipts=(), index=None, older=None):
    """-> (text, n_waiting, n_older)"""
    now = time.time() if now is None else now
    waiting, stale, credited = classify(coord, read_rows(coord))
    out = ["REPAIRED, NOT CREDITED: %d waiting, %d stale, %d credited (dropped)" % (len(waiting), len(stale), len(credited)),
           "unit\tdb\tage_days\tfurthest step proven from files\tall steps"]
    n_old = 0
    for r in sorted(waiting, key=lambda r: r["time"]):
        age = _age_days(r["time"], now)
        n_old += older is not None and age >= older
        st = steps_of(coord, r, receipts, index)
        out.append("%s %s\t%s\t%.1f\t%s\t%s" % (r["die"], r["unit"], r["db"][:12], age, st[-1], ",".join(st)))
    if stale:
        out.append("STALE (the unit moved on: counted sha is not the base; kept, never dropped):")
        for r in stale:
            out.append("%s %s\tdb %s\tbase %s\tcounted now %s" % (r["die"], r["unit"], r["db"][:12], r["base"][:12], counted_sha(coord, r["die"], r["unit"])[:12] or "none"))
    return "\n".join(out) + "\n", len(waiting), n_old


def summary_line(coord, now=None):
    """the one line stage1_tally prints; a ledger that cannot be read says so instead of reading 0"""
    try:
        now = time.time() if now is None else now
        waiting, _, _ = classify(coord, read_rows(coord))
        oldest = max((_age_days(r["time"], now) for r in waiting), default=0.0)
    except Exception as e:                       # the publish must never fail or change the count because of this ledger
        return "REPAIRED, NOT CREDITED: UNREADABLE (%s)\n" % str(e).replace("\n", " ")[:120]
    return "REPAIRED, NOT CREDITED: %d (oldest %.0f days)\n" % (len(waiting), oldest)


def _days(text):
    m = re.fullmatch(r"(\d+(?:\.\d+)?)d", text)
    if not m:
        raise argparse.ArgumentTypeError("--older-than wants Nd, e.g. 2d")
    return float(m.group(1))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a_ = sub.add_parser("add")
    a_.add_argument("--short-odb-sha", required=True)
    a_.add_argument("--image", default=None)
    for k in ("die", "unit", "db", "base", "host", "path", "truth", "short", "lane"):
        a_.add_argument("--" + k, required=True)
    l_ = sub.add_parser("list")
    l_.add_argument("--older-than", type=_days, default=None)
    l_.add_argument("--receipts", action="append", default=[])
    l_.add_argument("--index", default=None)
    for p in (a_, l_):
        p.add_argument("--coord", default=None)
    a = ap.parse_args(argv)
    import hub_coord
    try:
        coord = hub_coord.resolve(a.coord)
    except hub_coord.CoordError as e:
        print("repair_ledger: %s" % str(e).splitlines()[0], file=sys.stderr)
        return 2
    try:
        if a.cmd == "add":
            r = add(coord, a.die, a.unit, a.db, a.base, a.host, a.path, a.truth, a.short, a.lane, short_odb=a.short_odb_sha, image=a.image)
            print("repair_ledger: added %s %s %s" % (r["die"], r["unit"], r["db"][:12]))
            return 0
        index = a.index or os.environ.get("COUNT_INDEX") or str(Path.home() / ".local/state/fleet-viz/agidock_archive_index.json")
        text, _, old = list_text(coord, receipts=a.receipts, index=index, older=a.older_than)
        print(text, end="")
        return 1 if (a.older_than is not None and old) else 0
    except (ValueError, OSError) as e:
        print("repair_ledger: %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
