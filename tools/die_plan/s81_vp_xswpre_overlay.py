#!/usr/bin/env python3
"""S81-VP-XSWPRE (S81-LEAFBCAST 11-30, FABLE-RC-S81-1130 problem 2c): the vp's two one-flop row-select broadcasts move in
front of the register they follow, 0 cycles.

Measured, c085 leaf t12 post-CTS TT: g_u_vp_driver_xsw2_q -> x_qd (60 endpoints to -385 ps; the one select flop has 512
mux loads and the mux outputs then travel ~500 um to x_qd), g_u_vp_driver_dodd_q -> yrow_d / vp_src (26 endpoints to
-151 ps; 256 loads), and x_qd -> u_vs/x_qd (13 endpoints to -140 ps: x_qd is the only register between the two row SRAMs
and the vs pins).  A replica of the select alone (S81-VP-SELREP) cuts the fan-out but leaves mux + wire in one cycle.

With the bare-name define OT_S81SL_VP_XSWPRE the 2:1 row swap is done on the SRAM outputs, before the macro output
register stage:
  xq_pre  8 x 32-bit registers, xq_pre <= sel ? {rq0, rq1} : {rq1, rq0}, each with its own kept copy of xsw1
          (D = t_xsw, as xsw1); x_qd <= xq_pre.  x_qd becomes a flop-to-flop stage the placer can put half way.
  q1r     8 x 16-bit registers, <= sel ? rq1 : rq0, each with its own kept copy of dodd1 (D = t_odd, as dodd1).
Same edge, same values for every input stream: q0 <= rq0, xsw2 <= xsw1 and dodd <= dodd1 happen on that edge, so
xq_pre == (xsw2 ? {q0, q1} : {q1, q0}) and q1r == (dodd ? q1 : q0) after every edge.  The select fans out to 32 (16) mux
bits at the SRAM face, with the SRAM output on the same short path.  Cost per vp: 384 flops + 16 select copies.
Define absent: the source logic, token for token.  Every edit stays on its own source line (names carry source
positions).  Composes with S81-VP-SELREP in either order of definition (XSWPRE wins on x_qd).

  python3 -I s81_vp_xswpre_overlay.py ROOT|FILE     exact counted replacements; refuses on a miss or a second run.
"""
import os
import sys
from pathlib import Path

REL = "rtl/dsrom_sys/s81_dv/slice/ot_s81sl_vp.sv"
TAG = "S81-VP-XSWPRE"
DEF = "OT_S81SL_VP_XSWPRE"

EDIT_SEL = "xsw1 <= t_xsw; xsw2 <= xsw1; end"
EDIT_Q1R = "wire [127:0] q1r = dodd ? q1 : q0;"
XQD_PLAIN = "x_qd <= xsw2 ? {q0, q1} : {q1, q0};"
XQD_SELREP = "x_qd <= (SELREP != 0) ? xq_sel : xsw2 ? {q0, q1} : {q1, q0};"


def _once(s, old, new):
    c = s.count(old)
    if c != 1:
        raise SystemExit(f"XSWPRE_OVERLAY_MISS expected 1 x {old!r}, found {c}")
    return s.replace(old, new)


def patch(s):
    if TAG in s:
        raise SystemExit("XSWPRE_OVERLAY_TWICE ot_s81sl_vp.sv already carries XSWPRE")
    lines = s.split("\n")
    n0 = len(lines)
    xqd = XQD_SELREP if XQD_SELREP in s else XQD_PLAIN
    rhs = xqd[len("x_qd <= "):-1]
    hit = {"sel": 0, "q1r": 0, "xqd": 0}
    for i, ln in enumerate(lines):
        if EDIT_SEL in ln:
            hit["sel"] += 1
            ln = ln.replace(EDIT_SEL, EDIT_SEL + SEL_INLINE)
        if EDIT_Q1R in ln:
            hit["q1r"] += 1
            ln = ln.replace(EDIT_Q1R, Q1R_INLINE)
        if xqd in ln:
            hit["xqd"] += 1
            ln = ln.replace(xqd, f"x_qd <= (XSWPRE != 0) ? xq_pre : {rhs};")
        lines[i] = ln
    if hit != {"sel": 1, "q1r": 1, "xqd": 1}:
        raise SystemExit(f"XSWPRE_OVERLAY_MISS {hit}")
    s = "\n".join(lines)
    if len(s.split("\n")) != n0:
        raise SystemExit("XSWPRE_OVERLAY_LINES the edit moved a source line")
    return s


# One-line forms (a generate on a localparam, so the define needs no preprocessor line of its own).
SEL_INLINE = (
    "  localparam integer XSWPRE = `ifdef " + DEF + " 1 `else 0 `endif ; wire [255:0] xq_pre; generate if (XSWPRE != 0) begin : g_xqp"
    " wire [255:0] xqp_a = {rq0, rq1}, xqp_b = {rq1, rq0};"
    " for (genvar gp = 0; gp < 8; gp = gp + 1) begin : g_b (* keep *) reg s; reg [31:0] r;"
    " always @(posedge clk) begin s <= t_xsw; r <= s ? xqp_a[32 * gp +: 32] : xqp_b[32 * gp +: 32]; end"
    " assign xq_pre[32 * gp +: 32] = r; end end else begin : g_nxqp assign xq_pre = 256'd0; end endgenerate  /* " + TAG + " */")
Q1R_INLINE = (
    "wire [127:0] q1r; generate if (XSWPRE != 0) begin : g_q1p"
    " for (genvar go = 0; go < 8; go = go + 1) begin : g_b (* keep *) reg s; reg [15:0] r;"
    " always @(posedge clk) begin s <= t_odd; r <= s ? rq1[16 * go +: 16] : rq0[16 * go +: 16]; end"
    " assign q1r[16 * go +: 16] = r; end end else begin : g_nq1p assign q1r = dodd ? q1 : q0; end endgenerate")


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    p = Path(argv[0])
    if p.is_dir():
        p = p / REL
    new = patch(p.read_text())
    tmp = p.with_name(p.name + ".xswpre.tmp")
    tmp.write_text(new)
    os.replace(tmp, p)
    print(f"{TAG}: {p} patched (define {DEF}: row swap in front of the SRAM output stage, x_qd and q1r)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
