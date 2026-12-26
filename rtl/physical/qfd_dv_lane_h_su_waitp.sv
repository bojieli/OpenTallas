// Opt-in SU memory-transport successor; no default or plan adoption.
`timescale 1ns/1ps
// QW-CLUSTER3/HEAD 2026-10-19: ot_qc_su_waitp_qfd_dv_lane_h_safe1 -- structurally safe successor of the opt-in ML5 native head
// (rtl/qwen_dv/qfd_dv_head_native_b64.sv @5cd31ebb8, CONTROL_SAFE=1 path, which stays byte-identical).
// Values and every output port's cycle are those of the CONTROL_SAFE=1 head; the changes are structural only:
//   R  reset: rst_n lands in TWO registered stages at the face (ot_qc_su_waitp_qfd_dv_s1_rst_land: async assert, sync release),
//      then a balanced relay tree (3 branch relays -> 11 leaf relays, every leaf at depth 4, kept hierarchy);
//      every leaf drives <= 32 asynchronous-reset sinks (the old single tile reset register rt drove 1,603).
//      FPU payload reset off (DRST 0: only valid bits reset; results are valid-tagged).  Release is +3 edges after
//      rst_n deasserts (boot only; no steady-state cycle).
//   F  fanout: the broad roots get KEPT same-edge copies (ot_qc_su_waitp_qfd_dv_s1_cp1 / cp4 / cp5: unparameterised modules
//      with keep_hierarchy, so opt_merge cannot fold them): the TLS ring_on decode (130 loads) and the class
//      one-hot are registered at the face from the cls pin (same edge as q_cls), 5 + 1 copies; the S1 tag
//      lane (128 / 64 loads) x4, bsrc (65) x3; the dmc mc flag (33) is written twice into a spare SRAM column.
//   H  holding chains: imm1/ma/mb/ad/imm2 + the 62-bit tail no longer ride s1_tag -> s2 -> s3 flop lines after the
//      SRAM capture: they ride a separate same-clock native ring of age ML+2 (q = the S2 value) and land in ONE
//      flop (s3) before the next ring; daddr leaves the dmd ring for its own ring of age LM+1 (q = the lane write
//      address register), so SRAM capture -> face out flop is the only remaining hop.
// Every added FF is a same-edge copy or a reset relay; added steady-state cycles: 0.
// Mutant OT_HS1_RON_MUT (bench must FAIL): ring_on copy 1 (the C operand bits of the tap) captures 0.
module ot_qc_su_waitp_qfd_dv_lane_h_safe1 #(parameter integer CONTROL_SAFE=1) (
    input  wire              clk,
    input  wire              rst_n,
    input  wire              emit0,
    input  wire              live,
    input  wire [17:0]       i,
    input  wire [18:0]       fin_th,
    input  wire              i_last_r,
    input  wire [23:0]       cura0, curb0, curc0, curd0, rrow,
    input  wire [23:0]       asi, bsi, csi, dsi,
    input  wire              asrc, bsrc, csrc, mc, md, redsq,
    input  wire [1:0]        ma, mb, dst, red,
    input  wire [2:0]        ad,
    input  wire [31:0]       imm1, imm2,
    input  wire [2:0]        cls,
    input  wire              accept,
    input  wire [2:0]        i_sfu,
    output wire              va_re,
    output wire [23:0]       va_addr,
    input  wire [31:0]       va_q,
    output wire              vb_re,
    output wire [23:0]       vb_addr,
    input  wire [31:0]       vb_q,
    output wire              vc_re,
    output wire [23:0]       vc_addr,
    input  wire [31:0]       vc_q,
    output wire              wrom_re,
    output wire [23:0]       wrom_addr,
    input  wire [255:0]      wrom_q,
    output wire              crom_re,
    output wire [23:0]       crom_addr,
    input  wire [63:0]       crom_q,
    output wire              vm_we,
    output wire [23:0]       vm_waddr,
    output wire [31:0]       vm_wdata,
    output wire              kv_we,
    output wire [23:0]       kv_waddr,
    output wire [31:0]       kv_wdata,
    output wire              l_ov,
    output wire [31:0]       l_out,
    output wire [1:0]        l_red,
    output wire              l_redsq,
    output wire [23:0]       l_raddr,
    output wire              l_last,
    output wire              retire,
    output wire              l_fault,
    output wire              sx_exp_v,
    output wire [31:0]       sx_exp_x,
    input  wire [31:0]       sy_exp_y,
    input  wire              sy_exp_vo,
    input  wire              sy_exp_f,
    output wire              sx_rcp_v,
    output wire [31:0]       sx_rcp_x,
    input  wire [31:0]       sy_rcp_y,
    input  wire              sy_rcp_f,
    output wire              sx_rsq_v,
    output wire [31:0]       sx_rsq_x,
    input  wire [31:0]       sy_rsq_y,
    input  wire              sy_rsq_f
);
    ot_qc_su_waitp_qfd_dv_safe1_head u_h (
        .clk(clk), .rst_n(rst_n), .emit0(emit0), .live(live), .i(i), .fin_th(fin_th), .i_last_r(i_last_r),
        .cura0(cura0), .curb0(curb0), .curc0(curc0), .curd0(curd0), .rrow(rrow), .asi(asi), .bsi(bsi), .csi(csi),
        .dsi(dsi), .asrc(asrc), .bsrc(bsrc), .csrc(csrc), .mc(mc), .md(md), .redsq(redsq), .ma(ma), .mb(mb),
        .dst(dst), .red(red), .ad(ad), .imm1(imm1), .imm2(imm2), .cls(cls), .accept(accept), .i_sfu(i_sfu),
        .va_re(va_re), .va_addr(va_addr), .va_q(va_q), .vb_re(vb_re), .vb_addr(vb_addr), .vb_q(vb_q), .vc_re(vc_re),
        .vc_addr(vc_addr), .vc_q(vc_q), .wrom_re(wrom_re), .wrom_addr(wrom_addr), .wrom_q(wrom_q), .crom_re(crom_re),
        .crom_addr(crom_addr), .crom_q(crom_q), .vm_we(vm_we), .vm_waddr(vm_waddr), .vm_wdata(vm_wdata),
        .kv_we(kv_we), .kv_waddr(kv_waddr), .kv_wdata(kv_wdata), .l_ov(l_ov), .l_out(l_out), .l_red(l_red),
        .l_redsq(l_redsq), .l_raddr(l_raddr), .l_last(l_last), .retire(retire), .l_fault(l_fault),
        .sx_exp_v(sx_exp_v), .sx_exp_x(sx_exp_x), .sy_exp_y(sy_exp_y), .sy_exp_vo(sy_exp_vo), .sy_exp_f(sy_exp_f),
        .sx_rcp_v(sx_rcp_v), .sx_rcp_x(sx_rcp_x), .sy_rcp_y(sy_rcp_y), .sy_rcp_f(sy_rcp_f),
        .sx_rsq_v(sx_rsq_v), .sx_rsq_x(sx_rsq_x), .sy_rsq_y(sy_rsq_y), .sy_rsq_f(sy_rsq_f));
endmodule

// safe2 = safe1 with fixed-age rings <=2048bits in flops; MIF1 adds a separate133-bit reply stage: ot_qc_su_waitp_qfd_dv_s1_flop_ring (16-bit slices, own pointer,
// N = D - 1 slots, write and read the same slot each edge = age D). Default uses no 32x64 macros;
// opt-in SEGMENTED_MEMORY_DELAY uses native SRAM for long payload delays. TLS 128x64 natives kept.
module qfd_dv_lane_h_su_waitp #(parameter integer CONTROL_SAFE=1, MEMORY_ALIGNMENT=3, MEMORY_READ_EXTRA=4, KV_WR_PIPE=0, LANE_ID=0, SEGMENTED_MEMORY_DELAY=0) (
    input  wire              clk,
    input  wire              rst_n,
    input  wire              emit0,
    input  wire              live,
    input  wire [17:0]       i,
    input  wire [18:0]       fin_th,
    input  wire              i_last_r,
    input  wire [23:0]       cura0, curb0, curc0, curd0, rrow,
    input  wire [23:0]       asi, bsi, csi, dsi,
    input  wire              asrc, bsrc, csrc, mc, md, redsq,
    input  wire [1:0]        ma, mb, dst, red,
    input  wire [2:0]        ad,
    input  wire [31:0]       imm1, imm2,
    input  wire [2:0]        cls,
    input  wire              accept,
    input  wire [2:0]        i_sfu,
    output wire              va_re,
    output wire [23:0]       va_addr,
    input  wire [31:0]       va_q,
    output wire              vb_re,
    output wire [23:0]       vb_addr,
    input  wire [31:0]       vb_q,
    output wire              vc_re,
    output wire [23:0]       vc_addr,
    input  wire [31:0]       vc_q,
    output wire              wrom_re,
    output wire [23:0]       wrom_addr,
    input  wire [255:0]      wrom_q,
    output wire              crom_re,
    output wire [23:0]       crom_addr,
    input  wire [63:0]       crom_q,
    output wire              vm_we,
    output wire [23:0]       vm_waddr,
    output wire [31:0]       vm_wdata,
    output wire              kv_we,
    output wire [23:0]       kv_waddr,
    output wire [31:0]       kv_wdata,
    output wire              l_ov,
    output wire [31:0]       l_out,
    output wire [1:0]        l_red,
    output wire              l_redsq,
    output wire [23:0]       l_raddr,
    output wire              l_last,
    output wire              retire,
    output wire              l_fault,
    output wire              sx_exp_v,
    output wire [31:0]       sx_exp_x,
    input  wire [31:0]       sy_exp_y,
    input  wire              sy_exp_vo,
    input  wire              sy_exp_f,
    output wire              sx_rcp_v,
    output wire [31:0]       sx_rcp_x,
    input  wire [31:0]       sy_rcp_y,
    input  wire              sy_rcp_f,
    output wire              sx_rsq_v,
    output wire [31:0]       sx_rsq_x,
    input  wire [31:0]       sy_rsq_y,
    input  wire              sy_rsq_f
);
    // All-memory MIF staging adds one reply edge without changing relative operand alignment.
`ifndef SYNTHESIS
    initial if (MEMORY_READ_EXTRA < 0) $fatal(1,"private memory read extra must be nonnegative");
