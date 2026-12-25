#!/usr/bin/env python3
"""LEP-PERR-ST (hd_lep0N): opt-in registered inputs of the RX pair check that sets the sticky flag perr.

hd_lep0N arm 3f after global route: RX SRAM rd_out -> ~740 um of buffers -> pair mux / type decode / parity XOR -> perr has
+0.05 ps TT setup.  PERR_ST 1 registers the 11 word bits per lane that the check reads (sequence parity [H], [9:0]) in one
kept leaf per lane, and the pair releases and ring flags in one kept leaf cleared by rnx; the same check then reads the
registered copies.  perr -> fault -> fault_o0 come exactly one edge later.  perr is sticky and is read only by the sticky
fault collector; nothing aligns it with data.  The RX overflow term (|rxf) and hacc / iacc / qacc for the data path are
not delayed.  Every other output is unchanged.

The core parameter defaults to 0 and its branch holds the original statement; the knob value is the default of the head
wrapper ot_s81hd_lep_idx_nr_txext (same scheme as LEP-PUSHDUP-3).  Knob off = file copied unchanged.
Fails closed on a missing / repeated anchor.   Usage: head_lep_perr_st.py IN OUT [--perr-st 0|1]"""
import argparse

TAG = "LEP-PERR-ST"
PARAM_NEXT = "    parameter integer RTG = 0,         // RST-FAN-1: reset tree groups (0 = ot_rst_relay_tree3; >0 = ot_rst_relay_tree3m)\n"
CORE = "module ot_s81hd_lep_core_nr_txext #(\n"
WRAP = "module ot_s81hd_lep_idx_nr_txext #(\n"
START = "    always @(posedge clk or negedge rnx)\n        if (!rnx) perr <= 1'b0;\n"
END = "            if (relp[0] && relp[1]) perr <= 1'b1;\n        end\n"

NEW = """    end else begin : g_perr_st   // LEP-PERR-ST: the same check one edge later, from kept copies of its inputs
        initial if (PERR_ST != 1 || NL != 4) $fatal(1, "PERR_ST is 0 or 1 and needs AB_EN 1");
        wire [NL*11-1:0] w; wire [1:0] relp_k, rfl_k;
        for (genvar t = 0; t < NL; t = t + 1) begin : g_l
            wire [10:0] wq;
            ot_s81hd_lep_rxh_st #(.W(11)) u_st(.clk(clk), .d_i({rhd[t*(H+1)+H], rhd[t*(H+1)+:10]}), .d_o(wq));
`ifdef OT_S81HD_LEPK_MUT_PERRSKEW
            if (t == 1) begin : g_mut assign w[t*11+:11] = {rhd[t*(H+1)+H], wq[9:0]}; end   // MUTANT: lane 1 parity skips the rank
            else begin : g_ok assign w[t*11+:11] = wq; end
`else
            assign w[t*11+:11] = wq;
`endif
        end
        ot_s81hd_lep_rxh_ctl #(.W(4)) u_ctl(.clk(clk), .rn(rnx), .d_i({relp, ring_meta_regions[2*4+1], ring_meta_regions[1]}),
            .d_o({relp_k, rfl_k}));
        wire rel_k = |relp_k;
        wire rpb_k = relp_k[1] && !relp_k[0];
        wire [10:0] k0 = rpb_k ? w[2*11+:11] : w[0+:11];     // {parity, head[9:0]} of the pair's first lane
        wire [10:0] k1 = rpb_k ? w[3*11+:11] : w[11+:11];
        wire ring_k = rpb_k ? rfl_k[1] : rfl_k[0];
        wire hacc_k = (HOST_EN != 0) && !rpb_k && !ring_k && (k0[3:1] == 3'd1 || k0[3:1] == 3'd2);
        wire iacc_k = (IRX != 0) && !k0[0] && k0[3:1] == 3'd5 && (IDX_TP == 0 || !rpb_k);
        wire qacc_k = (QEN != 0) && !k0[0] && k0[3:1] == 3'd6 && rpb_k;
        always @(posedge clk or negedge rnx)
            if (!rnx) perr <= 1'b0;
            else begin
                if (|rxf) perr <= 1'b1;
                if (rel_k && (k0[10] != k1[10] || (!ring_k && !hacc_k && !iacc_k && !qacc_k))) perr <= 1'b1;
                if (rel_k && iacc_k && (!k0[4] || k0[9:8] != ((IDX_TP != 0 || rpb_k) ? 2'd2 : 2'd3))) perr <= 1'b1;
                if (rel_k && qacc_k && !k0[4]) perr <= 1'b1;
                if (relp_k[0] && relp_k[1]) perr <= 1'b1;
            end
    end endgenerate
"""


def _one(s, a, lo=0, hi=None):
    hi = len(s) if hi is None else hi
    if s.count(a, lo, hi) != 1:
        raise SystemExit(f"{TAG} anchor count {s.count(a, lo, hi)} != 1: {a[:80]!r}")
    return s.index(a, lo, hi)


def apply(s, value):
    if value not in (0, 1):
        raise SystemExit(f"{TAG}: PERR_ST is 0 or 1, got {value!r}")
    if value == 0:
        return s
    if TAG in s:
        raise SystemExit(f"{TAG} already applied")
    c, w = _one(s, CORE), _one(s, WRAP)
    if not c < w:
        raise SystemExit(f"{TAG}: module order changed")
    # wrapper first (the later text), then the check, then the core parameter
    e = s.index("endmodule", w)
    i = _one(s, "parameter integer RXH = 0,\n", w, e)
    s = s[:i] + f"parameter integer PERR_ST = {value}, " + s[i:]
    e = s.index("endmodule", w)
    i = _one(s, ".TXP(TXP), .RXH(RXH),", w, e)
    s = s[:i] + ".PERR_ST(PERR_ST), " + s[i:]
    a = _one(s, START, c, w)
    b = _one(s, END, a, w) + len(END)
    if b - a > 1600:
        raise SystemExit(f"{TAG}: the check block grew ({b - a} characters)")
    s = s[:a] + "    generate if (PERR_ST == 0) begin : g_perr0\n" + s[a:b] + NEW + s[b:]
    i = _one(s, PARAM_NEXT, c, _one(s, WRAP))
    return s[:i] + f"    parameter integer PERR_ST = 0,     // {TAG}: 1 = RX pair check reads registered inputs (fault +1 edge)\n" + s[i:]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src"); ap.add_argument("dst")
    ap.add_argument("--perr-st", type=int, default=1)
    a = ap.parse_args()
    with open(a.src) as f:
        text = f.read()
    with open(a.dst, "w") as f:
        f.write(apply(text, a.perr_st))
    print(TAG, a.perr_st, a.dst)
