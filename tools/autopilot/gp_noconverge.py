#!/usr/bin/env python3
"""gp_noconverge.py -- global-placement no-progress report (KW-FIX-44, COORD 11-10 gp-noconverge-scan).

The 2-h hung-job watchdog (watchdog.py) stops a job whose log stops moving.  A non-converging global placement keeps
logging, so it never trips: HBM runs reached 20-40 h and 900k iterations with overflow flat at 0.3-0.5.  This tool reads the
overflow series of live placements (3_3_place_gp.tmp.log exists only while the step runs) and says which ones have stopped
making progress.  REPORT ONLY: it stops nothing and writes nothing but its report.

Rule, either condition:
  CAP       the run has logged at least CAP_ROWS table rows (one row = 10 iterations).
  NO-FLOOR  split the series in blocks of WINDOW rows; a block's floor is its lowest overflow.  STREAK consecutive blocks
            without a lower floor than the block before.

Values come from a replay of every global-place log on the fleet on 11-10 (5 hosts, 568 unique finished runs of >= 100
rows): the longest run that finished had 19,811 rows, and no finished run reached the streak (longest streak seen: 1).
The evidence is thin at the long end, where the rule can act: the streak needs 8,000 rows, and only 2 finished runs got
that far.  The longest of them sat near overflow 0.72 for about 16,000 rows before it converged, and passed because block
floors kept falling by small amounts, so a flat stretch alone does not prove a run will never finish.

A stop by this rule, when enabled, is FLOW/no-converge, not INFRA: the kit is kept and the row is not retried unchanged.

PLACE-NOCONVERGE gate (KW-FIX-44, COORD 11-10, acting): --gate LOG reads one finished 3_3_place_gp.log.  When OpenROAD
stopped global placement at its built-in Nesterov iteration limit (GPL-1010, 5,000 in this image) and the last overflow
row is still above --overflow (0.1, the ORFS target), the run ends at place: exit 3, the verdict line and, with
--marker FILE, the same line in FILE.  gp_noconverge_gate.tcl (PRE_RESIZE_TCL) calls it before resize, so the buffering
and DPL steps never run on a placement that did not converge (HBM kv_line vC: 0.370 at the cap, then +459k buffers and
DPL-0038 at 153%).  A run that reached the cap at or below the overflow limit, or never reached it, passes.

PLACE-HPWL gate (FABLE-PD-S81-STRIP 11-16, acting where the kit sets OT_GPL_HPWL_RATIO): --hpwl-gate LOG --exit-hpwl UM
compares the measured half-perimeter wirelength of the GPL result (gp_noconverge_gate.tcl sums it on the database
before resize) with the lowest HPWL the same run printed in its Nesterov table.  S81 strip leaves t47 / t75 / t8fix left
GPL at 2.36 / 1.91 / 1.81 x that minimum after the non-virtual timing-driven pass (t47: 1.10e7 -> 2.58e7 um, combinational
cells 250-700 um from their FIRM flops, 15,893 failing CTS paths) while PLACE-NOCONVERGE passed; the good leaves left at
1.01-1.05 (t28 1.959e7 / 1.944e7, t34 7.62e6 / 7.28e6).  Above --ratio: exit 3, verdict line, --marker FILE.

Usage: gp_noconverge.py [--hosts a,b,c] [--out FILE]
       gp_noconverge.py --gate LOG [--overflow 0.1] [--marker FILE]
       gp_noconverge.py --hpwl-gate LOG --exit-hpwl UM [--ratio 1.3] [--marker FILE]
"""
import argparse, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