`endif
    // S8 memory contract: CROM answers3 edges after VM and1 after BTAB. Match data and
    // metadata to the slowest reply; physical CROM relay stages remain intact. Opt-in until exact gate.
    wire [31:0] aligned_va, aligned_vb, aligned_vc; wire [255:0] aligned_wr;
    generate if (MEMORY_ALIGNMENT == 3) begin : g_memory_alignment
        reg [95:0] vm_pipe[0:2]; reg [255:0] wr_pipe;
        always @(posedge clk) begin
            vm_pipe[0] <= {va_q,vb_q,vc_q}; vm_pipe[1] <= vm_pipe[0]; vm_pipe[2] <= vm_pipe[1];
            wr_pipe <= wrom_q;
        end
`ifdef OT_S8_CROM_ALIGN_MUTANT
        assign {aligned_va,aligned_vb,aligned_vc} = vm_pipe[1];
`else
        assign {aligned_va,aligned_vb,aligned_vc} = vm_pipe[2];
`endif
        assign aligned_wr = wr_pipe;
    end else begin : g_memory_unmodified
        assign {aligned_va,aligned_vb,aligned_vc,aligned_wr} = {va_q,vb_q,vc_q,wrom_q};
    end endgenerate
`ifndef SYNTHESIS
    initial if (MEMORY_ALIGNMENT != 0 && MEMORY_ALIGNMENT != 3) $fatal(1,"S8 memory alignment must be0 or3");
`endif
    wire i_va_re, i_vb_re, i_vc_re, i_crom_re, i_wrom_re; wire [23:0] i_va_addr, i_vb_addr, i_vc_addr, i_crom_addr, i_wrom_addr;
    wire [5:0] pad_req, pad_wrom;
    ot_qc_su_waitp_qfd_dv_safe1_head #(.LANE_ID(LANE_ID), .FLOP(1), .SEGMENTED_MEMORY_DELAY(SEGMENTED_MEMORY_DELAY), .ML(5+MEMORY_ALIGNMENT+MEMORY_READ_EXTRA), .KV_WR_PIPE(KV_WR_PIPE)) u_h (
        .clk(clk), .rst_n(rst_n), .emit0(emit0), .live(live), .i(i), .fin_th(fin_th), .i_last_r(i_last_r),
        .cura0(cura0), .curb0(curb0), .curc0(curc0), .curd0(curd0), .rrow(rrow), .asi(asi), .bsi(bsi), .csi(csi),
        .dsi(dsi), .asrc(asrc), .bsrc(bsrc), .csrc(csrc), .mc(mc), .md(md), .redsq(redsq), .ma(ma), .mb(mb),
        .dst(dst), .red(red), .ad(ad), .imm1(imm1), .imm2(imm2), .cls(cls), .accept(accept), .i_sfu(i_sfu),
        .va_re(i_va_re), .va_addr(i_va_addr), .va_q(aligned_va), .vb_re(i_vb_re), .vb_addr(i_vb_addr), .vb_q(aligned_vb), .vc_re(i_vc_re),
        .vc_addr(i_vc_addr), .vc_q(aligned_vc), .wrom_re(i_wrom_re), .wrom_addr(i_wrom_addr), .wrom_q(aligned_wr), .crom_re(i_crom_re),
        .crom_addr(i_crom_addr), .crom_q(crom_q), .vm_we(vm_we), .vm_waddr(vm_waddr), .vm_wdata(vm_wdata),
        .kv_we(kv_we), .kv_waddr(kv_waddr), .kv_wdata(kv_wdata), .l_ov(l_ov), .l_out(l_out), .l_red(l_red),
        .l_redsq(l_redsq), .l_raddr(l_raddr), .l_last(l_last), .retire(retire), .l_fault(l_fault), .pad_req(pad_req), .pad_wrom(pad_wrom),
        .sx_exp_v(sx_exp_v), .sx_exp_x(sx_exp_x), .sy_exp_y(sy_exp_y), .sy_exp_vo(sy_exp_vo), .sy_exp_f(sy_exp_f),
        .sx_rcp_v(sx_rcp_v), .sx_rcp_x(sx_rcp_x), .sy_rcp_y(sy_rcp_y), .sy_rcp_f(sy_rcp_f),
        .sx_rsq_v(sx_rsq_v), .sx_rsq_x(sx_rsq_x), .sy_rsq_y(sy_rsq_y), .sy_rsq_f(sy_rsq_f));
    // read requests leave 5 clocks later plus the loaded pad, so that all eight lanes reach the memory in one clock; the wrom
    // request (lane 0 only is used) has its own number
    wire arst_land;
    ot_qc_su_waitp_qfd_dv_s1_rst_land u_rrst (.clk(clk), .arst_n(rst_n), .q(arst_land));
    ot_qc_su_waitp_req #(.W(96)) u_req (.clk(clk), .rst_n(arst_land), .pad(pad_req), .v({i_va_re, i_vb_re, i_vc_re, i_crom_re}),
        .d({i_va_addr, i_vb_addr, i_vc_addr, i_crom_addr}), .vq({va_re, vb_re, vc_re, crom_re}), .q({va_addr, vb_addr, vc_addr, crom_addr}));
    generate if (LANE_ID == 0) begin : g_wrom
        ot_qc_su_waitp_req #(.W(24), .NV(1)) u_wreq (.clk(clk), .rst_n(arst_land), .pad(pad_wrom), .v(i_wrom_re), .d(i_wrom_addr), .vq(wrom_re), .q(wrom_addr));
    end else begin : g_nowrom
        reg re_q; reg [23:0] ad_q; always @(posedge clk) begin re_q <= i_wrom_re; ad_q <= i_wrom_addr; end
        assign wrom_re = re_q; assign wrom_addr = ad_q;
    end endgenerate
endmodule

// ---- reset: face landing (two registered stages) + balanced relay tree, kept hierarchy ----------------------
(* keep_hierarchy *)
module ot_qc_su_waitp_qfd_dv_s1_rst_land (input wire clk, input wire arst_n, output wire q);
    reg [1:0] s; // OWNER DECISION13: timed synchronous core reset, same two-edge release.
    always @(posedge clk) if (!arst_n) s <= 2'b00; else s <= {s[0], 1'b1};
    assign q = s[1];
endmodule
(* keep_hierarchy *)
module ot_qc_su_waitp_qfd_dv_s1_rst_relay (input wire clk, input wire arst_n, output reg q);
    always @(posedge clk or negedge arst_n) if (!arst_n) q <= 1'b0; else q <= 1'b1;
endmodule
// ---- kept same-edge copies (unparameterised: keep_hierarchy survives synthesis, opt_merge cannot fold them) ----
(* keep_hierarchy *)
module ot_qc_su_waitp_qfd_dv_s1_cp1 (input wire clk, input wire d, output reg q);
    always @(posedge clk) q <= d;
endmodule
(* keep_hierarchy *)
module ot_qc_su_waitp_qfd_dv_s1_cp4 (input wire clk, input wire [3:0] d, output reg [3:0] q);
    always @(posedge clk) q <= d;
endmodule
(* keep_hierarchy *)
module ot_qc_su_waitp_qfd_dv_s1_cp5 (input wire clk, input wire [4:0] d, output reg [4:0] q);
    always @(posedge clk) q <= d;
endmodule

