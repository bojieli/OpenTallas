`timescale 1ns/1ps
// OPUS-FIX-S81-BKSEL-R4 11-20 (bk_sel__t2 300-um hop cap, links no plan row can fix): OT_BKSEL_L4 = ONE bare macro for
// the four RTL link stage sets (inert unless defined; explicit OT_BKSEL_* defines win; defined in dsdv_bk_sel.sv AND
// portfix178/dsdv_idx_l20s.sv so file order never matters):
//   RRD 6  hard-core reset relays: every hard core (u_q[0..3], u_c, u_g, u_tx) takes rst_n through its OWN 6-flop relay
//          (dsdv_bk_rrd, plain flops like the ot_dp_rrelay tree): equal depth for all 7 cores, reset release +6 cycles for
//          the cores only (rst_n held >= 64 clocks, owner 10-29); legs tap t22 -> core pin 172-1,934 um -> hops <= 276 um.
//   LPS 4  loop-back lane u_tx.lo -> lp_q -> u_vm.i_l: +4 reset-less stages after lp_q (valid bit reset), loop 1,204 um
//          -> 5 hops of 241 um; the loop-back beat reaches u_vm 4 edges later (vmux schedule LAT_L +4, compiler).
//   DSP 3  TX destination decode: octl/dst/lpe decoded at u_g.vo_s, carried 3 stages to dst/lpe at the u_tx N-edge
//          gate (1,380 um -> 5 hops of 276 um).  dst/lpe change 3 edges later; the first lo beat of a job is >= 4 edges
//          after its CTL (n32 slot grid CTL + 1 + DLY, FACE 2 +3), so routing is unchanged; a lo beat inside the 3-edge
//          window is a sticky fault (dwf, fault ring), proof proof_l4 (no dwf -> tl_o/tpn_o/tps_o/lp_q equal the DSP 0 form).
//   RO 8   quarter -> control t_o stations 7 -> 8 (placed R3a: u_stn_o q0 detour 2,525 um, 8 hops measured 322.5 um ->
//          9 hops of 281 um); +1 edge on t_o only (dsdv_bksel_c XDX uses RC / RS / QRX, not RO: the signed u_c view is kept).
//   RSD 5  (S81-BKSEL-R5 11-21) dst / lpe / lp_q[0] reset rs1: rs0 / rs1r (the 2-flop landing of rst_n) stay at the u_rs reset, rs1 =
//          5 more plain relay flops (dsdv_bk_rrd) to the dst / lpe / lp_q[0] site 1,205 um away (placed R4 chain: rq -> rs1 705 um).
//          Release (and assert) +5 edges on those three control regs only: dst / lpe are 0 in reset and their first load is a CTL
//          beat far after release (rst_n held >= 64 clocks).  RSD 0 = as built.
//   FSP 3  fault feeder: tx_st[0] | dwf -> 3 stages -> fq (u_tx N edge -> fq 973 um -> 4 hops of 243 um); sticky, +3 edges.
`ifdef OT_BKSEL_L4
`ifndef OT_BKSEL_RO
`define OT_BKSEL_RO 8
`endif
`ifndef OT_BKSEL_RRD
`define OT_BKSEL_RRD 6
`endif
`ifndef OT_BKSEL_LPS
`define OT_BKSEL_LPS 4
`endif
`ifndef OT_BKSEL_DSP
`define OT_BKSEL_DSP 3
`endif
`ifndef OT_BKSEL_FSP
`define OT_BKSEL_FSP 3
`endif
`ifndef OT_BKSEL_RSD
`define OT_BKSEL_RSD 5
`endif
`endif
`ifndef OT_BKSEL_RRD
`define OT_BKSEL_RRD 0
`endif
`ifndef OT_BKSEL_LPS
`define OT_BKSEL_LPS 0
`endif
`ifndef OT_BKSEL_DSP
`define OT_BKSEL_DSP 0
`endif
`ifndef OT_BKSEL_FSP
`define OT_BKSEL_FSP 0
`endif
`ifndef OT_BKSEL_RSD
`define OT_BKSEL_RSD 0
`endif
// S81-BKSEL-O 11-16: dsdv_idx_tx_n32 / txm_n32 / txm_grp spliced from rtl/dsrom_sys/s81_dv/idx/dsdv_idx_l20s.sv (the signed vb form:
// declares FACE/MLK/LKL/PDC; SPLIT 0 = signed); u_tx passes the full signed parameter set. Other modules unchanged (frozen cohort).
// ---------------------------------------------------------------------------------------------------------------------
// S81-RTLGAP/RG-L20 (10-21, MU.S81.L20.RTL): the L20 SPLIT die RTL for the 72-frame MU die (dv_plan --idxrd 4).
//
// What the 72-frame die (claude/s81-die72-g3-1021 4ee613834, IDX4 overlay) already carries for the index rank tree:
//   16 x dsfd_ctrl_rg3 rrq/rrd <-> 8 x dsdv_idx_rg3 rqo/rri (the old B1 svc splice is native in rg3/ctrl_rg3),
//   iq_src_l0/l1 s_3S iq -> iqf qs (the 513-b query frame on TWO PARALLEL 276-b lanes, 276 + 237: no serializer; owner
//   10-20 forbids 2-cycle edge serialization, so the old "513 -> 2 x 276 serializer" item is closed by the 2-lane split),
//   iqf ql / qc0 / qc1 (rank-tree parent / child query links: die ports), bk_sel = dsdv_bk_sel_vm (dsdv_idx_vmux in front
//   of dsdv_bk_sel: column rung + score-chain tail is_tail + child lanes ca / cb: die ports).
// What was MISSING for the split (a die that is a CHILD in the k = 3 / k = 6 rank tree cannot send its merged result):
//   the tree transmitter (score store + IDX -> BEAT re-encoder + slot-grid emitter, dsdv_idx_tx of S81-L20DIE) and its
//   output lane to the parent die.  This file adds it as part of the bk_sel die master (it taps the selector's vi_s /
//   vo_s, so it lives in the same block, same clock, no new die link inside the die):
//
//   dsdv_bk_sel_vmtx   die master = dsdv_bk_sel_vm ports + tl_o[275:0] (tree lane to the parent die: die port, the
//                      parent's ca / cb) + tx_st[15:0] (status: die status port).  u_vm / u_sel are unchanged
//                      (dsdv_idx_vmux, dsdv_bk_sel); u_tx = dsdv_idx_tx_n32.
//   dsdv_idx_tx_n32    safe-design successor of dsdv_idx_tx: SAME ports, SAME output stream at the SAME edges (the
//                      compiler's lower_bk job_rank_tree_rd schedule and its prices are unchanged: +0 edges), rebuilt
//                      for the safe-design checklist:
//                        * reset only on control / valid bits, 5 ot_rst_relay leaves (2-stage sync + 1 relay, <= 25
//                          loads each); datapath (hs, cur, e_lo, iw, score buffers, job fields, counters set at arm)
//                          unreset;
//                        * every wide write / load enable is a REGISTERED one-hot select in KEPT copies of <= 32 loads,
//                          computed one edge early from the pin inputs (hs field writes, c_hs lane mux, e_lo load, iw
//                          load, job-field loads on the CTL, score-store bank select);
//                        * the 4 x 276-b beat staging shift register (one comb pop select into 1,104 muxes + 275 output
//                          gates) is replaced by a 2-buffer window store (ping-pong; the closing window is never copied)
//                          + a 1-entry beat descriptor; the output beat is built from registered kept selects (the next
//                          cycle's grid slot and beat type are precomputed from the next state), so lo leaves a flop
//                          and no single select drives more than 32 data gates;
//                        * all storage > 2 kb in SRAM macros (score store 8 x ot_sram_1r1w_1024x256, IDX buffer 2);
//                          flops: two 256-b window buffers, 4 x 256-b part-0 holds, 8 x 36-b result FIFO (< 2 kb each).
//   dsdv_idx_txm_n32   the score store: dsdv_idx_txm with the bank select as kept one-hot copies (8 a bank, 32 bits a
//                      copy) instead of one 3-b register decoded into 8 x 256 AND gates.
//
// Static schedule: no credit / ready / back-pressure anywhere; every job is armed by a compiled CTL beat (uid 0x5C op 2)
// and every output beat leaves on the compiled slot grid (TX_SM 1600, R 1); violations are sticky faults (st).
// Clock: one clock ck (= the bk_sel block clock clk); the tree lane tl_o crosses dies through the die-to-die link
// (landed at the parent's ca / cb, fixed latency <= 729 edges: lower_bk LEG).
// ---------------------------------------------------------------------------------------------------------------------

// ===================================================================================================================
// dsdv_idx_txm_n32: score store (D windows x 256 b), 1 read + 1 masked write a cycle, read data 2 edges after re.
// ===================================================================================================================
// Same-edge consumer copy; no inserted pipeline stage. RESET0 is datapath
// staging, RESET1 preserves the caller's existing regional release age.
(* keep_hierarchy="yes" *)
module dsdv_tx_copy #(parameter integer W=1,RESET=0,ID=0)(
 input wire ck,rn,input wire[W-1:0]d,output wire[W-1:0]q);
 (* keep *)reg[W-1:0]r;
 generate if(RESET!=0)begin:g_r
  always @(posedge ck or negedge rn)if(!rn)r<=0;else r<=d;
 end else begin:g_d
  always @(posedge ck)r<=d;
 end endgenerate
 assign q=r;
endmodule

// Existing predicate producers and register consumers have separate ABC boundaries.
// STW-S81c-COLLA 10-22 (t gate census: the rf_pop NAND 35 loads): two keep_hierarchy instances of the pop predicate,
// one for the 9 kept read-select copies, one for the rest.  Same function, same edge.
(* keep_hierarchy="yes" *)
module dsdv_tx_pop_pred #(parameter integer ID=0)(
 input wire any,armed,hdr_q,fin,wv,r_in,flush_ok,output wire pop);
 assign pop=any&&armed&&hdr_q&&!fin&&(!wv||r_in||flush_ok);
endmodule
(* keep_hierarchy="yes" *)
module dsdv_tx_score_enable #(parameter integer ID=0)(
 input wire accept,onehot,output wire en);
 assign en=accept&&onehot;
endmodule
(* keep_hierarchy="yes" *)
module dsdv_tx_open_enable #(parameter integer BANK=0,ID=0)(
 input wire pop,inwin,target,output wire en);
 assign en=pop&&!inwin&&((BANK==0)?!target:target);
endmodule
(* keep_hierarchy="yes" *)
module dsdv_tx_score_field #(parameter integer ID=0)(
 input wire ck,en,input wire[15:0]d,output wire[15:0]q);
 (* keep *)reg[15:0]value;
 always @(posedge ck)if(en)value<=d;
 assign q=value;
endmodule
(* keep_hierarchy="yes" *)
module dsdv_tx_window_valid #(parameter integer ID=0)(
 input wire ck,open,acc,input wire[3:0]mask,output wire[3:0]q);
 (* keep *)reg[3:0]value;
 always @(posedge ck)if(open)value<=mask;else if(acc)value<=value|mask;
 assign q=value;
endmodule
(* keep_hierarchy="yes" *)
module dsdv_tx_window_addr #(parameter integer ID=0)(
 input wire ck,open,input wire[9:0]d,output wire[9:0]q);
 (* keep *)reg[9:0]value;
 always @(posedge ck)if(open)value<=d;
 assign q=value;