WINDOW, STREAK, CAP_ROWS = 2000, 3, 25000
CLASS = "FLOW no-converge"
PLACE_CLASS = "PLACE-NOCONVERGE"
NOCONV_OVERFLOW = 0.1                                          # ORFS global placement target overflow
GPL_CAP = re.compile(r"GPL-1010\]?\s+GPL reached the maximum number of iterations for nesterov\s+(\d+)")
DEFAULT_HOSTS = "intel2,epyc7"   # epyc4 terminated
HUB = os.environ.get("OT_HUB_NAME", "intel2")                  # the hub cannot ssh to its own name
ROW = re.compile(r"^\s*(\d+) \|\s+([0-9.]+) \|")
ROW_OLD = re.compile(r"Iter:\s*(\d+)\s+overflow:\s*([0-9.]+)", re.I)
ROW_HPWL = re.compile(r"^\s*\d+ \|\s+[0-9.]+ \|\s+([0-9.]+(?:e[+-]?\d+)?) \|", re.I)
HPWL_CLASS = "PLACE-HPWL"
HPWL_RATIO = 1.3
# FABLE-FIX-S81-LEAF 11-19 (COORD ruling, measurement bug): growth is counted only once the placement has converged, i.e. from the first table
# row at overflow <= HPWL_CONV_OVERFLOW or from the first non-virtual timing repair (it only fires below keep_resize_below_overflow), whichever is
# first.  Before that the table shows the compressed start (S81 leaf t27: HPWL flat at 4.33e6 um from iteration 0 to overflow 0.41, then 6.0e6 um
# at 0.19), and exit / that minimum is the normal spread of a sparse macro-heavy block, not a divergence: two t27 kits 300 flops apart read
# 1.275 (pass) and 1.39 (stop), t24 1.36 / 1.47, t37 1.38-1.40, kv_leaf t3 1.32, all of it before the repair.
# FLEET-OPS-R5 12-15 (S81-SVC-HPWL census): the latch re-arms at a routability revert.  A routability-driven run reverts
# to its snapshot at every routability iteration (GPL-0087, 9-36 times on the S81 svc_lo and leaf kits), and each revert
# prints a table row at overflow 0.59-0.74 -- the restored snapshot, a pile of overlapping cells, not a placement.  The
# 11-19 latch ("from the first converged row ON") let those rows define the converged minimum: svc_lo w__t1 divided by the
# iteration-2890 row at overflow 0.7365 (5.168e7) instead of a converged one, and svc_lo t3 / t5 / t7 read 1.31-1.33
# against a true 1.15-1.21, so four marginal kits were stopped on the measurement.  See hpwl_segments for the rule, and
# why it can only ever read at or below the 11-19 latch.
HPWL_CONV_OVERFLOW = 0.30
ROW_OVF_HPWL = re.compile(r"^\s*\d+ \|\s+([0-9.]+) \|\s+([0-9.]+(?:e[+-]?\d+)?) \|", re.I)


def overflows(lines):
    out = []
    for line in lines:
        m = ROW.match(line) or ROW_OLD.search(line)
        if m:
            out.append(float(m.group(2)))
    return out


def judge(series, window=WINDOW, streak=STREAK, cap_rows=CAP_ROWS):
    """-> (verdict, why): verdict is 'STOP' or 'OK'; only full blocks count"""
    if len(series) >= cap_rows:
        return "STOP", f"cap: {len(series)} rows >= {cap_rows}"
    floors = [min(series[i:i + window]) for i in range(0, len(series) - window + 1, window)]
    run = best = 0
    for i in range(1, len(floors)):
        run = run + 1 if floors[i] >= floors[i - 1] else 0
        best = max(best, run)
        if run >= streak:
            return "STOP", f"no lower overflow floor for {run} blocks of {window} rows (fired at row {(i + 1) * window})"
    return "OK", f"{len(floors)} full blocks, longest streak {best} of {streak}"


def gate(text, overflow=NOCONV_OVERFLOW):
    """finished global-place log -> (verdict, why).  Each GPL-1010 closes one Nesterov pass (routability / timing-driven
    runs restart the table); the first pass that stopped at the iteration cap with its last overflow row above
    `overflow` gives 'STOP', the same reading as kit_wave.gpl_cap_noconverge (DIE-HBM-97 classifier).  'OK' otherwise."""
    rows, capped = [], 0
    for line in (text or "").splitlines():
        m = GPL_CAP.search(line)
        if m:
            capped += 1
            if rows and rows[-1] > overflow:
                return "STOP", (f"{PLACE_CLASS}: global placement stopped at the {m.group(1)}-iteration Nesterov cap "
                                f"(GPL-1010, capped pass {capped}) with overflow {rows[-1]:.4f} > {overflow:g} "
                                f"(best {min(rows):.4f}, {len(rows)} rows)")
            rows = []
            continue
        rows += overflows([line])
    if not capped:
        return "OK", "no GPL-1010: placement converged before the Nesterov iteration cap"
    return "OK", f"{capped} capped pass(es), none above overflow {overflow:g}"