module ot_qc_su_waitp_qfd_dv_safe1_head #(
    parameter integer LANE_ID = 0,
    parameter integer WR = 16, AW = 24, NW = 18, KV_FP8 = 1, ML = 5, RD = 2, QLA = 4, QLM = 5, FLOP = 0,
    // KV_WR_PIPE 1 (DIE-QC-58 10-31): the lane's kv_wdata flop carries the fp8r pre-word (fp8r_pre) and this head's
    // existing kv_wdata out flop finishes it (fp8r_fin): the same function, the same cycle, no added register.
    parameter integer SEGMENTED_MEMORY_DELAY = 0,
    parameter integer KV_WR_PIPE = 0
) (
    input  wire              clk,
    input  wire              rst_n,
    input  wire              emit0,
    input  wire              live,
    input  wire [NW-1:0]     i,
    input  wire [NW:0]       fin_th,
    input  wire              i_last_r,
    input  wire [AW-1:0]     cura0, curb0, curc0, curd0, rrow,
    input  wire [AW-1:0]     asi, bsi, csi, dsi,
    input  wire              asrc, bsrc, csrc, mc, md, redsq,
    input  wire [1:0]        ma, mb, dst, red,
    input  wire [2:0]        ad,
    input  wire [31:0]       imm1, imm2,
    input  wire [2:0]        cls,
    input  wire              accept,
    input  wire [2:0]        i_sfu,
    output reg               va_re,
    output reg  [AW-1:0]     va_addr,
    input  wire [31:0]       va_q,
    output reg               vb_re,
    output reg  [AW-1:0]     vb_addr,
    input  wire [31:0]       vb_q,
    output reg               vc_re,
    output reg  [AW-1:0]     vc_addr,
    input  wire [31:0]       vc_q,
    output reg               wrom_re,
    output reg  [AW-1:0]     wrom_addr,
    input  wire [WR*16-1:0]  wrom_q,
    output reg               crom_re,
    output reg  [AW-1:0]     crom_addr,
    input  wire [63:0]       crom_q,
    output reg               vm_we,
    output reg  [AW-1:0]     vm_waddr,
    output reg  [31:0]       vm_wdata,
    output reg               kv_we,
    output reg  [AW-1:0]     kv_waddr,
    output reg  [31:0]       kv_wdata,
    output reg               l_ov,
    output reg  [31:0]       l_out,
    output reg  [1:0]        l_red,
    output reg               l_redsq,
    output reg  [AW-1:0]     l_raddr,
    output reg               l_last,
    output reg               retire,
    output reg               l_fault,
    output wire [5:0]        pad_req, pad_wrom,
    output wire              sx_exp_v,
    output wire [31:0]       sx_exp_x,
    input  wire [31:0]       sy_exp_y,
    input  wire              sy_exp_vo,
    input  wire              sy_exp_f,
    output wire              sx_rcp_v,
    output wire [31:0]       sx_rcp_x,
    input  wire [31:0]       sy_rcp_y,
    input  wire              sy_rcp_f,
    output wire              sx_rsq_v,
    output wire [31:0]       sx_rsq_x,
    input  wire [31:0]       sy_rsq_y,
    input  wire              sy_rsq_f
);
    // ---- reset: face landing (2 stages) -> 3 branch relays -> 11 leaf relays (all leaves at depth 4) ----
    localparam integer NL = 11;
    wire r_land;
    wire [3:0] r_br;      // r_br[3]: the flop rings' own leaf relays (FLOP 1)
    wire [NL-1:0] rl;
    ot_qc_su_waitp_qfd_dv_s1_rst_land u_rland (.clk(clk), .arst_n(rst_n), .q(r_land));
    genvar gb;
    for (gb = 0; gb < 4; gb = gb + 1) begin : g_rbr
        ot_qc_su_waitp_qfd_dv_s1_rst_relay u_r (.clk(clk), .arst_n(r_land), .q(r_br[gb]));
    end
    for (gb = 0; gb < NL; gb = gb + 1) begin : g_rlf
        ot_qc_su_waitp_qfd_dv_s1_rst_relay u_r (.clk(clk), .arst_n(r_br[gb / 4]), .q(rl[gb]));
    end
    wire rt = rl[0];      // leaf 0: the face valid pin / out flops (15 sinks)

    // ---- pin flops: valid bits (reset) ----
    reg q_emit0, q_live, q_ilast, q_accept;
    always @(posedge clk or negedge rt)
        if (!rt) begin q_emit0 <= 1'b0; q_live <= 1'b0; q_ilast <= 1'b0; q_accept <= 1'b0; end
        else begin q_emit0 <= emit0; q_live <= live; q_ilast <= i_last_r; q_accept <= accept; end
    // ---- pin flops: data (no reset) ----
    reg [NW-1:0] q_i; reg [NW:0] q_fin_th;
    reg [AW-1:0] q_cura, q_curb, q_curc, q_curd, q_rrow, q_asi, q_bsi, q_csi, q_dsi;
    reg q_asrc, q_bsrc, q_csrc, q_mc, q_md, q_redsq;
    reg [1:0] q_ma, q_mb, q_dst, q_red; reg [2:0] q_ad, q_cls, q_isfu; reg [31:0] q_imm1, q_imm2;
    reg [31:0] q_va, q_vb, q_vc; reg [WR*16-1:0] q_wrom; reg [63:0] q_crom;
    always @(posedge clk) begin
        q_i <= i; q_fin_th <= fin_th;
        q_cura <= cura0; q_curb <= curb0; q_curc <= curc0; q_curd <= curd0; q_rrow <= rrow;
        q_asi <= asi; q_bsi <= bsi; q_csi <= csi; q_dsi <= dsi;
        q_asrc <= asrc; q_bsrc <= bsrc; q_csrc <= csrc; q_mc <= mc; q_md <= md; q_redsq <= redsq;
        q_ma <= ma; q_mb <= mb; q_dst <= dst; q_red <= red; q_ad <= ad; q_cls <= cls; q_isfu <= i_sfu;
        q_imm1 <= imm1; q_imm2 <= imm2;
        q_va <= va_q; q_vb <= vb_q; q_vc <= vc_q; q_wrom <= wrom_q; q_crom <= crom_q;
    end
    // ---- class decode registered at the face, same edge as q_cls (kept copies) ----
    wire ron_d = (cls == 3'd1) || (cls == 3'd2) || (cls == 3'd3) || (cls == 3'd4);
    wire [4:0] q_ron;
    for (gb = 0; gb < 5; gb = gb + 1) begin : g_ron
`ifdef OT_HS1_RON_MUT
        ot_qc_su_waitp_qfd_dv_s1_cp1 u_c (.clk(clk), .d((gb == 1) ? 1'b0 : ron_d), .q(q_ron[gb]));
`else
        ot_qc_su_waitp_qfd_dv_s1_cp1 u_c (.clk(clk), .d(ron_d), .q(q_ron[gb]));
