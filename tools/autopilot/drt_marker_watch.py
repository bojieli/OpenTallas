#!/usr/bin/env python3
"""drt_marker_watch.py -- R5 runtime early stop for a detailed route (ROUTE-PRECHECK 12-06, ROUTE-ROOT R5; pure rules, no process control).

Two measured failure shapes of S81 leaf / column routes (LEAF-FTSTRIP t60 A2R: 4,800 -> 3,148 -> 2,363 -> 13,534 markers at iterations 5 / 10 / 15 / 20,
98 % of them in one 20 x 30 um corner; REVIEW-T60: "> 1,000 markers stay inside one 100 um box"):

  BOX   the intermediate DRC report of iteration N (3 <= N <= BOX_MAX_ITER, `-drc_report_iter_step 5` writes 5_route_drc.rpt-<N>.rpt) holds more than
        BOX_MARKERS (1000) markers inside ONE 100 x 100 um box, and the box is not clearing: the previous report (same box +-100 um) was > 1000 too, or
        no previous report exists and the DRT-0199 totals fell by < 20 % over the last completed iteration.
  FLAT  the last FLAT_ITERS (10) completed iterations did not improve the best total by 2 % and the total is above FLAT_MIN (5) markers, while the
        job's own setup number is already outside the gate (TT setup < -42 ps): a route that can neither reach DRC 0 nor sign on timing.

`decide()` is pure.  noprog_watchdog.marker_box_pass() turns a hit into the verdict DRT-BOX-STALL / DRT-FLAT-STALL, which its normal two-pass decide() cancels
by exact ot-heavy-stop unit (database and kit dir kept).  Switch off with <noprog state>/policy/drt-marker-watch.off.

  python3 -I drt_marker_watch.py REPORTS_DIR [--log 5_2_route.log] [--setup-ps -60]     # dry decision on a kit's reports dir
"""
import argparse
import glob
import json
import os
import re
import sys

BOX_UM = 100.0
BOX_MARKERS = 1000
BOX_MIN_ITER, BOX_MAX_ITER = 3, 10
BOX_FALL_MAX = 0.20
FLAT_ITERS, FLAT_MIN, FLAT_IMPROVE = 10, 5, 0.02
GATE_SETUP_PS = -42.0
DRT_ITER = re.compile(r"DRT-0199\]\s+Number of violations = (\d+)")
BLOCK = re.compile(r"^\s*violation type:\s*(.+?)\s*$")
BBOX = re.compile(r"bbox\s*=\s*\(\s*([-\d.]+),\s*([-\d.]+)\s*\)\s*-\s*\(\s*([-\d.]+),\s*([-\d.]+)\s*\)\s*on Layer (\S+)")
REPORT_RE = re.compile(r"5_route_drc\.rpt(?:-(\d+)(?:\.rpt)?)?$")


def totals(log_text):
    """DRT-0199 violation totals, one per completed iteration (iteration 0 first)"""
    return [int(m.group(1)) for m in DRT_ITER.finditer(log_text)]


def marker_points(text):
    """[(x, y)] marker centres (um) of an OpenROAD -output_drc report"""
    pts = []
    for ln in text.splitlines():
        m = BBOX.search(ln)
        if m:
            pts.append(((float(m.group(1)) + float(m.group(3))) / 2, (float(m.group(2)) + float(m.group(4))) / 2))
    return pts