endmodule
(* keep_hierarchy="yes" *)
module dsdv_tx_priority_mux #(parameter integer W=10,OFF=0,ID=0)(
 input wire ck,input wire[15:0]lvl_next,input wire[319:0]iw,output reg[W-1:0]q);
 (* keep *)reg[15:0]lv;
 always @(posedge ck)lv<=lvl_next;
 reg[3:0]n;
 integer i;
 always @*begin
  n=0;for(i=15;i>=0;i=i-1)if(lv[i])n=4'(i);
  q=0;for(i=0;i<16;i=i+1)q=q|(iw[20*i+OFF+:W]&{W{n==4'(i)}});
 end
endmodule

module dsdv_idx_txm_n32 #(
    parameter integer D = 8192,
    parameter bit SRAM_MACRO = 0,
    // STW-S81c-COLLA 10-22 (TX h NEEDS_RTL TT -219: SRAM rd_out -> 8-bank AND-OR -> rd over ~330 ps wire, 256 paths;
    // m_wd -> 8 macros wd_in -175, 192 paths): RDL = 1 captures every bank's rd_out in a kept register at its pins
    // (read latency +1: rd valid one edge later, the consumer pipeline in dsdv_idx_tx_n32 follows RDL); WDL = 1 lands
    // the write port (we/wa/wd/mask) in a kept register per bank next to its macro (write +1 edge).
    parameter integer RDL = 0,
    parameter integer WDL = 0,
    // STW-S81c-COLLA2-TX 10-22 (TX t TT class B: one m_wd/m_wa register fed both macro columns, ~600 ps of wire to
    // banks 6/7): WDC = 1 feeds banks >= WCB (column B) from a second, identical write-port register (we_b/wa_b/wd_b,
    // same D, same edge); 0 cycles.
    parameter integer WDC = 0,
    parameter integer WCB = 5,
    // STW-S81c-COLLA2 10-22 (TX v/w REJECTED: reg -> macro r_ce_in -65.8): RIL = 1 lands the read port (r_ce_in bank
    // decode + r_addr_in) in a kept register per bank beside its macro: the read is issued one edge later (+1 lookup
    // edge, the bank select and the consumer pipe in dsdv_idx_tx_n32 follow RIL like RDL)
    parameter integer RIL = 0,
    parameter integer RIL_MUT = 0,  // bench mutant (tb_tx_miter MUT 5): the bank select ignores the landed read address
    // STW-S81c-TOK4 10-22 (TX y FB: one clock root over 626 x 562 um): SPLIT = 1 builds the store as two bank groups
    // (dsdv_idx_txm_grp: banks [0, WCB) = column A, a hardened child with its own clock root; banks [WCB, NB) = column B
    // in the parent).  Each group lands its read/write ports (RIL/WDL), captures rd_out (RDL) and ORs its banks under its
    // own bank-select copies; the parent ORs the two partial words into rd.  Same function, same edges (0 cycles).
    // DIE-S81-66/IDX vA 11-05: SPLIT = 2 = SPLIT 1 with the column-A child in its face-landed form (dsdv_idx_txm_grp FL = 1).
    parameter integer SPLIT = 0,
    // S81-IDX-B 11-05: MLK = 1 negative-edge lockup flop on every macro input (SPLIT = 0 only), 0 cycles; 2 = bench mutant
    parameter integer MLK = 0
) (
    input  wire                 ck,
    input  wire                 re,
    input  wire [$clog2(D)-1:0] ra,
    output reg  [255:0]         rd,
    input  wire                 we,
    input  wire [$clog2(D)-1:0] wa,
    input  wire [255:0]         wd,
    input wire[255:0]wm,
    input wire[15:0]wm_next, // next value of original registered sixteen lane masks
    input  wire                 we_b,     // WDC: column-B copy of we / wa / wd (same values, same edge)
    input  wire [$clog2(D)-1:0] wa_b,
    input  wire [255:0]         wd_b
);
    localparam integer AW = $clog2(D);
    generate if (SRAM_MACRO && SPLIT != 0) begin : g_s
        localparam integer NB = D / 1024;
        initial if (MLK != 0) $fatal(1, "dsdv_idx_txm_n32: MLK needs SPLIT = 0");
        initial if (D % 1024 != 0 || NB <= WCB) $fatal(1, "dsdv_idx_txm_n32 SPLIT: D must be a multiple of 1024 with NB > WCB");
        wire [255:0] pa, pb;
        // column A (banks 0..WCB-1): the hardened child (own clock root)
        dsdv_idx_txm_grp #(.D(D), .B0(0), .NG(WCB), .RDL(RDL), .WDL(WDL), .RIL(RIL), .RIL_MUT(RIL_MUT), .POUT(1), .FL((SPLIT == 2) ? 1 : 0)) u_ga (
            .ck(ck), .re(re), .ra(ra), .we(we), .wa(wa), .wd(wd), .wm_next(wm_next), .p(pa));
        // column B (banks WCB..NB-1, fed by the WDC copy of the write port when WDC = 1)
        dsdv_idx_txm_grp #(.D(D), .B0(WCB), .NG(NB - WCB), .RDL(RDL), .WDL(WDL), .RIL(RIL), .RIL_MUT(RIL_MUT), .POUT(1)) u_gb (
            .ck(ck), .re(re), .ra(ra), .we((WDC != 0) ? we_b : we), .wa((WDC != 0) ? wa_b : wa), .wd((WDC != 0) ? wd_b : wd),
            .wm_next(wm_next), .p(pb));
        always @* rd = pa | pb;  // POUT = 1: pa / pb are the groups' pin flops (same edge as the former rd register)
    end endgenerate
    // STW-S81c-TOK4 10-22: independent generate ifs (yosys named an else-if branch genblk1.g_m -> kit macro paths u_sm.g_m.* not found)
    generate if (SRAM_MACRO && SPLIT == 0) begin : g_m
        localparam integer NB = D / 1024;
        initial if (D % 1024 != 0 || D < 1024) $fatal(1, "dsdv_idx_txm_n32: D must be a multiple of 1024");
        wire [255:0] q [0:NB-1];
        genvar b, c;
        for (b = 0; b < NB; b = b + 1) begin : g_b
            wire[255:0]wm_bank;
            for(genvar f=0;f<16;f=f+1)begin:g_mask
                wire bit_q;
                dsdv_tx_copy #(.W(1),.ID(1000+b*16+f))u(.ck(ck),.rn(1'b1),.d(wm_next[f]),.q(bit_q));
                if (WDL != 0) begin : g_wdl
                    wire bit_q2;
                    dsdv_tx_copy #(.W(1),.ID(5000+b*16+f))u2(.ck(ck),.rn(1'b1),.d(bit_q),.q(bit_q2));
                    assign wm_bank[f*16+:16]={16{bit_q2}};
                end else begin : g_wd0
                    assign wm_bank[f*16+:16]={16{bit_q}};
                end
            end
            wire we_m; wire [9:0] wa_m; wire [255:0] wd_m;
            wire we_c = (WDC != 0 && b >= WCB) ? we_b : we;
            wire [AW-1:0] wa_c = (WDC != 0 && b >= WCB) ? wa_b : wa;
            wire [255:0] wd_c = (WDC != 0 && b >= WCB) ? wd_b : wd;
            if (WDL != 0) begin : g_wl
                (* keep = "true" *) reg we_l; (* keep = "true" *) reg [9:0] wa_l; (* keep = "true" *) reg [255:0] wd_l;
                always @(posedge ck) begin we_l <= we_c && (NB == 1 || wa_c[AW-1:10] == b); wa_l <= wa_c[9:0]; wd_l <= wd_c; end
                assign we_m = we_l; assign wa_m = wa_l; assign wd_m = wd_l;
            end else begin : g_w0
                assign we_m = we_c && (NB == 1 || wa_c[AW-1:10] == b); assign wa_m = wa_c[9:0]; assign wd_m = wd_c;
            end
            wire [255:0] q_raw;
            wire re_m; wire [9:0] ra_m;
            if (RIL != 0) begin : g_ril
                (* keep = "true" *) reg re_l; (* keep = "true" *) reg [9:0] ra_l;
                always @(posedge ck) begin re_l <= re && (NB == 1 || ra[AW-1:10] == b); ra_l <= ra[9:0]; end
                assign re_m = re_l; assign ra_m = ra_l;
            end else begin : g_ri0
                assign re_m = re && (NB == 1 || ra[AW-1:10] == b); assign ra_m = ra[9:0];
            end
            wire mk_re, mk_we; wire [9:0] mk_ra, mk_wa; wire [255:0] mk_wd, mk_wm;
            if (MLK == 1) begin : g_mlk
                reg l_re, l_we; reg [9:0] l_ra, l_wa; reg [255:0] l_wd, l_wm;
                always @(negedge ck) begin l_re <= re_m; l_ra <= ra_m; l_we <= we_m; l_wa <= wa_m; l_wd <= wd_m; l_wm <= wm_bank; end
                assign mk_re = l_re; assign mk_ra = l_ra; assign mk_we = l_we; assign mk_wa = l_wa; assign mk_wd = l_wd; assign mk_wm = l_wm;
            end else if (MLK == 2) begin : g_mlkm  // bench mutant: rising-edge stage (+1 edge on the macro inputs)
                reg l_re, l_we; reg [9:0] l_ra, l_wa; reg [255:0] l_wd, l_wm;
                always @(posedge ck) begin l_re <= re_m; l_ra <= ra_m; l_we <= we_m; l_wa <= wa_m; l_wd <= wd_m; l_wm <= wm_bank; end
                assign mk_re = l_re; assign mk_ra = l_ra; assign mk_we = l_we; assign mk_wa = l_wa; assign mk_wd = l_wd; assign mk_wm = l_wm;
            end else begin : g_mlk0
                assign mk_re = re_m; assign mk_ra = ra_m; assign mk_we = we_m; assign mk_wa = wa_m; assign mk_wd = wd_m; assign mk_wm = wm_bank;
            end
            ot_sram_1r1w_1024x256_m2_r2c2 u_mem (
                .clk(ck), .r_ce_in(mk_re), .r_addr_in(mk_ra), .rd_out(q_raw),
                .w_ce_in(mk_we), .w_addr_in(mk_wa), .wd_in(mk_wd), .w_mask_in(mk_wm),
                .rr_en(2'b0), .rr_addr(18'b0), .cr_en(2'b0), .cr_sel(16'b0));
            if (RDL != 0) begin : g_rl
                (* keep = "true" *) reg [255:0] q_l;      // capture at the macro pins
                always @(posedge ck) q_l <= q_raw;
                assign q[b] = q_l;
            end else begin : g_r0
                assign q[b] = q_raw;
            end
        end
        // bank select of the read issued at edge t: valid in cycle t + 1 (the only cycle the consumer samples rd at
        // edge t + 2).  Loaded every edge from ra (no enable), 8 kept copies a bank, each gating 32 data bits.
        (* keep = "true" *) reg [NB*8-1:0] bsk0;
        wire [AW-1:0] ra_bs;
        if (RIL != 0) begin : g_rabs
            reg [AW-1:0] ra_q;                       // RIL: the read reaches the macros one edge later
            always @(posedge ck) ra_q <= ra;
            assign ra_bs = (RIL_MUT != 0) ? ra : ra_q;
        end else begin : g_rabs0
            assign ra_bs = ra;
        end
        always @(posedge ck) begin : g_bs
            integer k_;
            for (k_ = 0; k_ < NB * 8; k_ = k_ + 1) bsk0[k_] <= (NB == 1) ? 1'b1 : (ra_bs[AW-1:10] == (k_ / 8));
        end
        wire [NB*8-1:0] bsk;
        if (RDL != 0) begin : g_bsl
            (* keep = "true" *) reg [NB*8-1:0] bsk1;   // the bank select follows the captured data one edge
            always @(posedge ck) bsk1 <= bsk0;
            assign bsk = bsk1;
        end else begin : g_bs0
            assign bsk = bsk0;
        end
        reg [255:0] mx;
        integer k, g;
        always @* begin
            mx = 256'd0;
            for (k = 0; k < NB; k = k + 1)
                for (g = 0; g < 8; g = g + 1)
                    mx[32 * g +: 32] = mx[32 * g +: 32] | (q[k][32 * g +: 32] & {32{bsk[8 * k + g]}});
        end
        always @(posedge ck) rd <= mx;
    end endgenerate
    generate if (!SRAM_MACRO) begin : g_b
        reg [255:0] mem [0:D-1];
        reg [255:0] q;
        always @(posedge ck) begin
            if (we) mem[wa] <= (mem[wa] & ~wm) | (wd & wm);
            if (re) q <= mem[ra];
            rd <= q;
        end
    end endgenerate
endmodule

// STW-S81c-TOK4 10-22: one bank group of the TX score store (dsdv_idx_txm_n32 SPLIT = 1).  Banks B0 .. B0+NG-1 of the
// D-score store, each exactly as dsdv_idx_txm_n32 g_m builds it (mask copies, WDL write landing, RIL read landing, RDL
// capture), plus this group's own bank-select copies; p = OR over the group's banks of (captured word AND bank select):
// the parent registers pa | pb into rd.  Every input lands in a flop of this group before any logic (re/ra/we/wa/wd/
// wm_next), every output comes from flops through one AND-OR: a clean hardened child with its own clock root.
module dsdv_idx_txm_grp #(
    parameter integer D = 8192,
    parameter integer B0 = 0,
    parameter integer NG = 5,
    parameter integer RDL = 1,
    parameter integer WDL = 1,
    parameter integer RIL = 1,
    parameter integer RIL_MUT = 0,
    // STW-S81c-TOK5 10-22 (ga route EARLY_FAIL_SETUP -506 ps TT post-CTS: p was the AND-OR of the 5 banks' q_l under
    // bsk1, unregistered, driving the pin with a 0.6 T output budget; worst g_bsl.bsk1[0] -> p[1] 435 ps wire): POUT = 1
    // registers the AND-OR inside the group one stage later (p is a pin flop) and the SPLIT parent ORs pa | pb
    // combinationally into rd.  rd sees the same edge as the old rd <= pa | pb (0 cycles).
    parameter integer POUT = 0,
    // DIE-S81-66/IDX vA 11-05 (face_guard RAW 'shared' 300: every input pin fed 5 per-bank landing flops across the
    // column): FL = 1 lands each input bit in ONE flop at the pin (re_f / ra_f / we_f / wa_f / wd_f, mask stage 1 wm_f) and
    // moves the per-bank decode (re && ra[AW-1:10] == b, we && wa[AW-1:10] == b) after that flop; the mask keeps its
    // per-bank second stage.  Needs RIL = 1 and WDL = 1 (the landing edge it replaces).  Same function, same edges (0 cycles).
    parameter integer FL = 0
) (
    input  wire                 ck,
    input  wire                 re,
    input  wire [$clog2(D)-1:0] ra,
    input  wire                 we,
    input  wire [$clog2(D)-1:0] wa,
    input  wire [255:0]         wd,
    input  wire [15:0]          wm_next,
    output reg  [255:0]         p
);
    localparam integer AW = $clog2(D), NB = D / 1024;
    initial if (FL != 0 && (RIL == 0 || WDL == 0)) $fatal(1, "dsdv_idx_txm_grp FL needs RIL = 1 and WDL = 1");
    // FL = 1: the face landing (one kept flop per input bit at the pin)
    wire re_f, we_f; wire [AW-1:0] ra_f, wa_f; wire [255:0] wd_f; wire [15:0] wm_f;
    if (FL != 0) begin : g_fl
        (* keep = "true" *) reg re_r, we_r; (* keep = "true" *) reg [AW-1:0] ra_r, wa_r;
        (* keep = "true" *) reg [255:0] wd_r; (* keep = "true" *) reg [15:0] wm_r;
        always @(posedge ck) begin re_r <= re; ra_r <= ra; we_r <= we; wa_r <= wa; wd_r <= wd; wm_r <= wm_next; end
        assign re_f = re_r; assign ra_f = ra_r; assign we_f = we_r; assign wa_f = wa_r; assign wd_f = wd_r; assign wm_f = wm_r;
    end else begin : g_fl0
        assign re_f = 1'b0; assign ra_f = '0; assign we_f = 1'b0; assign wa_f = '0; assign wd_f = '0; assign wm_f = '0;
    end
    wire [255:0] q [0:NG-1];
    genvar i;
    for (i = 0; i < NG; i = i + 1) begin : g_b
        localparam integer b = B0 + i;
        wire[255:0]wm_bank;
        for(genvar f=0;f<16;f=f+1)begin:g_mask
            wire bit_q;
            if (FL != 0) begin : g_mf
                assign bit_q = wm_f[f];
            end else begin : g_m1
                dsdv_tx_copy #(.W(1),.ID(1000+b*16+f))u(.ck(ck),.rn(1'b1),.d(wm_next[f]),.q(bit_q));
            end
            if (WDL != 0) begin : g_wdl
                wire bit_q2;
                dsdv_tx_copy #(.W(1),.ID(5000+b*16+f))u2(.ck(ck),.rn(1'b1),.d(bit_q),.q(bit_q2));
                assign wm_bank[f*16+:16]={16{bit_q2}};
            end else begin : g_wd0
                assign wm_bank[f*16+:16]={16{bit_q}};
            end
        end
        wire we_m; wire [9:0] wa_m; wire [255:0] wd_m;
        if (FL != 0) begin : g_wf
            assign we_m = we_f && (NB == 1 || wa_f[AW-1:10] == b); assign wa_m = wa_f[9:0]; assign wd_m = wd_f;
        end else if (WDL != 0) begin : g_wl
            (* keep = "true" *) reg we_l; (* keep = "true" *) reg [9:0] wa_l; (* keep = "true" *) reg [255:0] wd_l;
            always @(posedge ck) begin we_l <= we && (NB == 1 || wa[AW-1:10] == b); wa_l <= wa[9:0]; wd_l <= wd; end
            assign we_m = we_l; assign wa_m = wa_l; assign wd_m = wd_l;
        end else begin : g_w0
            assign we_m = we && (NB == 1 || wa[AW-1:10] == b); assign wa_m = wa[9:0]; assign wd_m = wd;
        end
        wire [255:0] q_raw;
        wire re_m; wire [9:0] ra_m;
        if (FL != 0) begin : g_rf
            assign re_m = re_f && (NB == 1 || ra_f[AW-1:10] == b); assign ra_m = ra_f[9:0];
        end else if (RIL != 0) begin : g_ril
            (* keep = "true" *) reg re_l; (* keep = "true" *) reg [9:0] ra_l;
            always @(posedge ck) begin re_l <= re && (NB == 1 || ra[AW-1:10] == b); ra_l <= ra[9:0]; end
            assign re_m = re_l; assign ra_m = ra_l;
        end else begin : g_ri0
            assign re_m = re && (NB == 1 || ra[AW-1:10] == b); assign ra_m = ra[9:0];
        end
        ot_sram_1r1w_1024x256_m2_r2c2 u_mem (
            .clk(ck), .r_ce_in(re_m), .r_addr_in(ra_m), .rd_out(q_raw),
            .w_ce_in(we_m), .w_addr_in(wa_m), .wd_in(wd_m), .w_mask_in(wm_bank),
            .rr_en(2'b0), .rr_addr(18'b0), .cr_en(2'b0), .cr_sel(16'b0));
        if (RDL != 0) begin : g_rl
            (* keep = "true" *) reg [255:0] q_l;
            always @(posedge ck) q_l <= q_raw;
            assign q[i] = q_l;
        end else begin : g_r0
            assign q[i] = q_raw;
        end
    end
    (* keep = "true" *) reg [NG*8-1:0] bsk0;
    wire [AW-1:0] ra_bs;
    if (FL != 0) begin : g_rabsf
        assign ra_bs = (RIL_MUT != 0) ? ra : ra_f;   // FL: the face-landed ra is the RIL ra_q
    end else if (RIL != 0) begin : g_rabs
        reg [AW-1:0] ra_q;
        always @(posedge ck) ra_q <= ra;
        assign ra_bs = (RIL_MUT != 0) ? ra : ra_q;
    end else begin : g_rabs0
        assign ra_bs = ra;
    end
    always @(posedge ck) begin : g_bs
        integer k_;
        for (k_ = 0; k_ < NG * 8; k_ = k_ + 1) bsk0[k_] <= (NB == 1) ? 1'b1 : (ra_bs[AW-1:10] == (B0 + k_ / 8));
    end
    wire [NG*8-1:0] bsk;
    if (RDL != 0) begin : g_bsl
        (* keep = "true" *) reg [NG*8-1:0] bsk1;
        always @(posedge ck) bsk1 <= bsk0;
        assign bsk = bsk1;
    end else begin : g_bs0
        assign bsk = bsk0;
    end
    integer k, g;
    reg [255:0] p_c;
    always @* begin
        p_c = 256'd0;
        for (k = 0; k < NG; k = k + 1)
            for (g = 0; g < 8; g = g + 1)
                p_c[32 * g +: 32] = p_c[32 * g +: 32] | (q[k][32 * g +: 32] & {32{bsk[8 * k + g]}});
    end
    if (POUT != 0) begin : g_po
        always @(posedge ck) p <= p_c;
    end else begin : g_pc
        always @* p = p_c;
    end
