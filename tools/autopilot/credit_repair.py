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


def _names(path):
    """-> the odb_sha256 a result.json names, or None (unreadable, not json, not an object)"""
    import json
    try:
        got = json.loads(path.read_text()).get("odb_sha256")
    except (OSError, ValueError, AttributeError):
        return None
    return got if isinstance(got, str) else None


def evidence_for(coord, unit, db, source):
    """-> the path the SWAP-ALLOWED gate text cites for a database whose sweep row says real 0.  Bound by odb_sha256 == the database, never by path alone:
    1. markers/<unit>/<sha12>/result.json (the per-sha result of the harvest, #359) when it exists: its odb_sha256 must equal the database AND its directory name
       (sha12 of it), else REFUSED (a mislabelled file is not evidence);
    2. else markers/<unit>/result.json when it exists: it must name the database; the PRE-REPAIR result a harvest keyed by unit left behind (w457, w517, w2104,
       ctl_repair4_leaf, coll_ftc, slw_su_l1__clcc9d0155) is REFUSED, not cited and not replaced (it is the pre-repair evidence);
    3. else (S81 results-file sweeps have no markers file) the results file the sweep row was found in.
    A good per-sha file wins over a stale unit file."""
    mk = Path(coord) / "lanes" / "evidence" / "SIGNED-DRC-SWEEP2" / "markers" / unit
    ps = mk / db[:12] / "result.json"
    if ps.is_file():
        got = _names(ps)
        if got != db or got[:12] != ps.parent.name:
            raise ValueError("%s/%s names database %s, not %s (or not its own directory): the evidence is of another database" % (ps.parent.name, ps.name, str(got)[:12], db[:12]))
        return "lanes/evidence/SIGNED-DRC-SWEEP2/markers/%s/%s/result.json" % (unit, db[:12])
    rj = mk / "result.json"
    if rj.is_file():
        got = _names(rj)
        if got != db:
            raise ValueError("%s names database %s, not %s: the evidence is of another database" % (rj.name, str(got)[:12], db[:12]))
        return "lanes/evidence/SIGNED-DRC-SWEEP2/markers/%s/result.json" % unit
    return "lanes/evidence/" + source


def counted_rows(coord):
    """-> {(die, unit): dict(odb_sha256, record)} of the published tally"""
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
            out[(r.get("die"), r.get("unit"))] = dict(odb_sha256=r.get("odb_sha256") or "", record=r.get("record") or "")
    return out


def counted_db(coord):
    """-> {(die, unit): counted database sha} of the published tally"""
    return {k: v["odb_sha256"] for k, v in counted_rows(coord).items()}


def nets_wired(body):
    """-> the number of nets the record's short scan found carrying a wire (short_scan.nets_wired, top level or under checks), or None when it carries none.
    A figure of 0 is MISSING, not comparable (a database with no wired net is a vacuous scan: 0 against 0 would read OK, and a counted 0 would pass any figure);
    a body that is not a dict, a negative or boolean figure are missing too"""
    if not isinstance(body, dict):
        return None
    checks = body.get("checks")
    for sec in (body.get("short_scan"), checks.get("short_scan") if isinstance(checks, dict) else None):
        n = sec.get("nets_wired") if isinstance(sec, dict) else None
        if isinstance(n, int) and not isinstance(n, bool) and n > 0:
            return n
    return None


def cache_records(cache_dir):
    """-> a loader record id -> body from the verified record cache (<id>.json.gz), None when absent or unreadable"""
    import gzip
    import json

    def load(rid):
        try:
            return json.loads(gzip.decompress((Path(cache_dir) / (rid + ".json.gz")).read_bytes()))
        except (OSError, ValueError, EOFError):             # unreadable, not gzip, truncated, not json: no body
            return None
    return load


def wired_verdict(base_n, new_n):
    """-> ('STOP' | 'OK' | 'NOT-COMPARABLE', text): a repair must not lose wired nets (an ECO that ripped 167 nets and re-routed 73 passed markers, shorts,
    router DRC and the net NAME set: 94 nets had no wire at all)"""
    if base_n is None or new_n is None:
        return "NOT-COMPARABLE", "wired-net count missing (short_scan.nets_wired of the %s record)" % ("counted" if base_n is None else "repaired")
    if new_n < base_n:
        return "STOP", "the repaired record has %d wired nets, the counted one %d: %d net(s) LOST their wire" % (new_n, base_n, base_n - new_n)
    return "OK", "wired nets %d (counted %d)" % (new_n, base_n)