REPAIR = re.compile(r"GPL-0100\]?\s+Timing-driven iteration \d+/\d+, virtual: false")
# a routability iteration that throws the placement away and restarts it from the GPL-0038 snapshot
GPL_REVERT = re.compile(r"GPL-0087\].*revert back to snapshot|GPL-0089\].*Reverting to minimal observed")
# a per-GROUP table row: the trailing Group field names a placement region, and the row carries THAT region's overflow
# beside the whole design's HPWL, so its overflow must never be read as the run's.  kv3_hub_Wo prints both for iteration 0:
#         0 |   0.4453 |  1.267256e+07 |   +0.00% |  2.97e-14 |
#         0 |   0.9811 |  1.267256e+07 |   +0.00% |  2.07e-14 |  (ot_region_seq_xs_grp)
# 16 of 356 fleet logs print them (kv3_hub_Wo: 127 of 181 rows, 24 of them at a group overflow <= 0.30 while the design sat
# at 0.63-0.70; all 44 of its iterations that print both rows print the same HPWL in each).  A group row never decides
# convergence for the new reading.  Anchored on the "(name)" form OpenROAD prints: any other sixth field (a future column)
# is an ordinary row, so an unknown table shape is read as 11-19 read it instead of being skipped.
ROW_GROUP = re.compile(r"^\s*\d+ \|[^|]*\|[^|]*\|[^|]*\|[^|]*\|\s*\(\S+\)\s*$")


def hpwl_min(text):
    """lowest HPWL (um) printed in the Nesterov tables of one global-place log (every pass), or None"""
    vals = [float(m.group(1)) for m in map(ROW_HPWL.match, (text or "").splitlines()) if m]
    return min(vals) if vals else None


def _segment_rows(text, conv=HPWL_CONV_OVERFLOW):
    """[(new, old), ...] per netlist segment (a non-virtual repair, GPL-0100 virtual: false, starts the next one: its buffers
    make the rows after it measure another netlist).  `old` = the rows the 11-19 latch kept: every row from the first one at
    overflow <= conv, or from the first repair, to the end of the log -- including per-group rows, exactly as 11-19 read
    them.  `new` = the rows this reading keeps, a subset of `old`:
      * a per-group row (ROW_GROUP) never counts and never decides convergence;
      * a routability revert (GPL_REVERT) RE-ARMS the latch, but only when the current segment already holds a row that
        converged on its own overflow.  That row is the baseline the restored-snapshot rows would otherwise undercut
        (w__t1, the four marginal svc_lo kits).  With no such baseline yet -- a run that has not converged, or whose only
        licence is a repair -- the revert changes nothing and 11-19 stands: there is nothing to protect, and the rows after
        the revert are the only evidence of what the placement did;
      * the next row at overflow <= conv in that segment, or the next repair, arms it again.
    conv=None: no filter, every row in both."""
    segs = [([], [])]
    on = conv is None
    new_ok = old_ok = on
    own = False               # the current segment holds a non-group row kept on its OWN overflow
    for line in (text or "").splitlines():
        if GPL_REVERT.search(line):
            if own and not on:
                new_ok = False
            continue
        if REPAIR.search(line):
            segs.append(([], []))
            new_ok = old_ok = True
            own = False
            continue
        m = ROW_OVF_HPWL.match(line)
        if not m:
            continue
        ovf, h = float(m.group(1)), float(m.group(2))
        grp = bool(ROW_GROUP.match(line))
        conv_row = not on and ovf <= conv
        if conv_row:
            old_ok = True
            if not grp:
                new_ok = True
        if old_ok:
            segs[-1][1].append(h)
        if new_ok and not grp:
            segs[-1][0].append(h)
            own = own or conv_row
    return segs


