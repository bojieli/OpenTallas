#!/usr/bin/env python3
"""S81-DSDV-OUTLINE 12-17: carry the XOUT relay change (xw_v / xw_d / fault after the output register, opt-in, default 0 = logic
unchanged) onto an ot_s81sl_xs4.sv of EITHER lineage: current main (has RDQ / HOPS / NARROW / WREG forms) or the S81 die source tree
(default form only).  Usage: xout_patch_xs4.py IN.sv OUT.sv [DEFAULT_N] (DEFAULT_N 0..4 = depth when no define is given: for a private tree whose kit config.mk cannot carry
the bare define; default 0).  Exits 1 if an anchor is missing or appears more than once, so a base
that moved cannot be patched half-way.  Nothing else in the file is touched; in particular nothing is pulled in from the other lineage."""
import re, sys

DEFS = '''// XOUT (lane S81-DSDV-OUTLINE 12-17; structural fix "register relays" for the x out leg): XOUT plain flops on xw_v / xw_d
// (1,101 b) after the output register xw_q, so the 1.1-1.6 mm leg from the streamer to the N-face pin registers (x_o0 / x_o1) is cut
// into <= 405 um hops (reach 405).  Opt-in, default 0 = the existing logic (no cell added).  Bare plan defines OT_S81SL_XS4_XOUT1 ..
// OT_S81SL_XS4_XOUT4 select the depth (or +define+OT_S81SL_XS4_XOUT=n).  xw_v / xw_d / fault = the default form XOUT edges later.
// The fault chain stages have the async reset of the sticky flag (rst_l[30]), so a reset clears fault at once, not XOUT edges later.
// Mutants (negative controls): OT_S81SL_XS4_MUT_XOUT = the data chain has XOUT - 1 stages; OT_S81SL_XS4_MUT_FRST = the fault chain
// stages have no reset.
`ifndef OT_S81SL_XS4_XOUT
`ifdef OT_S81SL_XS4_XOUT4
`define OT_S81SL_XS4_XOUT 4
`elsif OT_S81SL_XS4_XOUT3
`define OT_S81SL_XS4_XOUT 3
`elsif OT_S81SL_XS4_XOUT2
`define OT_S81SL_XS4_XOUT 2
`elsif OT_S81SL_XS4_XOUT1
`define OT_S81SL_XS4_XOUT 1
`else
`define OT_S81SL_XS4_XOUT 0
`endif
`endif
'''

XW_OLD = "    assign xw_d = xw_q;\n    assign xw_v = xw_q[0];\n"
XW_NEW = '''`ifdef OT_S81SL_XS4_MUT_XOUT
    localparam integer XOUT_N = (`OT_S81SL_XS4_XOUT > 0) ? `OT_S81SL_XS4_XOUT - 1 : 0;
`else
    localparam integer XOUT_N = `OT_S81SL_XS4_XOUT;
`endif
    // XOUT data chain: one named register per stage (a reg array would be inferred as a memory and lose the keep)
    wire [1100:0] xo_c [0:XOUT_N];
    assign xo_c[0] = xw_q;
    genvar xo_i;
    generate for (xo_i = 0; xo_i < XOUT_N; xo_i = xo_i + 1) begin : g_xo
        (* keep = "true" *) reg [1100:0] r;
        always @(posedge clk) r <= xo_c[xo_i];
        assign xo_c[xo_i+1] = r;
    end endgenerate
    assign xw_d = xo_c[XOUT_N];
    assign xw_v = xo_c[XOUT_N][0];
'''

MARK = "    // ================================================================== sticky fault (registered output)\n"
FAULT_DECL = "    reg fault_p;   // the sticky fault flop of the selected form; the XOUT chain (default 0 = wire) follows it\n"
FAULT_CHAIN = '''    // XOUT fault chain: the same XOUT edges as xw_v / xw_d; each stage has the async reset of the sticky flag
    wire fo_c [0:XOUT_N];
    assign fo_c[0] = fault_p;
    genvar fo_i;
    generate for (fo_i = 0; fo_i < XOUT_N; fo_i = fo_i + 1) begin : g_fo
        (* keep = "true" *) reg r;
`ifdef OT_S81SL_XS4_MUT_FRST
        always @(posedge clk) r <= fo_c[fo_i];
`else
        always @(posedge clk or negedge rst_l[30])
            if (!rst_l[30]) r <= 1'b0;
            else r <= fo_c[fo_i];
`endif
        assign fo_c[fo_i+1] = r;
    end endgenerate
    always @* fault = fo_c[XOUT_N];
'''


def need_one(s, old, what):
    n = s.count(old)
    if n != 1:
        sys.exit(f"xout_patch_xs4: anchor '{what}' found {n} times (need exactly 1); base moved, not patching")


def main(a, b, dflt=0):
    s = open(a).read()
    global DEFS
    if not isinstance(dflt, int) or not 0 <= dflt <= 4:
        sys.exit(f"xout_patch_xs4: DEFAULT_N {dflt!r} outside 0..4")
    dline = "`else\n`define OT_S81SL_XS4_XOUT 0\n"
    if DEFS.count(dline) != 1:
        sys.exit("xout_patch_xs4: the default define line was not found exactly once")
    DEFS = DEFS.replace(dline, f"`else\n`define OT_S81SL_XS4_XOUT {dflt}\n")
    if "XOUT" in s:
        sys.exit("xout_patch_xs4: input already carries XOUT")
    # 1 defines, right before the top module
    ms = list(re.finditer(r"^module ot_s81sl_xs4 #\(parameter INSTANCE = \"\"\) \(", s, re.M))
    if len(ms) != 1:
        sys.exit("xout_patch_xs4: top module anchor missing")
    s = s[:ms[0].start()] + DEFS + "\n" + s[ms[0].start():]
    # 2 data chain
    need_one(s, XW_OLD, "xw assigns")
    s = s.replace(XW_OLD, XW_NEW)
    # 3 fault: from the marker to the end of the top module
    need_one(s, MARK, "sticky fault marker")
    i = s.index(MARK) + len(MARK)
    e = s.index("endmodule", i)
    blk = s[i:e]
    blk, n = re.subn(r"\bfault <=", "fault_p <=", blk)
    if n < 1:
        sys.exit("xout_patch_xs4: no fault assignment in the fault block")
    k = blk.find("`undef OT_XS4_MRD")
    if k < 0:
        k = len(blk)
    blk = FAULT_DECL + blk[:k] + FAULT_CHAIN + blk[k:]
    s = s[:i] + blk + s[e:]
    open(b, "w").write(s)
    print(f"xout_patch_xs4: {n} fault assignment(s) renamed fault_p; wrote {b}")


def _n(t):
    try:
        return int(t)
    except ValueError:
        sys.exit(f"xout_patch_xs4: DEFAULT_N {t!r} is not an integer")


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], _n(sys.argv[3]) if len(sys.argv) == 4 else 0)