`endif
    end
    wire [4:0] q_coh;     // one-hot {SIGM, RSQRT, RECIP, EXP, other}
    ot_qc_su_waitp_qfd_dv_s1_cp5 u_coh (.clk(clk), .d({cls == 3'd4, cls == 3'd3, cls == 3'd2, cls == 3'd1,
                                         !((cls == 3'd1) || (cls == 3'd2) || (cls == 3'd3) || (cls == 3'd4))}), .q(q_coh));

    wire          n_va_re, n_vb_re, n_vc_re, n_wrom_re, n_crom_re, n_vm_we, n_kv_we;
    wire [AW-1:0] n_va_addr, n_vb_addr, n_vc_addr, n_wrom_addr, n_crom_addr, n_vm_waddr, n_kv_waddr;
    wire [31:0]   n_vm_wdata, n_kv_wdata;
    wire          n_ov, n_redsq, n_last, n_retire, n_fault;
    wire [31:0]   n_out;
    wire [1:0]    n_red;
    wire [AW-1:0] n_raddr;
    ot_qc_su_waitp_qfd_dv_safe1_lane #(.LANE_ID(LANE_ID), .WR(WR), .AW(AW), .NW(NW), .LANE(0), .KV_FP8(KV_FP8), .KV_WR_PIPE(KV_WR_PIPE), .ML(ML + 2 + 2 * RD), .QLA(QLA), .QLM(QLM),
                        .NL(NL), .FLOP(FLOP), .SEGMENTED_MEMORY_DELAY(SEGMENTED_MEMORY_DELAY)) u_lane (
        .clk(clk), .rl(rl), .rbr(r_br[3]), .ron(q_ron), .coh(q_coh),
        .emit0(q_emit0), .live(q_live), .i(q_i), .fin_th(q_fin_th), .i_last_r(q_ilast),
        .cura0(q_cura), .curb0(q_curb), .curc0(q_curc), .curd0(q_curd), .rrow(q_rrow),
        .asi(q_asi), .bsi(q_bsi), .csi(q_csi), .dsi(q_dsi),
        .asrc(q_asrc), .bsrc(q_bsrc), .csrc(q_csrc), .mc(q_mc), .md(q_md), .redsq(q_redsq),
        .ma(q_ma), .mb(q_mb), .dst(q_dst), .red(q_red), .ad(q_ad), .imm1(q_imm1), .imm2(q_imm2),
        .cls(q_cls), .accept(q_accept), .i_sfu(q_isfu),
        .va_re(n_va_re), .va_addr(n_va_addr), .va_q(q_va),
        .vb_re(n_vb_re), .vb_addr(n_vb_addr), .vb_q(q_vb),
        .vc_re(n_vc_re), .vc_addr(n_vc_addr), .vc_q(q_vc),
        .wrom_re(n_wrom_re), .wrom_addr(n_wrom_addr), .wrom_q(q_wrom),
        .crom_re(n_crom_re), .crom_addr(n_crom_addr), .crom_q(q_crom),
        .vm_we(n_vm_we), .vm_waddr(n_vm_waddr), .vm_wdata(n_vm_wdata),
        .kv_we(n_kv_we), .kv_waddr(n_kv_waddr), .kv_wdata(n_kv_wdata),
        .l_ov(n_ov), .l_out(n_out), .l_red(n_red), .l_redsq(n_redsq),
        .l_raddr(n_raddr), .l_last(n_last), .retire(n_retire), .l_fault(n_fault), .pad_req(pad_req), .pad_wrom(pad_wrom),
        .sx_exp_v(sx_exp_v), .sx_exp_x(sx_exp_x), .sy_exp_y(sy_exp_y), .sy_exp_vo(sy_exp_vo), .sy_exp_f(sy_exp_f),
        .sx_rcp_v(sx_rcp_v), .sx_rcp_x(sx_rcp_x), .sy_rcp_y(sy_rcp_y), .sy_rcp_f(sy_rcp_f),
        .sx_rsq_v(sx_rsq_v), .sx_rsq_x(sx_rsq_x), .sy_rsq_y(sy_rsq_y), .sy_rsq_f(sy_rsq_f));

    // fp8r second half (KV_WR_PIPE): finish the pre-word of ot_qc_su_waitp_qfd_dv_safe1_lane.fp8r_pre.  Pre-word:
    // [31] sign, [30:29] class (0 zero, 1 normal, 2 subnormal); normal [7:0] ex, [10:8] v[22:20], [11] up;
    // subnormal [2:0] n0 (pre-round), [3] round-up.  fp8r_fin(fp8r_pre(v)) == fp8r(v) for every v (yosys SAT proof).
    function automatic [31:0] fp8r_fin(input [31:0] p);
        reg [3:0] m4; reg [8:0] e9; reg [3:0] n; reg [31:0] y;
        begin
            y = 32'd0;
            if (p[30:29] == 2'd1) begin
                m4 = {1'b1, p[10:8]} + {3'd0, p[11]};
                e9 = {1'b0, p[7:0]};
                if (m4 == 4'd0) begin e9 = e9 + 9'd1; m4 = 4'd8; end
                if (e9 > 9'd135 || (e9 == 9'd135 && m4 > 4'd14)) y = {p[31], 8'd135, 3'b110, 20'd0};
                else y = {p[31], e9[7:0], m4[2:0], 20'd0};
            end else if (p[30:29] == 2'd2) begin
                n = {1'b0, p[2:0]} + {3'd0, p[3]};
                if (n == 4'd0) y = 32'd0;
                else if (n[3]) y = {p[31], 8'd121, 23'd0};
                else if (n[2]) y = {p[31], 8'd120, n[1:0], 21'd0};
                else if (n[1]) y = {p[31], 8'd119, n[0], 22'd0};
                else y = {p[31], 8'd118, 23'd0};
            end
            fp8r_fin = y;
        end
    endfunction

    // ---- out flops ----
    always @(posedge clk or negedge rt)
        if (!rt) begin
            va_re <= 1'b0; vb_re <= 1'b0; vc_re <= 1'b0; wrom_re <= 1'b0; crom_re <= 1'b0; vm_we <= 1'b0; kv_we <= 1'b0;
            l_ov <= 1'b0; l_last <= 1'b0; retire <= 1'b0; l_fault <= 1'b0;
        end else begin
            va_re <= n_va_re; vb_re <= n_vb_re; vc_re <= n_vc_re; wrom_re <= n_wrom_re; crom_re <= n_crom_re;
            vm_we <= n_vm_we; kv_we <= n_kv_we; l_ov <= n_ov; l_last <= n_last; retire <= n_retire; l_fault <= n_fault;
        end
    always @(posedge clk) begin
        va_addr <= n_va_addr; vb_addr <= n_vb_addr; vc_addr <= n_vc_addr; wrom_addr <= n_wrom_addr;
        crom_addr <= n_crom_addr; vm_waddr <= n_vm_waddr; vm_wdata <= n_vm_wdata; kv_waddr <= n_kv_waddr;
        kv_wdata <= (KV_WR_PIPE != 0 && KV_FP8 != 0) ? fp8r_fin(n_kv_wdata) : n_kv_wdata; l_out <= n_out; l_red <= n_red; l_redsq <= n_redsq; l_raddr <= n_raddr;
    end
endmodule

// FPU wrappers: the same units as ot_hdc_qmul / ot_hdc_qadd at L > 3 (bit for bit), payload reset off (DRST 0).
module ot_qc_su_waitp_qfd_dv_s1_qmul #(parameter integer L = 5) (
    input wire clk, rst_n, v, input wire [31:0] a, b, output wire [31:0] y, output wire fault);
    wire [1:0] err; wire vo;
    ot_hdc_fp32_mul_lat #(.LAT(L), .DRST(0)) u (.clk(clk), .rst_n(rst_n), .valid_in(v), .a(a), .b(b), .y(y), .err(err),
                                              .valid_out(vo));
    assign fault = vo && (err != 2'd0);
endmodule
module ot_qc_su_waitp_qfd_dv_s1_qadd #(parameter integer L = 4) (
    input wire clk, rst_n, v, input wire [31:0] a, b, output wire [31:0] y, output wire fault);
    wire [1:0] err; wire vo;
    ot_hdc_fp32_add_lat #(.LAT(L), .DRST(0)) u (.clk(clk), .rst_n(rst_n), .valid_in(v), .a(a), .b(b), .y(y), .err(err),
                                              .valid_out(vo));
    assign fault = vo && (err != 2'd0);
endmodule

module ot_qc_su_waitp_qfd_dv_safe1_lane #(
    parameter integer LANE_ID = 0,
    parameter integer WR = 16, AW = 24, NW = 18, LANE = 0, KV_FP8 = 1, ML = 11, QLA = 4, QLM = 5, NL = 11, FLOP = 0,
    parameter integer SEGMENTED_MEMORY_DELAY = 0,
    parameter integer KV_WR_PIPE = 0   // 1: kv_wdata carries fp8r_pre(out); the head's out flop applies fp8r_fin
) (
    input  wire              clk,
    input  wire [NL-1:0]     rl,          // reset leaves (each <= 32 sinks)
    input  wire              rbr,         // reset branch for the flop rings' own leaves (FLOP 1)
    input  wire [4:0]        ron,         // ring_on, registered at the face (kept copies)
    input  wire [4:0]        coh,         // class one-hot, registered at the face
    input  wire              emit0,
    input  wire              live,
    input  wire [NW-1:0]     i,
    input  wire [NW:0]       fin_th,
    input  wire              i_last_r,
    input  wire [AW-1:0]     cura0, curb0, curc0, curd0, rrow,
    input  wire [AW-1:0]     asi, bsi, csi, dsi,
    input  wire              asrc, bsrc, csrc, mc, md, redsq,
    input  wire [1:0]        ma, mb, dst, red,
    input  wire [2:0]        ad,
    input  wire [31:0]       imm1, imm2,
    input  wire [2:0]        cls,
    input  wire              accept,
    input  wire [2:0]        i_sfu,
    output reg               va_re,
    output reg  [AW-1:0]     va_addr,
    input  wire [31:0]       va_q,
    output reg               vb_re,
    output reg  [AW-1:0]     vb_addr,
    input  wire [31:0]       vb_q,
    output reg               vc_re,
    output reg  [AW-1:0]     vc_addr,
    input  wire [31:0]       vc_q,
    output reg               wrom_re,
    output reg  [AW-1:0]     wrom_addr,
    input  wire [WR*16-1:0]  wrom_q,
    output reg               crom_re,
    output reg  [AW-1:0]     crom_addr,
    input  wire [63:0]       crom_q,
    output reg               vm_we,
    output wire [AW-1:0]     vm_waddr,
    output reg  [31:0]       vm_wdata,
    output reg               kv_we,
    output wire [AW-1:0]     kv_waddr,
    output reg  [31:0]       kv_wdata,
    output wire              l_ov,
    output wire [31:0]       l_out,
    output wire [1:0]        l_red,
    output wire              l_redsq,
    output wire [AW-1:0]     l_raddr,
    output wire              l_last,
    output wire              retire,
    output wire              l_fault,
    output reg  [5:0]        pad_req, pad_wrom,
    output wire              sx_exp_v,
    output wire [31:0]       sx_exp_x,
    input  wire [31:0]       sy_exp_y,
    input  wire              sy_exp_vo,
    input  wire              sy_exp_f,
    output wire              sx_rcp_v,
    output wire [31:0]       sx_rcp_x,
    input  wire [31:0]       sy_rcp_y,
    input  wire              sy_rcp_f,
    output wire              sx_rsq_v,
    output wire [31:0]       sx_rsq_x,
    input  wire [31:0]       sy_rsq_y,
    input  wire              sy_rsq_f
);
    // reset leaves (rl[0] is the head face leaf)
    wire r_ctl = rl[1], r_grd = rl[2], r_ml = rl[3], r_d38 = rl[4], r_tls = rl[5], r_dmx = rl[6],
         r_fab = rl[7], r_fcd = rl[8], r_fad = rl[9], r_sfx = rl[10];

    wire emit = emit0 && live;
    wire emit_rd = emit && !(cls == 3'd7 && (mc || md));           // load ops do not touch the memories
    wire [AW-1:0] cura = cura0 + LANE * asi;
    wire [AW-1:0] curb = curb0 + LANE * bsi;
    wire [AW-1:0] curc = curc0 + LANE * csi;
    wire [AW-1:0] curd = curd0 + LANE * dsi;
    localparam integer LW = $clog2(WR);
    localparam [1:0] MA_BYP = 0, MA_AB = 1, MA_AA = 2, MA_AIMM = 3;
    localparam [1:0] MB_OFF = 0, MB_POS = 1, MB_NEG = 2;
    localparam [2:0] AD_BYP = 0, AD_Q = 1, AD_C = 2, AD_NEGB = 3, AD_IMM = 4;
    localparam [2:0] SFU_NONE = 0, SFU_EXP = 1, SFU_RECIP = 2, SFU_RSQRT = 3, SFU_SIGM = 4;
    localparam integer LA = QLA, LM = QLM;
    localparam integer SFX = 4;
    localparam integer D_EXP = 7 * LM + 8 * LA + 4 + SFX, D_RECIP = 1 + 3 * (2 * LM + LA) + SFX,
                       D_RSQRT = 1 + 3 * (3 * LM + LA) + SFX;
    localparam integer D_SIGM = D_EXP + LA + D_RECIP;
    localparam integer TAP0 = LM + 1 + LA;
    localparam integer TAPMAX = TAP0 + D_SIGM;

    function automatic [31:0] fp8r(input [31:0] v);
        reg [7:0] ex; reg [22:0] mt; reg [24:0] sig; reg [4:0] sh; reg [24:0] n, rem, half;
        reg [3:0] m4; reg up; integer e; reg [31:0] y;
        begin
            ex = v[30:23]; mt = v[22:0]; e = ex - 127;
            if (ex == 0) y = 32'd0;
            else if (e >= -6) begin
                up = v[19] && ((|v[18:0]) || v[20]);
                m4 = {1'b1, v[22:20]} + up;
                if (m4 == 0) begin e = e + 1; m4 = 4'd8; end
                if (e > 8 || (e == 8 && m4 > 4'd14)) y = {v[31], 8'd135, 3'b110, 20'd0};
                else y = {v[31], e[7:0] + 8'd127, m4[2:0], 20'd0};
            end else begin
                sig = {2'b01, mt};
                if (14 - e >= 26) y = 32'd0;
                else begin
                    sh = 14 - e;
                    n = sig >> sh; rem = sig & ((25'd1 << sh) - 1); half = 25'd1 << (sh - 1);
                    if (rem > half || (rem == half && n[0])) n = n + 1;
                    if (n == 0) y = 32'd0;
                    else if (n[3]) y = {v[31], 8'd121, 23'd0};
                    else if (n[2]) y = {v[31], 8'd120, n[1:0], 21'd0};
                    else if (n[1]) y = {v[31], 8'd119, n[0], 22'd0};
                    else y = {v[31], 8'd118, 23'd0};
                end
            end
            fp8r = y;
        end
    endfunction

    // fp8r first half (KV_WR_PIPE, see ot_qc_su_waitp_qfd_dv_safe1_head.fp8r_fin): classify, pre-round mantissa, round decision.
    // Subnormal range: ex 116..120 (sh = 141 - ex = 25..21); ex <= 115 rounds to zero exactly as fp8r.
    function automatic [31:0] fp8r_pre(input [31:0] v);
        reg [7:0] ex; reg [22:0] mt; reg [2:0] n0; reg r; reg [31:0] p;
        begin
            ex = v[30:23]; mt = v[22:0]; p = 32'd0; p[31] = v[31];
            if (ex == 8'd0) p[30:29] = 2'd0;
            else if (ex >= 8'd121) begin
                p[30:29] = 2'd1; p[7:0] = ex; p[10:8] = v[22:20];
                p[11] = v[19] && ((|v[18:0]) || v[20]);
            end else if (ex >= 8'd116) begin
                p[30:29] = 2'd2;
                case (ex)
                    8'd120: begin n0 = {1'b1, mt[22:21]}; r = mt[20] && ((|mt[19:0]) || mt[21]); end   // sh 21
                    8'd119: begin n0 = {2'b01, mt[22]};   r = mt[21] && ((|mt[20:0]) || mt[22]); end   // sh 22
                    8'd118: begin n0 = 3'd1;              r = mt[22] && ((|mt[21:0]) || 1'b1); end     // sh 23
                    8'd117: begin n0 = 3'd0;              r = (|mt); end                                // sh 24
                    default: begin n0 = 3'd0;             r = 1'b0; end                                 // sh 25
                endcase
                p[2:0] = n0; p[3] = r;
            end
            fp8r_pre = p;
        end
    endfunction

    localparam integer BOOTW = $clog2(TAPMAX + 2);
    wire [BOOTW-1:0] valid_boot_age, valid_class_age;
    wire valid_class_clear = accept && i_sfu != cls;
    ot_qc_su_waitp_qfd_dv_s1_valid_guards #(.LIMIT(TAPMAX)) u_valid_guards (
        .clk(clk), .rst_n(r_grd), .clear(valid_class_clear), .boot(valid_boot_age), .epoch(valid_class_age));

    // -- address cycle (c') --------------------------------------------------------
    reg          e_v;
    reg          e_asrc, e_bsrc, e_csrc, e_mc, e_md, e_redsq;
    reg [1:0]    e_ma, e_mb, e_dst, e_red;
    reg [2:0]    e_ad;
    reg [31:0]   e_imm1, e_imm2;
    reg [LW-1:0] e_lane;
    reg          e_ifirst, e_first8, e_final, e_last;
    reg [2:0]    e_p;
    reg [AW-1:0] e_daddr, e_raddr;
    always @(posedge clk or negedge r_ctl) begin
        if (!r_ctl) begin
            e_v <= 1'b0; va_re <= 1'b0; vb_re <= 1'b0; vc_re <= 1'b0; wrom_re <= 1'b0; crom_re <= 1'b0;
        end else begin
            e_v <= emit;
            va_re <= emit_rd && !asrc; wrom_re <= emit_rd && asrc;
            vb_re <= emit_rd && !bsrc; vc_re <= emit_rd && !csrc;
            crom_re <= emit_rd && (bsrc || csrc);
        end
    end
    always @(posedge clk) begin
        va_addr <= cura; wrom_addr <= cura >> LW; e_lane <= cura[LW-1:0];
        vb_addr <= curb; vc_addr <= curc; crom_addr <= bsrc ? curb : curc;
        e_asrc <= asrc; e_bsrc <= bsrc; e_csrc <= csrc; e_mc <= mc; e_md <= md; e_redsq <= redsq;
        e_ma <= ma; e_mb <= mb; e_ad <= ad; e_dst <= dst; e_red <= red;
        e_imm1 <= imm1; e_imm2 <= imm2;
        e_ifirst <= (i == 0); e_first8 <= (i < 8);
        e_final <= ($signed({1'b0, i}) >= $signed(fin_th)); e_last <= i_last_r;
        e_p <= i[2:0]; e_daddr <= curd; e_raddr <= rrow;
    end

    // -- S1 (memories answer) -> S2 (capture) -> S3 (operand select) ------------------
    // S1 fields (age ML): valid + the operand-source selects; the S2/S3 fields ride their own ring (age ML+2).
    localparam integer TT = 1 + 1 + 2 + AW + 2 + 1 + AW + 1+1+1+1 + 3;
    localparam integer HW = 1 + 3 + LW;                         // v, asrc, bsrc, csrc, lane
    localparam integer SW = 32 + 2 + 2 + 3 + 32 + TT;           // imm1, ma, mb, ad, imm2, tail
    // a boot op carries its opcode in mc / md: it must not start the output multipliers, whose invalid-number fault would latch on
    // the random vector memory contents at power-on
    reg  e_cal_q;
    wire [TT-1:0] e_tail = {e_mc && !e_cal_q, e_md && !e_cal_q, e_dst, e_daddr, e_red, e_redsq, e_raddr, e_ifirst, e_first8, e_final, e_last, e_p};
    wire packed_ml_v, m_asrc, m_bsrc, m_csrc;
    wire [LW-1:0] m_lane;
    // Programmable memory wait: the round trip (added request + answer stages) comes from the boot op, class 7, one byte
    // per lane in {imm2,imm1}.  Its two beats read the marker pair WM0, WM1 back to back, so a wait that is one clock off
    // in either direction samples a wrong word and raises a lasting fault.  Work before a passed boot op is a fault too.
    localparam [31:0] WM0 = 32'h3FA50000, WM1 = 32'hC05A0000;
    localparam integer RTMAX = 100, PADMAX = 60, BASE = ML - 1;              // ML here is the wait at MEMORY_READ_EXTRA as if round trip = EXTRA-1
    wire e_cal = (cls == 3'd7);                                   // class 7 = boot op; {mc,md}: 0 check, 1 load wait, 2 load request pad, 3 load wrom pad
    reg [1:0] e_op; always @(posedge clk) e_op <= {mc, md};
    wire e_load = e_v && e_cal_q && e_op != 2'd0, e_chk = e_v && e_cal_q && e_op == 2'd0;
    always @(posedge clk) e_cal_q <= e_cal;
    wire [7:0] rt_new = {e_imm2, e_imm1} >> (8 * LANE_ID);
    reg  [6:0] wait_rt; reg [2:0] loaded; reg cal_ok, wfault;
    wire e_wait_bad = (e_load && e_op == 2'd1 && (rt_new == 8'd0 || rt_new > RTMAX)) || (e_load && e_op != 2'd1 && rt_new > PADMAX) ||
                      (e_chk && loaded != 3'b111) || (e_v && !e_cal_q && !cal_ok);
    always @(posedge clk or negedge r_ctl)
        if (!r_ctl) begin wait_rt <= 7'd0; pad_req <= 6'd0; pad_wrom <= 6'd0; loaded <= 3'd0; end
        else if (e_load) begin
            if (e_op == 2'd1) begin wait_rt <= rt_new[6:0]; loaded[0] <= 1'b1; end
            if (e_op == 2'd2) begin pad_req <= rt_new[5:0]; loaded[1] <= 1'b1; end
            if (e_op == 2'd3) begin pad_wrom <= rt_new[5:0]; loaded[2] <= 1'b1; end
        end
    wire [31:0] r2_imm1, r2_imm2;
    wire [1:0]  r2_ma, r2_mb;
    wire [2:0]  r2_ad;
    wire [TT-1:0] r2_tail;
    wire r2_cal;
    ot_qc_su_waitp_mem #(.BASE(BASE), .HW(HW), .SW(SW + 1)) u_wait (.clk(clk), .rst_n(r_ml), .rt(wait_rt),
        .dh({e_v, e_asrc, e_bsrc, e_csrc, e_lane}), .qh({packed_ml_v, m_asrc, m_bsrc, m_csrc, m_lane}),
        .ds({e_chk, e_imm1, e_ma, e_mb, e_ad, e_imm2, e_tail}), .qs({r2_cal, r2_imm1, r2_ma, r2_mb, r2_ad, r2_imm2, r2_tail}));
    reg [7:0] wait_age;                                         // every slot of the 128-deep ring is written once before use
    always @(posedge clk or negedge r_ctl) if (!r_ctl) wait_age <= 8'd0; else if (!wait_age[7]) wait_age <= wait_age + 8'd1;
    wire e_v_m = packed_ml_v && wait_age[7];
    reg s1_v, s2_v, s3_v;
    always @(posedge clk or negedge r_ctl) begin
        if (!r_ctl) begin s1_v <= 0; s2_v <= 0; s3_v <= 0; end
        else begin s1_v <= e_v_m; s2_v <= s1_v; s3_v <= s2_v; end
    end
    // S1 select captures: kept copies (lane x4: one per 4-bit group of the 16-bit weight lane; bsrc x3)
    wire [4*LW-1:0] t_lane_c;
    wire t_asrc, t_csrc;
    wire [2:0] t_bsrc_c;
    genvar gk, gl;
    for (gk = 0; gk < 4; gk = gk + 1) begin : g_lane_cp
        ot_qc_su_waitp_qfd_dv_s1_cp4 u_c (.clk(clk), .d(m_lane), .q(t_lane_c[LW*gk +: LW]));
    end
    for (gk = 0; gk < 3; gk = gk + 1) begin : g_bsrc_cp
        ot_qc_su_waitp_qfd_dv_s1_cp1 u_c (.clk(clk), .d(m_bsrc), .q(t_bsrc_c[gk]));
    end
    ot_qc_su_waitp_qfd_dv_s1_cp1 u_asrc_c (.clk(clk), .d(m_asrc), .q(t_asrc));
    ot_qc_su_waitp_qfd_dv_s1_cp1 u_csrc_c (.clk(clk), .d(m_csrc), .q(t_csrc));
    reg [31:0] s2_a, s2_blo, s2_bhi, s2_c;
    // weight-lane select as a one-hot AND-OR per 4-bit group g, each group decoded from its own lane copy
    wire [15:0] w_sel;
    for (gk = 0; gk < 4; gk = gk + 1) begin : g_wsel
        wire [4*WR-1:0] terms;
        for (gl = 0; gl < WR; gl = gl + 1) begin : g_t
            assign terms[4*gl +: 4] = {4{t_lane_c[LW*gk +: LW] == gl}} & wrom_q[16*gl + 4*gk +: 4];
        end
        wire [4*(WR+1)-1:0] acc;
        assign acc[3:0] = 4'd0;
        for (gl = 0; gl < WR; gl = gl + 1) begin : g_or
            assign acc[4*(gl+1) +: 4] = acc[4*gl +: 4] | terms[4*gl +: 4];
        end
        assign w_sel[4*gk +: 4] = acc[4*WR +: 4];
    end
    always @(posedge clk) begin
        s2_a <= t_asrc ? {w_sel, 16'h0000} : va_q;
        s2_blo <= t_bsrc_c[0] ? crom_q[31:0] : vb_q;
        s2_bhi <= t_bsrc_c[1] ? crom_q[63:32] : 32'd0;
        s2_c <= (t_csrc && !t_bsrc_c[2]) ? crom_q[31:0] : vc_q;
    end
    reg [31:0] ma_x, ma_y, mb_x, mb_y, s3_a, s3_blo, s3_c, s3_imm2;
    reg [1:0]  s3_ma, s3_mb;
    reg [2:0]  s3_ad;
    reg [TT-1:0] s3_tail;
    always @(posedge clk) begin
        ma_x <= s2_a;
        ma_y <= (r2_ma == MA_AB) ? s2_blo : (r2_ma == MA_AA) ? s2_a : r2_imm1;
        mb_x <= s2_c;
        mb_y <= (r2_mb == MB_NEG) ? {~s2_bhi[31], s2_bhi[30:0]} : s2_bhi;
        s3_a <= s2_a; s3_blo <= s2_blo; s3_c <= s2_c; s3_imm2 <= r2_imm2;
        s3_ma <= r2_ma; s3_mb <= r2_mb; s3_ad <= r2_ad; s3_tail <= r2_tail;
    end

    // boot op check on the selected operands (any memory the boot op names is covered)
    reg s3_cal, s4_cal, s4_first, s4_bad, s4_c, s4_a, bad1, ok_a, ok_c; reg [1:0] s2f, s3f;
    // s?f = {operand a comes from WROM, b and c both from CROM}.  In the second case the lane has no c word (c reads 0), so c is
    // not compared.  Work is allowed only after two passed checks: one with a from WROM and one with c compared.
    always @(posedge clk) begin
        s3_cal <= r2_cal;
        s2f <= {t_asrc, t_csrc && t_bsrc_c[2]}; s3f <= s2f;
        s4_first <= s3_tail[6]; s4_a <= s3f[1]; s4_c <= !s3f[0];
        s4_bad <= (s3_a != (s3_tail[6] ? WM0 : WM1)) || (s3_blo != (s3_tail[6] ? WM0 : WM1)) || (!s3f[0] && s3_c != (s3_tail[6] ? WM0 : WM1));
    end
    always @(posedge clk or negedge r_ctl)
        if (!r_ctl) begin s4_cal <= 1'b0; cal_ok <= 1'b0; wfault <= 1'b0; ok_a <= 1'b0; ok_c <= 1'b0; bad1 <= 1'b0; end
        else begin
            s4_cal <= s3_v && s3_cal;
            if (s4_cal && s4_first) bad1 <= s4_bad;
            if (e_load) begin ok_a <= 1'b0; ok_c <= 1'b0; end
            else if (s4_cal && !s4_first && !s4_bad && !bad1) begin if (s4_a) ok_a <= 1'b1; if (s4_c) ok_c <= 1'b1; end
            cal_ok <= ok_a && ok_c && !e_load;
            if (e_wait_bad || (s4_cal && s4_bad)) wfault <= 1'b1;
        end

    // -- S3 -> S3+LM: the two multipliers ------------------------------------------
    wire [31:0] p_mul, q_mul;
    wire fa, fb_;
    ot_qc_su_waitp_qfd_dv_s1_qmul #(.L(LM)) u_ma (clk, r_fab, s3_v && s3_ma != MA_BYP, ma_x, ma_y, p_mul, fa);
    ot_qc_su_waitp_qfd_dv_s1_qmul #(.L(LM)) u_mb (clk, r_fab, s3_v && s3_mb != MB_OFF, mb_x, mb_y, q_mul, fb_);
    wire [31:0] a8, blo8, c8, imm2_8;
    wire [1:0]  ma8;
    wire [2:0]  ad8;
    wire packed_v3;
    ot_qc_su_waitp_qfd_dv_s1_delay #(.W(32*4 + 2 + 3 + 1), .D(LM), .FLOP(FLOP)) u_d38 (.clk(clk), .rbr(rbr), .rst_n(r_d38),
        .d({s3_v, s3_a, s3_blo, s3_c, s3_imm2, s3_ma, s3_ad}), .q({packed_v3, a8, blo8, c8, imm2_8, ma8, ad8}));
    reg final_v;
    always @(posedge clk or negedge r_ctl) if (!r_ctl) final_v <= 0; else final_v <= packed_v3 && valid_boot_age >= LM;
    wire [LM+1:0] v3 = {final_v, {LM{1'b0}}, s3_v};

    // -- S3+LM -> operand select -> adder (LA) -> R ----------------------------------
    reg [31:0] ad_x, ad_y;
    reg [2:0]  ad9;
    always @(posedge clk) begin
        ad_x <= (ma8 == MA_BYP) ? a8 : p_mul;
        case (ad8)
            AD_Q:    ad_y <= q_mul;
            AD_C:    ad_y <= c8;
            AD_NEGB: ad_y <= {~blo8[31], blo8[30:0]};
            default: ad_y <= imm2_8;
        endcase
        ad9 <= ad8;
    end
    wire [31:0] r_add, px14;
    wire fad;
    ot_qc_su_waitp_qfd_dv_s1_qadd #(.L(LA)) u_ad (clk, r_fad, v3[LM+1] && ad9 != AD_BYP, ad_x, ad_y, r_add, fad);
    wire packed_v9;
    wire [2:0] ad14;
    ot_qc_su_waitp_qfd_dv_s1_delay #(.W(36), .D(LA), .FLOP(FLOP)) u_d914 (.clk(clk), .rbr(rbr), .rst_n(r_d38), .d({v3[LM+1], ad_x, ad9}),
        .q({packed_v9, px14, ad14}));
    wire [LA:0] v9 = {(packed_v9 && valid_boot_age >= LA), {LA{1'b0}}};
    wire [31:0] r14 = (ad14 == AD_BYP) ? px14 : r_add;
    wire        v14 = v9[LA];

    // -- R: special functions (SFH = 1: hardened tiles over the sx_* / sy_* ports) ------
    wire [31:0] y_exp, y_rcp, y_rsq;
    wire vo_exp, f_exp, f_rcp, f_rsq;
    wire        exp_v = v14 && (cls == SFU_EXP || cls == SFU_SIGM);
    wire        rsq_v = v14 && cls == SFU_RSQRT;
    wire [31:0] e1;
    wire f_e1;
    ot_qc_su_waitp_qfd_dv_s1_qadd #(.L(LA)) u_e1 (clk, r_fad, vo_exp && cls == SFU_SIGM, y_exp, 32'h3F800000, e1, f_e1);
    wire delayed_v;
    ot_qc_su_waitp_qfd_dv_s1_small_valid_ring #(.D(LA)) u_ve1 (.clk(clk), .rst_n(r_grd), .d(vo_exp && cls == SFU_SIGM), .q(delayed_v));
    wire [LA:0] ve1 = {(delayed_v && valid_boot_age >= LA), {LA{1'b0}}};
    wire        rcp_v = (cls == SFU_SIGM) ? ve1[LA] : (v14 && cls == SFU_RECIP);
    wire [31:0] rcp_x = (cls == SFU_SIGM) ? e1 : r14;
    reg        lv_exp, lv_rcp, lv_rsq;
    reg [31:0] lx_exp, lx_rcp, lx_rsq;
    always @(posedge clk or negedge r_sfx)
        if (!r_sfx) begin lv_exp <= 1'b0; lv_rcp <= 1'b0; lv_rsq <= 1'b0; end
        else begin lv_exp <= exp_v; lv_rcp <= rcp_v; lv_rsq <= rsq_v; end
    always @(posedge clk) begin lx_exp <= r14; lx_rcp <= rcp_x; lx_rsq <= r14; end
    assign sx_exp_v = lv_exp; assign sx_exp_x = lx_exp;
    assign sx_rcp_v = lv_rcp; assign sx_rcp_x = lx_rcp;
    assign sx_rsq_v = lv_rsq; assign sx_rsq_x = lx_rsq;
    reg        cv_exp, cf_exp, cf_rcp, cf_rsq;
    reg [31:0] cy_exp, cy_rcp, cy_rsq;
    always @(posedge clk or negedge r_sfx)
        if (!r_sfx) begin cv_exp <= 1'b0; cf_exp <= 1'b0; cf_rcp <= 1'b0; cf_rsq <= 1'b0; end
        else begin cv_exp <= sy_exp_vo; cf_exp <= sy_exp_f; cf_rcp <= sy_rcp_f; cf_rsq <= sy_rsq_f; end
    always @(posedge clk) begin cy_exp <= sy_exp_y; cy_rcp <= sy_rcp_y; cy_rsq <= sy_rsq_y; end
    assign y_exp = cy_exp; assign vo_exp = cv_exp; assign f_exp = cf_exp;
    assign y_rcp = cy_rcp; assign f_rcp = cf_rcp;
    assign y_rsq = cy_rsq; assign f_rsq = cf_rsq;

    // -- B, C and the tail: TAP0 ring (non-SFU tap) + the TLS 128-word native ring (SFU class taps) ----
    localparam integer LT = 32 + 32 + TT;
    wire packed_tap0_v, packed_tls_v;
    wire [LT-1:0] t0;
    ot_qc_su_waitp_qfd_dv_s1_delay #(.W(LT + 1), .D(TAP0), .FLOP(FLOP)) u_tap0_ring (.clk(clk), .rbr(rbr), .rst_n(r_tls),
        .d({(s3_v && !valid_class_clear), s3_blo, s3_c, s3_tail}), .q({packed_tap0_v, t0}));
    reg [7:0] dsel;
    always @(*) begin
        case (cls)
            SFU_EXP:   dsel = D_EXP;
            SFU_RECIP: dsel = D_RECIP;
            SFU_RSQRT: dsel = D_RSQRT;
            default:   dsel = D_SIGM;
        endcase
    end
    reg  [6:0]  wp, rp;
    always @(posedge clk or negedge r_tls)
        if (!r_tls) begin wp <= 7'd0; rp <= 7'd0; end
`ifdef OT_TLS_MUT
        else begin wp <= wp + 7'd1; rp <= wp + 7'd2 - dsel[6:0]; end
