#!/usr/bin/env python3
"""fine_hold_pad: per-end hold pad sizing loop, HB1..HB4 instead of the HB4-only pad (STACK-TOOLS 12-11, COORD).

Inputs (TSV with header, one row per hold end):  end  ff_hold_ps  tt_setup_ps  [pad_cell n_pads tt_ps_placed]
  end            capture flop instance (or port key) the D pad is inserted in front of
  ff_hold_ps     FF-corner hold slack in ps (negative = violating)
  tt_setup_ps    TT-corner setup slack in ps of the same end (the room the pad may use)
  pad_cell n_pads tt_ps_placed   optional: a pad already placed on this end and its measured TT delay (ps) -> per-end scale

    fine_hold_pad.py plan  ENDS.tsv --out PLAN.tsv [--scale S | --calib-hb4-tt-ps 132.8] [--margin-ps 2] [--max-stack 2] [--hold-margin-ps 0]
    fine_hold_pad.py judge BEFORE.tsv AFTER.tsv --out VERDICT.tsv [--hold-margin-ps 0]

plan: delay scale S = measured in-place HB4 TT delay / liberty HB4 TT delay (AUTO-CLOSE2: 132.8 / 66.9); every end gets the smallest pad chosen by
hold_pad_cells.choose(need_ff = -ff_hold + hold margin, room_tt = tt_setup, S).  Ends with no pad that fits are written as SKEW (needs a clock offset on the
capture flop or a launch-side change), never forced.  Output columns: end cell n est_ff_ps est_tt_ps verdict(PAD|SKEW|OK).
judge (accept/reject after the in-place re-time): an end is ACCEPT when ff_hold >= margin and tt_setup >= 0; REJECT-SETUP when the pad cost the setup;
RETRY when hold still fails and setup has room (next round: the end's measured scale replaces the global one); the pad is removed on REJECT.
fine_hold_pad.tcl inserts the PLAN rows (PAD) as chains of the named cell in front of the capture D pin, as face_hold_pad.tcl does for HB4."""
import argparse, csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hold_pad_cells as HPC

HB4 = "HB4xp67_ASAP7_75t_R"


def read(path):
    with open(path) as f:
        rows = [r for r in csv.reader(f, delimiter="\t") if r and not r[0].startswith("#")]
    hdr, body = rows[0], rows[1:]
    return [dict(zip(hdr, r)) for r in body]


def calib_scale(tt_ps_placed, cell=HB4):
    return tt_ps_placed / HPC.CELLS[cell][0]


def end_scale(r, default):
    """per-end scale from a pad already placed on the end, else the global one"""
    if r.get("pad_cell") and r.get("tt_ps_placed") and r["pad_cell"] in HPC.CELLS:
        n = max(int(r.get("n_pads") or 1), 1)
        return float(r["tt_ps_placed"]) / n / HPC.CELLS[r["pad_cell"]][0]
    return default


def plan(rows, scale=1.0, margin_ps=2.0, max_stack=1, hold_margin_ps=0.0, setup_floor_ps=0.0):
    out = []
    for r in rows:
        ff, tt = float(r["ff_hold_ps"]), float(r["tt_setup_ps"]) - setup_floor_ps   # room down to the floor (sign-off gate minus guard)
        need = hold_margin_ps - ff
        if need <= 0:
            out.append(dict(end=r["end"], cell="", n=0, est_ff_ps=0.0, est_tt_ps=0.0, verdict="OK"))
            continue
        c = HPC.choose(need, tt, end_scale(r, scale), margin_ps, max_stack)
        if c.get("cell"):
            out.append(dict(end=r["end"], cell=c["cell"], n=c["n"], est_ff_ps=c["ff_ps"], est_tt_ps=c["tt_ps"], verdict="PAD"))
        else:
            out.append(dict(end=r["end"], cell="", n=0, est_ff_ps=need, est_tt_ps=0.0, verdict="SKEW"))
    return out


def judge(before, after, hold_margin_ps=0.0, setup_floor_ps=0.0):
    b = {r["end"]: r for r in before}
    out = []
    for r in after:
        ff, tt = float(r["ff_hold_ps"]), float(r["tt_setup_ps"])
        if ff >= hold_margin_ps and tt >= setup_floor_ps:
            v = "ACCEPT"
        elif tt < setup_floor_ps and (r["end"] not in b or float(b[r["end"]]["tt_setup_ps"]) >= setup_floor_ps):
            v = "REJECT-SETUP"
        elif ff < hold_margin_ps and tt >= setup_floor_ps:
            v = "RETRY"
        else:
            v = "REJECT-SETUP"
        out.append(dict(end=r["end"], ff_hold_ps=ff, tt_setup_ps=tt, verdict=v))
    return out


def write(path, rows, cols):
    with open(path, "w") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            f.write("\t".join(str(r[c]) for c in cols) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan"); p.add_argument("ends"); p.add_argument("--out", required=True)
    p.add_argument("--scale", type=float, default=None); p.add_argument("--calib-hb4-tt-ps", type=float, default=None)
    p.add_argument("--margin-ps", type=float, default=2.0); p.add_argument("--max-stack", type=int, default=2)
    p.add_argument("--hold-margin-ps", type=float, default=0.0)
    p.add_argument("--setup-floor-ps", type=float, default=0.0, help="lowest TT setup slack an end may be left at (sign-off gate -42 minus guard 4 = -38); default 0")
    j = sub.add_parser("judge"); j.add_argument("before"); j.add_argument("after"); j.add_argument("--out", required=True)
    j.add_argument("--hold-margin-ps", type=float, default=0.0)
    j.add_argument("--setup-floor-ps", type=float, default=0.0)
    a = ap.parse_args(argv)
    if a.cmd == "plan":
        scale = a.scale if a.scale is not None else (calib_scale(a.calib_hb4_tt_ps) if a.calib_hb4_tt_ps else 1.0)
        res = plan(read(a.ends), scale, a.margin_ps, a.max_stack, a.hold_margin_ps, a.setup_floor_ps)
        write(a.out, res, ["end", "cell", "n", "est_ff_ps", "est_tt_ps", "verdict"])
        cnt = {}
        for r in res: cnt[r["verdict"]] = cnt.get(r["verdict"], 0) + 1
        print("FINE_HOLD_PAD plan scale %.3f ends %d %s" % (scale, len(res), cnt))
        return 0
    res = judge(read(a.before), read(a.after), a.hold_margin_ps, a.setup_floor_ps)
    write(a.out, res, ["end", "ff_hold_ps", "tt_setup_ps", "verdict"])
    cnt = {}
    for r in res: cnt[r["verdict"]] = cnt.get(r["verdict"], 0) + 1
    print("FINE_HOLD_PAD judge ends %d %s" % (len(res), cnt))
    return 0 if all(r["verdict"] == "ACCEPT" for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
