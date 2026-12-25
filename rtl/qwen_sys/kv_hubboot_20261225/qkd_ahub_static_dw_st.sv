`timescale 1ns/1ps
// KV-HG 2026-12-25: qkd_ahub_static_dw with AP_OFS / FR_OFS as static strap pins (boot fields of hub_C), as the counted qkd_ahub
// core has them.  Written by ahub_strap_ofs.apply() from rtl/hdc/nearhbm/qkd_ahub_static_dw.sv; nothing else differs.
module qkd_ahub_static_io_st #(
    parameter integer WF_RLY = 0,
    parameter integer MUT = 0
) (
    input  wire          ck,
    input  wire          rst_n,
    // attention root word (kvs_attn attn_root {start_qk, ep, layer, ctx, cal[127:16], cal[175:160]})
    input  wire          hs_start,
    input  wire [15:0]   hs_ep,
    input  wire [5:0]    hs_layer,
    input  wire [13:0]   hs_ctx,
    input  wire [111:0]  hs_cal_lo,           // cal[127:16]: LMAX_START, Z_START, HUB_LMAX, HUB_Z, HUB_RECIP, HUB_PUB, PV_START
    input  wire [15:0]   hs_cal_r,            // cal[175:160]: R
    // KV-AHUB-RH1 11-21: die offsets as ID-strap pins (tied at the hub_C parent, quasi-static, no pin register)
    input  wire [31:0]   strap_ofs_ap,        // AP_OFS_s = sext16(strap_ofs_ap[8 s +: 8])
    input  wire [7:0]    strap_ofs_fr,        // FR_OFS = sext(strap_ofs_fr)
    // to the hub
    output reg           start,
    output reg  [15:0]   epoch,
    output reg  [5:0]    layer,
    output reg  [13:0]   T,
    output wire [191:0]  hub_cal,             // {RZ_PUBLISH, RECIP_ISSUE, Z_START, LMAX_ISSUE, Z_IN x4, LMAX_IN x4}
    output reg  [63:0]   si_epoch,
    output reg  [23:0]   si_layer,
    // from the hub
    input  wire          rz_publish,
    input  wire [15:0]   rz_epoch,
    input  wire [127:0]  rz_vector,
    input  wire          hub_fault,
    // export to pvfin.fr and the die hub fault
    output reg           fr_valid,
    output reg  [15:0]   fr_epoch,
    output reg  [127:0]  fr_rz,
    output reg           fault
);
    // KV-AHUBDW 10-18 (pin rule: flop-first pins): every hs bit lands in a pin flop first (cal_q / cal_r_q beside start /
    // epoch / layer / T); the calendar adds (constant AP_OFS) and the export target are computed from the pin flops in the
    // same cycle start is high, so the hub still samples hub_cal on start (no added edge, behaviour unchanged).
    wire [63:0] AP_OFS = {{8{strap_ofs_ap[31]}}, strap_ofs_ap[31:24], {8{strap_ofs_ap[23]}}, strap_ofs_ap[23:16],
                          {8{strap_ofs_ap[15]}}, strap_ofs_ap[15:8],  {8{strap_ofs_ap[7]}},  strap_ofs_ap[7:0]};
    wire signed [18:0] FR_OFS = {{11{strap_ofs_fr[7]}}, strap_ofs_fr};
    reg  [111:0] cal_q;  reg [15:0] cal_r_q;
    always @(posedge ck) begin cal_q <= hs_cal_lo; cal_r_q <= hs_cal_r; end
    wire [15:0] c_lmax = cal_q[15:0],  c_z = cal_q[31:16],  c_hl = cal_q[47:32], c_hz = cal_q[63:48];
    wire [15:0] c_hr = cal_q[79:64],   c_hp = cal_q[95:80], c_pv = cal_q[111:96];
    reg  [191:0] cal_n;
    integer s_;
    always @* begin
        cal_n = {c_hp, c_hr, c_hz, c_hl, 128'd0};
        for (s_ = 0; s_ < 4; s_ = s_ + 1) begin
            cal_n[16*s_ +: 16]      = c_lmax + AP_OFS[16*s_ +: 16];
            cal_n[64 + 16*s_ +: 16] = c_z + AP_OFS[16*s_ +: 16];
        end
    end
    // export target from the same command's PV_START + R (17-bit + sign: never wraps into a reachable age)
    // KV-AHUB7 10-19 (COORD 17:00): the export leaves WF_RLY registered relay edges before the W-face pins, so u_io emits
    // WF_RLY edges earlier; FR_OFS keeps its die meaning (fr still lands on pvfin's R slot, no die re-binding).
    wire signed [18:0] tgt_n = $signed({3'd0, c_pv}) + $signed({3'd0, cal_r_q}) + FR_OFS - WF_RLY + ((MUT == 1) ? 1 : 0);
    // pin stage (every input registered; start / held words ride together, so the hub samples one coherent command)
    always @(posedge ck or negedge rst_n)
        if (!rst_n) start <= 1'b0; else start <= hs_start;
    // KV-AHUBDW2 10-18: T is HELD with the command (captured with hs_start, as the core holds epoch / layer) so the core
    // can register nblk(T) and its calendar decodes one edge ahead (qkd_ahub_static_core_la).
    // T_p is the pin flop; T_h holds the start cycle's T; T = start ? T_p : T_h (flops first, then the mux).
    reg  [13:0] T_p, T_h;
    always @(posedge ck) begin
        epoch <= hs_ep; layer <= hs_layer; T_p <= hs_ctx;
        if (start) T_h <= T_p;
    end
    always @* T = start ? T_p : T_h;
    assign hub_cal = cal_n;
    reg signed [18:0] tgt_q;
    always @(posedge ck) if (start) tgt_q <= tgt_n;
    // held si identity (the native service's held_epoch / held_layer, captured on start)
    always @(posedge ck) if (start) begin si_epoch <= {4{epoch}}; si_layer <= {4{layer}}; end
    // ---- reciprocal export: one registered word at io age tgt ---------------------------------------------------------
    reg         active, published, xf;
    reg  [15:0] age;
    reg  [15:0] prev_ep;
    wire [16:0] age_nx = start ? 17'd1 : {1'b0, age} + 17'd1;     // io age of the NEXT cycle
    // KV-AHUBDW2 10-18 (route a1: u_io.cal_r_q -> PV_START + R adder -> age compare -> 145 export enables at the W face,
    // -412 ps): the export edge is decided ONE EDGE AHEAD into em_q from the latched target tgt_q (a 19-bit equality of
    // flops), so the export flops' enable is one flop.  Same export edge as before for every meetable slot; a slot < 3
    // (export on the start edge or the one after, never a compiled slot: PV_START + R is hundreds of cycles) is now an
    // unmeetable-slot fault, and a start on a pending export edge (the next command colliding with the export) faults.
    reg         em_q;
    wire        emit   = em_q;
    // KV-AHUBDW2 a2e 10-18 (gate a2d: u_io.em_q (397,531) -> W-face fr_rz / fr_epoch export flops -11.1 ps, 16 levels over
    // ~660 um): em_w is a kept copy of em_q (same D, same reset) that drives only the W-face export (fr_valid, fr_rz,
    // fr_epoch, prev_ep), so it places beside the fr flops and em_q keeps the local io bookkeeping.  Same edges.
    (* keep *) reg em_w;
    wire        bad_t  = start && (tgt_n < 19'sd3 || tgt_n > 19'sd65535);
    wire        em_d   = !start && active && !em_q && ($signed({3'b0, 16'(age + 16'd1)}) + 19'sd1 == tgt_q);
    always @(posedge ck or negedge rst_n) begin
        if (!rst_n) begin active <= 1'b0; published <= 1'b0; age <= 16'd0; fr_valid <= 1'b0; xf <= 1'b0; em_q <= 1'b0; em_w <= 1'b0; end
        else begin
            fr_valid <= em_w;
            em_q <= em_d;
            em_w <= em_d;
            if (start) begin active <= !bad_t; age <= 16'd1; published <= 1'b0; xf <= bad_t || em_q; end
            else begin
                if (active) age <= age_nx[15:0];
                if (active && rz_publish) published <= 1'b1;
                if (rz_publish && !active) xf <= 1'b1;                           // a publication outside any pass
                if (emit) active <= 1'b0;                                          // once per pass
            end
            if (emit && !published) xf <= 1'b1;                                   // rz late: export before publication
            if (active && age_nx[16]) xf <= 1'b1;                                  // slot beyond the age range
        end
    end
    always @(posedge ck)
        if (em_w) begin
            fr_rz    <= (MUT == 2) ? {rz_vector[127:64], rz_vector[31:0], rz_vector[63:32]} : rz_vector;
            fr_epoch <= (MUT == 3) ? prev_ep : rz_epoch;
            prev_ep  <= rz_epoch;
        end
    always @(posedge ck or negedge rst_n)
        if (!rst_n) fault <= 1'b0; else fault <= xf || hub_fault;
endmodule

module qkd_ahub_static_dw_st #(
    parameter integer Z_IN_STRIDE = 16,
    parameter integer ZW_RLY = 0,
    parameter integer ZR_RLY = 0,
    parameter integer RX_RLY = 1,
    parameter integer RY_RLY = 2,
    parameter integer RS_RLY = 1,
    parameter integer WF_RLY = 1,
    parameter integer MUT = 0
) (
    input  wire          ck,
    input  wire          rst_n,
    input  wire          hs_start,
    input  wire [15:0]   hs_ep,
    input  wire [5:0]    hs_layer,
    input  wire [13:0]   hs_ctx,
    input  wire [111:0]  hs_cal_lo,
    input  wire [15:0]   hs_cal_r,
    input  wire [31:0]   strap_ofs_ap,        // KV-AHUB-RH1: AP_OFS_s = sext16(strap_ofs_ap[8 s +: 8]) (ID strap)
    input  wire [7:0]    strap_ofs_fr,        // KV-AHUB-RH1: FR_OFS = sext(strap_ofs_fr) (ID strap)
    input  wire [42:0]   ap0,
    input  wire [42:0]   ap1,
    input  wire [42:0]   ap2,
    input  wire [42:0]   ap3,
    output wire [35:0]   am0,
    output wire [35:0]   am1,
    output wire [35:0]   am2,
    output wire [35:0]   am3,
    output wire          fr_valid,
    output wire [15:0]   fr_epoch,
    output wire [127:0]  fr_rz,
    output wire          hf
);
    wire start;  wire [15:0] epoch;  wire [5:0] layer;  wire [13:0] T;  wire [191:0] hub_cal;
    wire [63:0] si_epoch;  wire [23:0] si_layer;
    wire [143:0] am;  wire rz_valid, rz_publish, hub_fault;  wire [1:0] rz_head;  wire [31:0] rz_data;
    wire [15:0] rz_epoch;  wire [127:0] rz_vector;
    // KV-AHUBDW 10-18 (pin rules): (a) synced regional resets: the rst_n port drives ONLY the 2-flop synchroniser of
    // u_rr (ot_rst_pipe, the relay form of ot_rst_relay for a cluster this size); each region is its own flop chain
    // placed by its loads: 0 io leaf + ap pin flops, 1 core (its own 4-region pipe inside), 2..5 the four Z trees'
    // rst_n pins, 6 the reciprocal leaf's rst_n pin.  Release = 2 + 2 edges after the port (no consumer counts from it).
    // (b) flop-first pins: the four stack words ap_s land in pin flops ap_q (+1 edge on the hub input ages: the plan's
    // AP_OFS_s = 2 + L_s + D(ap_s) - D(ks_ahs), kv_static_die.ahub_ages); hs lands in u_io's pin flops; every output
    // (am, fr, hf) leaves a flop.  (c) the sealed ot_qkd_ahub_static_die_cal is composed here child by child (same
    // core / relays / Z trees / reciprocal leaf, same parameters, RECIP_RETURN = R_ISSUE + 67 + RX + RY) so each hard
    // child gets its own reset region; tb_qkd_ahub_static_dw checks it edge-exact against the sealed master.
    wire [6:0] rr;
    ot_rst_pipe #(.REGIONS(7), .STAGES(2)) u_rr (.clk(ck), .rst_n_in(rst_n), .rst_n(rr));
    reg  [171:0] ap_q;
    always @(posedge ck) ap_q <= {ap3, ap2, ap1, ap0};
    wire [171:0] ap = ap_q;
    wire [3:0] si_valid, si_g, si_any;  wire [7:0] si_type, si_hh;  wire [15:0] si_k;  wire [127:0] si_data;
    genvar s;
    generate for (s = 0; s < 4; s = s + 1) begin : g_si
        wire [42:0] a = ap[43*s +: 43];
        assign si_valid[s] = a[0];  assign si_type[2*s +: 2] = a[2:1];  assign si_g[s] = a[3];
        assign si_hh[2*s +: 2] = a[5:4];  assign si_k[4*s +: 4] = a[9:6];  assign si_any[s] = a[10];
        assign si_data[32*s +: 32] = a[42:11];
    end endgenerate
    // hub am copy s = {valid 35, g 34, hh 33:32, data 31:0} -> the ASTK am order {data, hh, g, valid} (LSB first)
    function automatic [35:0] am_astk(input [35:0] h);
        am_astk = {h[31:0], h[33:32], h[34], h[35]};
    endfunction
    assign am0 = am_astk(am[35:0]);    assign am1 = am_astk(am[71:36]);
    assign am2 = am_astk(am[107:72]);  assign am3 = am_astk(am[143:108]);
    // KV-AHUB7 10-19 (COORD 17:00 review of a6: every leg > 405 um gets one registered relay stage; pins / macros as a6):
    //   (1) tree selects: rc_x = OR of four per-tree relay words rt_q[a] = q_rs[a] & root_a (RS_RLY, u_core; +1 edge);
    //   (2) reciprocal y -> core rz[]: RY_RLY 2 (u_ry stage 0 anchored at the leaf pins, stage 1 on the way; +1 edge);
    //   (3) W-face export: u_io's export flops -> u_rw (WF_RLY 1) -> fr pins; u_io emits WF_RLY edges earlier, so fr lands
    //       on the same die edge (FR_OFS unchanged).
    // Recip loop: RECIP_RETURN = R_ISSUE + 67 + RS + RX + RY = R_ISSUE + 71 (a6: + 69); the compiler's HUB_PUB law moves
    // to HUB_RECIP + 75 (attn_calendar.hub: pub = recip + 67 + 2 + 2 + 4), handed to MU-DIE-KV.
    // MUT 5 (bench): tree-select relay bypassed (data one edge early against the counted RECIP_RETURN); MUT 6: W-face relay
    // bypassed (fr one edge before pvfin's R slot).  Both must FAIL.
    wire fr_valid_i;  wire [15:0] fr_epoch_i;  wire [127:0] fr_rz_i;
    ot_qkd_drly #(.W(145), .N((MUT == 6) ? 0 : WF_RLY)) u_rw (.clk(ck), .d({fr_rz_i, fr_epoch_i, fr_valid_i}),
        .q({fr_rz, fr_epoch, fr_valid}));
    qkd_ahub_static_io_st #(.WF_RLY(WF_RLY), .MUT(MUT)) u_io (
        .strap_ofs_ap(strap_ofs_ap), .strap_ofs_fr(strap_ofs_fr),
        .ck(ck), .rst_n(rr[0]), .hs_start(hs_start), .hs_ep(hs_ep), .hs_layer(hs_layer), .hs_ctx(hs_ctx),
        .hs_cal_lo(hs_cal_lo), .hs_cal_r(hs_cal_r), .start(start), .epoch(epoch), .layer(layer), .T(T),
        .hub_cal(hub_cal), .si_epoch(si_epoch), .si_layer(si_layer), .rz_publish(rz_publish), .rz_epoch(rz_epoch),
        .rz_vector(rz_vector), .hub_fault(hub_fault), .fr_valid(fr_valid_i), .fr_epoch(fr_epoch_i), .fr_rz(fr_rz_i),
        .fault(hf));
    // ---- the static hub (= ot_qkd_ahub_static_die_cal, cal {RZ_PUBLISH, RECIP_ISSUE, Z_START, LMAX_ISSUE, Z_IN x4,
    // LMAX_IN x4}; RECIP_RETURN is the leaf + relay geometry) ----
    wire [3:0] zh_start, zh_g;  wire [511:0] zh_we, zh_sid;  wire [15:0] zh_iv, zh_err;
    wire [23:0] zh_p;  wire [255:0] zh_root;
    // KV-AHUBDW2 10-18: the Z trees' zerr outputs are registered beside each tree (zh_err_q, +1 edge on that fault input
    // only; the child zerr -> core fault OR tree was -273 ps across the cluster)
    reg  [15:0] zh_err_q;
    always @(posedge ck) zh_err_q <= zh_err;
    wire rc_v, rc_vo, rc_fault;  wire [31:0] rc_x, rc_y;
    wire [15:0] recip_return = hub_cal[175:160] + 16'(67 + RS_RLY + RX_RLY + RY_RLY);
    // KV-AHUBDW2 10-18: the look-ahead core (decodes registered one edge ahead, edge-exact; see below)
    qkd_ahub_static_core_la #(.Z_IN_STRIDE(Z_IN_STRIDE), .Z_LEVEL_GAP(10), .RS_RLY(RS_RLY), .MUT(MUT)) u_core (
        .cal({hub_cal[191:176], recip_return, hub_cal[175:0]}),
        .clk(ck), .rst_n(rr[1]), .start(start), .active_layer_parity(layer[0]), .request_epoch(epoch),
        .active_layer(layer), .T(T),
        .si_valid(si_valid), .si_type(si_type), .si_g(si_g), .si_hh(si_hh), .si_k(si_k), .si_any(si_any),
        .si_epoch(si_epoch), .si_layer(si_layer), .si_data(si_data),
        .am(am), .zh_start(zh_start), .zh_we(zh_we), .zh_sid(zh_sid), .zh_iv(zh_iv), .zh_g(zh_g), .zh_p(zh_p),
        .zh_root(zh_root), .zh_err(zh_err_q), .rc_v(rc_v), .rc_x(rc_x), .rc_y(rc_y), .rc_vo(rc_vo), .rc_fault(rc_fault),
        .rz_valid(rz_valid), .rz_head(rz_head), .rz_data(rz_data), .rz_epoch(rz_epoch), .rz_publish(rz_publish),
        .rz4(rz_vector), .fault(hub_fault));
    genvar a;
    generate for (a = 0; a < 4; a = a + 1) begin : g_zh
        wire [267:0] zi;  wire [67:0] zo, zot;
        ot_qkd_drly #(.W(268), .N(ZW_RLY)) u_ri (.clk(ck),
            .d({zh_start[a], zh_we[128*a +: 128], zh_sid[128*a +: 128], zh_iv[4*a +: 4], zh_g[a], zh_p[6*a +: 6]}), .q(zi));
        ot_nhb_zh u_zh (.clk(ck), .rst_n(rr[2 + a]), .start(zi[267]), .zs_we(zi[266:139]), .sid(zi[138:11]),
                        .ziv(zi[10:7]), .zg(zi[6]), .zp(zi[5:0]), .root(zot[63:0]), .zerr(zot[67:64]));
        ot_qkd_drly #(.W(68), .N(ZR_RLY)) u_ro (.clk(ck), .d(zot), .q(zo));
        assign zh_root[64*a +: 64] = zo[63:0];  assign zh_err[4*a +: 4] = zo[67:64];
    end endgenerate
    wire [32:0] rx;  wire [33:0] ry, ryt;
    ot_qkd_drly #(.W(33), .N(RX_RLY)) u_rx (.clk(ck), .d({rc_v, rc_x}), .q(rx));
    ot_qkh_recip_leaf u_recip (.clk(ck), .rst_n(rr[6]), .v(rx[32]), .x(rx[31:0]), .y(ryt[31:0]), .vo(ryt[32]),
                               .fault(ryt[33]));
    ot_qkd_drly #(.W(34), .N(RY_RLY)) u_ry (.clk(ck), .d(ryt), .q(ry));
    assign rc_y = ry[31:0];  assign rc_vo = ry[32];  assign rc_fault = ry[33];
endmodule
