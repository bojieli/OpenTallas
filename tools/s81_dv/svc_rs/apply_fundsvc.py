#!/usr/bin/env python3
"""FUND-SVC (12-03): opt-in constructs for the S81 service controller cones without a knob, applied by anchored
replacement to any copy of dsdv_svc_rs_c (the repo dsdv_svc_rs.sv and the as-built s81_svc_*_sources/dsdv_svc_rs_c_j7_hi4.sv),
as apply_setap.py does.  With none of the defines set the preprocessed text is the unpatched text.
  OT_SVC_PFIRE_LA   P-beat fire strobe from registered state (0 added cycles)      mutant OT_SVC_PFIRE_LA_MUT
  OT_SVC_HMUX_OH    centre-register select as kept one-hot copies (0 added cycles) mutant OT_SVC_HMUX_OH_MUT
  OT_SVC_LTAP_D=n   n uniform stages on the score-exchange leaf in (all 16 slices; lower_svc --svc-ltap-d n)
                                                                                    mutant OT_SVC_LTAP_MUT
usage: apply_fundsvc.py FILE [FILE ...]   (the two helper modules are appended to a file that holds dsdv_svc_p_source)"""
import sys
from pathlib import Path

MARK = "OT_SVC_PFIRE_LA"

CIN_OLD = "    wire [DW-1:0] cin = (par == 3'd0) ? (pinj ? {hst[DW-1:513], rm_d[511:0], 1'b1} : hst) : dfi[par - 3'd1];\n"
CIN_NEW = """`ifdef OT_SVC_HMUX_OH
    // FUND-SVC OT_SVC_HMUX_OH: par is a field of the role ROM of the sid strap (quasi-static).  The select is decoded
    // at the ROM output into one-hot flops (same edge as `role`), one kept copy per 128 bits, and the capture is a flat
    // AND-OR: no `par - 1` index arithmetic and no 805-load select in the data cycle.  0 added cycles.
    localparam integer HG = (DW + 127) / 128;
    wire [21:0] hm_role_n = rs_role(sid);
    wire [2:0] hm_par_n = hm_role_n[10:8];
    // bit 0 is stored inverted so that the reset value 0 means "host leg" (role resets to par = 0)
    wire [4:0] hm_d = {hm_par_n == 3'd4, hm_par_n == 3'd3, hm_par_n == 3'd2, hm_par_n == 3'd1, hm_par_n != 3'd0};
    wire [DW-1:0] hm_h = pinj ? {hst[DW-1:513], rm_d[511:0], 1'b1} : hst;
    wire [DW-1:0] cin;
    generate for (genvar hg = 0; hg < HG; hg = hg + 1) begin : g_hmux
        localparam integer LO = 128 * hg;
        localparam integer W = (LO + 128 <= DW) ? 128 : DW - LO;
        wire [4:0] s;
        ot_hdc_v41x_kreg #(.W(5), .R(1)) u_sel (.clk(ck), .rst_n(rn), .d(hm_d), .q(s));
`ifdef OT_SVC_HMUX_OH_MUT
        wire s_h = !s[0] && hg != 1;                  // bench negative control: copy 1 never selects the host leg
`else
        wire s_h = !s[0];
`endif
        assign cin[LO +: W] = (hm_h[LO +: W] & {W{s_h}}) | (dfi[0][LO +: W] & {W{s[1]}}) | (dfi[1][LO +: W] & {W{s[2]}})
                            | (dfi[2][LO +: W] & {W{s[3]}}) | (dfi[3][LO +: W] & {W{s[4]}});
    end endgenerate
`else
""" + CIN_OLD + "`endif\n"

SX_PRE_OLD = "    reg pl_v; reg [LW-1:0] pl_d;                     // P beat (registered), muxed onto the engine's score-beat port\n"
SX_PRE_NEW = SX_PRE_OLD + """`ifdef OT_SVC_LTAP_D
    wire sx_l_v; wire [LW-1:0] sx_l_d;               // FUND-SVC: the staged leaf-in bus (logic with the P path below)
`endif
"""

