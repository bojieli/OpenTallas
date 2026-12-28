#!/usr/bin/env python3
"""die_fit_row.py: compute and append ONE row of lanes/DIE-FIT.tsv (STACK-TOOLS-2 12-19, spec spec_die_fit_row).

Since #403 a DIE-BOUND pin moves a counted unit only onto a database with a FITS row for (die, unit, db12) in lanes/DIE-FIT.tsv
(stage1_tally.die_fit_fits, the only reader of the FITS rows).  The file used to be written only by the hub-local fitcmp.py, which
REWRITES the whole file from the tally and drops rows on other hashes.  This tool writes one row and never touches any other.

    die_fit_row.py DIE UNIT DB_SHA256 --ports PORTS.json[.gz] --pins PINS.json[.gz] --tally STAGE1-TALLY.tsv
                   [--candidates CANDIDATES-WAITING.tsv] [--index ARCHIVE-INDEX.json] [--slot-outlines SLOT-OUTLINES.tsv] [--file lanes/DIE-FIT.tsv] [--write]

Default is a DRY RUN: the one row and the unified diff the append would make; the file is not touched.  --write appends exactly one row
(flock on the file, timestamped backup, header checked first, append only; a second row for the same (die, unit, db12) only with another plan sha than the rows there, the newest row of a key decides, a FITS -> not FITS change is reported loudly) and needs --slot-outlines
(a FITS row without the outline check would be a verdict nobody measured).  The verdict is recomputed here by fit_verdict(); there is no
way to pass one in.

The database must be known: a row of the tally for (die, unit) with this odb_sha256 (stage1 / signed from that row), or, for a pin-swap target that is still
an uncounted CANDIDATE, a row of --candidates (lanes/CANDIDATES-WAITING.tsv) or --index (archive index, sha256 or legacy odb_sha256 column) for the same die and unit (the row then
says stage1 no / signed no).  A sha known to none of them, or a candidate of another die or unit, is refused.  --tally is always required.

Known mismatch with the spec text: fitcmp.py (kept as is) puts a core-face pin that is off position (> 1 um) in `moved` (PIN-MOVED), not in the soft
STRAP-OR-TAP-POSITION class the spec says; only faces other than E/W/N/S/core are soft.  Refusals exit 2 and print no verdict: unreadable files, a pin dump of another sha or with an error, a sha that is
known to none of tally / candidates / index for (die, unit), a NOT-CHECKED verdict (a non-measurement is not a row), a duplicate key, another header.

fit_verdict is the comparison of fitcmp.py moved here as a pure function, same rules in the same order.  STALE (TOOLFIX 12-23): a new row ends its examples column with ` plan=<sha12>` = plan_sha(ports of the unit, slot outline); `die_fit_row.py stale --file DIE-FIT.tsv
--slot-outlines S --ports DIE=PORTS` (read only) shows a FITS row whose plan sha is no longer the current one as STALE, one without a plan sha as FITS-NO-PLAN-SHA.  Nothing
reads that state: stage1_tally.die_fit_fits is unchanged, so no count moves.  Producing a pin dump for a new
database (defx / odbx) is a separate step: without one the tool says so and stops.
"""
import argparse
import csv
import difflib
import fcntl
import gzip
import hashlib
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path

HEADER = "die\tunit\tstage1\tsigned\tdb\tverdict\tmissing\tmissing_clock_taps\tmoved\texamples"
ALONG = 0.0025          # um, along the face of an edge pin
ACROSS = 1.0            # um, across it
OUTLINE_TOL = 0.01      # um, bbox against the slot outline
TAP = re.compile(r"(clk|ck)(_[tc]\d+)?\[0\]$")
NOT_CHECKED = "NOT-CHECKED"


class Refused(Exception):
    """a refusal: rc 2, no verdict printed"""


def norm(name):
    return name if name.endswith("]") else name + "[0]"


