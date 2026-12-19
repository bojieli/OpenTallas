#!/usr/bin/env python3
"""credit_repair: ONE dry-diff message per wave for crediting repaired databases (R84 P1 credit tool; read-only: it writes nothing and runs nothing).

The path of a repaired database to the count has four steps, each its own guarded step: sweep (judged drc_truth on the exact database), enqueue (the lane's own
auto_export enqueue; the host scan never exports a second database of a counted name, #311), a SWAP-ALLOWED row that cites the sweep evidence (swap_allowed.py
add; the writer opens the cited file and stores its sha), and the publish.  This tool reads the wave file and the hub state and prints, per unit, where it
stands and the exact next command, so COORD reads one message per wave and says 'write now' per row set.

  wave file (tab separated, '#' comments):  die  unit  host  signoff_path  record_sha256(64)  database_sha256(64)  [enqueue flags, e.g. --regate-supersede]
  python3 credit_repair.py plan --wave wave.tsv [--coord DIR] [--index F]

Per unit: (1) sweep: the judged row of the database (results.tsv / results-s81-other-lane.tsv / S81-DRC-SWEEP-RESULTS.tsv: real count) or NOT SWEPT; a real
count above 0 is a stop; (2) enqueue: the exact command, or INDEXED when the record is already in the archive index; (3) SWAP-ALLOWED: the exact dry row (validated by
swap_allowed.append(write=False): record in the index for the unit, evidence file opened) once steps 1 and 2 hold, else what it waits for; a database the unit is
already counted on needs no row (CURRENT)."""
import argparse
import csv
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import swap_allowed  # noqa: E402

HEX64 = re.compile(r"[0-9a-f]{64}\Z", re.ASCII)
SWEEP_FILES = ("SIGNED-DRC-SWEEP2/results-s81-other-lane.tsv", "SIGNED-DRC-SWEEP2/results.tsv", "S81-DRC-SWEEP-RESULTS.tsv")
AUTO_EXPORT = "tools/autopilot/auto_export.py"


def read_wave(path):
    """-> [dict(die, unit, host, signoff, record, db, flags)]; a malformed row is an error, never skipped"""
    out = []
    for n, ln in enumerate(Path(path).read_text().split("\n"), 1):
        if not ln.strip() or ln.startswith("#"):
            continue
        f = ln.split("\t")
        if len(f) < 6 or not HEX64.match(f[4]) or not HEX64.match(f[5]) or not f[3].endswith("signoff.json") or f[0] not in swap_allowed.TALLY_TO_ARCHIVE:
            raise ValueError("%s:%d: need die(KV/S81/HEAD/QC) unit host signoff.json record(64 hex) database(64 hex) [flags]" % (path, n))
        out.append(dict(die=f[0], unit=f[1], host=f[2], signoff=f[3], record=f[4], db=f[5], flags=f[6].strip() if len(f) > 6 else ""))
    return out


def sweep_rows(coord):
    """-> ({database sha: (real count, source file)}, {database sha: (status, source file)}) of the judged sweep rows.  OK rows give the count (the worse count when a
    database has two); a database whose LAST row in any one file has a status other than OK (a FAILED-rc row) is in the second dict and stops the plan"""
    out, failed = {}, {}
    ev = Path(coord) / "lanes" / "evidence"
    for name in SWEEP_FILES:
        try:
            lines = (ev / name).read_text().split("\n")
        except OSError:
            continue
        last = {}
        for ln in lines:
            c = ln.split("\t")
            if len(c) > 3 and HEX64.match(c[1]):
                last[c[1]] = c[2]
                if c[2] == "OK" and c[3].isdigit():
                    n = int(c[3])
                    if c[1] not in out or n > out[c[1]][0]:
                        out[c[1]] = (n, name)
        for sha, st in last.items():
            if st != "OK":
                failed[sha] = (st, name)
    return out, failed


def evidence_for(coord, unit, db, source):
    """-> the path the SWAP-ALLOWED gate text cites for a database whose sweep row says real 0: the unit's markers/<unit>/result.json ONLY when that file names this
    exact database (its odb_sha256); a result.json of another database is refused; with no such file (S81 results-file sweeps) the results file the row was found in"""
    import json
    rj = Path(coord) / "lanes" / "evidence" / "SIGNED-DRC-SWEEP2" / "markers" / unit / "result.json"
    if rj.is_file():
        try:
            got = json.loads(rj.read_text()).get("odb_sha256")
        except (OSError, ValueError):
            got = None
        if got != db:
            raise ValueError("%s names database %s, not %s: the evidence is of another database" % (rj.name, str(got)[:12], db[:12]))
        return "lanes/evidence/SIGNED-DRC-SWEEP2/markers/%s/result.json" % unit
    return "lanes/evidence/" + source


def counted_db(coord):
    """-> {(die, unit): counted database sha} of the published tally"""
    out, head = {}, None
    try:
        text = (Path(coord) / "lanes" / "STAGE1-TALLY.tsv").read_text()
    except OSError:
        return out
    for ln in text.split("\n"):
        if not ln.strip() or ln.startswith("#"):
            continue
        f = ln.split("\t")
        if head is None:
            head = f
        else:
            r = dict(zip(head, f))
            out[(r.get("die"), r.get("unit"))] = r.get("odb_sha256") or ""
    return out