FOLD_OLD = "    // (3) fold root: rt P beats -> PV frame words"
FOLD_NEW = """`ifdef OT_SVC_LTAP_D
    // FUND-SVC OT_SVC_LTAP_D: the score exchange's leaf-in bus {l_v, l_d} (engine score beats and P beats) goes through
    // LTAP plain stages between the controller and the 8 head rows; the same depth on every row and every slice, so the
    // exchange's outputs move by LTAP edges and the compiled dates move with them (lower_svc --svc-ltap-d).  The P-beat
    // select of the first stage is a kept copy of pl_v per 128 bits (pl_v's 1 b -> LW-load select was the cone).
    localparam integer LTAP = `OT_SVC_LTAP_D;
    localparam integer LG = (LW + 127) / 128;
    wire [(LW+1)*(LTAP+1)-1:0] lt_c;
    assign lt_c[LW] = l_v || pl_v;
    generate for (genvar lg = 0; lg < LG; lg = lg + 1) begin : g_lsel
        localparam integer LO = 128 * lg;
        localparam integer W = (LO + 128 <= LW) ? 128 : LW - LO;
        wire s;
        ot_hdc_v41x_kreg #(.W(1), .R(1)) u_sel (.clk(ck), .rst_n(rn), .d(pfire), .q(s));
        assign lt_c[LO +: W] = s ? pl_d[LO +: W] : l_d[LO +: W];
    end endgenerate
    generate for (genvar lt = 0; lt < LTAP; lt = lt + 1) begin : g_ltap
        reg v; reg [LW-1:0] d;
        always @(posedge ck or negedge rn) if (!rn) v <= 1'b0; else v <= lt_c[(LW+1)*lt + LW];
        always @(posedge ck) d <= lt_c[(LW+1)*lt +: LW];
        assign lt_c[(LW+1)*(lt+1) +: LW+1] = {v, d};
    end endgenerate
`ifdef OT_SVC_LTAP_MUT
    // bench negative control: slice 3 has one stage more than its 15 siblings (non-uniform depth)
    reg ltx_v; reg [LW-1:0] ltx_d;
    always @(posedge ck or negedge rn) if (!rn) ltx_v <= 1'b0; else ltx_v <= lt_c[(LW+1)*LTAP + LW];
    always @(posedge ck) ltx_d <= lt_c[(LW+1)*LTAP +: LW];
    assign sx_l_v = (sid == 4'd3) ? ltx_v : lt_c[(LW+1)*LTAP + LW];
    assign sx_l_d = (sid == 4'd3) ? ltx_d : lt_c[(LW+1)*LTAP +: LW];
`else
    assign sx_l_v = lt_c[(LW+1)*LTAP + LW];
    assign sx_l_d = lt_c[(LW+1)*LTAP +: LW];
`endif
`endif
""" + FOLD_OLD

LIN_OLD = ".l_v(l_v || pl_v), .l_d(pl_v ? pl_d : l_d),"
LIN_NEW = """
`ifdef OT_SVC_LTAP_D
        .l_v(sx_l_v), .l_d(sx_l_d),
`else
        .l_v(l_v || pl_v), .l_d(pl_v ? pl_d : l_d),
`endif
       """

H8_OLD = "        .fire(pfire), .missing(p_missing), .beat(pl_next));\n"
H8_NEW = """`ifdef OT_SVC_PFIRE_LA
        .fire(), .missing(), .beat(pl_next));
    dsdv_svc_pfire_la u_pfire_la (.ck(ck), .rn(rn), .go(go), .taken(pfire), .pio(pio), .jcs(jcs), .tjob(tjob), .pk(pk),
        .fire(pfire));
    assign p_missing = pfire && hsel && {2'b00, pb_n} <= {2'b00, pk[7:2]};
`ifndef SYNTHESIS
    always @(posedge ck) if (rn && pfire !== (pon && 10'(pk) < nbt && jcs == pio + {7'd0, pk, 1'b0}))
        $display("PFIRE_LA_MISMATCH %m t=%0t fire=%b pk=%0d jcs=%0d pio=%0d tjob=%0d", $time, pfire, pk, jcs, pio, tjob);
`endif
`else
""" + H8_OLD + "`endif\n"