def fit_verdict(plan_ports, db_pins, bbox, slot, sha=True):
    """-> (verdict, missing, taps, moved, soft) with the four lists of normalised names; verdict as in fitcmp.py.
    plan_ports: {"pins": {name: [layer, x, y, face]}, "errors": [...]} or None; db_pins: {name: [layer, x, y]} or None; bbox [x0, y0, x1, y1];
    slot (w, h); None = the slot list has no line for the block: NOT-CHECKED, whatever the pins say (COORD 12-26: kv3_io_ft and kv3_io_ft_v1 got FITS that
    way, built 1,200.96 and 1,278.72 um wide for slots of 3,741.12 and 3,818.88 um); sha False = no database cited."""
    miss, moved, tap, soft = [], [], [], []
    if not sha:
        return "NOT-CHECKED no database cited (signed flag only)", miss, tap, moved, soft
    if not db_pins:
        return "NOT-CHECKED layout not read", miss, tap, moved, soft
    P = plan_ports
    # Preserve legacy count notices. "interior pins: <exception>" means
    # planports.py returned a partial pin list, even if every bus pin fits.
    if not P or not P.get("pins") or any(
        not isinstance(e, str) or not re.fullmatch(r"interior pins [0-9]+", e)
        for e in P.get("errors") or []
    ):
        return "NOT-CHECKED no plan ports", miss, tap, moved, soft
    pins = {norm(x): y for x, y in db_pins.items()}
    for name, p in P["pins"].items():
        key = norm(name)
        g = pins.get(key)
        if g is None:
            (tap if TAP.match(key) else miss).append(key)
            continue
        layer, px, py, face = p[:4]
        if face in ("E", "W"):
            bad = g[0] != layer or abs(g[2] - py) > ALONG or abs(g[1] - px) > ACROSS
        elif face in ("N", "S"):
            bad = g[0] != layer or abs(g[1] - px) > ALONG or abs(g[2] - py) > ACROSS
        else:
            bad = abs(g[1] - px) > ACROSS or abs(g[2] - py) > ACROSS
        if bad:
            (soft if face not in ("E", "W", "N", "S", "core") else moved).append(key)
    wh = (bbox[2] - bbox[0], bbox[3] - bbox[1])
    if not slot:
        v = "NOT-CHECKED no slot outline for this block"
    elif abs(wh[0] - slot[0]) > OUTLINE_TOL or abs(wh[1] - slot[1]) > OUTLINE_TOL:
        v = "OUTLINE"
    elif miss:
        v = "PORT-MISSING"
    elif moved:
        v = "PIN-MOVED"
    elif tap:
        v = "CLOCK-TAP-ONLY"
    elif soft:
        v = "STRAP-OR-TAP-POSITION"
    else:
        v = "FITS"
    return v, miss, tap, moved, soft


def examples(miss, tap, moved, soft, note=""):
    """fitcmp.py's examples column: the first 4 of missing + moved + taps + soft, then the soft count"""
    text = ",".join((miss + moved + tap + soft)[:4]) + (" strap/tap-moved %d" % len(soft) if soft else "")
    return text or note