def hpwl_segments_info(text, conv=HPWL_CONV_OVERFLOW):
    """(segments, fallbacks): hpwl_segments, plus how many segments were read on the 11-19 rows because the new reading
    kept nothing in them (a table of per-group rows only, for one)."""
    out, fallbacks = [], 0
    for new, old in _segment_rows(text, conv):
        if not old:
            continue                                   # 11-19 had no row here either: the same segments as the latch
        if not new:
            out.append(list(old))                      # nothing the new reading trusts: read it as 11-19 did
            fallbacks += 1
            continue
        s = list(new)
        if s[-1] != old[-1]:
            s.append(old[-1])                          # the segment ends where 11-19 ended it: the row before the next repair
        out.append(s)
    return out, fallbacks


def hpwl_segments(text, conv=HPWL_CONV_OVERFLOW):
    """[[HPWL rows], ...] of one global-place log, one list per netlist segment (see _segment_rows for which rows count).

    It can only ever read at or below the 11-19 latch, by construction, for any exit HPWL:
      * a segment is present exactly when 11-19 had it (a segment the new reading empties is read on the 11-19 rows), so
        the exit always lands on the same netlist and is never handed to an earlier one;
      * each segment ends on the row 11-19 ended it on (its last row before the next repair), so the numerator of every
        non-final segment is unchanged -- a blow-up above conv before a repair still counts;
      * its rows are a subset of the 11-19 rows, so its minimum -- the denominator -- can only be higher.
    So it turns a STOP into a PASS only where a restored-snapshot row had been the minimum, and never a PASS into a STOP."""
    return hpwl_segments_info(text, conv)[0]


def hpwl_growth(text, exit_hpwl):
    """(ratio, parts): growth of HPWL after the placement converged, with the netlist change of each repair taken out.
    Per netlist segment the growth is (last row, or the measured exit HPWL for the last segment) / (lowest CONVERGED row
    of that segment); the ratio is the product.  The step from the last row before a repair to the first row after it
    (the buffer nets) is not counted.  A log with HPWL rows but no converged row has nothing to judge: (1.0, [])."""
    segs = hpwl_segments(text)
    if not segs:
        return (1.0, []) if hpwl_min(text) else (None, [])
    parts = [(exit_hpwl if k == len(segs) - 1 else s[-1]) / min(s) for k, s in enumerate(segs)]
    r = 1.0
    for q in parts:
        r *= max(q, 1.0)
    return r, parts


def hpwl_gate(text, exit_hpwl, ratio=HPWL_RATIO):
    """(verdict, why): STOP when the HPWL growth after the minimum (hpwl_growth) exceeds ratio"""
    lo = hpwl_min(text)
    if not lo or exit_hpwl is None or exit_hpwl <= 0:
        return "OK", "no HPWL table or no exit HPWL: not judged"
    r, parts = hpwl_growth(text, exit_hpwl)
    seg = " x ".join(f"{q:.3f}" for q in parts)
    fb = hpwl_segments_info(text)[1]
    rule = (f"rows from overflow <= {HPWL_CONV_OVERFLOW:g} or the first repair on, re-armed after a routability revert, "
            f"group rows not counted, repair steps not counted"
            + (f"; {fb} segment(s) read on the 11-19 rows (no converged non-group row in them)" if fb else ""))
    if r > ratio:
        return "STOP", (f"{HPWL_CLASS}: global placement left at HPWL {exit_hpwl:.4e} um = {r:.2f} x its converged minimum "
                        f"(limit {ratio:g}; per netlist segment {seg}, {rule}; run minimum {lo:.4e} um); "
                        f"the placement diverged after it had converged")
    return "OK", (f"exit HPWL {exit_hpwl:.4e} um = {r:.3f} x its converged minimum (limit {ratio:g}; per netlist segment "
                  f"{seg or 'none converged'}, {rule}; run minimum {lo:.4e} um)")


def hpwl_gate_main(log, exit_hpwl, ratio, marker=None):
    try:
        with open(log, errors="replace") as f:
            text = f.read()
    except OSError as e:
        print(f"{HPWL_CLASS} gate NOT RUN: {e}")
        return 0
    verdict, why = hpwl_gate(text, exit_hpwl, ratio)
    if verdict == "STOP":
        print(why)
        if marker:
            with open(marker, "a") as f:
                f.write(why + "\n")
        return 3
    print(f"{HPWL_CLASS} gate OK: {why}")
    return 0