def plan(wave, coord, index=None, records=None):
    """-> (text, summary dict).  Pure read: nothing is written or run.  records: loader record id -> record body (see cache_records); without it the
    wired-net comparison is NOT COMPARABLE for every unit"""
    coord = Path(coord)
    if not index or not Path(index).is_file():
        raise ValueError("the archive index is not readable (%s): the plan needs it to tell INDEXED from ENQUEUE; refusing to plan" % (index,))
    sweeps, failed = sweep_rows(coord)
    crow = counted_rows(coord)
    counted = {k: v["odb_sha256"] for k, v in crow.items()}
    names, recs = swap_allowed.index_rows(index)
    allowed = swap_allowed.read(coord / "lanes")[0]
    lines, summ = [], dict(units=len(wave), current=0, stop=0, sweep=0, enqueue=0, row=0, row_exists=0, nets_stop=0, nets_nc=0)
    stopped = {}                 # database -> why its row waits ("sweep" / "nets")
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
            stopped[w["db"]] = "sweep"
        elif real is None:
            steps.append("1 SWEEP: NOT SWEPT (no judged row for this database): sweep first, then re-plan")
            summ["sweep"] += 1
        elif real[0] > 0:
            steps.append("1 SWEEP: STOP, judged real %d in %s: not creditable as DRC 0" % (real[0], real[1]))
            summ["stop"] += 1
            stopped[w["db"]] = "sweep"
        else:
            steps.append("1 SWEEP: real 0 (%s)" % real[1])
        # 1b: the repaired record must not have fewer wired nets than the counted one
        base_rec = (crow.get((w["die"], w["unit"])) or {}).get("record") or ""
        loader = records or (lambda rid: None)
        verdict, vtext = wired_verdict(nets_wired(loader(base_rec) if base_rec else None), nets_wired(loader(w["record"])))
        steps.append("1b WIRED NETS: %s: %s" % (verdict, vtext))
        if verdict == "STOP":
            summ["nets_stop"] += 1
            if w["db"] not in stopped:                    # a unit stopped by its sweep AND by its wired nets is one stopped unit
                summ["stop"] += 1
            stopped.setdefault(w["db"], "nets")
        elif verdict == "NOT-COMPARABLE":
            summ["nets_nc"] += 1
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
        elif verdict != "OK" and real is not None and real[0] == 0 and indexed:
            steps.append("3 SWAP-ALLOWED: waits for a comparable, not-lower wired-net count (%s)" % verdict)
        elif real is not None and real[0] == 0 and indexed:
            try:
                ev = evidence_for(coord, w["unit"], w["db"], real[1])
                gate = "gate PASS: judged drc_truth sweep real 0 on %s, evidence %s (sweep row of this database in %s)" % (w["db"][:12], ev, real[1])
                row, _ = swap_allowed.append(coord / "lanes", w["die"], w["unit"], w["record"], gate, index=index, write=False, coord=coord)
                steps.append("3 SWAP-ALLOWED (dry row, writer validated it): %s" % row.replace("\t", " | ")[:260])
                summ["row"] += 1
            except ValueError as e:
                steps.append("3 SWAP-ALLOWED: refused by the writer: %s" % e)
        elif stopped.get(w["db"]) == "nets":
            steps.append("3 SWAP-ALLOWED: waits for a repair that keeps its wired nets")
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
    ap.add_argument("--record-cache", default=None, help="the verified record cache (<id>.json.gz); default: tier_record_cache beside the index")
    a = ap.parse_args(argv)
    import hub_coord
    try:
        coord = hub_coord.resolve(a.coord)
    except hub_coord.CoordError as e:
        print("credit_repair: %s" % str(e).splitlines()[0], file=sys.stderr)
        return 2
    index = Path(a.index or os.environ.get("COUNT_INDEX") or (Path.home() / ".local/state/fleet-viz/agidock_archive_index.json"))
    try:
        text, _ = plan(read_wave(a.wave), coord, index, cache_records(a.record_cache or (index.parent / "tier_record_cache")))
    except (ValueError, OSError) as e:
        print("credit_repair: %s" % e, file=sys.stderr)
        return 2
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
