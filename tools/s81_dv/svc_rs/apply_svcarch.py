#!/usr/bin/env python3
"""SVC-ARCH (12-05): opt-in constructs for the two S81 service cones that still fail at placement after the FUND-SVC
knobs (REDESIGN-SVC row2 census of svc_hi_dsdv_svc_rs__t4: packer -164 ps, SO-bank write -343 ps), applied by anchored
replacement, as apply_fundsvc.py does.  With neither define set the preprocessed text is the unpatched text.
  OT_SVC_PP_OH     PV-frame packer: the P-tap valid `rtp` (1 flop -> 64 H phold enables + 513 pp_d selects) becomes kept
                   copies, one per 128 bits, formed from the next state (0 added cycles; needs OT_SVC_PTAP_D >= 1)
                                                                                    mutant OT_SVC_PP_OH_MUT
  OT_SVC_SOW_STG   SO target: one kept register stage {we, addr, data} per SRAM bank, and a kept copy of the head
                   strap's half select per bank.  The bank write lands one edge later; no compiled date moves (the
                   target's own config check keeps the first read >= 2 edges after the last staged write)
                                                                                    mutant OT_SVC_SOW_STG_MUT
usage: apply_svcarch.py FILE [FILE ...]   (any copy of dsdv_svc_rs_c / dsdv_svc_rs_c_j7_hi4 / dsdv_sm_so_target)"""
import sys
from pathlib import Path

MARK_PP, MARK_SOW = "OT_SVC_PP_OH", "OT_SVC_SOW_STG"