def plan_sha(plan_ports, slot):
    """TOOLFIX 12-23 (COORD, DIE-KV): sha256[:12] of what a verdict was measured against: the slot outline (w, h) and every plan-port key of the unit
    (pins with layer / x / y / face = the pin sides, and any other key such as cuts); only the free-text `errors` notices are left out."""
    ports = {k: plan_ports[k] for k in sorted(plan_ports) if k != "errors"} if isinstance(plan_ports, dict) else {}
    blob = json.dumps({"slot": [float(x) for x in slot] if slot else None, "ports": ports}, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(blob.encode()).hexdigest()[:12]


PLAN_TOKEN = re.compile(r" plan=([0-9a-f]{12})$")


def row_plan(row):
    """-> the plan sha12 a row was measured on (the ` plan=<sha12>` token at the end of its examples column), or None for a row without one"""
    m = PLAN_TOKEN.search(row.rstrip("\n").split("\t")[-1])
    return m.group(1) if m else None


def row_for(die, unit, sha, stage1, signed, plan_ports, db_pins, bbox, slot, note="plan ports vs pin dump (die_fit_row)", plan=None):
    """-> the one row (a tab-joined line without the newline); plan = plan_sha(...) is appended to the examples column as ` plan=<sha12>`"""
    v, miss, tap, moved, soft = fit_verdict(plan_ports, db_pins, bbox, slot)
    ex = examples(miss, tap, moved, soft, note) + (" plan=" + plan if plan else "")
    return "\t".join((die, unit, stage1, signed, sha[:12], v, str(len(miss)), str(len(tap)), str(len(moved)), ex))


def stale_state(row, current, slot=True):
    """-> FITS | STALE | FITS-NO-SLOT | FITS-NO-PLAN-SHA | UNKNOWN-CURRENT | the row's own verdict.  `current` = the plan sha12 now (None = not known).
    A FITS row whose plan sha differs from the current one is STALE; a FITS row without a plan sha cannot be judged (FITS-NO-PLAN-SHA);
    a FITS row whose current plan is unknown is UNKNOWN-CURRENT.  Report only: nothing reads this state to change a count."""
    v = verdict_of(row)
    if v != "FITS":
        return v
    if not slot:                        # a FITS written before 12-26 for a block without a slot line: its outline was never compared
        return "FITS-NO-SLOT"
    have = row_plan(row)
    if have is None:
        return "FITS-NO-PLAN-SHA"
    if current is None:
        return "UNKNOWN-CURRENT"
    return "FITS" if have == current else "STALE"


def stale_main(argv):
    """die_fit_row.py stale --file DIE-FIT.tsv --slot-outlines S.tsv --ports DIE=PORTS.json [--ports DIE2=...]: READ ONLY.
    Per (die, unit, db12) FITS row: the current plan sha from that die's ports file and the slot outline; prints the states and per-die counts."""
    ap = argparse.ArgumentParser(prog="die_fit_row.py stale")
    ap.add_argument("--file", required=True)
    ap.add_argument("--slot-outlines", required=True)
    ap.add_argument("--ports", action="append", default=[], help="DIE=PORTS.json[.gz] (repeat per die)")
    a = ap.parse_args(argv)
    try:
        ports = {}
        for spec in a.ports:
            d, _, pth = spec.partition("=")
            if not pth:
                raise Refused("--ports needs DIE=PATH, got %r" % spec)
            ports[d] = _load_json(pth, "ports file")
        text = Path(a.file).read_text(errors="surrogateescape")
        check_header(text, Path(a.file).name)
        counts, stale_rows, no_slot = {}, [], []
        for ln in newest_rows(text).values():
            f = ln.split("\t")
            if len(f) != 10:
                continue
            P = (ports.get(f[0]) or {}).get(f[1]) if isinstance(ports.get(f[0]), dict) else None
            slot = read_slot(a.slot_outlines, f[0], f[1])
            cur = plan_sha(P, slot) if P else None
            st = stale_state(ln, cur, slot)
            counts.setdefault(f[0], {}).setdefault(st, 0)
            counts[f[0]][st] += 1
            if st == "FITS-NO-SLOT":
                no_slot.append((f[0], f[1], f[4]))
            if st == "STALE":
                stale_rows.append((f[0], f[1], f[4], row_plan(ln), cur))
    except (Refused, OSError) as e:
        print("die_fit_row stale: refused: %s" % e, file=sys.stderr)
        return 2
    for d in sorted(counts):
        print("DIE %s %s" % (d, " ".join("%s=%d" % (k, v) for k, v in sorted(counts[d].items()))))
    for r in stale_rows:
        print("STALE %s %s db %s measured-on %s now %s" % r)
    for r in no_slot:
        print("FITS-NO-SLOT %s %s db %s: no slot outline is listed, so this FITS never compared the outline" % r)
    print("READ ONLY: %s not touched" % a.file)
    return 0


def verdict_of(row):
    return row.split("\t")[5]


def key_of(row):
    f = row.split("\t")
    return (f[0], f[1], f[4])


def _data_lines(text):
    return [ln for ln in text.split("\n") if ln.strip() and not ln.startswith("#")]


def check_header(text, name="DIE-FIT.tsv"):
    """the first non-comment line must be the DIE-FIT header, byte for byte"""
    lines = _data_lines(text)
    if not lines or lines[0] != HEADER:
        raise Refused("%s has no / another header (first data line %r): refusing to append, a file is never rewritten to fit" % (name, lines[0][:60] if lines else ""))


def _check_row(row):
    f = row.split("\t")
    if len(f) != 10 or "\n" in row:
        raise Refused("a DIE-FIT row has 10 tab-separated columns (got %d)" % len(f))
    if f[5].startswith(NOT_CHECKED) or not f[5]:
        raise Refused("verdict %r is not a measurement: NOT-CHECKED is never a row" % f[5])


def check_append(text, row, name="DIE-FIT.tsv"):
    """validate appending `row` to the file text `text`; raises Refused"""
    _check_row(row)
    check_header(text, name)
    if text and not text.endswith("\n"):
        raise Refused("%s does not end with a newline: refusing to append to a torn last row" % name)
    k = key_of(row)
    new_plan = row_plan(row)
    for ln in _data_lines(text)[1:]:
        f = ln.split("\t")
        if len(f) >= 5 and (f[0], f[1], f[4]) == k:
            # PLAN-SUPERSEDE 12-25 (COORD): a second row for the same (die, unit, db12) is a NEW measurement only when it names another plan sha than
            # every earlier row (an earlier row without a plan sha names none, so any plan sha differs).  The same plan again, or a new row
            # without a plan sha, is still refused.  Nothing here changes an old line: the file only grows, readers take the NEWEST row of a key.
            if new_plan is None or row_plan(ln) == new_plan:
                raise Refused("a row for %s %s db %s already exists (verdict %s%s): a second row is accepted only for another plan sha than the rows already there" % (
                    k + (f[5] if len(f) > 5 else "?", ", plan " + (row_plan(ln) or "none") if new_plan is not None else "")))


def newest_rows(text):
    """-> {(die, unit, db12): the newest (last) data line of that key}; the file only grows, so the last line of a key is the current measurement"""
    out = {}
    for ln in _data_lines(text)[1:]:
        f = ln.split("\t")
        if len(f) >= 6:
            out[(f[0], f[1], f[4])] = ln
    return out


def verdict_change(text, row):
    """-> (old verdict, new verdict) when `row` supersedes a NEWEST earlier row of its key whose verdict is FITS and the new one is not; else None"""
    old = newest_rows(text).get(key_of(row))
    if old is not None and verdict_of(old) == "FITS" and verdict_of(row) != "FITS":
        return verdict_of(old), verdict_of(row)
    return None


def diff_text(old, row, name="DIE-FIT.tsv"):
    def lines(t):                                   # split on \n only: a stray \r inside a row is not a line break
        return [x + "\n" for x in t.split("\n")[:-1]] + ([t.rsplit("\n", 1)[-1]] if t and not t.endswith("\n") else [])
    return "".join(difflib.unified_diff(lines(old), lines(old + row + "\n"), "a/" + name, "b/" + name, n=1))


def append_row(path, row, now=None):
    """-> the backup path.  Appends ONE row under flock on the file itself, after a backup, header first; every other byte is left as it is"""
    path = Path(path)
    _check_row(row)
    if not path.is_file():
        raise Refused("%s does not exist: a DIE-FIT.tsv is never created here" % path)
    with open(path, "r+b") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        old = fh.read().decode("utf-8", errors="surrogateescape")       # read under the lock: the duplicate check sees every row that landed before us
        check_append(old, row, path.name)
        bak = path.with_name("%s.bak-%s-%d" % (path.name, time.strftime("%Y%m%dT%H%M%SZ", time.gmtime(now)), os.getpid()))
        shutil.copy2(path, bak)
        fh.seek(0, os.SEEK_END)
        fh.write((row + "\n").encode())
        fh.flush()
        os.fsync(fh.fileno())
    return bak


def _load_json(path, what):
    try:
        opener = gzip.open if str(path).endswith(".gz") else open
        with opener(path, "rt") as fh:
            return json.load(fh)
    except (OSError, ValueError) as e:
        raise Refused("cannot read the %s %s: %s" % (what, path, e))


def read_tally(path, die, unit, sha):
    """-> (stage1, signed) of the tally row for (die, unit) whose odb_sha256 is `sha`, or None when the tally has no such row"""
    try:
        lines = [ln for ln in Path(path).read_text().split("\n") if not ln.startswith("#")]
    except OSError as e:
        raise Refused("cannot read the tally %s: %s" % (path, e))
    for r in csv.DictReader(lines, delimiter="\t", quoting=3):
        if r.get("die") == die and r.get("unit") == unit and r.get("odb_sha256") == sha:
            return r.get("stage1") or "", r.get("signed") or ""
    return None


def is_candidate(die, unit, sha, candidates=None, index=None):
    """True when `sha` is a candidate database of (die, unit): a row of lanes/CANDIDATES-WAITING.tsv (die, unit, counted record, candidate record, candidate
    database, ...; written by every publish) or a row of the archive index whose database digest is `sha` (die as the archive names it, element = unit).
    A candidate of another die or unit is not one."""
    if candidates:
        try:
            text = Path(candidates).read_text()
        except OSError as e:
            raise Refused("cannot read the candidates %s: %s" % (candidates, e))
        for ln in text.split("\n"):
            f = ln.split("\t")
            if not ln.startswith("#") and len(f) >= 5 and (f[0], f[1], f[4]) == (die, unit, sha):
                return True
    if index:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
        from swap_allowed import TALLY_TO_ARCHIVE
        try:
            lines = (json.loads(Path(index).read_text()).get("agidock_index_tsv") or "").splitlines()
        except (OSError, ValueError) as e:
            raise Refused("cannot read the archive index %s: %s" % (index, e))
        head = lines[0].split("\t") if lines else []
        # die_bound.index_pairs reads the database hash from sha256 in the fleet index.
        # Recognize that exact schema so an unrelated digest cannot qualify an export.
        fleet = head == "die element kind record db rtx_db size sha256 pack meta status src".split()
        if len(set(head)) != len(head) or ("sha256" in head and not fleet):
            return False
        key = "sha256" if fleet else "odb_sha256"
        for ln in lines[1:]:
            fields = ln.split("\t")
            if len(fields) != len(head):
                continue
            r = dict(zip(head, fields))
            if fleet and (r["status"] not in {"RTX-FULL-AGI-META", "ARCHIVED-BOTH", "ARCHIVED-BOTH-NO-VIEWPACK",
                                              "ARCHIVED-NO-VIEWPACK", "ARCHIVED-AGIDOCK-1106-RTX-PENDING",
                                              "ARCHIVED-BOTH-VIEWPACK", "ARCHIVED-STREAM"} or not (r["db"] or r["rtx_db"])):
                continue
            if (r.get("die"), r.get("element"), r.get(key)) == (TALLY_TO_ARCHIVE.get(die), unit, sha):
                return True
    return False


def stage1_signed(a, die, unit, sha):
    """-> (stage1, signed): the tally row of that database when it is counted; a candidate database (uncounted) is stage1 no / signed no"""
    t = read_tally(a.tally, die, unit, sha)
    if t is not None:
        return t
    if is_candidate(die, unit, sha, a.candidates, a.index):
        return "no", "no"
    raise Refused("%s %s database %s is in neither the tally %s nor the candidates / archive index given (--candidates, --index): a row for a database nobody knows"
                  % (die, unit, sha[:12], a.tally))


def read_slot(path, die, unit):
    """-> (w, h) of SLOT-OUTLINES (die unit w h ...), with fitcmp.py's fallbacks (unit before '#', unit without '#core'); None when there is none"""
    try:
        text = Path(path).read_text()
    except OSError as e:
        raise Refused("cannot read the slot outlines %s: %s" % (path, e))
    slots = {}
    for ln in text.split("\n"):
        f = ln.split("\t")
        if ln.startswith("#") or len(f) < 4:
            continue
        try:
            slots[(f[0], f[1])] = (float(f[2]), float(f[3]))
        except ValueError:
            continue
    return slots.get((die, unit)) or slots.get((die, unit.split("#")[0])) or slots.get((die, unit[:-5] if unit.endswith("#core") else unit))


def build(a):
    """-> (row, verdict) for the parsed arguments; raises Refused"""
    sha = a.sha
    if not re.fullmatch(r"[0-9a-f]{64}", sha):
        raise Refused("DB_SHA256 must be 64 lowercase hex")
    stage1, signed = stage1_signed(a, a.die, a.unit, sha)
    ports = _load_json(a.ports, "ports file")
    P = ports.get(a.unit) if isinstance(ports, dict) else None
    if not P:
        raise Refused("no plan ports for %s in %s" % (a.unit, a.ports))
    dump = _load_json(a.pins, "pin dump")
    if not isinstance(dump, dict) or dump.get("sha") != sha:
        raise Refused("the pin dump %s is of database %s, not %s" % (a.pins, str((dump or {}).get("sha"))[:12] if isinstance(dump, dict) else "?", sha[:12]))
    if dump.get("error"):
        raise Refused("the pin dump %s has an error: %s" % (a.pins, dump["error"]))
    if not dump.get("pins") or not dump.get("bbox") or len(dump["bbox"]) != 4:
        raise Refused("the pin dump %s has no pins / bbox: the layout was not read" % a.pins)
    slot = read_slot(a.slot_outlines, a.die, a.unit) if a.slot_outlines else None
    if a.write and not a.slot_outlines:
        raise Refused("--write needs --slot-outlines: a FITS row without the outline check is not a measurement")
    row = row_for(a.die, a.unit, sha, stage1, signed, P, dump["pins"], dump["bbox"], slot, plan=plan_sha(P, slot))
    return row


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "stale":
        return stale_main(argv[1:])
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("die")
    ap.add_argument("unit")
    ap.add_argument("sha", metavar="DB_SHA256")
    ap.add_argument("--ports", required=True)
    ap.add_argument("--pins", required=True)
    ap.add_argument("--tally", required=True, help="lanes/STAGE1-TALLY.tsv: stage1 / signed come from the row of this database; a sha not in it is refused")
    ap.add_argument("--candidates", default=None, help="lanes/CANDIDATES-WAITING.tsv: a sha listed there for this die and unit is accepted as an uncounted candidate (stage1 no, signed no)")
    ap.add_argument("--index", default=None, help="archive index json: a row of this die/unit with this odb_sha256 is accepted as a candidate as well")
    ap.add_argument("--slot-outlines", default=None)
    ap.add_argument("--file", default=None, help="lanes/DIE-FIT.tsv (default: the hub's, through hub_coord)")
    ap.add_argument("--write", action="store_true", help="really append the row; without it a dry run")
    a = ap.parse_args(argv)
    try:
        path = a.file
        if not path:
            sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
            import hub_coord
            path = str(hub_coord.lanes(hub_coord.resolve(None)) / "DIE-FIT.tsv")
        row = build(a)
        _check_row(row)
        old = Path(path).read_text(errors="surrogateescape") if Path(path).exists() else ""
        check_append(old, row, Path(path).name)
        vc = verdict_change(old, row)
        if vc:
            print("!!! VERDICT CHANGE %s %s db %s: FITS -> %s (plan %s); the newest row decides, DIE-BOUND swaps onto this database stop" % (
                a.die, a.unit, a.sha[:12], vc[1], row_plan(row)), file=sys.stderr)
        if not a.write:
            print("DRY RUN (add --write to append): the file is not touched\n" + row + "\n" + diff_text(old, row, Path(path).name), end="")
            return 0
        bak = append_row(path, row)
    except (Refused, OSError) as e:
        print("die_fit_row: refused: %s" % e, file=sys.stderr)
        return 2
    print("WROTE: %s   (backup %s)" % (row, bak))
    return 0


if __name__ == "__main__":
    sys.exit(main())