def box_peak(pts, box=BOX_UM):
    """-> (count, (x0, y0)) of the fullest box x box window; origins tried on a box/2 lattice, so a cluster is not split by a grid line"""
    best = (0, (0.0, 0.0))
    if not pts:
        return best
    h = box / 2
    cnt = {}
    for x, y in pts:
        i, j = int(x // h), int(y // h)
        cnt[(i, j)] = cnt.get((i, j), 0) + 1
    for (i, j) in list(cnt):
        for a in (i - 1, i):
            for b in (j - 1, j):
                n = sum(cnt.get((a + da, b + db), 0) for da in (0, 1) for db in (0, 1))
                if n > best[0]:
                    best = (n, (a * h, b * h))
    return best


def report_iteration(path):
    """iteration number of 5_route_drc.rpt-<N>[.rpt] or None (the final / unnumbered report)"""
    m = REPORT_RE.search(os.path.basename(path))
    return int(m.group(1)) if m and m.group(1) else None


def summarise_reports(reports_dir, read=None):
    """-> [(iteration, n_markers, box_count, (x0, y0))] of the numbered intermediate reports, oldest iteration first"""
    read = read or (lambda p: open(p, errors="replace").read())
    out = []
    for p in glob.glob(os.path.join(reports_dir, "5_route_drc.rpt*")):
        it = report_iteration(p)
        if it is None:
            continue
        try:
            pts = marker_points(read(p))
        except OSError:
            continue
        n, org = box_peak(pts)
        out.append((it, len(pts), n, org))
    return sorted(out)


def decide(tot, reps, setup_ps=None, age_h=0.0, min_age_h=0.0):
    """-> (class | None, why, rec).  tot = DRT-0199 totals, reps = summarise_reports(), setup_ps = the job's own setup WNS (ps) or None."""
    rec = {"completed_iterations": len(tot), "reports": [(i, n, b) for i, n, b, _o in reps], "setup_ps": setup_ps}
    if age_h <= min_age_h:
        return None, "job age %.1f h <= %.1f h" % (age_h, min_age_h), rec
    if reps and reps[-1][0] >= BOX_MIN_ITER and reps[-1][2] > BOX_MARKERS:
        it, n, b, org = reps[-1]
        prev = reps[-2] if len(reps) > 1 else None
        if prev is not None:
            stays = prev[2] > BOX_MARKERS and abs(prev[3][0] - org[0]) <= BOX_UM and abs(prev[3][1] - org[1]) <= BOX_UM
        else:           # the first report (iteration <= BOX_MAX_ITER): not clearing = the last completed iteration fell by < 20 %
            stays = it <= BOX_MAX_ITER and len(tot) > it and tot[it - 1] > 0 and tot[it] >= (1 - BOX_FALL_MAX) * tot[it - 1]
        if stays:
            return ("DRT-BOX-STALL", "iteration %d report: %d of %d markers inside one %d um box at x%.0f y%.0f (> %d), not clearing"
                    % (it, b, n, BOX_UM, org[0], org[1], BOX_MARKERS), dict(rec, box_origin=org))
    if len(tot) > FLAT_ITERS + 1:
        win = tot[-(FLAT_ITERS + 1):]
        before = min(tot[:-FLAT_ITERS])
        if tot[-1] > FLAT_MIN and min(win[1:]) > (1 - FLAT_IMPROVE) * before:
            if setup_ps is not None and setup_ps < GATE_SETUP_PS:
                return ("DRT-FLAT-STALL", "no total below %.0f in the last %d iterations (now %d > %d markers) while TT setup %.1f ps < %.0f ps"
                        % (before * (1 - FLAT_IMPROVE), FLAT_ITERS, tot[-1], FLAT_MIN, setup_ps, GATE_SETUP_PS), rec)
            return None, "flat for %d iterations at %d markers but setup %s is not outside the gate" % (FLAT_ITERS, tot[-1], setup_ps), rec
    return None, "no stall", rec


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("reports")
    ap.add_argument("--log")
    ap.add_argument("--setup-ps", type=float)
    a = ap.parse_args(argv)
    tot = totals(open(a.log, errors="replace").read()) if a.log else []
    cls, why, rec = decide(tot, summarise_reports(a.reports), a.setup_ps, 99.0)
    print(json.dumps({"class": cls, "why": why, "rec": rec}))
    return 3 if cls else 0


if __name__ == "__main__":
    sys.exit(main())