endmodule

// ===================================================================================================================
// dsdv_idx_tx_n32: tree transmit (child die).  Function, job word and fault codes = dsdv_idx_tx (dsdv_idx_tree.sv):
// CAPTURE every ingress beat of kind IK on vi (per lane cursor, part-0 scores held, part 1 writes the 16 scores masked
// by lane-valid at window (cursor >> 4) mod D); JOB = CTL beat on vo (kind 0, p[7:0] == UID, p[10:8] == 2): [22:21] L,
// [30:23] PT, [40:31] K, [60:41] HB, [68:61] OT, [84:69] DLY, [87:85] R, [99:88] SM; IDX words of tag OT on vo -> IDX
// buffer, DONE ends the input; lookup one selected position a cycle; group into 16-aligned windows (REBASE when the
// window is not the lane cursor, BEAT part 0 scores, part 1 {2, PT, last, lv}); output HDR first, then the beats, one a
// grid slot (first slot = CTL vo edge + 1 + DLY, pitch R, SM slots).  st: {fault cause [15:8], 4'b0, done, armed, busy,
// fault}.  MUT (bench negative controls only): 1 score of the neighbouring lane field, 2 the final BEAT without last,
// 3 the grid one pitch late, 4 capture without the lane-valid mask.
// ===================================================================================================================
module dsdv_idx_tx_n32 #(
    parameter integer V = 276,
    parameter integer IK = 4,
    parameter integer EK = 5,
    parameter integer UID = 8'h5C,
    parameter integer D = 8192,
    parameter integer IB = 64,
    parameter bit SRAM_MACRO = 0,
    parameter integer MUT = 0,
    parameter integer RDL = 0,      // STW-S81c-COLLA 10-22: score-store read capture at the macro pins (+1 lookup edge)
    parameter integer WDL = 0,      // score-store write landing per bank (+1 write edge)
    parameter integer WDC = 0,      // STW-S81c-COLLA2-TX 10-22: column-B copy of the score-store write port (0 cycles)
    parameter integer SCS = 0,      // STW-S81c-COLLA2-TX 10-22: grid-slot count compare carry-selected off slot_q (0 cycles)
    parameter integer RIL = 0,      // STW-S81c-COLLA2 10-22: score-store read issue landed at the macro pins (+1 lookup edge)
    parameter integer RHP = 0,      // STW-S81c-COLLA2 10-22: result-FIFO head prefetched into a register (0 cycles)
    parameter integer SPLIT = 0,    // STW-S81c-TOK4 10-22: score store as two bank groups (column A hardened child), 0 cycles
    // DIE-S81-51/RF-C RE-FORM 11-03 (OWNER TWO-STRIKES, registered faces, S81-056): FACE = 1 lands every vi / vo bit in its
    // own face flop (vi_f / vo_f: port -> flop, no logic) BEFORE the one-edge-early selects (n_p0w / n_octl / n_ep0, hsw,
    // shs, scl_*) and the pin registers vi_r / vo_r, which then load from vi_f / vo_f.  The whole core sees its inputs one
    // edge later: lo / st = the FACE 0 core's lo / st delayed by exactly +1 ck edge (bench_idx_tx_face.sh, bit-exact,
    // shifted).  FACE = 0 is the old form, unchanged.
    parameter integer FACE = 0,
    // S81-IDX-B 11-05 (OWNER 19:3x version B, safe by construction): FACE = 2 keeps the FACE 1 face flops at the pins and
    // re-times both face rows to the core (+1 edge in: vi_f -> vi_g (one full cycle of pure wire) -> core; +1 edge out:
    // lo_q / st_q -> lo_n (negedge lockup) -> lo_o (posedge, at the pin) -> port: the core -> late face-row crossing gets
    // half a cycle of hold and setup margin against clock skew).  lo / st = the FACE 1 core lo / st delayed by exactly
    // +2 ck edges (tb_dsdv_idx_tx_vb).
    // MLK = 1: every SRAM macro input (ce / addr / wd / mask of the score store and the IDX buffer) passes a
    // negative-edge lockup flop at the macro pins: the macro still samples at the same rising edge the value launched one
    // edge earlier (0 cycles, bit-exact), and the register -> macro hold check gets half a cycle of margin.
    parameter integer MLK = 0,
    // LKL = 1 (DIE-S81-51/CLK crossing table row 1, core->parent face): a NEGATIVE-level lockup latch (transparent while
    // ck is low) after each registered output flop drives the port, so the output changes half a cycle after the launch
    // edge (parent FF hold >= +179 ps est.).  0 cycles: the parent's capture edge sees the same value.
    parameter integer LKL = 0,
    // PDC = 1 (S81-IDX-B5 vG 11-06, OWNER safe form): the capture-select decode (c_v / c_p1 / c_sg / c_ty of vi_r[19:0]
    // and the lane one-hot scl_w) is registered one stage earlier from vi_p, on the same edge and the same reset leaf
    // rl[0] as vi_r[0]: per-lane cur load / increment flags and c_v && c_p1 (cap_unal) come straight from flops placed at
    // their consumers (vE: vi_r[0] -> 4 decode levels -> ~470 um -> cur[l] select, TT -29..-34 ps on 67 endpoints).
    // 0 cycles, bit-exact (PIN CYCLES 0).  PDC = 0 is the old form, unchanged.  PDC = 2: bench-only mutant (c_sg ignored).
    parameter integer PDC = 0
) (
    input  wire          ck,
    input  wire          rst,       // active low (as dsdv_idx_tx / the bk_sel rst_n)
    input  wire [V-1:0]  vi,        // tap: u_sel.vi_s (the vmux output)
    input  wire [V-1:0]  vo,        // tap: u_sel.vo_s
    output wire [V-1:0]  lo,        // tree link to the parent die
    output wire [15:0]   st
);
    reg [V-1:0] lo_q; reg [15:0] st_q;     // the registered output face (drives the ports; LKL: through the latch)
    localparam integer AW = $clog2(D), IW = $clog2(IB);
    localparam integer IBD = (IB < 1024) ? 1024 : IB, IBA = $clog2(IBD);

    // ------------------------------------------------------------------ reset forest (control / valid bits only)
    // rl[0] pins + lookup control (24), rl[1] job / staging control (19), rl[2] CTL copies + faults (23),
    // rl[3] output selects + lo[0] (25), rl[4] status (16).
    wire [6:0] rl;
    ot_rst_relay #(.REGIONS(7), .SYNC_STAGES(2), .TREE_STAGES(1)) u_rr (.clk(ck), .rst_n_in(rst), .rst_n(rl));

    // ------------------------------------------------------------------ pin registers
    // FACE: input face flops (vi_f[0] / vo_f[0] on the same reset leaf as vi_r[0] / vo_r[0])
    wire [V-1:0] vi_p, vo_p;
    generate if (FACE != 0) begin : g_face
        reg [V-1:0] vi_f, vo_f;
        always @(posedge ck or negedge rl[0])
            if (!rl[0]) begin vi_f[0] <= 1'b0; vo_f[0] <= 1'b0; end
            else begin vi_f[0] <= vi[0]; vo_f[0] <= vo[0]; end
        always @(posedge ck) begin vi_f[V-1:1] <= vi[V-1:1]; vo_f[V-1:1] <= vo[V-1:1]; end
        if (FACE >= 2) begin : g_fl
            // FACE 2: one rising-edge re-time stage, a full cycle of pure wire from the face row into the core (the
            // probe measured the N face rows ~100-200 ps LATER than the core: hold-safe direction, so no half-cycle leg).
            // No reset (rst is held >= 64 ck: vi_f[0] / vo_f[0] = 0 flushes through).
            reg [V-1:0] vi_g, vo_g;
            always @(posedge ck) begin vi_g <= vi_f; vo_g <= vo_f; end
            assign vi_p = vi_g; assign vo_p = vo_g;
        end else begin : g_fl0
            assign vi_p = vi_f; assign vo_p = vo_f;
        end
    end else begin : g_face0
        assign vi_p = vi; assign vo_p = vo;
    end endgenerate
    // rf1y: keep, so the 23 unread pin bits have a load in the raw netlist; synth_odb removes the unread flops and the face hook adds the capture flop
    (* keep *) reg [V-1:0] vi_r, vo_r;
    always @(posedge ck or negedge rl[0])
        if (!rl[0]) begin vi_r[0] <= 1'b0; vo_r[0] <= 1'b0; end
        else begin vi_r[0] <= vi_p[0]; vo_r[0] <= vo_p[0]; end
    always @(posedge ck) begin vi_r[V-1:1] <= vi_p[V-1:1]; vo_r[V-1:1] <= vo_p[V-1:1]; end

    // ------------------------------------------------------------------ one-edge-early selects from the pins (kept)
    wire       n_p0w  = vi_p[0] && vi_p[3:1] == 3'(IK) && !vi_p[6] && !vi_p[7];      // BEAT part 0 of kind IK
    wire       n_octl = vo_p[0] && vo_p[3:1] == 3'd0 && vo_p[28:21] == 8'(UID) && vo_p[31:29] == 3'd2;
    wire       n_ep0  = vo_p[0] && vo_p[3:1] == 3'(EK) && !vo_p[6];                 // egress part 0
    (* keep = "true" *) reg [63:0] hsw;      // [8 l + c]: hs[l][32 c +: 32] write enable
    (* keep = "true" *) reg [31:0] shs;      // [8 l + c]: lane l one-hot for m_wd[32 c +: 32]
    (* keep = "true" *) reg [3:0]  scl_m, scl_w;
    (* keep = "true" *) reg [15:0] eph;      // e_lo[32 c +: 32] load
    (* keep = "true" *) reg [17:0] okk;      // [16]: second sn copy (t/u census okk[12] 34 loads); [17]: nx_sm[5:0] (x census okk[14] 38)
         // the CTL (o_ctl) copies, see the job block
    always @(posedge ck) begin : g_pre
        integer l_, c_;
        for (l_ = 0; l_ < 4; l_ = l_ + 1) begin
            for (c_ = 0; c_ < 16; c_ = c_ + 1)
                hsw[16*l_+c_] <= n_p0w && vi_p[5:4] == 2'(l_);
            for(c_=0;c_<8;c_=c_+1)shs[8*l_+c_] <= vi_p[5:4] == 2'(l_);
            scl_m[l_] <= vi_p[5:4] == 2'(l_);
            scl_w[l_] <= vi_p[5:4] == 2'(l_);
        end
        eph <= {16{n_ep0}};
    end
    always @(posedge ck or negedge rl[2])
        if (!rl[2]) okk[15:0] <= 16'd0; else okk[15:0] <= {16{n_octl}};
    always @(posedge ck or negedge rl[3]) if (!rl[3]) okk[16] <= 1'b0; else okk[16] <= n_octl;   // own reset leaf (rl[2] at 33)
    always @(posedge ck or negedge rl[3]) if (!rl[3]) okk[17] <= 1'b0; else okk[17] <= n_octl;

    reg [7:0] fc_set, fc;

    // ------------------------------------------------------------------ capture
    wire        c_v  = vi_r[0] && vi_r[3:1] == 3'(IK);
    wire        c_p1 = vi_r[6], c_sg = vi_r[7];
    wire [3:0]  c_ty = vi_r[19:16];
    wire [3:0]  c_ld, c_inc;    // per-lane cur load / increment selects
    wire        c_vp1;          // c_v && c_p1
    generate if (PDC != 0) begin : g_pdc
        reg [3:0] ld_q, inc_q; reg vp1_q;
        wire       p_v  = vi_p[0] && vi_p[3:1] == 3'(IK);
        wire [3:0] p_ty = vi_p[19:16];
        always @(posedge ck or negedge rl[0])
            if (!rl[0]) begin ld_q <= 4'd0; inc_q <= 4'd0; vp1_q <= 1'b0; end
            else begin : g_pdcl
                integer l_;
                for (l_ = 0; l_ < 4; l_ = l_ + 1) begin
                    ld_q[l_]  <= vi_p[5:4] == 2'(l_) && p_v && !vi_p[6] && (PDC == 2 || vi_p[7]) && (p_ty == 4'd1 || p_ty == 4'd6);
                    inc_q[l_] <= vi_p[5:4] == 2'(l_) && p_v && vi_p[6];
                end
                vp1_q <= p_v && vi_p[6];
            end
        assign c_ld = ld_q; assign c_inc = inc_q; assign c_vp1 = vp1_q;
    end else begin : g_pdc0
        genvar gl;
        for (gl = 0; gl < 4; gl = gl + 1) begin : g_l
            assign c_ld[gl]  = scl_w[gl] && c_v && !c_p1 && c_sg && (c_ty == 4'd1 || c_ty == 4'd6);
            assign c_inc[gl] = scl_w[gl] && c_v && c_p1;
        end
        assign c_vp1 = c_v && c_p1;
    end endgenerate
    reg  [19:0] cur [0:3];
    reg  [255:0] hs [0:3];
    reg  [19:0] c_cur;
    integer li;
    always @* begin
        c_cur = 20'd0;
        for (li = 0; li < 4; li = li + 1) c_cur = c_cur | (cur[li] & {20{scl_m[li]}});
    end
    function automatic [255:0] lvmask(input [15:0] lv);
        integer i_; lvmask = 256'd0;
        for (i_ = 0; i_ < 16; i_ = i_ + 1) lvmask[16 * i_ +: 16] = {16{lv[i_]}};
    endfunction
    always @(posedge ck) begin : g_cap
        integer l_, c_;
        for (l_ = 0; l_ < 4; l_ = l_ + 1) begin
            if (c_ld[l_]) cur[l_] <= vi_r[39:20];
            else if (c_inc[l_]) cur[l_] <= c_cur + 20'd16;
            for(c_=0;c_<16;c_=c_+1)if(hsw[16*l_+c_])hs[l_][16*c_+:16]<=vi_r[20+16*c_+:16];
        end
    end
    // score-store write port: free-running data / address / mask (used only with m_we), m_we = a BEAT part 1
    reg         m_we; reg [AW-1:0] m_wa; reg [255:0] m_wd, m_wm;
    always @(posedge ck or negedge rl[0]) if (!rl[0]) m_we <= 1'b0; else m_we <= c_v && c_p1;
    reg  [255:0] m_wd_d;
    always @* begin : g_mwd
        integer l_, c_; reg [31:0] x_;
        for (c_ = 0; c_ < 8; c_ = c_ + 1) begin
            x_ = 32'd0;
            for (l_ = 0; l_ < 4; l_ = l_ + 1) x_ = x_ | (hs[l_][32 * c_ +: 32] & {32{shs[8 * l_ + c_]}});
            m_wd_d[32 * c_ +: 32] = x_;
        end
    end
    always @(posedge ck) begin : g_mw
        m_wa <= AW'(c_cur[19:4]);
        m_wm <= (MUT == 4) ? {256{1'b1}} : lvmask(vi_r[35:20]);
        m_wd <= m_wd_d;
    end
    // WDC: column-B write port = kept copies of m_we / m_wa / m_wd (same D, same reset, same edge)
    wire m_we_b; wire [AW-1:0] m_wa_b; wire [255:0] m_wd_b;
    generate if (WDC != 0) begin : g_wdc
        dsdv_tx_copy #(.W(1),.RESET(1),.ID(8100))u_we(.ck(ck),.rn(rl[0]),.d(c_v && c_p1),.q(m_we_b));
        dsdv_tx_copy #(.W(AW),.ID(8101))u_wa(.ck(ck),.rn(1'b1),.d(AW'(c_cur[19:4])),.q(m_wa_b));
        dsdv_tx_copy #(.W(256),.ID(8102))u_wd(.ck(ck),.rn(1'b1),.d(m_wd_d),.q(m_wd_b));
    end else begin : g_wdc0
        assign m_we_b = m_we; assign m_wa_b = m_wa; assign m_wd_b = m_wd;
    end endgenerate
    wire cap_unal = c_vp1 && c_cur[3:0] != 4'd0;

    // ------------------------------------------------------------------ job fields (CTL on vo), kept-copy enables
    wire         o_v  = vo_r[0];
    wire [185:0] cp   = vo_r[21 +: 186];
    wire         o_eg = o_v && vo_r[3:1] == 3'(EK);
    reg  [1:0]  j_l; reg [7:0] j_pt, j_ot; reg [9:0] j_k; reg [19:0] j_hb; reg [15:0] j_dly; reg [2:0] j_r; reg [11:0] j_sm;
    always @(posedge ck) begin
        if(okk[0])begin j_l<=cp[22:21];j_pt<=cp[30:23];end
        if(okk[1])begin j_k<=cp[40:31];j_r<=cp[87:85];end
        if(okk[2])j_hb[9:0]<=cp[50:41];
        if(okk[3])j_hb[19:10]<=cp[60:51];
        if(okk[4])j_ot<=cp[68:61];
        if(okk[5])j_sm<=cp[99:88];
        if(okk[6])j_dly<=cp[84:69];
    end

    // ------------------------------------------------------------------ egress capture -> IDX buffer
    reg  [255:0] e_lo;
    always @(posedge ck) begin : g_elo
        integer c_;
        for(c_=0;c_<16;c_=c_+1)if(eph[c_])e_lo[16*c_+:16]<=vo_r[20+16*c_+:16];
    end
    reg          armed, busy, done, in_end, e_h;
    wire [511:0] e_w    = {vo_r[275:20], e_lo};
    wire         e_cpl  = o_eg && vo_r[6] && e_h;
    wire         e_mine = e_w[507:500] == j_ot;
    reg  [IW:0]  ib_w, ib_r;
    wire         ib_push = armed && e_cpl && e_mine && e_w[511:508] == 4'd3;
    wire         ib_re;
    wire [511:0] ib_q;
    dsdv_idx_txm #(.D(IBD), .SRAM_MACRO(SRAM_MACRO), .MLK(MLK)) u_ib0 (.ck(ck), .re(ib_re), .ra(IBA'(ib_r[IW-1:0])),
        .rd(ib_q[255:0]), .we(ib_push), .wa(IBA'(ib_w[IW-1:0])), .wd(e_w[255:0]), .wm({256{1'b1}}));
    dsdv_idx_txm #(.D(IBD), .SRAM_MACRO(SRAM_MACRO), .MLK(MLK)) u_ib1 (.ck(ck), .re(ib_re), .ra(IBA'(ib_r[IW-1:0])),
        .rd(ib_q[511:256]), .we(ib_push), .wa(IBA'(ib_w[IW-1:0])), .wd(e_w[511:256]), .wm({256{1'b1}}));

    // ------------------------------------------------------------------ lookup
    reg  [1:0]  fw;
    (* keep = "true" *) reg [19:0]fwk;        // fw[1] copies: iw[32 c +: 32] load
    wire fw_ctl,fw_lvl;
    dsdv_tx_copy #(.W(1),.RESET(1),.ID(2000))u_fwc(.ck(ck),.rn(rl[0]),.d(fw[0]),.q(fw_ctl));
    dsdv_tx_copy #(.W(1),.RESET(1),.ID(2001))u_fwl(.ck(ck),.rn(rl[0]),.d(fw[0]),.q(fw_lvl));
    reg         iw_v;
    assign      ib_re = !iw_v && fw == 2'b00 && ib_r != ib_w && armed;
    reg  [319:0] iw;                          // 16 x 20-b selected positions (bits [335:320] = lv go to lvl)
    reg  [15:0] lvl;
    reg [15:0] lvl_next;
    reg  [3:0]  rq_n;
    wire        rq_room = rq_n < 4'd5;
    reg  [3:0]  ne; reg ne_v;
    integer bi_;
    always @* begin
        ne = 4'd0; ne_v = 1'b0;
        for (bi_ = 15; bi_ >= 0; bi_ = bi_ - 1) if (lvl[bi_]) begin ne = 4'(bi_); ne_v = 1'b1; end
    end
    wire[19:0]ne_idx,ne_mem_idx;
    dsdv_tx_priority_mux #(.W(10),.OFF(0),.ID(6100))u_pix0(.ck(ck),.lvl_next(lvl_next),.iw(iw),.q(ne_idx[9:0]));
    dsdv_tx_priority_mux #(.W(10),.OFF(10),.ID(6101))u_pix1(.ck(ck),.lvl_next(lvl_next),.iw(iw),.q(ne_idx[19:10]));
    dsdv_tx_priority_mux #(.W(8),.OFF(4),.ID(6102))u_pim0(.ck(ck),.lvl_next(lvl_next),.iw(iw),.q(ne_mem_idx[11:4]));
    dsdv_tx_priority_mux #(.W(8),.OFF(12),.ID(6103))u_pim1(.ck(ck),.lvl_next(lvl_next),.iw(iw),.q(ne_mem_idx[19:12]));
    assign ne_mem_idx[3:0]=4'd0; // not consumed by score-memory address
    wire lk_go=iw_v&&ne_v&&rq_room;
    always @* begin
        lvl_next=fw_lvl?ib_q[335:320]:lvl;
        if(lk_go)lvl_next[ne]=1'b0;
    end
    wire [255:0] m_rd;
    dsdv_idx_txm_n32 #(.D(D), .SRAM_MACRO(SRAM_MACRO), .RDL(RDL), .WDL(WDL), .WDC(WDC), .RIL(RIL), .RIL_MUT(MUT == 5), .SPLIT(SPLIT), .MLK(MLK)) u_sm (.ck(ck), .re(lk_go), .ra(AW'(ne_mem_idx[19:4])), .rd(m_rd),
        .we(m_we), .wa(m_wa), .wd(m_wd), .wm(m_wm),.wm_next((MUT==4)?16'hffff:vi_r[35:20]),
        .we_b(m_we_b), .wa_b(m_wa_b), .wd_b(m_wd_b));
    localparam integer LP = 2 + ((RDL != 0) ? 1 : 0) + ((RIL != 0) ? 1 : 0);   // lookup pipe: issue -> rd valid
    reg  [LP-1:0] lp_v; reg [19:0] lp_i [0:LP-1];
    reg  [35:0] rf [0:7];
    reg  [2:0]  rf_w, rf_r; reg [3:0] rf_n;
    wire [3:0]  sel_f = (MUT == 1) ? lp_i[LP-1][3:0] + 4'd1 : lp_i[LP-1][3:0];
    // STW-S81c-TOK4 10-22 (x gate native census: lp_i[LP-1][3:0] drove the 16-way decode, 80..125 loads): with RIL the
    // beat select is a REGISTERED one-hot formed from lp_i[LP-2] on the same edge that loads lp_i[LP-1] (0 cycles, each
    // bit 16 loads).
    wire [3:0]  sel_p = (MUT == 1) ? lp_i[LP-2][3:0] + 4'd1 : lp_i[LP-2][3:0];
    (* keep = "true" *) reg [15:0] sel_oh;
    always @(posedge ck) sel_oh <= 16'd1 << sel_p;
    reg  [15:0] lk_s;
    always @* begin
        lk_s = 16'd0;
        for (bi_ = 0; bi_ < 16; bi_ = bi_ + 1)
            lk_s = lk_s | (m_rd[16 * bi_ +: 16] & {16{(RIL != 0) ? sel_oh[bi_] : sel_f == 4'(bi_)}});
    end
    wire        rf_pop;
    wire        rf_pop_r;               // read-select copy feed (second pop predicate instance)
    wire        lk_idle = !iw_v && fw == 2'b00 && lp_v == '0 && ib_r == ib_w;
    always @(posedge ck or negedge rl[0])
        if (!rl[0]) begin
            fw <= 2'b00; iw_v <= 1'b0; lp_v <= '0; rf_w <= 3'd0; rf_r <= 3'd0; rf_n <= 4'd0; ib_r <= '0;
        end else begin
            fw <= {fw[0], ib_re};
            if (ib_re) ib_r <= ib_r + 1'b1;
            if (fw_ctl) iw_v <= 1'b1;
            if (lk_go && (lvl & ~(16'd1 << ne)) == 16'd0) iw_v <= 1'b0;
            if (iw_v && !ne_v) iw_v <= 1'b0;
            lp_v <= LP'({lp_v, lk_go});
            if (lp_v[LP-1]) rf_w <= rf_w + 1'b1;
            if (rf_pop) rf_r <= rf_r + 1'b1;
            rf_n <= rf_n + (lp_v[LP-1] ? 4'd1 : 4'd0) - (rf_pop ? 4'd1 : 4'd0);
        end
    always @(posedge ck) begin : g_lk
        integer c_;
        fwk <= {20{fw[0]}};
        for(c_=0;c_<20;c_=c_+1)if(fwk[c_])iw[16*c_+:16]<=ib_q[16*c_+:16];
        lvl<=lvl_next;
        lp_i[0] <= ne_idx; for (c_ = 1; c_ < LP; c_ = c_ + 1) lp_i[c_] <= lp_i[c_ - 1];

    end
    always @* begin : g_rqn
        integer q_; rq_n = rf_n;
        for (q_ = 0; q_ < LP; q_ = q_ + 1) rq_n = rq_n + 4'(lp_v[q_]);
    end

    // ------------------------------------------------------------------ window store (2 buffers) + beat descriptor
    reg         wv;                          // a window is open (in buffer act)
    reg         act;                         // buffer of the open window
    reg  [15:0] w0c_h;                       // the open window's base, 16-aligned: no state for the zero low bits (LEC: unreset constants)
    wire [19:0] w0c = {w0c_h, 4'd0};
    wire [19:0] w0b [0:1]; wire [15:0] wlvb [0:1]; wire [255:0] wscb [0:1];
    reg  [19:0] lcur;                        // the parent lane's cursor
    reg  [2:0]  bq_n;                        // beats left in the descriptor
    reg  [1:0]  bix;                         // next beat index of the descriptor
    reg         d_h, d_buf, d_rb, d_em, d_last;   // descriptor: HDR / buffer / REBASE first / empty / last
    reg         hdr_q, fin;
    reg  [15:0] tc; reg [2:0] rc; reg [11:0] sn;
    reg         slot_q;                      // = the grid slot of this cycle (precomputed from the next state)
    wire[35:0]rh;
    wire[2:0]rf_read_next=rf_r+3'(rf_pop_r),rf_write_next=rf_w+3'(lp_v[LP-1]);
    wire rf_pop_h;                      // RHP: third pop predicate instance (head select of fields 5..8)
    wire rf_pop_k;                      // RIL: fourth pop predicate instance (head select of fields 6..8)
    wire [71:0] rf_go;                  // RHP: entry a field c write enable of this edge (the g_rf_write go copies)
    generate for(genvar c=0;c<9;c=c+1)begin:g_rf_read
        wire[2:0]sel;
        dsdv_tx_copy #(.W(3),.RESET(1),.ID(3000+c))u(.ck(ck),.rn(rl[5+(c>=5)]),.d(rf_read_next),.q(sel));
        if (RHP == 0) begin : g_comb
            reg[3:0]part;
            always @*begin part=0;for(integer a=0;a<8;a=a+1)part=part|(rf[a][4*c+:4]&{4{sel==3'(a)}});end
            assign rh[4*c+:4]=part;
        end else begin : g_pf
            // STW-S81c-COLLA2 10-22 (TX v/w REJECTED: reg->reg -164.6 on the 16-level sel -> rf read mux -> r_in compare
            // -> pop -> next state -> srb stage): the head rh = rf[sel] after every edge is REGISTERED.  In the cycle
            // before, both candidates rf'[sel] and rf'[sel + 1] are formed (rf' = rf with this edge's write go/data
            // bypassed in) and the pop of this cycle (sel' = sel + pop) only selects: rh_q == rf'[sel'] == the old
            // combinational rh after the edge -> same values at the same edges (0 cycles).
            wire[2:0]sel1;
            dsdv_tx_copy #(.W(3),.RESET(1),.ID(3100+c))u1(.ck(ck),.rn(rl[5+(c>=5)]),.d(rf_read_next+3'd1),.q(sel1));
            wire[35:0]wdat={lp_i[LP-1],lk_s};
            reg[3:0]c0,c1;
            always @*begin
                c0=0;c1=0;
                for(integer a=0;a<8;a=a+1)begin
                    c0=c0|((rf_go[a*9+c]?wdat[4*c+:4]:rf[a][4*c+:4])&{4{sel==3'(a)}});
                    c1=c1|((rf_go[a*9+c]?wdat[4*c+:4]:rf[a][4*c+:4])&{4{sel1==3'(a)}});
                end
            end
            (* keep = "true" *) reg[3:0]hq;
            // RIL (x gate census u_popb 52 loads): fields 0..2 popb, 3..5 poph, 6..8 popk
            wire pp = (RIL != 0) ? ((c<3)?rf_pop_r:(c<6)?rf_pop_h:rf_pop_k) : ((c<5)?rf_pop_r:rf_pop_h);
            always @(posedge ck) hq <= (MUT != 6 && pp) ? c1 : c0;   // MUT 6: prefetch ignores the pop
            assign rh[4*c+:4]=hq;
        end
    end
    for(genvar a=0;a<8;a=a+1)begin:g_rf_write
        for(genvar c=0;c<9;c=c+1)begin:g_field
            wire go;
            dsdv_tx_copy #(.W(1),.ID(4000+a*9+c))u(.ck(ck),.rn(1'b1),.d(lp_v[LP-2]&&(rf_write_next==3'(a))),.q(go));
            assign rf_go[a*9+c]=go;
            wire[35:0]data={lp_i[LP-1],lk_s};
            always @(posedge ck)if(go)rf[a][4*c+:4]<=data[4*c+:4];
        end
    end endgenerate
    wire [19:0] r_i  = rh[35:16];
    wire        r_in = wv && r_i[19:4] == w0c[19:4];
    wire        pop  = slot_q && bq_n != 3'd0;
    wire        flush_ok = (bq_n == 3'd0 && !pop) || (bq_n == 3'd1 && pop);
    dsdv_tx_pop_pred #(.ID(7000)) u_popa (.any(rf_n != 4'd0), .armed(armed), .hdr_q(hdr_q), .fin(fin), .wv(wv), .r_in(r_in),
        .flush_ok(flush_ok), .pop(rf_pop));
    dsdv_tx_pop_pred #(.ID(7001)) u_popb (.any(rf_n != 4'd0), .armed(armed), .hdr_q(hdr_q), .fin(fin), .wv(wv), .r_in(r_in),
        .flush_ok(flush_ok), .pop(rf_pop_r));
    generate if (RHP != 0) begin : g_poph
        dsdv_tx_pop_pred #(.ID(7002)) u_poph (.any(rf_n != 4'd0), .armed(armed), .hdr_q(hdr_q), .fin(fin), .wv(wv), .r_in(r_in),
            .flush_ok(flush_ok), .pop(rf_pop_h));
    end else begin : g_poph0
        assign rf_pop_h = rf_pop_r;
    end endgenerate
    generate if (RHP != 0 && RIL != 0) begin : g_popk
        dsdv_tx_pop_pred #(.ID(7003)) u_popk (.any(rf_n != 4'd0), .armed(armed), .hdr_q(hdr_q), .fin(fin), .wv(wv), .r_in(r_in),
            .flush_ok(flush_ok), .pop(rf_pop_k));
    end else begin : g_popk0
        assign rf_pop_k = rf_pop_h;
    end endgenerate
    wire        in_done = in_end && lk_idle && rf_n == 4'd0;
    wire        fl  = armed && hdr_q && !fin && flush_ok && ((rf_pop && wv && !r_in) || (in_done && rf_n == 4'd0));
    wire        o_ctl_c = okk[7];            // control copy
    wire        o_ctl_t = okk[10];            // tc / rc / sn copy
    wire        o_ctl_j = okk[13];            // next-state job-field copy
    wire ct_tick_pred,ct_delay_hi,hdr_lcur;
    dsdv_tx_copy #(.W(1),.RESET(1),.ID(6010))u_ctp(.ck(ck),.rn(rl[6]),.d(n_octl),.q(ct_tick_pred));
    dsdv_tx_copy #(.W(1),.RESET(1),.ID(6011))u_cdh(.ck(ck),.rn(rl[6]),.d(n_octl),.q(ct_delay_hi));
    dsdv_tx_copy #(.W(1),.RESET(1),.ID(6012))u_hlc(.ck(ck),.rn(rl[6]),.d(nx_hdr_q),.q(hdr_lcur));
    wire ct_tick_lo;                    // RIL (x census u_ctp 34 loads): nx_tc_pred[7:0] clear copy
    dsdv_tx_copy #(.W(1),.RESET(1),.ID(6013))u_ctq(.ck(ck),.rn(rl[6]),.d(n_octl),.q(ct_tick_lo));
    wire [15:0] nx_tc_inc = (armed&&tc!=16'hffff)?tc+16'd1:tc;
    wire [15:0] nx_tc_pred = {ct_tick_pred ? 8'd0 : nx_tc_inc[15:8], ((RIL != 0) ? ct_tick_lo : ct_tick_pred) ? 8'd0 : nx_tc_inc[7:0]};
    wire fl_lcur = armed&&hdr_lcur&&!fin&&flush_ok&&
        ((rf_pop&&wv&&!r_in)||(in_done&&rf_n==4'd0));
    wire [19:0] nx_lcur_private = (armed&&!hdr_lcur&&!okk[8]) ? j_hb :
        ((fl_lcur&&wv)?w0c+20'd16:lcur);
    wire        g_on = armed && tc >= j_dly + ((MUT == 3) ? 16'(j_r) : 16'd0);
    wire        lastf = in_done && rf_n == 4'd0 && (MUT != 2);
    wire        nb_t = wv ? ~act : act;      // buffer a new window opens in
    // next state (mirrors dsdv_idx_tx's update order exactly)
    reg         nx_armed, nx_busy, nx_done, nx_in_end, nx_wv, nx_act, nx_hdr_q, nx_fin, nx_slot;
    reg  [15:0] nx_tc; reg [2:0] nx_rc; reg [11:0] nx_sn; reg [2:0] nx_bq_n; reg [1:0] nx_bix;
    reg         nx_d_h, nx_d_buf, nx_d_rb, nx_d_em, nx_d_last; reg [19:0] nx_lcur, nx_w0c;
    reg  [15:0] nx_dly; reg [11:0] nx_sm; reg [2:0] nx_r;
    reg  [11:0] sn_i, sn_h; reg sn_inc, nx_snlt;
    always @* begin
        nx_armed = armed; nx_busy = busy; nx_done = done; nx_in_end = in_end; nx_wv = wv; nx_act = act;
        nx_hdr_q = hdr_q; nx_fin = fin; nx_tc = tc; nx_rc = rc; nx_sn = sn; nx_bq_n = bq_n; nx_bix = bix;
        nx_d_h = d_h; nx_d_buf = d_buf; nx_d_rb = d_rb; nx_d_em = d_em; nx_d_last = d_last; nx_lcur = lcur; nx_w0c = w0c;
        if (armed && e_cpl && e_mine && e_w[511:508] == 4'd4) nx_in_end = 1'b1;
        if (o_ctl_c) begin
            nx_armed = 1'b1; nx_busy = 1'b1; nx_done = 1'b0; nx_in_end = 1'b0; nx_wv = 1'b0; nx_fin = 1'b0; nx_hdr_q = 1'b0;
        end
        if(okk[10])nx_tc=0;else if(armed&&tc!=16'hffff)nx_tc=tc+16'd1;
        if(okk[11])nx_rc=0;else if(armed&&g_on&&!done)nx_rc=(rc==0)?j_r-3'd1:rc-3'd1;
        begin
            // SCS: both candidates (sn + 1 / sn, same okk clears) and their compares against nx_sm are formed off
            // slot_q; slot_q only selects (same values as the plain form below)
            sn_i=sn+12'd1; sn_h=sn;
            if(okk[12])begin sn_i[5:0]=6'd0; sn_h[5:0]=6'd0; end
            if(okk[16])begin sn_i[11:6]=6'd0; sn_h[11:6]=6'd0; end
            sn_inc=armed&&g_on&&!done&&slot_q;
            nx_sn=sn_inc?sn_i:sn_h;
        end
        // staging: HDR first, else pop / flush
        if (armed && !hdr_q && !okk[8]) begin
            nx_d_h = 1'b1; nx_bq_n = 3'd1; nx_bix = 2'd0; nx_hdr_q = 1'b1; nx_lcur = j_hb;
        end else begin
            if (pop) begin nx_bq_n = bq_n - 3'd1; nx_bix = bix + 2'd1; end
            if (fl) begin
                nx_d_h = 1'b0; nx_d_buf = act; nx_d_em = !wv; nx_d_rb = wv && w0c != lcur; nx_d_last = lastf; nx_bix = 2'd0;
                nx_bq_n = (wv && w0c != lcur) ? 3'd3 : 3'd2;
                if (wv) nx_lcur = w0c + 20'd16;
                if (in_done && rf_n == 4'd0) nx_fin = 1'b1;
            end
        end
        // window open
        if (rf_pop && !r_in) begin nx_wv = 1'b1; nx_w0c = {r_i[19:4], 4'd0}; nx_act = nb_t; end
        if (fin && bq_n == 3'd0 && armed && !done) begin nx_done = 1'b1; nx_busy = 1'b0; end
        // the next cycle's grid slot
        nx_dly = {ct_delay_hi?cp[84:77]:j_dly[15:8],okk[13]?cp[76:69]:j_dly[7:0]}; nx_sm = {okk[14] ? cp[99:94] : j_sm[11:6], ((RIL != 0) ? okk[17] : okk[14]) ? cp[93:88] : j_sm[5:0]}; nx_r = okk[15] ? cp[87:85] : j_r;
        nx_snlt = (SCS != 0) ? (sn_inc ? (sn_i < nx_sm) : (sn_h < nx_sm)) : (nx_sn < nx_sm);
        nx_slot = nx_armed && nx_tc_pred >= nx_dly + ((MUT == 3) ? 16'(nx_r) : 16'd0) && nx_rc == 3'd0 && nx_snlt && !nx_done;
    end
    always @(posedge ck or negedge rl[1])
        if (!rl[1]) begin
            armed <= 1'b0; busy <= 1'b0; done <= 1'b0; in_end <= 1'b0; e_h <= 1'b0; ib_w <= '0; wv <= 1'b0;
            hdr_q <= 1'b0; fin <= 1'b0; bq_n <= 3'd0; slot_q <= 1'b0;
        end else begin
            armed <= nx_armed; busy <= nx_busy; done <= nx_done; in_end <= nx_in_end; wv <= nx_wv;
            hdr_q <= nx_hdr_q; fin <= nx_fin; bq_n <= nx_bq_n; slot_q <= nx_slot;
            if (o_eg && !vo_r[6]) e_h <= 1'b1;
            else if (o_eg && vo_r[6]) e_h <= 1'b0;
            if (ib_push) ib_w <= ib_w + 1'b1;
        end
    always @(posedge ck) begin
        act <= nx_act; w0c_h <= nx_w0c[19:4]; tc <= nx_tc; rc <= nx_rc; sn <= nx_sn; bix <= nx_bix; lcur <= nx_lcur_private;
        d_h <= nx_d_h; d_buf <= nx_d_buf; d_rb <= nx_d_rb; d_em <= nx_d_em; d_last <= nx_d_last;
    end
    // window buffers: field f of buffer b written with the result score when the result lands in b
    wire        t_acc0  = rf_pop && r_in && !act,  t_acc1  = rf_pop && r_in && act;
    wire        t_open0 = rf_pop && !r_in && !nb_t, t_open1 = rf_pop && !r_in && nb_t;
    wire [15:0] r_oh = 16'd1 << r_i[3:0];
    generate for(genvar b=0;b<2;b=b+1)begin:g_window_score
        wire accept=(b==0)?(t_acc0||t_open0):(t_acc1||t_open1);
        for(genvar f=0;f<16;f=f+1)begin:g_field
            wire en;
            dsdv_tx_score_enable #(.ID(16*b+f))u_enable(.accept(accept),.onehot(r_oh[f]),.en(en));
            dsdv_tx_score_field #(.ID(16*b+f))u_field(.ck(ck),.en(en),.d(rh[15:0]),.q(wscb[b][16*f+:16]));
        end
        wire acc=(b==0)?t_acc0:t_acc1;
        for(genvar f=0;f<4;f=f+1)begin:g_valid
            wire open;
            dsdv_tx_open_enable #(.BANK(b),.ID(4*b+f))u_enable(.pop(rf_pop),.inwin(r_in),.target(nb_t),.en(open));
            dsdv_tx_window_valid #(.ID(4*b+f))u(.ck(ck),.open(open),.acc(acc),.mask(r_oh[4*f+:4]),.q(wlvb[b][4*f+:4]));
        end
        wire[19:0]base={r_i[19:4],4'd0};
        for(genvar f=0;f<2;f=f+1)begin:g_addr
            wire open;
            dsdv_tx_open_enable #(.BANK(b),.ID(100+2*b+f))u_enable(.pop(rf_pop),.inwin(r_in),.target(nb_t),.en(open));
            dsdv_tx_window_addr #(.ID(2*b+f))u(.ck(ck),.open(open),.d(base[10*f+:10]),.q(w0b[b][10*f+:10]));
        end
    end endgenerate

    // ------------------------------------------------------------------ output: registered kept selects -> lo
    // beat type of descriptor (h, rb, ix): HDR | REBASE (rb, 0) | BEAT part 0 (rb ? 1 : 0) | BEAT part 1 (rb ? 2 : 1)
    wire        nx_pop = nx_slot && nx_bq_n != 3'd0;
    wire        nx_isr  = !nx_d_h && nx_d_rb && nx_bix == 2'd0;
    wire        nx_isb0 = !nx_d_h && (nx_d_rb ? nx_bix == 2'd1 : nx_bix == 2'd0);
    wire        nx_isb1 = !nx_d_h && (nx_d_rb ? nx_bix == 2'd2 : nx_bix == 2'd1);
    (* keep = "true" *) reg [15:0] sb0;      // [8 b + c]: BEAT part-0 scores of buffer b, bits [32 c +: 32]
    (* keep = "true" *) reg [1:0]  srb, sb1; // REBASE base / part-1 lane-valid of buffer b
    (* keep = "true" *) reg        s_b0, s_b1, s_h, s_p;   // any part 0 / any part 1 / HDR / any beat
    always @(posedge ck or negedge rl[3])
        if (!rl[3]) begin sb0 <= 16'd0; srb <= 2'd0; sb1 <= 2'd0; s_b0 <= 1'b0; s_b1 <= 1'b0; s_h <= 1'b0; s_p <= 1'b0; lo_q[0] <= 1'b0; end
        else begin : g_sel
            integer b_, c_;
            for (b_ = 0; b_ < 2; b_ = b_ + 1) begin
                for (c_ = 0; c_ < 8; c_ = c_ + 1) sb0[8 * b_ + c_] <= nx_pop && nx_isb0 && !nx_d_em && nx_d_buf == b_[0];
                srb[b_] <= nx_pop && nx_isr && nx_d_buf == b_[0];
                sb1[b_] <= nx_pop && nx_isb1 && !nx_d_em && nx_d_buf == b_[0];
            end
            s_b0 <= nx_pop && nx_isb0; s_b1 <= nx_pop && nx_isb1; s_h <= nx_pop && nx_d_h; s_p <= nx_pop;
            lo_q[0] <= s_p;
        end
    wire s_h_data;
    dsdv_tx_copy #(.W(1),.RESET(1),.ID(5000))u_shd(.ck(ck),.rn(rl[3]),.d(nx_pop&&nx_d_h),.q(s_h_data));
    wire [255:0] wmk0 = wscb[0] & lvmask(wlvb[0]), wmk1 = wscb[1] & lvmask(wlvb[1]);   // stale fields masked
    always @(posedge ck) begin : g_lo
        integer c_;
        reg [255:0] dd; reg [11:0] tt;
        dd = {224'd0, {32{s_h_data}} & {j_l, j_k, j_hb}};                          // HDR {L, K, HB}
        dd[255:252] = dd[255:252] | ({4{s_b1}} & 4'd2);                       // part 1 {2, PT, 0, last, lv}
        dd[251:244] = dd[251:244] | ({8{s_b1}} & j_pt);
        dd[16]      = dd[16] | (s_b1 && d_last);
        dd[19:0]    = dd[19:0] | ({20{srb[0]}} & w0b[0]) | ({20{srb[1]}} & w0b[1]);   // REBASE {0, base}
        dd[15:0]    = dd[15:0] | ({16{sb1[0]}} & wlvb[0]) | ({16{sb1[1]}} & wlvb[1]);
        for (c_ = 0; c_ < 8; c_ = c_ + 1)                                      // part 0 scores
            dd[32 * c_ +: 32] = dd[32 * c_ +: 32] | ({32{sb0[c_]}} & wmk0[32 * c_ +: 32]) | ({32{sb0[8 + c_]}} & wmk1[32 * c_ +: 32]);
        tt = s_h ? {4'd1, j_pt} : (srb != 2'd0) ? {4'd6, j_pt} : s_b0 ? {4'd2, j_pt} : 12'd0;
        lo_q[V-1:1] <= {dd, tt, s_h || srb != 2'd0, s_b1, {2{s_p}} & j_l, {3{s_p}} & 3'(IK)};
    end

    // ------------------------------------------------------------------ faults / status
    always @(posedge ck or negedge rl[2])
        if (!rl[2]) begin fc_set <= 8'd0; fc <= 8'd0; end
        else begin
            fc_set <= 8'd0;
            if (o_eg && vo_r[6] && !e_h) fc_set[0] <= 1'b1;                           // part 1 without part 0
            if (ib_push && (ib_w - ib_r) == (IW + 1)'(IB)) fc_set[1] <= 1'b1;          // IDX buffer overflow
            if (okk[9] && busy) fc_set[2] <= 1'b1;                                     // a job while one is active
            if (okk[9] && (cp[87:85] == 3'd0 || cp[20:16] < 5'd8)) fc_set[3] <= 1'b1;
            if (rf_pop && !r_in && wv && r_i[19:4] < w0c[19:4]) fc_set[4] <= 1'b1;     // selection not ascending
            if (armed && !done && sn == j_sm && g_on) fc_set[5] <= 1'b1;               // grid exhausted, job not done
            if (cap_unal) fc_set[6] <= 1'b1;
            if (rf_n == 4'd8 && lp_v[LP-1] && !rf_pop) fc_set[7] <= 1'b1;
            fc <= fc | fc_set;
        end
    always @(posedge ck or negedge rl[4])
        if (!rl[4]) st_q <= 16'd0;
        else st_q <= {fc, 4'b0, done, armed, busy, fc != 8'd0};
    // FACE 2: lo_q / st_q -> negedge lockup -> posedge face flop at the pin (+1 edge, no reset: see g_fl)
    wire [V-1:0] lo_x; wire [15:0] st_x;
    generate if (FACE >= 2) begin : g_fo
        reg [V-1:0] lo_n, lo_o; reg [15:0] st_n, st_o;
        always @(negedge ck) begin lo_n <= lo_q; st_n <= st_q; end
        always @(posedge ck) begin lo_o <= lo_n; st_o <= st_n; end
        assign lo_x = lo_o; assign st_x = st_o;
    end else begin : g_fo0
        assign lo_x = lo_q; assign st_x = st_q;
    end endgenerate
    // output face: flop -> port (LKL: flop -> negative-level lockup latch -> port; no other logic)
    generate if (LKL != 0) begin : g_lkl
        reg [V-1:0] lo_l; reg [15:0] st_l;
        always @* if (!ck) begin lo_l = lo_x; st_l = st_x; end
        assign lo = lo_l; assign st = st_l;
    end else begin : g_lkl0
        assign lo = lo_x; assign st = st_x;
    end endgenerate
endmodule

// ===================================================================================================================
// S81/H23 (2026-10-24, COORD H3, attn.gather): dsdv_bk_selids, the on-die SEL_IDS ENCODER of the final top-k (bk_sel
// leg).  Taps u_sel.vo_s exactly as the tree transmitter does (same block, same clock): the IDX words of the selector's
// egress (kind EK, part 0 + part 1, 512-b word {type 3 [511:508], tag [507:500], lv [335:320], 16 x 20-b ascending
// positions [319:0]}) whose tag is the armed job's OT.  JOB = CTL beat on vo_s (kind 0, p[7:0] == UID, p[10:8] == 3):
// [40:31] K (ranks of the selection, 1..512), [68:61] OT, [72:69] mask (SEL_IDS header mask; bit 0 = the svc
// attention share).  Each index word -> 2 relay beats north on vo_n (the rung to seqhost, xtier__bk_sel__seqhost),
// back to back, 2 edges after its part 1 is at u_sel.vo_s:
//   [0] 1, [3:1] 0 (CTL kind), [8:4] 0, [12:9] 4'hB, [20:13] 8'hA5 (relay marker: a real CTL beat has 0 there),
//   [21 + 21 e +: 21] id of rank s_first + 8 part + e (the position, zero-extended; 0 past s_cnt), [189] part,
//   [199:190] s_first (ranks before this word in the job), [204:200] s_cnt = popcount(lv) (lv must be a prefix),
//   [208:205] mask, [275:209] 0.
// (svc_att SEL_IDS ids ARE the compressed positions: toksim_gath_vectors.py sel.hex = attn.idx.topk_final.)
// The job ends when K ranks are sent.  No buffer SRAM: a word's 2 beats leave before the next word's part 1 can land
// (the egress is >= 2 beats a word), so the IDX buffer of the tx is not needed and the closed tx core is unchanged.
// Sticky faults (st[0]): lv not a prefix, ranks past K, a job CTL while a job is open.  Reset: control / valid flops.
// MUT (bench only): 1 = s_first not advanced (every word ranks from 0), 2 = id of lane e + 1.
// ===================================================================================================================
module dsdv_bk_selids #(
    parameter integer V   = 276,
    parameter integer EK  = 5,
    parameter integer UID = 8'h5C,
    parameter integer MUT = 0
) (
    input  wire          ck,
    input  wire          rst,       // active low
    input  wire [V-1:0]  vo,        // tap: u_sel.vo_s
    output reg  [V-1:0]  o,         // relay beat (0 = idle)
    output reg           fault
);
    reg [V-1:0] vr;
    always @(posedge ck or negedge rst) if (!rst) vr[0] <= 1'b0; else vr[0] <= vo[0];
    always @(posedge ck) vr[V-1:1] <= vo[V-1:1];
    wire [185:0] cp = vr[21 +: 186];
`ifdef OT_BKSEL_IDSP
    // S81-BKSEL-IDSP 12-25 (opt-in, 0 cycles): the beat decode is registered from vo beside vr, on the same edge and the same reset
    // as vr[0], so jctl / eg_l / eg_h / hit / nz / gt equal the decode of vr every cycle and wv is a 3-input AND.
    // Routed bk_sel__t2 (bec3c91a): cnt / armed / vr -> decode -> 276 o bits and 256 lo enables, 19-24 points, TT -268.05.
    // hit compares with the ot of the NEXT cycle (ot loads only on jctl).
    reg jctl, eg_l, eg_h, hit, nz, jnz; reg [15:0] gt;
`else
    wire jctl = vr[0] && vr[3:1] == 3'd0 && cp[7:0] == 8'(UID) && cp[10:8] == 3'd3;
    wire eg = vr[0] && vr[3:1] == 3'(EK);
`endif
    reg armed, e_h; reg [9:0] remaining, rk; reg [7:0] ot; reg [3:0] msk; reg [255:0] lo;
    wire [511:0] w = {vr[275:20], lo};
`ifdef OT_BKSEL_IDSP
    wire eg_v = vo[0] && vo[3:1] == 3'(EK);
    wire [7:0] ot_n = jctl ? cp[68:61] : ot;
    always @(posedge ck or negedge rst)
        if (!rst) begin jctl <= 1'b0; eg_l <= 1'b0; eg_h <= 1'b0; hit <= 1'b0; end
        else begin
            jctl <= vo[0] && vo[3:1] == 3'd0 && vo[28:21] == 8'(UID) && vo[31:29] == 3'd3;
            eg_l <= eg_v && !vo[6]; eg_h <= eg_v && vo[6];
            hit  <= eg_v && vo[6] && vo[275:272] == 4'd3 && vo[271:264] == ot_n;
        end
    wire wv = armed && e_h && hit;
`else
    wire eg_l = eg && !vr[6], eg_h = eg && vr[6];
    wire wv = armed && eg && vr[6] && e_h && w[511:508] == 4'd3 && w[507:500] == ot;
`endif
    wire [15:0] lv = w[335:320];
    // S81-BKSEL-R7 11-22: cnt / pre of lv = w[335:320] = vr[99:84] are registered from vo[99:84] beside vr (vr[V-1:1] is a
    // plain unreset copy of vo), so they equal the old combinational values every cycle after the first edge: 0 cycles.
    // Both are read only under wv (armed, reset 0, set by a jctl at least one edge after reset release).
    wire [15:0] lv_d = vo[99:84];
`ifdef OT_BKSEL_HCNT
    // S81-BKSEL-HCNT 12-25 (opt-in, 0 cycles, needs OT_BKSEL_IDSP): the 16 bits are counted in two halves before the register, each as a
    // number and as the flags "more than i"; the halves are joined after it.  cnt and gt keep their value in every cycle.  Trial placement
    // of bk_sel__t2 with IDSP: vo_s[90] (core output, 150 ps after the local clock) -> cnt[3] 20 points, TT -40.8; gt +22.7.
    reg [3:0] ca_d, cb_d, ca, cb; reg [7:0] ta, tb; reg pre;
    always @* begin
        ca_d = 4'd0; cb_d = 4'd0;
        for (int i = 0; i < 8; i++) begin ca_d = ca_d + 4'(lv_d[i]); cb_d = cb_d + 4'(lv_d[8 + i]); end
    end
    always @(posedge ck) begin
        ca <= ca_d; cb <= cb_d; pre <= ((lv_d + 16'd1) & lv_d) == 16'd0;
        for (int i = 0; i < 8; i++) begin ta[i] <= ca_d > 4'(i); tb[i] <= cb_d > 4'(i); end
    end
    wire [4:0] cnt = 5'(ca) + 5'(cb);
    wire [8:0] ha = {ta, 1'b1}, hb = {tb, 1'b1};                            // [j]: the half holds at least j
    always @* begin
        gt = 16'd0;
        for (int i = 0; i < 16; i++) for (int j = 0; j < 9; j++)
            if (i + 1 >= j && i + 1 - j < 9) gt[i] = gt[i] | (ha[j] & hb[i + 1 - j]);
    end
`else
    reg [4:0] cnt_d; reg [4:0] cnt; reg pre;
    always @* begin cnt_d = 5'd0; for (int i = 0; i < 16; i++) cnt_d = cnt_d + 5'(lv_d[i]); end
    always @(posedge ck) begin cnt <= cnt_d; pre <= ((lv_d + 16'd1) & lv_d) == 16'd0; end
`endif
`ifdef OT_BKSEL_IDSP
    integer ig;
    always @(posedge ck) begin
        nz <= lv_d != 16'd0; jnz <= vo[61:52] != 10'd0;
`ifndef OT_BKSEL_HCNT
        for (ig = 0; ig < 16; ig = ig + 1) gt[ig] <= cnt_d > 5'(ig);
`endif
    end
`else
    wire nz = cnt != 5'd0, jnz = cp[40:31] != 10'd0;
    wire [15:0] gt = 16'd0;                                                 // not read: beat() compares with sc
`endif
    always @(posedge ck) if (eg_l) lo <= vr[275:20];
`ifdef OT_BKSEL_ROWALL
    // S81-BKSEL-ROWALL 12-26 (opt-in, 0 cycles, no pin): layout "every reading die holds every compressed row".  The service slices read only
    // rows whose owner bits g[7:4] equal their die and stack position, at block g[20:9] of channel g[8].  A job with CTL bit cp[73] = 1 gets
    // its row number g sent as {g[16:5], g[4], 4'd0, g[3:0]}: with position 0 in CFG on every die each slice then takes all rows, 16-row
    // group g[19:4] on channel g[4] at block g[19:4] / 2.  The block has 12 bits: g must be below 131,072; a sent rank past that sets fault three
    // edges after its word.  cp[73] = 0: as without the define.  Ids 0..7 are renumbered on their way into lo8, ids 8..15 into b1.
    function automatic [20:0] rnum(input [19:0] g, input a);
        rnum = a ? {g[16:5], g[4], 4'd0, g[3:0]} : {1'b0, g};
    endfunction
    (* keep = "true" *) reg [7:0] ra;                                       // the job's switch, one copy per two ids
    reg [167:0] lo8; reg [15:0] big, big_q; reg wv_q, over; integer ir;
    always @(posedge ck) begin
        if (jctl) ra <= {8{cp[73]}};
        if (eg_l) for (ir = 0; ir < 8; ir = ir + 1) lo8[21 * ir +: 21] <= rnum(vr[20 + 20 * ir +: 20], ra[ir / 2]);
        if (eg_l) for (ir = 0; ir < 8; ir = ir + 1) big[ir] <= vr[20 + 20 * ir + 17 +: 3] != 3'd0;
        if (eg_l) for (ir = 8; ir < 12; ir = ir + 1) big[ir] <= vr[20 + 20 * ir + 17 +: 3] != 3'd0;
        for (ir = 0; ir < 16; ir = ir + 1) big_q[ir] <= ra[4] && (ir < 12 ? big[ir] : w[20 * ir + 17 +: 3] != 3'd0) && (16'(cnt) > 16'(ir));
    end
    always @(posedge ck or negedge rst) if (!rst) begin wv_q <= 1'b0; over <= 1'b0; end
        else begin wv_q <= wv; over <= wv_q && big_q != 16'd0; end
`endif
    reg w1v; reg [V-1:0] b1;
`ifdef OT_BKSEL_ROWALL
`define ROWALL_ARG , lo8, ra
`else
`define ROWALL_ARG
`endif
    function automatic [V-1:0] beat(input [511:0] ww, input h, input [9:0] sf, input [4:0] sc, input [3:0] m, input [15:0] g
`ifdef OT_BKSEL_ROWALL
        , input [167:0] low, input [7:0] a
`endif
        );
        reg [V-1:0] b; integer e, l;
        b = '0; b[0] = 1'b1; b[12:9] = 4'hB; b[20:13] = 8'hA5;
        for (e = 0; e < 8; e = e + 1) begin
            l = 8 * h + e + ((MUT == 2) ? 1 : 0);
`ifdef OT_BKSEL_IDSP
            if (g[8 * h + e])
`else
            if (8 * h + e < sc)
`endif
`ifdef OT_BKSEL_ROWALL
                b[21 + 21 * e +: 21] = (l > 15) ? 21'd0 : (l < 8) ? low[21 * l +: 21] : rnum(ww[20 * l +: 20], a[4 + (l - 8) / 2]);
`else
                b[21 + 21 * e +: 21] = (l < 16) ? {1'b0, ww[20 * l +: 20]} : 21'd0;
`endif
        end
        b[189] = h; b[199:190] = sf; b[204:200] = sc; b[208:205] = m;
        beat = b;
    endfunction
    always @(posedge ck or negedge rst)
        if (!rst) begin armed <= 1'b0; e_h <= 1'b0; rk <= 10'd0; fault <= 1'b0; w1v <= 1'b0; o[0] <= 1'b0; end
        else begin
            if (eg_l) e_h <= 1'b1; else if (eg_h) e_h <= 1'b0;
            if (jctl) begin
                if (armed) fault <= 1'b1;                                       // a job while one is open
                armed <= jnz; rk <= 10'd0;
            end else if (wv) begin
                if (!pre || 10'(cnt) > remaining) fault <= 1'b1;
                rk <= (MUT == 1) ? rk : rk + 10'(cnt);
                if (10'(cnt) >= remaining) armed <= 1'b0;
            end
`ifdef OT_BKSEL_ROWALL
            if (over) fault <= 1'b1;
`endif
            o[0] <= (wv && nz) | w1v; w1v <= wv && nz;   // an empty word (lv 0) sends nothing
        end
    // DIE-S81-59 11-05: b1 has a reset, 0 cycles.  A held register whose constant bits (b[18], b[189]) never load before the
    // first wv: synth folds them, a free-init gold flop does not, so LEC read NOT EQUIVALENT with nothing different in
    // function: o reads b1 only on w1v, which follows the wv that loads it.
`ifdef OT_BKSEL_RB1
    // S81-BKSEL-R7 J9 (COORD 22:3x, IDS-RSPLIT): the one tap relay rst (u_rrl_30, depth 10) drove all 199 kept b1 reset pins
    // through one INVx3 and 1.1 ns of wire (C kit post-CTS recovery -243 ps).  b1 now takes its reset from NB1 local copies
    // u_rb1[g] (dsdv_bk_rrd D=1, kept plain flops, d = rst), each resetting <= GB1 = 56 bits, so the placer seats each copy at
    // its own b1 group.  b1 assert / release move 1 edge later; b1 is read only through w1v, which needs armed (reset with
    // rst, set by a jctl at least one edge after release), so o / fault are unchanged (inductive proof w/bksel_ids/inv_S).
    localparam integer GB1 = 56, NB1 = (V + GB1 - 1) / GB1;
    wire [NB1-1:0] rb1;
    wire [V-1:0] b1_d = beat(w, 1'b1, rk, cnt, msk, gt `ROWALL_ARG);
    genvar gb;
    for (gb = 0; gb < NB1; gb = gb + 1) begin : g_b1
        localparam integer LO = gb * GB1, HI = (gb * GB1 + GB1 > V) ? V : gb * GB1 + GB1;
        dsdv_bk_rrd #(.D(1)) u_rb1 (.ck(ck), .d(rst), .q(rb1[gb]));
        always @(posedge ck or negedge rb1[gb])
            if (!rb1[gb]) b1[HI-1:LO] <= {(HI-LO){1'b0}};
            else if (wv) b1[HI-1:LO] <= b1_d[HI-1:LO];
    end
`else
    always @(posedge ck or negedge rst)
        if (!rst) b1 <= {V{1'b0}};
        else if (wv) b1 <= beat(w, 1'b1, rk, cnt, msk, gt `ROWALL_ARG);
`endif
    always @(posedge ck) begin
        // S81-BKSEL-R7 11-22 (Codex remaining-count): while armed, remaining + rk == the job size cp[40:31]; 0 cycles.
        if (jctl) begin remaining <= cp[40:31]; ot <= cp[68:61]; msk <= cp[72:69]; end
        else if (wv && MUT != 1) remaining <= remaining - 10'(cnt);
        o[V-1:1] <= (wv && nz) ? beat(w, 1'b0, rk, cnt, msk, gt `ROWALL_ARG) >> 1 : w1v ? b1 >> 1 : {(V-1){1'b0}};
    end
`undef ROWALL_ARG
endmodule

// ===================================================================================================================
// dsdv_bk_sel_vmtx: the 72-frame die bk_sel master for the L20 split (= dsdv_bk_sel_vm + the tree transmitter).
// Ports = dsdv_bk_sel_vm + tl_o (tree lane to the parent die: die port <inst>_tl_o, the parent's ca / cb) + tx_st
// (die status port).  The TX ingress / egress kinds are the selector's straps of the die (ik 4, ek 5).
// S81/H23 (10-24, COORD H3): + dsdv_bk_selids (SEL_IDS encoder of the final top-k) on the same vo_s tap; its relay
// beats join u_sel.vo_n in ONE output register (vo_n leaves a flop: the northbound rung bk_sel -> seqhost is one edge
// longer for every beat, priced in the rung schedule); a relay beat in a cycle where u_sel.vo_n is not idle (all-zero)
// is a sticky fault (static schedule, never arbitrated).  fault = u_sel.fault | the encoder / merge faults (registered).
// S81/PORTFIX-FLT 10-25: fault = sticky (registered) OR of u_sel.fault, u_vm.fault, u_tx.st[0] and the encoder / merge
// faults; the vm_fault / tx_st ports are gone (die fault ring: 1-bit feeder bk_sel -> gunit -> s_3N C stop).
// SELE 0 = the pre-H23 master (no encoder, vo_n / fault straight from u_sel).
// ===================================================================================================================
module dsdv_bk_sel_vmtx #(
    parameter integer V      = 276,
    parameter integer MUT    = 0,
    parameter integer TX_MUT = 0,
    parameter bit     TX_SRAM = 1,
    parameter integer SELE = 1,
    parameter integer SEL_MUT = 0,
    parameter integer IDX_MUT = 0,
    parameter integer VM_MUT = 0
) (
    input  wire          clk,
    input  wire          rst_n,
    input  wire [7:0]    tap_k,
    input  wire [7:0]    sink_k,
    input  wire [2:0]    ik,
    input  wire [2:0]    ek,
    input  wire [7:0]    uid,
    input  wire          eg_n,
    input  wire [V-1:0]  vi_s,
    output wire [V-1:0]  vo_n,
    input  wire [V-1:0]  vi_n,
    output wire [V-1:0]  vo_s,
    input  wire [V-1:0]  vi_idx,
    input  wire [V-1:0]  ca,
    input  wire [V-1:0]  cb,
    output wire          fault,
    output wire [V-1:0]  tl_o,
    output wire [V-1:0]  tpn_o,
    output wire [V-1:0]  tps_o,
    input  wire [V-1:0]  tpn_i
);
    wire vm_fault; wire [15:0] tx_st; // internal detail; one sticky fault output
    wire [V-1:0] vi_m, lo;
    wire [V-1:0] sel_vo_n; wire sel_f;
    reg  [V-1:0] lp_q;
    wire [V-1:0] lp_d; wire rst_tx, dwf, txf;   // OPUS-FIX-S81-BKSEL-R4 (OT_BKSEL_L4) stage nets
    dsdv_idx_vmux6 #(.V(V), .MUT(VM_MUT)) u_vm (.ck(clk), .rst(rst_n), .i_r(vi_s), .i_s(vi_idx), .i_a(ca), .i_b(cb),
        .i_n(tpn_i), .i_l(lp_d), .o(vi_m), .fault(vm_fault));
    dsdv_bk_sel #(.V(V), .MUT(MUT)) u_sel (.clk(clk), .rst_n(rst_n), .tap_k(tap_k), .sink_k(sink_k), .ik(ik), .ek(ek),
        .uid(uid), .eg_n(eg_n), .vi_s(vi_m), .vo_n(sel_vo_n), .vi_n(vi_n), .vo_s(vo_s), .fault(sel_f));
    dsdv_idx_tx_n32 #(.V(V), .IK(4), .EK(5), .UID(8'h5C), .SRAM_MACRO(TX_SRAM), .MUT(TX_MUT),
        // S81-BKSEL-O 11-16 (HCPARAM-ALL): the signed vb core view was built with this set (view config.mk VERILOG_TOP_PARAMS);
        // FACE 2 = lo/st +3 ck edges vs FACE 0 (+1 FACE 1 face flops, +2 FACE 2 re-timed face rows); PDC/WDC/SCS/RHP 0 cycles.
        .D(8192), .IB(64), .RDL(1), .WDL(1), .WDC(1), .SCS(1), .RIL(1), .RHP(1), .FACE(2), .LKL(0), .MLK(0), .PDC(1)) u_tx (
        .ck(clk), .rst(rst_tx), .vi(vi_m), .vo(vo_s), .lo(lo), .st(tx_st));
    // OPUS-FIX-S81-BKSEL-R4 (OT_BKSEL_L4): u_tx reset relay (RRD), fault feeder stages (FSP) on tx_st[0] | dwf
    dsdv_bk_rrd #(.D(`OT_BKSEL_RRD)) u_rst_relay_tx (.ck(clk), .d(rst_n), .q(rst_tx));
    dsdv_bk_fsp #(.D(`OT_BKSEL_FSP)) u_fsp (.ck(clk), .rn(rst_n), .d(tx_st[0] | dwf), .q(txf));
    generate if (SELE != 0) begin : g_sel
        wire [V-1:0] eo; wire ef;
        dsdv_bk_selids #(.V(V), .EK(5), .UID(8'h5C), .MUT(SEL_MUT)) u_ids (.ck(clk), .rst(rst_n), .vo(vo_s), .o(eo), .fault(ef));
        reg [V-1:0] vn; reg mf, fq;
        always @(posedge clk or negedge rst_n)
            if (!rst_n) begin vn[0] <= 1'b0; mf <= 1'b0; fq <= 1'b0; end
            else begin
                vn[0] <= sel_vo_n[0] | eo[0];
                if (eo[0] && sel_vo_n != {V{1'b0}}) mf <= 1'b1;               // relay beat on a busy rung slot
                fq <= fq | sel_f | ef | mf | vm_fault | txf;
            end
        always @(posedge clk) vn[V-1:1] <= sel_vo_n[V-1:1] | eo[V-1:1];
        assign vo_n = vn; assign fault = fq;
    end else begin : g_nosel
        reg fq;
        always @(posedge clk or negedge rst_n) if (!rst_n) fq <= 1'b0; else fq <= fq | sel_f | vm_fault | txf;
        assign vo_n = sel_vo_n; assign fault = fq;
    end endgenerate
    // ---- TX destination (control state only is reset: 2-flop landing of rst_n)
    reg rs0, rs1r; wire rs1;
    always @(posedge clk or negedge rst_n) if (!rst_n) begin rs0 <= 1'b0; rs1r <= 1'b0; end else begin rs0 <= 1'b1; rs1r <= rs0; end
    // S81-BKSEL-R5 (OT_BKSEL_L4 RSD): plain relay flops from the landing flop to the dst / lpe / lp_q[0] site (RSD 0 = rs1 = rs1r, as built)
    dsdv_bk_rrd #(.D(`OT_BKSEL_RSD)) u_rst_relay_dsp (.ck(clk), .d(rs1r), .q(rs1));
    wire octl = vo_s[0] && vo_s[3:1] == 3'd0 && vo_s[28:21] == 8'h5C && vo_s[31:29] == 3'd2;
    wire [1:0] dst; wire lpe;
    // OPUS-FIX-S81-BKSEL-R4 (OT_BKSEL_L4 DSP): the decoded CTL fields reach dst / lpe through DSP stages (DSP 0 = as built)
    dsdv_bk_dsp #(.D(`OT_BKSEL_DSP)) u_dsp (.ck(clk), .rn(rst_n), .rs1(rs1), .octl(octl),
        .fd((IDX_MUT == 1) ? 2'd0 : vo_s[21+101 -: 2]), .fl(vo_s[21+102]), .lo_v(lo[0]), .dst(dst), .lpe(lpe), .wf(dwf));
    // ---- outputs: data = lo, valid gated by DST; the loop-back beat (registered, lane 3) -> vmux i_l
    always @(posedge clk or negedge rs1) if (!rs1) lp_q[0] <= 1'b0; else lp_q[0] <= lo[0] && lpe;
    // The selector's HDR binds each input lane to a quarter.  The local copy
    // occupies physical lane3. Preserve TX's original-global-rank qslot so
    // selector drain order remains quarter0..3 across both TP4 merge stages.
    wire [V-1:0] loop_word;
    dsdv_idx_loop_lane3 #(.V(V), .MUT(IDX_MUT)) u_loop_word (.i(lo), .o(loop_word));
    always @(posedge clk) lp_q[V-1:1] <= loop_word[V-1:1];
    // OPUS-FIX-S81-BKSEL-R4 (OT_BKSEL_L4 LPS): loop-back lane stages lp_q -> u_vm.i_l (LPS 0 = lp_q, as built)
    dsdv_bk_lpd #(.W(V), .D(`OT_BKSEL_LPS)) u_lpd (.ck(clk), .rn(rst_n), .d(lp_q), .q(lp_d));
    assign tl_o  = {lo[V-1:1], lo[0] && dst == 2'd0};
    assign tpn_o = {lo[V-1:1], lo[0] && dst == 2'd1};
    assign tps_o = {lo[V-1:1], lo[0] && dst == 2'd2};
endmodule


// OPUS-FIX-S81-BKSEL-R4 11-20 (OT_BKSEL_L4): link stage helpers of dsdv_bk_sel_vmtx (D = 0: the as-built logic exactly).
// dsdv_bk_lpd: D lane stages, data reset-less, valid bit 0 reset (rn).
module dsdv_bk_lpd #(parameter integer W = 276, parameter integer D = 0) (input wire ck, input wire rn, input wire [W-1:0] d,
                                                                       output wire [W-1:0] q);
    generate if (D == 0) begin : g_w
        assign q = d;
    end else begin : g_r
        reg [W-1:0] r [0:D-1];
        integer i;
        always @(posedge ck or negedge rn)
            if (!rn) for (i = 0; i < D; i = i + 1) r[i][0] <= 1'b0;
            else begin r[0][0] <= d[0]; for (i = 1; i < D; i = i + 1) r[i][0] <= r[i-1][0]; end
        always @(posedge ck) begin r[0][W-1:1] <= d[W-1:1]; for (i = 1; i < D; i = i + 1) r[i][W-1:1] <= r[i-1][W-1:1]; end
        assign q = r[D-1];
    end endgenerate
endmodule

// dsdv_bk_fsp: D sticky-fault feeder stages (reset rn); D = 0: wire.
module dsdv_bk_fsp #(parameter integer D = 0) (input wire ck, input wire rn, input wire d, output wire q);
    generate if (D == 0) begin : g_w
        assign q = d;
    end else begin : g_r
        reg [D-1:0] r;
        always @(posedge ck or negedge rn)
            if (!rn) r <= {D{1'b0}};
            else r <= (D == 1) ? d : {r[(D > 1 ? D - 2 : 0):0], d};
        assign q = r[D-1];
    end endgenerate
endmodule

// dsdv_bk_dsp: TX destination register (dst / lpe, reset rs1, load on octl).  D = 0: the as-built dst / lpe.  D > 0: the
// decoded CTL (octl valid on rn, fields fd / fl reset-less) crosses D stages first, so dst / lpe load D edges later.
// wf (sticky, rn): a lo beat (lo_v) in one of the D cycles where the as-built form would already route by the NEW
// destination: at the edge after dst loads, h holds exactly those D lo samples (wf is set <= D + 1 edges after the beat).
// OT_BKSEL_MUT_DSPW (proof mutant only): wf never set.
module dsdv_bk_dsp #(parameter integer D = 0) (input wire ck, input wire rn, input wire rs1, input wire octl,
                                              input wire [1:0] fd, input wire fl, input wire lo_v,
                                              output reg [1:0] dst, output reg lpe, output wire wf);
    wire cv; wire [1:0] cd; wire cl;
    generate if (D == 0) begin : g_w
        assign cv = octl; assign cd = fd; assign cl = fl; assign wf = 1'b0;
    end else begin : g_r
        // S81-BKSEL-R5: keep sd / sl stage 0: without it yosys merges it with the u_ids.cp copy of the same vo_s bit (the placed R5 chain then
        // had 3 hops, not 4, over the 1,022 um cp -> dst route)
        reg [D-1:0] v; (* keep = "true" *) reg [1:0] sd [0:D-1]; (* keep = "true" *) reg [D-1:0] sl; reg wq;
        integer i;
        always @(posedge ck or negedge rn)
            if (!rn) v <= {D{1'b0}};
            else v <= (D == 1) ? octl : {v[(D > 1 ? D - 2 : 0):0], octl};
        always @(posedge ck) begin
            sd[0] <= fd; sl[0] <= fl;
            for (i = 1; i < D; i = i + 1) begin sd[i] <= sd[i-1]; sl[i] <= sl[i-1]; end
        end
        assign cv = v[D-1]; assign cd = sd[D-1]; assign cl = sl[D-1];
        reg [D-1:0] h; reg cvd;            // lo_v sampled at the last D edges; cv one edge later (all inputs of wq registered)
        always @(posedge ck or negedge rn)
            if (!rn) begin h <= {D{1'b0}}; cvd <= 1'b0; end
            else begin h <= (D == 1) ? lo_v : {h[(D > 1 ? D - 2 : 0):0], lo_v}; cvd <= cv; end
        always @(posedge ck or negedge rn)
            if (!rn) wq <= 1'b0;
`ifdef OT_BKSEL_MUT_DSPW
            else wq <= 1'b0;
`else
            else if (cvd && (|h)) wq <= 1'b1;
`endif
        assign wf = wq;
    end endgenerate
    always @(posedge ck or negedge rs1)
        if (!rs1) begin dst <= 2'd0; lpe <= 1'b0; end
        else if (cv) begin dst <= cd; lpe <= cl; end
endmodule

module dsdv_idx_vmux6 #(
    parameter integer V = 276,
    parameter integer MUT = 0
) (
    input  wire          ck,
    input  wire          rst,
    input  wire [V-1:0]  i_r,
    input  wire [V-1:0]  i_s,
    input  wire [V-1:0]  i_a,
    input  wire [V-1:0]  i_b,
    input  wire [V-1:0]  i_n,
    input  wire [V-1:0]  i_l,
    output reg  [V-1:0]  o,
    output reg           fault
);
    localparam integer NI = 6, NJ = (V - 1 + 23) / 24;
    reg rs0;
    always @(posedge ck or negedge rst) if (!rst) rs0 <= 1'b0; else rs0 <= 1'b1;
    wire [NI:0] rl;
    genvar k, c;
    generate for (k = 0; k <= NI; k = k + 1) begin : g_reset
        dsdv_vm_bit #(.ID(k)) u (.ck(ck), .rn(rst), .d(rs0), .q(rl[k]));
    end endgenerate
    wire [NI*V-1:0] iv = {i_l, i_n, i_b, i_a, i_s, i_r};
    reg  [NI*V-1:0] r;                     // input stage (data no reset)
    wire [NI*NJ-1:0] vk;                   // kept valid copies, one per 24-b data slice
    generate for (k = 0; k < NI; k = k + 1) begin : g_in
        localparam integer KS = (MUT == 1 && k == 4) ? 2 : k;
        for (c = 0; c < NJ; c = c + 1) begin : g_c
            dsdv_vm_bit #(.ID(100 * (k + 1) + c)) u (.ck(ck), .rn(rl[k]), .d(iv[KS*V]), .q(vk[k*NJ+c]));
        end
        always @(posedge ck or negedge rl[NI]) if (!rl[NI]) r[k*V] <= 1'b0; else r[k*V] <= iv[k*V];
        always @(posedge ck) r[k*V+1 +: V-1] <= iv[k*V+1 +: V-1];
    end endgenerate
    always @(posedge ck or negedge rl[NI])
        if (!rl[NI]) begin o[0] <= 1'b0; fault <= 1'b0; end
        else begin
            o[0] <= r[0] | r[V] | r[2*V] | r[3*V] | r[4*V] | ((MUT == 2) ? 1'b0 : r[5*V]);
            if ((3'(r[0]) + 3'(r[V]) + 3'(r[2*V]) + 3'(r[3*V]) + 3'(r[4*V]) + 3'(r[5*V])) > 3'd1) fault <= 1'b1;
        end
    generate for (c = 0; c < NJ; c = c + 1) begin : g_out
        localparam integer LO = 1 + 24 * c, SW = (V - LO < 24) ? V - LO : 24;
        always @(posedge ck)
            o[LO +: SW] <= (r[0*V+LO +: SW] & {SW{vk[0*NJ+c]}}) | (r[1*V+LO +: SW] & {SW{vk[1*NJ+c]}}) |
                           (r[2*V+LO +: SW] & {SW{vk[2*NJ+c]}}) | (r[3*V+LO +: SW] & {SW{vk[3*NJ+c]}}) |
                           (r[4*V+LO +: SW] & {SW{vk[4*NJ+c]}}) | (r[5*V+LO +: SW] & {SW{vk[5*NJ+c]}});
    end endgenerate
endmodule


module dsdv_idx_loop_lane3 #(parameter integer V=276, MUT=0)(
    input wire [V-1:0] i, output reg [V-1:0] o);
    always @* begin
        o = i;
        if (MUT != 2) o[5:4] = 2'd3;
        if (MUT == 3 && i[0] && i[3:1] == 3'd4 && !i[6] && i[7] && i[19:16] == 4'd1)
            o[51:50] = 2'd2;
    end
endmodule