def gate_main(log, overflow, marker=None):
    try:
        with open(log, errors="replace") as f:
            text = f.read()
    except OSError as e:
        print(f"{PLACE_CLASS} gate NOT RUN: {e}")
        return 0                                               # no log, no verdict: the flow goes on as before
    verdict, why = gate(text, overflow)
    if verdict == "STOP":
        print(why)
        if marker:
            with open(marker, "a") as f:
                f.write(why + "\n")
        return 3
    print(f"{PLACE_CLASS} gate OK: {why}")
    return 0


HOST_SCRIPT = r"""
import glob, json, os, time
PR = {".git", "__pycache__", "objects", "results", "reports", "macros", "rtl", "physical", "tools", "node_modules", "lec"}
out = []
now = time.time()
for root in sorted(glob.glob("/srv/opentallas-scratch*/claude")):
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in PR and not d.startswith("src_")]
        if "3_3_place_gp.tmp.log" in fn:
            p = os.path.join(dp, "3_3_place_gp.tmp.log")
            try:
                age = now - os.path.getmtime(p)
                if age < 3600:
                    with open(p, errors="replace") as f:
                        out.append(dict(path=p, age_s=int(age), lines=[l for l in f if " | " in l or "overflow" in l.lower()]))
            except OSError:
                pass
print(json.dumps(out))
"""


def scan_host(host, timeout=240):
    remote = "cd /; nice -n 19 ionice -c3 python3 -I -"
    cmd = ["sh", "-c", remote] if host == HUB else ["ssh", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=10", host, remote]
    try:
        r = subprocess.run(cmd, input=HOST_SCRIPT, capture_output=True, text=True, timeout=timeout)
        return host, json.loads(r.stdout), "" if r.returncode == 0 else r.stderr[-200:]
    except (OSError, subprocess.SubprocessError, ValueError) as e:
        return host, [], str(e)[:200]


def report(results):
    """one row per run: the same run is often visible at two paths"""
    seen, rows, errors = set(), [], []
    for host, logs, err in results:
        if err:
            errors.append(f"{host}: {err}")
        for log in logs:
            s = overflows(log["lines"])
            key = (host, log["path"].split("/run/logs/")[-1], len(s) // 10)
            if not s or key in seen:
                continue
            seen.add(key)
            verdict, why = judge(s)
            rows.append(dict(host=host, path=log["path"], rows=len(s), iters=len(s) * 10, best=min(s), last=s[-1], verdict=verdict,
                             why=why, cls=CLASS if verdict == "STOP" else ""))
    return sorted(rows, key=lambda r: (r["verdict"] != "STOP", -r["rows"])), errors


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hosts", default=DEFAULT_HOSTS)
    ap.add_argument("--out")
    ap.add_argument("--gate", metavar="LOG", help="PLACE-NOCONVERGE verdict on one finished 3_3_place_gp.log")
    ap.add_argument("--overflow", type=float, default=NOCONV_OVERFLOW)
    ap.add_argument("--marker", help="with --gate / --hpwl-gate: append the STOP line to this file")
    ap.add_argument("--hpwl-gate", metavar="LOG", help="PLACE-HPWL verdict on one finished 3_3_place_gp.log")
    ap.add_argument("--exit-hpwl", type=float, help="with --hpwl-gate: measured GPL-exit HPWL in um")
    ap.add_argument("--ratio", type=float, default=HPWL_RATIO)
    a = ap.parse_args(argv)
    if a.hpwl_gate:
        return hpwl_gate_main(a.hpwl_gate, a.exit_hpwl, a.ratio, a.marker)
    if a.gate:
        return gate_main(a.gate, a.overflow, a.marker)
    with ThreadPoolExecutor(8) as ex:
        results = list(ex.map(scan_host, a.hosts.split(",")))
    rows, errors = report(results)
    text = "".join(f"{r['verdict']:4} {r['host']:7} rows {r['rows']:6} best {r['best']:.4f} last {r['last']:.4f} {r['why']} | {r['cls']} | {r['path']}\n" for r in rows)
    text += "".join(f"ERROR {e}\n" for e in errors)
    text += f"# REPORT ONLY: nothing stopped. {sum(r['verdict'] == 'STOP' for r in rows)} of {len(rows)} live placements would stop.\n"
    if a.out:
        with open(a.out, "w") as f:
            f.write(text)
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
