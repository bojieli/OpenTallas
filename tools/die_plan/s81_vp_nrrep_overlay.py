#!/usr/bin/env python3
"""S81-VP-NRREP (LEAF-REG 12-06): registered, replicated NORMR row select for the vp n_pre register, 0 cycles.

Measured (NEARMISS private kit, leaf t53__clb66fa5cb, plan event 33aebeb712, post-CTS TT before repair): the worst setup group is
g_u_lf3_u_vp_driver_dop_q[0] -> vp_src_f1528578ad0e54eef2ff_q[*] (= n_pre, 128 endpoints, -146 ps; after the stock CTS repair +3.2
ps with 17 stages, 261.7 ps cells + 359.3 ps wire on a 621 ps path).  nr_done = dv && dop == OP_NORMR is decoded from five flops
in the cycle it selects the 128-bit n_pre register; S81-VP-SELREP replicated the NORM select (nm_r) but left nr_done as one
unregistered decode in front of all 128 mux selects (old-plan evidence of the sibling path nm_r -> n_pre: t34 -152.6, t68 -253.8).
NRREP (opt-in by the bare-name define OT_S81SL_VP_NRREP; needs S81-VP-SELREP applied and SELREP, SR on = SRP):
  8 kept copies nq[g] of the decode taken ONE STAGE EARLY: nq <= {8{dv1 && dop1 == OP_NORMR}} (async reset rs_s, as dv), copy g
  selects n_pre[16g +: 16] where SELREP used nr_done.  dv <= dv1 and dop <= dop1 on the same edge, so nq[g](t) == nr_done(t) at
  every edge: same values, 0 cycles.  n_go / m_v / m_* / fault keep nr_done.  NRREP 0 (define absent) = the SELREP logic.
Every edit stays on its own source line (no line is added or removed).

  python3 -I s81_vp_nrrep_overlay.py ROOT|FILE     exact counted replacements; refuses on a miss, a second run, or no SELREP."""
import os
import sys
from pathlib import Path

REL = "rtl/dsrom_sys/s81_dv/slice/ot_s81sl_vp.sv"
TAG = "S81-VP-NRREP"
DEF = "OT_S81SL_VP_NRREP"
NEED = "S81-VP-SELREP"
EDITS = [  # (old text, new text), each must occur exactly once
    ("parameter integer SELREP = `ifdef OT_S81SL_VP_SELREP 1 `else 0 `endif",
     "parameter integer SELREP = `ifdef OT_S81SL_VP_SELREP 1 `else 0 `endif , parameter integer NRREP = `ifdef " + DEF + " 1 `else 0 `endif"),
    (" genvar gq; for (gq = 0; gq < 8; gq = gq + 1) begin : g_q assign npre_d[16 * gq +: 16] = q[gq] ? e_cd[32 + 16 * gq +: 16] : nr_done ? q1r[16 * gq +: 16] : n_pre[16 * gq +: 16]; end",
     " wire [7:0] nrs; if (NRREP != 0) begin : g_nrr (* keep *) reg [7:0] nq; always @(posedge clk or negedge rs_s) if (!rs_s) nq <= 8'd0; else nq <= {8{dv1 && dop1 == OP_NORMR}}; assign nrs = nq; end else begin : g_nnrr assign nrs = {8{nr_done}}; end  /* " + TAG + " */"
     " genvar gq; for (gq = 0; gq < 8; gq = gq + 1) begin : g_q assign npre_d[16 * gq +: 16] = q[gq] ? e_cd[32 + 16 * gq +: 16] : nrs[gq] ? q1r[16 * gq +: 16] : n_pre[16 * gq +: 16]; end"),
]


def patch(s):
    if TAG in s:
        raise SystemExit("NRREP_OVERLAY_TWICE ot_s81sl_vp.sv already carries NRREP")
    if NEED not in s:
        raise SystemExit("NRREP_OVERLAY_NEEDS_SELREP apply s81_vp_selrep_overlay.py first")
    n0 = s.count("\n")
    for old, new in EDITS:
        c = s.count(old)
        if c != 1:
            raise SystemExit(f"NRREP_OVERLAY_MISS expected 1 x {old.strip()[:70]!r}, found {c}")
        s = s.replace(old, new)
    if s.count("\n") != n0:
        raise SystemExit("NRREP_OVERLAY_LINES the edit moved a source line")
    return s


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    p = Path(argv[0])
    if p.is_dir():
        p = p / REL
    new = patch(p.read_text())
    tmp = p.with_name(p.name + ".nrrep.tmp")
    tmp.write_text(new)
    os.replace(tmp, p)
    print(f"{TAG}: {p} patched (define {DEF}: 8 registered NORMR select copies -> n_pre)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