`else
        else begin wp <= wp + 7'd1; rp <= wp + 7'd3 - dsel[6:0]; end
`endif
    reg  [LT-1:0] cq;
    wire [127:0] tls_in = {{(127-LT){1'b0}}, packed_tap0_v, t0};
    wire [127:0] tls_q;
    always @(posedge clk) cq <= tls_q[LT-1:0];
    reg cq_valid; always @(posedge clk) cq_valid <= tls_q[LT];
    assign packed_tls_v = cq_valid;
    genvar bank, bit_i;
    for (bank = 0; bank < 2; bank = bank + 1) begin : g_native_bank
        wire [63:0] mask;
        for (bit_i = 0; bit_i < 64; bit_i = bit_i + 1) begin : g_mask
            assign mask[bit_i] = (bank * 64 + bit_i < LT + 1);
        end
        ot_sram_1r1w2c_128x64_m1 u_tlm (.wclk(clk), .rclk(clk),
            .r_ce_in(ron[4]), .r_addr_in(rp),
`ifdef OT_HEAD_B64_BANK_MUT
            .rd_out(tls_q[64*(1-bank) +: 64]),
`else
            .rd_out(tls_q[64*bank +: 64]),
`endif
            .w_ce_in(ron[4]), .w_addr_in(wp), .wd_in(tls_in[64*bank +: 64]), .w_mask_in(mask));
    end
    // the 126-bit tap select, one kept ring_on copy per <= 32-bit group
    wire [LT-1:0] tap;
    assign tap[LT-1 -: 32]  = ron[0] ? cq[LT-1 -: 32]  : t0[LT-1 -: 32];        // B
    assign tap[LT-33 -: 32] = ron[1] ? cq[LT-33 -: 32] : t0[LT-33 -: 32];       // C
    assign tap[TT-1 -: 31]  = ron[2] ? cq[TT-1 -: 31]  : t0[TT-1 -: 31];        // tail high
    assign tap[TT-32:0]     = ron[3] ? cq[TT-32:0]     : t0[TT-32:0];           // tail low
`ifndef SYNTHESIS
    initial if (LT > 127 || D_SIGM > 129 || D_RECIP < 3 || D_RSQRT < 3 || D_EXP < 3 || TT < 33)
        $fatal(1, "ot_qc_su_waitp_qfd_dv_safe1_lane TLS: line %0d b, class depths %0d/%0d/%0d/%0d outside the ring", LT, D_EXP,
               D_RECIP, D_RSQRT, D_SIGM);
`endif
    // the SFU result select by the registered class one-hot {SIGM, RSQRT, RECIP, EXP, other}
    wire [31:0] s_val = ({32{coh[1]}} & y_exp) | ({32{coh[2] | coh[4]}} & y_rcp) | ({32{coh[3]}} & y_rsq) |
                        ({32{coh[0]}} & r14);
    wire safe_tapv = (valid_class_age >= (cls == SFU_EXP ? TAP0 + D_EXP : cls == SFU_RECIP ? TAP0 + D_RECIP :
                                          cls == SFU_RSQRT ? TAP0 + D_RSQRT : cls == SFU_SIGM ? TAP0 + D_SIGM : TAP0)) &&
                     ((cls >= SFU_EXP && cls <= SFU_SIGM) ? packed_tls_v : packed_tap0_v);

    // -- MC select (+1) -> multiplier (+LM) -> MD select (+1) -> multiplier (+LM) -> write --
    reg [31:0] mc_x, mc_y, mc_b;
    reg        mc_v;
    reg [TT-1:0] mc_tail;
    always @(posedge clk or negedge r_ctl) begin
        if (!r_ctl) mc_v <= 1'b0;
        else mc_v <= safe_tapv;
    end
    always @(posedge clk) begin
        mc_x <= s_val; mc_b <= tap[LT-1 -: 32]; mc_y <= tap[LT-33 -: 32]; mc_tail <= tap[TT-1:0];
    end
    wire [31:0] mc_out, byp5, b5;
    wire fmc;
    ot_qc_su_waitp_qfd_dv_s1_qmul #(.L(LM)) u_mc (clk, r_fcd, mc_v && mc_tail[TT-1], mc_x, mc_y, mc_out, fmc);
    wire [TT-1:0] c_tail;
    wire packed_vmc, c_mc_dup;
    // spare column 127 carries a second copy of the mc flag (the md_x select's high half)
    ot_qc_su_waitp_qfd_dv_s1_delay #(.W(64 + TT + 2), .D(LM), .FLOP(FLOP)) u_dmc (.clk(clk), .rbr(rbr), .rst_n(r_dmx),
        .d({mc_tail[TT-1], mc_v, mc_x, mc_b, mc_tail}), .q({c_mc_dup, packed_vmc, byp5, b5, c_tail}));
    wire [LM:0] vmc = {(packed_vmc && valid_boot_age >= LM), {LM{1'b0}}};
    reg [31:0] md_x, md_y;
    reg        md_v;
    reg [TT-1:0] md_tail;
    always @(posedge clk or negedge r_ctl) begin
        if (!r_ctl) md_v <= 1'b0;
        else md_v <= vmc[LM];
    end
    always @(posedge clk) begin
        md_x[15:0]  <= c_tail[TT-1] ? mc_out[15:0]  : byp5[15:0];
        md_x[31:16] <= c_mc_dup     ? mc_out[31:16] : byp5[31:16];
        md_y <= b5; md_tail <= c_tail;
    end
    wire [31:0] md_out, dbyp5;
    wire fmd;
    ot_qc_su_waitp_qfd_dv_s1_qmul #(.L(LM)) u_md (clk, r_fcd, md_v && md_tail[TT-2], md_x, md_y, md_out, fmd);
    // dmd ring: everything but the write address (TT - AW tail bits); daddr rides its own ring of age LM + 1,
    // whose capture flop IS the lane's write-address register (vm_waddr / kv_waddr)
    localparam integer TN = TT - AW;
    wire [TN-1:0] md_tail_n = {md_tail[TT-1 -: 4], md_tail[TT-5-AW:0]};      // {mc, md, dst} + {red ... p}
    wire [TN-1:0] o_tail_n;
    wire packed_vmd;
    ot_qc_su_waitp_qfd_dv_s1_delay #(.W(32 + TN + 1), .D(LM), .FLOP(FLOP)) u_dmd (.clk(clk), .rbr(rbr), .rst_n(r_dmx), .d({md_v, md_x, md_tail_n}),
        .q({packed_vmd, dbyp5, o_tail_n}));
    wire [AW-1:0] w_daddr;
    ot_qc_su_waitp_qfd_dv_s1_delay #(.W(AW), .D(LM + 1), .FLOP(FLOP)) u_dadr (.clk(clk), .rbr(rbr), .rst_n(r_dmx), .d(md_tail[TT-5 -: AW]), .q(w_daddr));
    wire [LM:0] vmd = {(packed_vmd && valid_boot_age >= LM), {LM{1'b0}}};
    wire          o_mc, o_md;
    wire [1:0]    o_dst, o_red;
    wire          o_redsq;
    wire [AW-1:0] o_raddr;
    wire          o_ifirst, o_first8, o_final, o_last;
    wire [2:0]    o_p;
    assign {o_mc, o_md, o_dst, o_red, o_redsq, o_raddr, o_ifirst, o_first8, o_final, o_last, o_p} = o_tail_n;
    wire [31:0] out = o_md ? md_out : dbyp5;
    wire        ov = vmd[LM];
    assign retire = ov;

    always @(posedge clk or negedge r_ctl) begin
        if (!r_ctl) begin vm_we <= 1'b0; kv_we <= 1'b0; end
        else begin
            vm_we <= ov && o_dst == 2'd1;
            kv_we <= ov && o_dst == 2'd2;
        end
    end
    assign vm_waddr = w_daddr;
    assign kv_waddr = w_daddr;
    always @(posedge clk) begin
        vm_wdata <= out;
        kv_wdata <= KV_FP8 ? (KV_WR_PIPE != 0 ? fp8r_pre(out) : fp8r(out))
                           : (out + 32'h7FFF + {31'd0, out[16]}) & 32'hFFFF0000;
    end

    assign l_ov = ov;
    assign l_out = out;
    assign l_red = o_red;
    assign l_redsq = o_redsq;
    assign l_raddr = o_raddr;
    assign l_last = o_last;
    reg lf;
    always @(posedge clk or negedge r_ctl) begin
        if (!r_ctl) lf <= 1'b0;
        else lf <= fa | fb_ | fad | f_exp | f_e1 | f_rcp | f_rsq | fmc | fmd;
    end
    assign l_fault = lf | wfault;
endmodule

// Fixed-age same-clock native SRAM ring (as qfd_dv_head_sram_delay @5cd31ebb8).
module ot_qc_su_waitp_qfd_dv_s1_sram_delay #(parameter integer W = 32, D = 3) (
    input wire clk, rst_n, input wire [W-1:0] d, output wire [W-1:0] q
);
    localparam integer NB = (W + 63) / 64;
    wire [NB*64-1:0] di = {{(NB*64-W){1'b0}}, d};
    wire [NB*64-1:0] qo;
    genvar b;
    for (b = 0; b < NB; b = b + 1) begin : g_bank
        (* keep_hierarchy = "yes" *) ot_qc_su_waitp_qfd_dv_s1_sram_delay_bank #(.D(D), .BANK_ID(b), .USED_BITS((W-64*b < 64) ? W-64*b : 64)) u_bank (
            .clk(clk), .rst_n(rst_n), .d(di[b*64 +: 64]), .q(qo[b*64 +: 64]));
    end
    assign q = qo[W-1:0];
`ifndef SYNTHESIS
    initial if (D < 3 || D > 32 || W < 1) $fatal(1, "S1_SRAM_DELAY unsupported shape");
`endif
endmodule
module ot_qc_su_waitp_qfd_dv_s1_sram_delay_bank #(parameter integer D = 3, BANK_ID = 0, USED_BITS = 64) (
    input wire clk, rst_n, input wire [63:0] d, output wire [63:0] q
);
    (* keep *) reg [4:0] wp;
`ifdef OT_HEAD_RING_AGE_MUT
    wire [4:0] rp = wp - 5'(D-3);
`else
    wire [4:0] rp = wp - 5'(D-2);
`endif
    always @(posedge clk or negedge rst_n)
        if (!rst_n) wp <= 0; else wp <= wp + 1'b1;
    wire [63:0] rq;
    ot_sram_1r1w_32x64_m1 u_mem (.clk(clk),
        .r_ce_in(1'b1), .r_addr_in(rp), .rd_out(rq),
        .w_ce_in(1'b1), .w_addr_in(wp), .wd_in(d), .w_mask_in(64'hffffffffffffffff >> (64-USED_BITS)));
    reg [USED_BITS-1:0] used_q;
    assign q = {{(64-USED_BITS){1'b0}}, used_q};
    always @(posedge clk) used_q <= rq[USED_BITS-1:0];
endmodule

module ot_qc_su_waitp_req #(parameter integer W = 96, NV = 4) (
    input wire clk, rst_n, input wire [5:0] pad, input wire [NV-1:0] v, output reg [NV-1:0] vq, input wire [W-1:0] d, output reg [W-1:0] q);
    localparam integer T = W + NV, NB = (T + 63) / 64;
    reg [6:0] wp, rp, off; reg [7:0] age; reg [T-1:0] di; wire [64*NB-1:0] ro; wire [6:0] wn = wp + 7'd1;
    always @(posedge clk or negedge rst_n) if (!rst_n) begin wp <= 7'd0; age <= 8'd0; end
        else begin wp <= wn; if (!age[7]) age <= age + 8'd1; end
    always @(posedge clk) begin off <= 7'd2 + {1'b0, pad}; rp <= wn - off; di <= {v, d}; q <= ro[W-1:0]; end
    always @(posedge clk or negedge rst_n) if (!rst_n) vq <= 0; else vq <= ro[W +: NV] & {NV{age[7]}};
    genvar b;
    for (b = 0; b < NB; b = b + 1) begin : g_b
        wire [63:0] w = 64'(di >> (64*b));
        ot_sram_1r1w2c_128x64_m1 u_mem (.wclk(clk), .rclk(clk), .r_ce_in(1'b1), .r_addr_in(rp), .rd_out(ro[64*b +: 64]),
            .w_ce_in(1'b1), .w_addr_in(wp), .wd_in(w), .w_mask_in({64{1'b1}}));
    end
endmodule

// fixed 128-deep SRAM ring with a loadable age: head bits come out after BASE+1+rt clocks, the rest two clocks later
module ot_qc_su_waitp_mem #(parameter integer BASE = 8, HW = 8, SW = 134) (
    input wire clk, rst_n, input wire [6:0] rt, input wire [HW-1:0] dh, output wire [HW-1:0] qh,
    input wire [SW-1:0] ds, output wire [SW-1:0] qs);
    localparam integer SP = SW - 128;                           // payload bits beside the head bits in the third macro
    reg [6:0] wp, rph, rps, oh, os; reg [191:0] di; wire [191:0] ro; reg [191:0] rq; reg [SP-1:0] sp1, sp2;
    wire [6:0] wn = wp + 7'd1;
    always @(posedge clk or negedge rst_n) if (!rst_n) wp <= 7'd0; else wp <= wn;
    always @(posedge clk) begin
        oh <= 7'(BASE + 1 - 3) + rt; os <= 7'(BASE + 3 - 3) + rt;
        rph <= wn - oh; rps <= wn - os;
        di <= {{(64-SP-HW){1'b0}}, ds[SW-1:128], dh, ds[127:0]};
        rq <= ro; sp1 <= rq[128+HW +: SP]; sp2 <= sp1;
    end
    genvar b;
    for (b = 0; b < 3; b = b + 1) begin : g_b
        ot_sram_1r1w2c_128x64_m1 u_mem (.wclk(clk), .rclk(clk), .r_ce_in(1'b1), .r_addr_in(b == 2 ? rph : rps), .rd_out(ro[64*b +: 64]),
            .w_ce_in(1'b1), .w_addr_in(wp), .wd_in(di[64*b +: 64]), .w_mask_in({64{1'b1}}));
    end
    assign qh = rq[128 +: HW]; assign qs = {sp2, rq[127:0]};
endmodule

module ot_qc_su_waitp_qfd_dv_s1_small_valid_ring #(parameter integer D = 4) (input wire clk, rst_n, d, output wire q);
    generate if (D < 3) begin : g_short
        reg [D-1:0] p; always @(posedge clk) p <= (p << 1) | d; assign q = p[D-1];
    end else begin : g_ring
        localparam integer N = D - 1, PW = $clog2(N);
        reg [N-1:0] bank; reg [PW-1:0] wp; reg result;
        always @(posedge clk or negedge rst_n) if (!rst_n) wp <= 0; else wp <= (wp == N-1) ? 0 : wp + 1'b1;
        always @(posedge clk) begin bank[wp] <= d; result <= bank[wp]; end
        assign q = result;
    end endgenerate
endmodule

module ot_qc_su_waitp_qfd_dv_s1_valid_guards #(parameter integer LIMIT = 136, W = $clog2(LIMIT+2)) (
    input wire clk, rst_n, clear, output reg [W-1:0] boot, epoch);
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin boot <= 0; epoch <= 0; end
        else begin
            if (boot < LIMIT) boot <= boot + 1'b1;
`ifdef OT_HEAD_VALID_CLEAR_MUT
            if (1'b0) epoch <= 0;
`else
            if (clear) epoch <= 0;
`endif
            else if (epoch < LIMIT) epoch <= epoch + 1'b1;
        end
    end
endmodule

// fixed-age delay: native SRAM ring (FLOP 0) or flop ring (FLOP 1), same age D
module ot_qc_su_waitp_qfd_dv_s1_delay #(parameter integer W = 32, D = 3, FLOP = 0, SEGMENTED = 0) (
    input wire clk, rbr, rst_n, input wire [W-1:0] d, output wire [W-1:0] q
);
    generate if (FLOP != 0 && SEGMENTED != 0 && D > 33) begin : g_segmented
        // Candidate only: bounded local rings for narrow S1, native SRAM for S2.
        // Each segment preserves its declared fixed age; no original ring limit changes.
        localparam integer NS = (D + 31) / 32;
        wire [W-1:0] stage [0:NS];
        assign stage[0] = d;
        for (genvar si=0; si<NS; si=si+1) begin : g_stage
            localparam integer SD = D / NS + ((si < D % NS) ? 1 : 0);
            if (W <= 16) begin : g_tag
                ot_qc_su_waitp_qfd_dv_s1_flop_ring #(.W(W), .D(SD)) u (
                    .clk(clk), .rbr(rbr), .d(stage[si]), .q(stage[si+1]));
            end else begin : g_payload
                ot_qc_su_waitp_qfd_dv_s1_sram_delay #(.W(W), .D(SD)) u (
                    .clk(clk), .rst_n(rst_n), .d(stage[si]), .q(stage[si+1]));
            end
        end
        assign q = stage[NS];
    end else if (FLOP != 0 && W == 133 && D >= 17) begin : g_mif_reply_edge
        // Private generalization of MIF1: preserve the same D16/1995-bit ring.
        // ML12 needs D20 here, so four explicit reply stages add532 bits.
        // The2048-bit ring cap below is unchanged; no larger ring is permitted.
        localparam integer EXTRA = D - 16;
`ifdef OT_ML12_DROP_REPLY
        localparam integer PIPE = EXTRA > 1 ? EXTRA - 1 : EXTRA;
`else
        localparam integer PIPE = EXTRA;
`endif
        reg [W-1:0] reply_q [0:PIPE-1];
        integer ri;
        always @(posedge clk) begin
            reply_q[0] <= d;
            for (ri=1;ri<PIPE;ri=ri+1) reply_q[ri] <= reply_q[ri-1];
        end
        ot_qc_su_waitp_qfd_dv_s1_flop_ring #(.W(W), .D(16)) u (.clk(clk), .rbr(rbr), .d(reply_q[PIPE-1]), .q(q));
    end else if (FLOP != 0) begin : g_f
        ot_qc_su_waitp_qfd_dv_s1_flop_ring #(.W(W), .D(D)) u (.clk(clk), .rbr(rbr), .d(d), .q(q));
    end else begin : g_s
        ot_qc_su_waitp_qfd_dv_s1_sram_delay #(.W(W), .D(D)) u (.clk(clk), .rst_n(rst_n), .d(d), .q(q));
    end endgenerate
endmodule
// flop ring: 16-bit slices (each pointer drives N slot compares; each slot select drives <= 32 loads), own leaf
// relays fed by the reset branch rbr (leaves at depth 4 like every other leaf, <= 32 pointer sinks each)
module ot_qc_su_waitp_qfd_dv_s1_flop_ring #(parameter integer W = 32, D = 3) (
    input wire clk, rbr, input wire [W-1:0] d, output wire [W-1:0] q
);
    localparam integer N = D - 1, PB = (N < 2) ? 1 : $clog2(N);
    localparam integer NS = (W + 15) / 16, SPL = 32 / PB, NLF = (NS + SPL - 1) / SPL;
    wire [NLF-1:0] lf;
    genvar k;
    for (k = 0; k < NLF; k = k + 1) begin : g_lf
        ot_qc_su_waitp_qfd_dv_s1_rst_relay u_r (.clk(clk), .arst_n(rbr), .q(lf[k]));
    end
    for (k = 0; k < NS; k = k + 1) begin : g_sl
        localparam integer SW = (W - 16 * k < 16) ? W - 16 * k : 16;
        ot_qc_su_waitp_qfd_dv_s1_ring_slice #(.W(SW), .N(N)) u_s (.clk(clk), .rst_n(lf[k / SPL]), .d(d[16*k +: SW]), .q(q[16*k +: SW]));
    end
`ifndef SYNTHESIS
    initial if (D < 3 || D > 33 || W * (D - 1) > 2048) $fatal(1, "S1_FLOP_RING unsupported shape W %0d D %0d", W, D);
`endif
endmodule
(* keep_hierarchy *)
module ot_qc_su_waitp_qfd_dv_s1_ring_slice #(parameter integer W = 16, N = 4) (
    input wire clk, rst_n, input wire [W-1:0] d, output reg [W-1:0] q
);
    localparam integer PB = (N < 2) ? 1 : $clog2(N);
    reg [PB-1:0] p;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) p <= 0; else p <= (p == N - 1) ? {PB{1'b0}} : p + 1'b1;
    reg [W*N-1:0] slot;
    wire [W*(N+1)-1:0] rd;
    assign rd[W-1:0] = {W{1'b0}};
    genvar j;
    for (j = 0; j < N; j = j + 1) begin : g_slot
        wire sel = (p == j);
        always @(posedge clk) if (sel) slot[W*j +: W] <= d;
        assign rd[W*(j+1) +: W] = rd[W*j +: W] | ({W{sel}} & slot[W*j +: W]);
    end
`ifdef OT_HS1_RING_AGE_MUT
    always @(posedge clk) q <= rd[W*N +: W] ^ {{(W-1){1'b0}}, (p == 0)};
`else
    always @(posedge clk) q <= rd[W*N +: W];
`endif
endmodule