PP_OLD_T = """    always @(posedge ck) begin
        if (rtp) phold <= pq_b;
        if (rtp && !phd) pp_d <= {1'b0, 4'd5, 1'b0, 4'b0001, tagj, 3'd0, 12'(pn), 480'd0};
        else if (pph == 2'd1 || P2) pp_d <= {1'b0, phold[511:0]};
        else pp_d <= {1'b0, phold[%(HI)s -: 512]};
    end
"""
# the repo dsdv_svc_rs.sv keeps the pre-tap text beside the tap text
PP_OLD_R = """    always @(posedge ck) begin
`ifndef OT_SVC_TAPS
        if (rtp) phold <= pbeat(rt_d);
`else
        if (rtp) phold <= pq_b;
`endif
        if (rtp && !phd) pp_d <= {1'b0, 4'd5, 1'b0, 4'b0001, tagj, 3'd0, 12'(pn), 480'd0};
        else if (pph == 2'd1 || P2) pp_d <= {1'b0, phold[511:0]};
        else pp_d <= {1'b0, phold[64*H-1 -: 512]};
    end
"""
PP_HEAD_T = """`ifdef OT_SVC_PP_OH
    // SVC-ARCH OT_SVC_PP_OH (0 added cycles): `rtp` (the last P-tap stage's valid flop) enabled all %(PW)s phold bits and,
    // with phd / pph, selected all 513 pp_d bits: one flop -> ~1.5k loads through a buffer tree (row2 census: 20 stages,
    // -164 ps).  Each 128-bit group gets its own kept copy of {pph == 1, phd, rtp}, formed from the NEXT state (the tap
    // stage before the last, and the packer's own next-state function), so every copy equals the original flop on every
    // edge.  Same reset (rn), same values; the single flops keep only the packer state machine.
    wire pp_rtp_n = pq_c[PQW*(PTAP-1) + PQW-1];
    wire pp_phd_n = go ? 1'b0 : (rtp || phd);
    reg [1:0] pp_pph_n;
    always @* begin
        pp_pph_n = pph;
        if (go) pp_pph_n = 2'd0;
        else if (P2) begin
            if (rtp) begin if (!phd || pph == 2'd0) pp_pph_n = 2'd1; end
            else if (pph == 2'd1) pp_pph_n = 2'd0;
        end
        else if (rtp) begin if (!phd || pph == 2'd2) pp_pph_n = 2'd1; end
        else if (pph == 2'd1) pp_pph_n = 2'd2;
        else if (pph == 2'd2) pp_pph_n = 2'd0;
    end
    wire [512:0] pp_hdr = {1'b0, 4'd5, 1'b0, 4'b0001, tagj, 3'd0, 12'(pn), 480'd0};
    wire [512:0] pp_lo = {1'b0, phold[511:0]};
    wire [512:0] pp_hi = {1'b0, phold[%(HI)s -: 512]};
    generate
        if (PTAP < 1) begin : g_pp_needs_ptap
            OT_SVC_PP_OH_needs_OT_SVC_PTAP_D_ge_1 u_err ();
        end
        for (genvar pg = 0; pg < (%(PW)s + 127) / 128; pg = pg + 1) begin : g_pho
            wire e;
            ot_hdc_v41x_kreg #(.W(1), .R(1)) u_e (.clk(ck), .rst_n(rn), .d(pp_rtp_n), .q(e));
            always @(posedge ck) if (e) phold[128*pg +: 128] <= pq_b[128*pg +: 128];
`ifndef SYNTHESIS
            always @(posedge ck) if (rn && e !== rtp) $display("PP_OH_MISMATCH %%m t=%%0t e=%%b rtp=%%b", $time, e, rtp);
`endif
        end
        for (genvar pg = 0; pg < 5; pg = pg + 1) begin : g_ppo
            localparam integer LO = 128 * pg;
            localparam integer W = (LO + 128 <= 513) ? 128 : 513 - LO;
            wire [2:0] s;                              // {pph == 1, phd, rtp}
`ifdef OT_SVC_PP_OH_MUT
            // bench negative control: copy 1 selects on pph == 2 (the other half of the beat)
            wire s2_n = (pg == 1) ? pp_pph_n == 2'd2 : pp_pph_n == 2'd1;
`else
            wire s2_n = pp_pph_n == 2'd1;
`endif
            ot_hdc_v41x_kreg #(.W(3), .R(1)) u_s (.clk(ck), .rst_n(rn), .d({s2_n, pp_phd_n, pp_rtp_n}), .q(s));
            always @(posedge ck)
                if (s[0] && !s[1]) pp_d[LO +: W] <= pp_hdr[LO +: W];
                else if (s[2] || P2) pp_d[LO +: W] <= pp_lo[LO +: W];
                else pp_d[LO +: W] <= pp_hi[LO +: W];
`ifndef SYNTHESIS
`ifndef OT_SVC_PP_OH_MUT
            always @(posedge ck) if (rn && s !== {pph == 2'd1, phd, rtp})
                $display("PP_OH_MISMATCH %%m t=%%0t s=%%b ref=%%b", $time, s, {pph == 2'd1, phd, rtp});
`endif
`endif
        end
    endgenerate
`else
"""

