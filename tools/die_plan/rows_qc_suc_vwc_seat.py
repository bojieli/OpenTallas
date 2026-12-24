#!/usr/bin/env python3
"""rows_qc_suc_vwc_seat.py (QC-VWC-SEAT 12-24; class QC-SU_C-SEAT on slw_su_c__cl19bb38ef, slw_su_c__cl92142dac) -- row_gate SCRIPT row.

  rows_qc_suc_vwc_seat.py IN_PLAN OUT_PLAN REPORT [--types T1,T2] [--root DIR] [--reach 100] [--halo 0]

Measured (cl19bb38ef arm 2 3_place, 12-24): TT setup wns -469.89 ps, worst path u_u_suvm_u_vm8q_u_vwc.q[531] -> u_vc: 11 stages, 1070.7 um of wire over a 575.7 um span.
vc's data / address pins are on its SOUTH face (1052 pins, M5) and WEST face (456, M4), but 430 of the 594 plan relay_sites seats of the u_vwc bank
('u_u_suvm_u_vm8q_u_vwc/q[N]', x 626-826, y 194-601) sit at y 546-604, ~490 um above the south pins (stale seats from an older vc position; vwa / vwb seats lie 40-55 um above
their own macros).  The 456 u_vwc flops WITHOUT a seat were placed by GPL at y~55, under the pins.
This row drops every u_vwc seat that is farther than --reach (100 um) from the vc box or lies inside a hard-core box (+halo): those flops are left to GPL like the other 456.
Nothing else changes (no tap, outline, core, reset or other relay_sites key).  Idempotent; refuses a type without the vc core.  The check script (check_qc_suc_vwc_seat.py) proves it.
"""
import argparse
import json
import re
import sys
from pathlib import Path

UNITS = ("slw_su_c__cl19bb38ef", "slw_su_c__cl92142dac")
VC = "u_suvm_u_vm8q_u_vc"
BANK = "u_u_suvm_u_vm8q_u_vwc/"


def lef_size(root, lef):
    txt = (Path(root) / lef).read_text(errors="replace")
    m = re.search(r"^\s*SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", txt, re.M)
    if not m:
        raise SystemExit(f"no SIZE in {lef}")
    return float(m.group(1)), float(m.group(2))


def boxes(t, root):
    """{inst: (x0, y0, x1, y1)} of the type's hard cores (size from outline_um / size_um, else the LEF under root; R90/R270 swap)"""
    out = {}
    for h in t.get("hard_cores", []):
        w, hh = h.get("outline_um") or h.get("size_um") or lef_size(root, h["lef"])
        if str(h.get("orient", "R0")) in ("R90", "R270", "MXR90", "MYR90"):
            w, hh = hh, w
        x, y = h["origin_um"]
        out[h["inst"]] = (x, y, x + w, y + hh)
    return out


def dist_to_box(p, b):
    dx = max(b[0] - p[0], 0.0, p[0] - b[2]); dy = max(b[1] - p[1], 0.0, p[1] - b[3])
    return dx + dy


def inside(p, b, halo):
    return b[0] - halo < p[0] < b[2] + halo and b[1] - halo < p[1] < b[3] + halo


def main(argv=None):
    ap = argparse.ArgumentParser()
    for a in ("inp", "out", "report"):
        ap.add_argument(a)
    ap.add_argument("--types", default=",".join(UNITS))
    ap.add_argument("--root", default=".")
    ap.add_argument("--reach", type=float, default=100.0)
    ap.add_argument("--halo", type=float, default=0.0)
    A = ap.parse_args(argv)
    raw = json.loads(Path(A.inp).read_bytes())
    rep = {}
    for T in [x for x in A.types.split(",") if x]:
        t = raw["partition_types"].get(T)
        if t is None:
            sys.exit(f"REFUSED {T}: not in the plan")
        bx = boxes(t, A.root)
        if VC not in bx:
            sys.exit(f"REFUSED {T}: no hard core {VC}")
        rs = t.get("relay_sites") or {}
        keep, drop = {}, []
        for k, v in rs.items():
            if k.startswith(BANK) and (dist_to_box(v, bx[VC]) > A.reach or any(inside(v, b, A.halo) for b in bx.values())):
                drop.append(k)
            else:
                keep[k] = v
        t["relay_sites"] = keep
        rep[T] = dict(vwc_seats_before=sum(k.startswith(BANK) for k in rs), dropped=len(drop), vwc_seats_kept=sum(k.startswith(BANK) for k in keep),
                      vc_box=bx[VC], reach_um=A.reach)
    Path(A.out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(A.report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep))


if __name__ == "__main__":
    main()
