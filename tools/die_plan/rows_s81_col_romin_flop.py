#!/usr/bin/env python3
"""rows_s81_col_romin_flop.py PLAN_IN PLAN_OUT [REPORT.json] [--types REGEX]   (XTAP-HOLD 12-05, row C-XTAP-HOLD-ROMIN-FLOP)
rows_s81_col_romin_flop.py --check PLAN [--types REGEX]                        (report-only: the rows it would change)

Turns every relay_depth sink row {D, lockup: true, lockup_cycles: N>=1} of the matched partition types (default ^col_) into
{D: D + N} with no latch.  The declared cycle count of the port (D + lockup_cycles) is unchanged, so bind_core_input_pipe.json,
LATCHECK and the die calendar see the same number; bind emits one more ot_dp_dly stage (u_y_xd_*_<D>) in place of the
ot_dp_lk latch (u_lk_xd_*), which is the form the east ROM halves of the same types already carry.

Why (S81 column cross-tap pre-GRT hold debt, census 12-05, representative col_h9_r1 cl49d7a23e pv0bab1162):
  lockup_cycles >= 1 says the sink core pin is captured on the FALLING clock edge (ot_v41_rom_elem_q_*_gb_hw/he negedge
  boundary copy).  A negative-level latch opens on that same falling edge, so latch -> core is a same-edge race between a
  fabric tap and the core tap: the plan tap window (93 ps) plus the hold uncertainty (25 ps) land on every bit with no
  half-cycle of protection.  Measured on the representative CTS database, FF, kit pre-GRT census: 2344 of 6759 violating
  endpoints and 66 % of the hold TNS (-119,034 of -179,519 ps) are u_lk_xd_* -> ROM pin, worst -93.8 ps; the east halves
  (rows {D: 2}, no latch) have 5.  With the latch swapped for a rising-edge flop on the same database the census is 4492
  endpoints / TNS -63,500, the same pin reads FF hold +328.8 and TT setup +259.5, and TT setup WNS stays +85.0.
  cfg_d[47:43] and [41:29] of each ROM half are checked on the RISING edge in the view lib (18 pins).  The element RTL
  (IFN = 1) copies all 48 bits on the falling edge, and a bench on that RTL (hub lanes/handoff/XTAP-HOLD/tb_cfg.v) reads the
  same latency on all 48 bits in both forms and 8 of 8 configuration words stored right, so the latch form is NOT a functional
  defect in the RTL model.  A pin-level capture that follows the view lib (the bench control) would see those 18 bits one
  cycle early in the latch form and equal in the flop form; whether the built macro does that is not checked here.
Rows with lockup true and no lockup_cycles (a latch in front of a rising-edge capture: a real half-cycle lockup) are kept."""
import json
import re
import sys

ROW = "C-XTAP-HOLD-ROMIN-FLOP"
NOTE = "XTAP-HOLD 12-05: lockup latch + lockup_cycles replaced by the same number of rising-edge stages (falling-edge capture)"


def _is_target(r):
    return r.get("side") == "sink" and bool(r.get("lockup")) and int(r.get("lockup_cycles") or 0) >= 1


def cycles(rows):
    """declared cycles per (inst, port, bits) of the sink rows: D + lockup_cycles"""
    out = {}
    for r in rows or []:
        if r.get("side") == "sink":
            k = (r["inst"], r.get("port", "i"), tuple(r.get("bits") or ()))
            out[k] = out.get(k, 0) + int(r["D"]) + int(r.get("lockup_cycles") or 0)
    return out


def apply(plan, types_re=r"^col_"):
    """-> report {types: {type: rows changed}, rows, types_changed}; the plan is edited in place"""
    rx = re.compile(types_re)
    rep = {}
    for tn, t in sorted((plan.get("partition_types") or {}).items()):
        rows = t.get("relay_depth") or []
        if not rx.search(tn) or not any(_is_target(r) for r in rows):
            continue
        before = cycles(rows)
        n = 0
        for r in rows:
            if not _is_target(r):
                continue
            r["D"] = int(r["D"]) + int(r.pop("lockup_cycles"))
            del r["lockup"]
            r["note"] = (r["note"] + " | " if r.get("note") else "") + NOTE
            n += 1
        if cycles(rows) != before:
            raise SystemExit(f"{ROW}: {tn}: declared cycles changed")
        rep[tn] = n
    return dict(row=ROW, types_re=types_re, types=rep, types_changed=len(rep), rows=sum(rep.values()))


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    types_re = r"^col_"
    if "--types" in a:
        i = a.index("--types")
        types_re = a[i + 1]
        del a[i:i + 2]
    if a and a[0] == "--check":
        rep = apply(json.load(open(a[1])), types_re)
        print("%s: would change %d row(s) on %d type(s)" % (ROW, rep["rows"], rep["types_changed"]))
        return 0
    if len(a) < 2:
        raise SystemExit(__doc__)
    plan = json.load(open(a[0]))
    rep = apply(plan, types_re)
    with open(a[1], "w") as f:
        json.dump(plan, f, indent=1)
        f.write("\n")
    if len(a) > 2:
        with open(a[2], "w") as f:
            json.dump(rep, f, indent=1)
            f.write("\n")
    print("%s: %d row(s) on %d type(s)" % (ROW, rep["rows"], rep["types_changed"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