def plan(wave, coord, index=None):
    """-> (text, summary dict).  Pure read: nothing is written or run"""
    coord = Path(coord)
    if not index or not Path(index).is_file():
        raise ValueError("the archive index is not readable (%s): the plan needs it to tell INDEXED from ENQUEUE; refusing to plan" % (index,))
    sweeps, failed = sweep_rows(coord)
    counted = counted_db(coord)
    names, recs = swap_allowed.index_rows(index)
    allowed = swap_allowed.read(coord / "lanes")[0]
    lines, summ = [], dict(units=len(wave), current=0, stop=0, sweep=0, enqueue=0, row=0, row_exists=0)
    stopped = set()
    for w in wave:
        adie = swap_allowed.TALLY_TO_ARCHIVE[w["die"]]
        head = "%s %s  db %s record %s" % (w["die"], w["unit"], w["db"][:12], w["record"][:12])
        if counted.get((w["die"], w["unit"])) == w["db"]:
            lines.append("%s\n  CURRENT: already the counted database; nothing to do" % head)
            summ["current"] += 1
            continue
        real = sweeps.get(w["db"])
        steps = []
        if w["db"] in failed:
            real = None
            steps.append("1 SWEEP: STOP, the sweep row of this database is %s in %s (a failed sweep is not a measurement): re-sweep first" % failed[w["db"]])
            summ["stop"] += 1
            stopped.add(w["db"])
        elif real is None:
            steps.append("1 SWEEP: NOT SWEPT (no judged row for this database): sweep first, then re-plan")
            summ["sweep"] += 1
        elif real[0] > 0:
            steps.append("1 SWEEP: STOP, judged real %d in %s: not creditable as DRC 0" % (real[0], real[1]))
            summ["stop"] += 1
        else:
            steps.append("1 SWEEP: real 0 (%s)" % real[1])
        indexed = (adie, w["unit"], w["record"]) in recs
        if indexed:
            steps.append("2 ENQUEUE: INDEXED (the record is in the archive index)")
        else:
            steps.append("2 ENQUEUE: on %s: python3 -I <rt>/%s enqueue %s --die %s --element %s%s" % (
                w["host"], AUTO_EXPORT, w["signoff"], adie, w["unit"], (" " + w["flags"]) if w["flags"] else ""))
            summ["enqueue"] += 1
        if (w["die"], w["unit"], w["record"]) in allowed:
            steps.append("3 SWAP-ALLOWED: ROW EXISTS")
            summ["row_exists"] += 1
        elif real is not None and real[0] == 0 and indexed:
            try:
                ev = evidence_for(coord, w["unit"], w["db"], real[1])
                gate = "gate PASS: judged drc_truth sweep real 0 on %s, evidence %s (sweep row of this database in %s)" % (w["db"][:12], ev, real[1])
                row, _ = swap_allowed.append(coord / "lanes", w["die"], w["unit"], w["record"], gate, index=index, write=False, coord=coord)
                steps.append("3 SWAP-ALLOWED (dry row, writer validated it): %s" % row.replace("\t", " | ")[:260])
                summ["row"] += 1
            except ValueError as e:
                steps.append("3 SWAP-ALLOWED: refused by the writer: %s" % e)
        elif w["db"] in stopped:
            steps.append("3 SWAP-ALLOWED: waits for a good sweep")
        else:
            steps.append("3 SWAP-ALLOWED: waits for %s" % " and ".join(x for x, ok in (("a real-0 sweep", real is not None and real[0] == 0), ("the record in the index", indexed)) if not ok))
        lines.append(head + "\n  " + "\n  ".join(steps))
    top = ("credit_repair plan: %(units)d unit(s): %(current)d current, %(stop)d stop, %(sweep)d to sweep, %(enqueue)d to enqueue, %(row)d swap row(s) ready, %(row_exists)d row(s) exist\n"
           "(read-only; each write is its own guarded step on COORD's 'write now': enqueue by the lane, swap_allowed.py add --write per row)\n") % summ
    return top + "\n".join(lines), summ


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("plan",))
    ap.add_argument("--wave", required=True)
    ap.add_argument("--coord", default=None)
    ap.add_argument("--index", default=None)
    a = ap.parse_args(argv)
    import hub_coord
    try:
        coord = hub_coord.resolve(a.coord)
    except hub_coord.CoordError as e:
        print("credit_repair: %s" % str(e).splitlines()[0], file=sys.stderr)
        return 2
    index = Path(a.index or os.environ.get("COUNT_INDEX") or (Path.home() / ".local/state/fleet-viz/agidock_archive_index.json"))
    try:
        text, _ = plan(read_wave(a.wave), coord, index)
    except (ValueError, OSError) as e:
        print("credit_repair: %s" % e, file=sys.stderr)
        return 2
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