H16_OLD = "    wire pfire = pon && hsel && 10'(pk) < nbt && jcs == pio + {7'd0, pk, 1'b0};\n"
H16_NEW = """`ifdef OT_SVC_PFIRE_LA
    wire pfire_la;
    wire pfire = pfire_la && hsel;
    dsdv_svc_pfire_la u_pfire_la (.ck(ck), .rn(rn), .go(go), .taken(pfire), .pio(pio), .jcs(jcs), .tjob(tjob), .pk(pk),
        .fire(pfire_la));
`ifndef SYNTHESIS
    always @(posedge ck) if (rn && pfire !== (pon && hsel && 10'(pk) < nbt && jcs == pio + {7'd0, pk, 1'b0}))
        $display("PFIRE_LA_MISMATCH %m t=%0t fire=%b pk=%0d jcs=%0d pio=%0d tjob=%0d", $time, pfire, pk, jcs, pio, tjob);
`endif
`else
""" + H16_OLD + "`endif\n"

MODULES = """
// ---------------------------------------------------------------------------------------------------------------------
// FUND-SVC OT_SVC_PFIRE_LA: the P-beat strobe `pon && pk < nbt && jcs == pio + 2 pk` from registered state, 0 added
// cycles.  d = jcs - pio - 2 pk (mod 2^16) is kept as a counter: jcs counts up by 1 a cycle from go (and saturates at
// 16'hffff), pk steps by 1 on a taken fire, so d' = d + {0 or 1} - {0 or 2}; z = (d == 0) and more = (pk < nbt) are
// flops formed from the next state.  Rule used: pio and tjob are constant from go until the job's last P beat (the att
// loads them from the GO header at least one edge before go).  `taken` = the fire that advances pk (the parent's pfire).
// ---------------------------------------------------------------------------------------------------------------------
module dsdv_svc_pfire_la (
    input  wire        ck, rn, go, taken,
    input  wire [15:0] pio, jcs,
    input  wire [9:0]  tjob,
    input  wire [7:0]  pk,
    output wire        fire
);
    reg [15:0] d; reg z, more, armed;
    wire sat = &jcs;
    wire [9:0] nbt = (tjob + 10'd3) >> 2;
    assign fire = armed && z && more && pio != 16'd0;
`ifdef OT_SVC_PFIRE_LA_MUT
    wire [15:0] inc_fire = 16'd1;                     // bench negative control: the beat count is forgotten in d
`else
    wire [15:0] inc_fire = 16'hffff;
`endif
    always @(posedge ck or negedge rn)
        if (!rn) begin armed <= 1'b0; z <= 1'b0; more <= 1'b0; d <= 16'h8000; end
        else if (go) begin armed <= 1'b1; d <= 16'd1 - pio; z <= pio == 16'd1; more <= nbt != 10'd0; end
        else begin
            d <= d + (taken ? (sat ? 16'hfffe : inc_fire) : (sat ? 16'd0 : 16'd1));
            z <= taken ? (sat ? d == 16'd2 : d == 16'd1) : (sat ? d == 16'd0 : d == 16'hffff);
            more <= taken ? 10'(pk) + 10'd1 < nbt : 10'(pk) < nbt;
        end
endmodule
"""

def once(s, old, new, f):
    assert s.count(old) == 1, "%s: anchor found %d times: %r" % (f, s.count(old), old[:70])
    return s.replace(old, new)

for f in sys.argv[1:]:
    p = Path(f); s = p.read_text()
    assert MARK not in s, f + ": already patched"
    s = once(s, CIN_OLD, CIN_NEW, f)
    s = once(s, SX_PRE_OLD, SX_PRE_NEW, f)
    s = once(s, LIN_OLD, LIN_NEW, f)
    s = once(s, FOLD_OLD, FOLD_NEW, f)
    s = once(s, H8_OLD, H8_NEW, f)
    s = once(s, H16_OLD, H16_NEW, f)
    if "module dsdv_svc_p_source" in s:
        s += MODULES
    p.write_text(s)
    print("patched", f)
