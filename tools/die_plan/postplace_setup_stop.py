"""postplace_setup_stop: end a kit after detail place when TT setup WNS is below the stop (PLACE-SETUP-STOP).

FLEET-WATCH-1630 (owner rule 11-20, cancel jobs measured unable to sign): 40 kits with post-place setup WNS below -300 ps ran CTS / GRT /
route for 114 h in 48 h and none of them could sign.  After 3_place.odb (detail place and its repair) run_kit measures the TT setup of the
placed DB (tt_setup_repair.tcl OT_TT_SETUP_MEASURE=1, OT_POSTPLACE_WORST=1) and calls this module:

  python3 -I postplace_setup_stop.py --log /work/postplace_setup.log --stop -300 --marker /work/FAIL_POSTCTS --json /work/place_setup_stop.json

exit 6 and one marker line   FAIL_POSTPLACE PLACE-SETUP-STOP wns <ps> ps < <stop> ps (TT, post-place) start=<pin> end=<pin> hop_um=<um>
path_um=<um> span_um=<um> stages=<n> ...  (hop_um = longest single cell-to-cell hop, path_um = summed hops, span_um = first -> last cell)
(the kit-wave classifier reads it as class PLACE-SETUP-STOP, a plan item for the die owner's next plan event); exit 0 otherwise.  The place
ODB, reports and logs stay in the kit.  A log with no measurement never stops the flow.  Exempt rows never get the step (gen_phys
postplace_stop_ps): hold-only failures (setup is the only thing measured), lane proofs (OT_LANE / OT_PRIVATE_KIT), ECO rows (OT_ECO),
rows flagged keep_going (OT_KEEP_GOING=1) and OT_POSTPLACE_SETUP_STOP=0.

FLOW-PLACEMEAS-1121 (FABLE-PD-QC-0840 items 1 / 4): the measured number is data setup only.  Reset recovery / removal (unbuffered
reset nets at place) is read from its own OT_POSTPLACE_RECOVERY line into the record (recovery_wns / recovery_start / recovery_end)
and never stops the kit; port-direct macro clocks (fclk_in_* -> landing macro) are timed propagated in the tcl.  The -300 stop is unchanged.

KV-HGRR 12-03: goal=place kits (place-only probes) run the same measure with --report-only after detail place (postplace_measure.on);
place_setup_stop.json then carries the post-place number that reviews read (the 3_detailed_place.rpt wns is an ideal-clock frame:
HG fclk_in_* landing paths read -224 there and +43 propagated)."""
import argparse
import json
import re
import sys

FRAME = "OT_POSTPLACE_WORST: port-direct macro clocks propagated, other clocks ideal"
WNS_RE = re.compile(r"OT_TT_SETUP_REPAIR\s+measure\s+TT setup wns\s+(-?[0-9.]+(?:[eE][-+]?[0-9]+)?)")
WORST_RE = re.compile(r"OT_POSTPLACE_WORST\s+start=(\S+)\s+end=(\S+)\s+hop_um=(\S+)(?:\s+path_um=(\S+)\s+span_um=(\S+)\s+stages=(\d+))?")
RECOV_RE = re.compile(r"OT_POSTPLACE_RECOVERY\s+wns\s+(-?[0-9.]+(?:[eE][-+]?[0-9]+)?)\s+start=(\S+)\s+end=(\S+)")


def read_log(text):
    """-> dict(wns, start, end, hop_um); wns None when the log has no measurement"""
    m = WNS_RE.findall(text)
    w = WORST_RE.findall(text)
    rv = RECOV_RE.findall(text)
    out = dict(wns=float(m[-1]) if m else None, start="?", end="?", hop_um=None, path_um=None, span_um=None, stages=None, recovery_wns=None, recovery_start=None, recovery_end=None)
    if w:
        out.update(start=w[-1][0], end=w[-1][1], hop_um=None if w[-1][2] in ("?", "nan") else float(w[-1][2]))
        if w[-1][5]:
            out.update(path_um=float(w[-1][3]), span_um=float(w[-1][4]), stages=int(w[-1][5]))
    if rv:
        out.update(recovery_wns=float(rv[-1][0]), recovery_start=rv[-1][1], recovery_end=rv[-1][2])
    return out


def decide(text, stop_ps):
    """-> (stop?, marker line, record)"""
    r = read_log(text)
    r["stop_ps"] = float(stop_ps)
    if r["wns"] is None or not r["wns"] < float(stop_ps):
        return False, "", r
    hop = "?" if r["hop_um"] is None else f"{r['hop_um']:.1f}"
    # FABLE-FIX-S81-STROBE 11-21: hop_um is the longest single cell-to-cell hop; the path length says whether distance is the cause
    if r["path_um"] is not None:
        hop += f" path_um={r['path_um']:.1f} span_um={r['span_um']:.1f} stages={r['stages']}"
    line = (f"FAIL_POSTPLACE PLACE-SETUP-STOP wns {r['wns']:.2f} ps < {float(stop_ps):.0f} ps (TT, post-place; routing cannot close it) "
            f"start={r['start']} end={r['end']} hop_um={hop}; place ODB, reports and logs kept (plan item for the die owner)")
    return True, line, r


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", required=True)
    ap.add_argument("--stop", type=float, default=-300.0)
    ap.add_argument("--marker")
    ap.add_argument("--json")
    ap.add_argument("--report-only", action="store_true", help="measure and record only: no marker, exit 0 (goal=place probes)")
    a = ap.parse_args(argv)
    try:
        text = open(a.log, errors="replace").read()
    except OSError:
        text = ""
    stop, line, rec = decide(text, a.stop)
    rec["frame"] = FRAME
    if a.report_only:
        stop, line = False, ""
        rec.update(stop_ps=None, report_only=True)
    if a.json:
        with open(a.json, "w") as f:
            json.dump(dict(rec, stopped=stop), f, indent=1)
            f.write("\n")
    if stop:
        print(line)
        if a.marker:
            with open(a.marker, "a") as f:
                f.write(line + "\n")
        return 6
    if a.report_only:
        print(f"OT_POSTPLACE_PROPAGATED setup wns {rec['wns']:.2f} ps start={rec['start']} end={rec['end']} ({FRAME}; this, not the ideal-clock "
              "3_detailed_place.rpt wns, is the post-place number)" if rec["wns"] is not None else "OT_POSTPLACE_PROPAGATED no measurement")
    else:
        print("OT_POSTPLACE_SETUP_STOP pass" if rec["wns"] is not None else "OT_POSTPLACE_SETUP_STOP no measurement, flow continues")
    if rec["recovery_wns"] is not None:
        print(f"OT_POSTPLACE_RECOVERY reported wns {rec['recovery_wns']:.2f} ps start={rec['recovery_start']} end={rec['recovery_end']} "
              "(reset recovery before the reset tree; not a setup stop)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