SOW_OLD = """        ot_sram_1r1w_32x64_m1 u_mem (
            .clk(clk), .r_ce_in(rce), .r_addr_in(ra), .rd_out(rq[b]),
            .w_ce_in(write_ok), .w_addr_in(nw[4:0]),
            .wd_in(payload[64*b+:64]), .w_mask_in(64'hffffffffffffffff));
"""
SOW_NEW = """`ifdef OT_SVC_SOW_STG
        // SVC-ARCH OT_SVC_SOW_STG: write_ok / nw / payload reached the 4 banks through the write-check cone AND ~0.5 ns
        // of repeaters (row2 census: head_q -> w_ce_in 18 stages -343 ps, -> wd_in -104 ps).  Each bank gets a kept
        // stage {we, addr, data} beside it, and its own kept copy of the head strap's half select (static from reset,
        // same D as head_q[0]).  The row lands one edge later.  No date moves: the last write strobe is at
        // cyc <= last_edge (bad[9]), so the staged write is sampled at the end of cycle <= last_edge + 1; the first read
        // strobe is in cycle read_edge + 1 and the config check (bad[1]) refuses read_edge <= last_edge + 1, so the
        // first read is sampled at the end of cycle >= last_edge + 3.  `seen` / nw / faults are unchanged.
        wire sow_hs;
        ot_hdc_v41x_kreg #(.W(1), .R(0)) u_hs (.clk(clk), .rst_n(1'b1), .d(head[0]), .q(sow_hs));
        wire sow_h = (HEAD >= 0) ? 1'(HEAD) : sow_hs;
        wire sow_we; wire [4:0] sow_a; wire [63:0] sow_d;
`ifdef OT_SVC_SOW_STG_MUT
        wire [4:0] sow_a_n = (b == 1) ? nw[4:0] + 5'd1 : nw[4:0];   // bench negative control: bank 1 one row off
`else
        wire [4:0] sow_a_n = nw[4:0];
`endif
        ot_hdc_v41x_kreg #(.W(1), .R(1)) u_we (.clk(clk), .rst_n(rn), .d(write_ok), .q(sow_we));
        ot_hdc_v41x_kreg #(.W(69), .R(0)) u_wr (.clk(clk), .rst_n(1'b1),
            .d({sow_a_n, sow_h ? wp_d[256 + 64*b +: 64] : wp_d[64*b +: 64]}), .q({sow_a, sow_d}));
        ot_sram_1r1w_32x64_m1 u_mem (
            .clk(clk), .r_ce_in(rce), .r_addr_in(ra), .rd_out(rq[b]),
            .w_ce_in(sow_we), .w_addr_in(sow_a),
            .wd_in(sow_d), .w_mask_in(64'hffffffffffffffff));
`ifndef SYNTHESIS
        reg sow_ref_v; reg [68:0] sow_ref;
        always @(posedge clk) begin
            sow_ref_v <= rn && write_ok; sow_ref <= {nw[4:0], payload[64*b +: 64]};
`ifndef OT_SVC_SOW_STG_MUT
            if (rn && sow_ref_v && (!sow_we || {sow_a, sow_d} !== sow_ref))
                $display("SOW_STG_MISMATCH %m t=%0t we=%b", $time, sow_we);
`endif
            if (rn && sow_we && rce) $display("SOW_STG_MISMATCH %m t=%0t staged write on a read strobe", $time);
        end
`endif
`else
""" + SOW_OLD + "`endif\n"


class Anchor(AssertionError):
    pass


def sub(s, old, new, f):
    if s.count(old) != 1:
        raise Anchor("%s: anchor found %d times: %r" % (f, s.count(old), old[:70]))
    return s.replace(old, new)


def patch(s, f="<text>"):
    """-> (patched text, [defines added]); raises Anchor when the text has no anchor or is already patched"""
    done = []
    if "module dsdv_sm_so_target" in s:
        if MARK_SOW in s:
            raise Anchor(f + ": already patched")
        s = sub(s, SOW_OLD, SOW_NEW, f); done.append(MARK_SOW)
    if "if (rtp) phold <= pq_b;" in s:
        if MARK_PP in s:
            raise Anchor(f + ": already patched")
        if "OT_SVC_PTAP_D" not in s:
            raise Anchor(f + ": no P tap (apply_setap.py first)")
        for hi, pw, tmpl in (("64*H-1", "64*H", PP_OLD_T), ("1024-1", "1024", PP_OLD_T), ("64*H-1", "64*H", None)):
            d = dict(HI=hi, PW=pw); old = (tmpl % d) if tmpl else PP_OLD_R
            if s.count(old) == 1:
                s = s.replace(old, PP_HEAD_T % d + old + "`endif\n"); done.append(MARK_PP); break
        else:
            raise Anchor(f + ": packer anchor not found")
    if not done:
        raise Anchor(f + ": nothing to patch")
    return s, done


def main(argv):
    for f in argv:
        p = Path(f); s, done = patch(p.read_text(), f)
        p.write_text(s)
        print("apply_svcarch: %s %s" % (f, " ".join(done)))


if __name__ == "__main__":
    main(sys.argv[1:])
