`timescale 1ns/1ps
// ---------------------------------------------------------------------------------------------------------------------
// RD-SVC-HI (2026-12-27): dsdv_svc_sx_sl, the score exchange of dsdv_svc_sx with its face lanes SLICED BY ROW PAIR.
// Selected by -DOT_SVC_SX_SL (default off: dsdv_svc_sx is unchanged and remains the only form otherwise).
// Rows never mix in the exchange, so rows 2 / 3 run ONE CYCLE BEHIND rows 0 / 1 through the whole tree and row q and
// row q + 2 share one physical lane on alternate cycles:
//   gather face 2132 -> 1066 b = {tag q=1, tag q=0, y 2 x 16 x 32, flags 2 x 16}; scatter face 1076 -> 538 b.
// A beat is exactly two phits on consecutive cycles (rows 0 / 1 first).  Each receiving lane keeps a 1-b toggle cleared
// at reset: no phase wire, no spare bit, no role-ROM change, no added cycle per hop.  Rows 0 / 1 are re-aligned at the
// root beat (rt_*) and the head tap (t_*): the block is dsdv_svc_sx delayed by exactly 1 cycle, bit for bit.
// CONTRACT: score beats at l_v must be >= 2 cycles apart (engine pacer in dsdv_svc_att; P beats already are).
// Sticky faults added: two beats back to back, a missing second phit, both rows of a lane valid in one cycle.
// MUT_SL (bench negative controls): 1 = the two rows of a lane swapped at the receiver; 2 = no skew of rows 2 / 3;
// (OT_SVC_LSX only) 3 = rows 2 / 3 take the undelayed per-half valid / tag; 4 = a half takes the other row's tag.
// ---------------------------------------------------------------------------------------------------------------------
// The whole file is empty without the define, so file lists may always carry it (run_att_pv_pad.sh builds with OT_SVC_LSX).
`ifdef OT_SVC_SX_SL
// Die guard (RD-SVC-HI, temporary): the sliced score rate moves the SM e rows later, so the compiler's P-beat date (lower_svc PIO)
// must move with it; without that the slice raises p_f "row not in pbuf".  Until that compiler change is merged, only a trial
// bench may elaborate the sliced form with OT_SVC_LSX (the die manifests' form).  Remove this block with the compiler change.
`ifdef OT_SVC_LSX
`ifndef OT_SVC_SX_SL_TRIAL
`error "OT_SVC_SX_SL with OT_SVC_LSX waits for the compiler's sliced P-beat date (RD-SVC-HI); trial benches set -DOT_SVC_SX_SL_TRIAL"
`endif
`endif
module dsdv_svc_sx_sl #(
`ifndef OT_SVC_SX_XSO
`define OT_SVC_SX_XSO 0
`endif
`ifndef OT_SVC_SX_XSI
`define OT_SVC_SX_XSI 0
`endif
`ifndef OT_SVC_SX_XGO
`define OT_SVC_SX_XGO 0
`endif
`ifndef OT_SVC_SX_XGI
`define OT_SVC_SX_XGI 0
`endif
    parameter integer MUT = 0,
    parameter integer NR = 1,
    parameter integer XSO = `OT_SVC_SX_XSO, XSI = `OT_SVC_SX_XSI, XGO = `OT_SVC_SX_XGO, XGI = `OT_SVC_SX_XGI,
    parameter integer H = 16,              // heads per pass (8 = OT_SVC_H8 role ROM), as dsdv_svc_sx
    parameter integer FX = 5,
    parameter integer F12 = 1,
    parameter integer MUT_SL = 0,
    parameter logic [3:0] FM_GI = 4'hf, FM_GO = 4'hf, FM_SI = 4'hf, FM_SO = 4'hf
) (
    input  wire              ck,
    input  wire              rst,
    input  wire [3:0]        sid,
`ifdef OT_SVC_LSX
    // SVC-LSX (as dsdv_svc_sx): valid and row tag once per half row (index 2 r + b); the same values as l_v / the tag in l_d
    input  wire [7:0]        l_vh, input wire [39:0] l_th,
`endif
    input  wire              l_v,
    input  wire [H*132+19:0] l_d,
    input  wire [3:0]        gi_v,
    input  wire [4*(H*66+10)-1:0] gi_d,
    output wire [3:0]        go_v,
    output wire [4*(H*66+10)-1:0] go_d,
    input  wire [3:0]        si_v,
    input  wire [4*538-1:0]  si_d,
    output wire [3:0]        so_v,
    output wire [4*538-1:0]  so_d,
    output wire              rt_v,
    output wire [H*132+19:0] rt_d,
    output wire              t_v,
    output wire [19:0]       t_tag,
    output wire [127:0]      t_y,
    output wire [3:0]        t_f,
    output wire              fault
);
    localparam integer W = H*132 + 20, FW = H*66 + 10, FSW = 538, HW = 269, HSW = 137, NH = H/2;
    genvar q, f, j, b, u;
    reg [1:0] rs;
    always @(posedge ck or negedge rst) if (!rst) rs <= 2'b00; else rs <= {rs[0], 1'b1};
    wire rn = rs[1];
    // leaf beat <-> half-row lane (as dsdv_svc_sx)
    function automatic [HW-1:0] g_leaf(input [W-1:0] x, input integer rr, input integer bb);
        g_leaf = '0;
        g_leaf[HW-1 -: 5] = x[132*H + 5*rr +: 5];
        for (int i = 0; i < NH; i++) begin
            g_leaf[8 + 32*i +: 32] = x[4*H + 32*H*rr + 32*(2*i + bb) +: 32];
            g_leaf[i] = x[H*rr + 2*i + bb];
        end
    endfunction
    // sliced face phit <-> half-row lane, lane slot qq (rows qq and qq + 2): {tags 2 x 5, y 2 x H x 32, flags 2 x H}
    function automatic [HW-1:0] g_face_half(input [FW-1:0] x, input integer qq, input integer bb);
        g_face_half = '0;
        g_face_half[HW-1 -: 5] = x[66*H + 5*qq +: 5];
        for (int i = 0; i < NH; i++) begin
            g_face_half[8 + 32*i +: 32] = x[2*H + 32*H*qq + 32*(2*i + bb) +: 32];
            g_face_half[i] = x[H*qq + 2*i + bb];
        end
    endfunction
    function automatic [HSW-1:0] s_face_half(input [FSW-1:0] x, input integer qq, input integer bb);
        s_face_half[HSW-1 -: 5] = x[528 + 5*qq +: 5];
        for (int i = 0; i < 4; i++) s_face_half[33*i +: 33] = {x[66*(2*i + bb) + 64 + qq], x[66*(2*i + bb) + 32*qq +: 32]};
    endfunction

    // ------------------------------------------------------------------ leaf beat: rows 2 / 3 one cycle later
    reg ld_v; reg [W-1:0] ld_d;
    always @(posedge ck or negedge rn) if (!rn) ld_v <= 1'b0; else ld_v <= l_v;
    always @(posedge ck) ld_d <= l_d;
`ifdef OT_SVC_LSX
    // the per-half valid / tag of rows 2 / 3 (halves 4 .. 7) one cycle later like their data, kept registers per half row
    wire [3:0] hv_d; wire [19:0] ht_d;
    generate for (u = 0; u < 4; u = u + 1) begin : g_hd
        ot_hdc_v41x_kreg #(.W(1), .R(1)) u_v (.clk(ck), .rst_n(rn), .d(l_vh[4 + u]), .q(hv_d[u]));
        ot_hdc_v41x_kreg #(.W(5)) u_t (.clk(ck), .rst_n(1'b1), .d(l_th[20 + 5*u +: 5]), .q(ht_d[5*u +: 5]));
    end endgenerate
`endif

    wire [7:0] rrt_v, rt_vv, rflt;              // index 2 r + b
    wire [HW:0] rrt [0:7]; wire [38:0] trt_r [0:3];
    wire [551:0] face_gout [0:7];               // index 4 q + f: {half 1, half 0}
    wire [275:0] face_sout [0:7];
    wire [63:0] gmiss, smiss, gboth, sboth;     // index 16 q + 4 f + b
    assign gmiss[63:32] = '0; assign smiss[63:32] = '0; assign gboth[63:32] = '0; assign sboth[63:32] = '0;

    generate for (q = 0; q < 2; q = q + 1) begin : g_q
        // half-row ports: index 8 u + 4 b + f, u = 0 row q, u = 1 row q + 2
        wire [HW:0] lgi [0:15], lgo [0:15]; wire [HSW:0] lsi [0:15], lso [0:15];
        for (f = 0; f < 4; f = f + 1) begin : g_f
            wire [551:0] gin [0:NR+XGI]; wire [275:0] sin [0:NR+XSI];
            if (FM_GI[f]) begin : g_gi
                assign gin[0] = {6'd0, gi_v[f], g_face_half(gi_d[FW*f +: FW], q, 1),
                                 6'd0, gi_v[f], g_face_half(gi_d[FW*f +: FW], q, 0)};
                for (j = 0; j < NR + XGI; j = j + 1) begin : g_c
                    dsdv_sx_rly_in #(.F(f)) u_g0 (.ck(ck), .rs(rst), .i(gin[j][275:0]),   .o(gin[j+1][275:0]));
                    dsdv_sx_rly_in #(.F(f)) u_g1 (.ck(ck), .rs(rst), .i(gin[j][551:276]), .o(gin[j+1][551:276]));
                end
            end else begin : g_gi0
                for (j = 0; j <= NR + XGI; j = j + 1) begin : g_z assign gin[j] = '0; end
            end
            if (FM_SI[f]) begin : g_si
                assign sin[0] = {si_v[f], s_face_half(si_d[FSW*f +: FSW], q, 1), si_v[f], s_face_half(si_d[FSW*f +: FSW], q, 0)};
                for (j = 0; j < NR + XSI; j = j + 1) begin : g_c
                    dsdv_sx_rly_in #(.F(f)) u_s  (.ck(ck), .rs(rst), .i(sin[j]),          .o(sin[j+1]));
                end
            end else begin : g_si0
                for (j = 0; j <= NR + XSI; j = j + 1) begin : g_z assign sin[j] = '0; end
            end
            // ---- demux: first phit of a pair -> row q, second -> row q + 2 (toggle per lane) ----
            for (b = 0; b < 2; b = b + 1) begin : g_dm
                wire gv = gin[NR+XGI][276*b + HW], sv = sin[NR+XSI][(HSW+1)*b + HSW];
                wire [HW-1:0] gd = gin[NR+XGI][276*b +: HW]; wire [HSW-1:0] sd = sin[NR+XSI][(HSW+1)*b +: HSW];
                reg gt, st;
                always @(posedge ck or negedge rn) if (!rn) begin gt <= 1'b0; st <= 1'b0; end
                    else begin gt <= gt ^ gv; st <= st ^ sv; end
                wire gsel = (MUT_SL == 1) ? !gt : gt, ssel = (MUT_SL == 1) ? !st : st;
                assign lgi[4*b + f]     = {gv && !gsel, gd};
                assign lgi[8 + 4*b + f] = {gv &&  gsel, gd};
                assign lsi[4*b + f]     = {sv && !ssel, sd};
                assign lsi[8 + 4*b + f] = {sv &&  ssel, sd};
                assign gmiss[16*q + 4*f + b] = gt && !gv;
                assign smiss[16*q + 4*f + b] = st && !sv;
            end
            // ---- merge the two rows onto one lane, then the OUT stations (A, B), NR + 1 deep ----
            wire [HW:0] gm [0:1]; wire [HSW:0] sm [0:1];
            for (b = 0; b < 2; b = b + 1) begin : g_mx
                assign gm[b] = ({(HW+1){lgo[4*b + f][HW]}} & lgo[4*b + f]) | ({(HW+1){lgo[8 + 4*b + f][HW]}} & lgo[8 + 4*b + f]);
                assign sm[b] = ({(HSW+1){lso[4*b + f][HSW]}} & lso[4*b + f]) |
                               ({(HSW+1){lso[8 + 4*b + f][HSW]}} & lso[8 + 4*b + f]);
                assign gboth[16*q + 4*f + b] = lgo[4*b + f][HW] && lgo[8 + 4*b + f][HW];
                assign sboth[16*q + 4*f + b] = lso[4*b + f][HSW] && lso[8 + 4*b + f][HSW];
            end
            wire [551:0] gout [0:NR+1+XGO]; wire [275:0] sout [0:NR+1+XSO];
            assign face_gout[4*q + f] = gout[NR+1+XGO];
            assign face_sout[4*q + f] = sout[NR+1+XSO];
            assign gout[0] = {6'd0, gm[1], 6'd0, gm[0]};
            assign sout[0] = {sm[1], sm[0]};
            if (FM_GO[f]) begin : g_go
                for (j = 0; j <= NR + XGO; j = j + 1) begin : g_ab
                    dsdv_sx_rly_out #(.F(f)) u_g0 (.ck(ck), .rs(rst), .i(gout[j][275:0]),   .o(gout[j+1][275:0]));
                    dsdv_sx_rly_out #(.F(f)) u_g1 (.ck(ck), .rs(rst), .i(gout[j][551:276]), .o(gout[j+1][551:276]));
                end
            end else begin : g_go0
                for (j = 1; j <= NR + 1 + XGO; j = j + 1) begin : g_z assign gout[j] = '0; end
            end
            if (FM_SO[f]) begin : g_so
                for (j = 0; j <= NR + XSO; j = j + 1) begin : g_ab
                    dsdv_sx_rly_out #(.F(f)) u_s  (.ck(ck), .rs(rst), .i(sout[j]),          .o(sout[j+1]));
                end
            end else begin : g_so0
                for (j = 1; j <= NR + 1 + XSO; j = j + 1) begin : g_z assign sout[j] = '0; end
            end
        end
        for (u = 0; u < 2; u = u + 1) begin : g_u
            localparam integer R = q + 2*u;
            wire use_d = (u == 1) && (MUT_SL != 2);
            wire [38:0] trt [0:1];
            for (b = 0; b < 2; b = b + 1) begin : g_h
`ifdef OT_SVC_LSX
                wire [HW-1:0] ih = g_leaf(use_d ? ld_d : l_d, R, b);
                wire use_dt = use_d && (MUT_SL != 3);                       // 3: rows 2 / 3 take the undelayed valid / tag
                localparam integer TG = (MUT_SL == 4) ? 2*(R ^ 1) + b : 2*R + b;   // 4: the other row's tag
                wire         hv = use_dt ? hv_d[2*q + b] : l_vh[2*R + b];
                wire [4:0]   ht = use_dt ? ht_d[5*(2*q + b) +: 5] : l_th[5*TG +: 5];
`endif
`ifndef OT_SVC_RS_HARD
                dsdv_svc_sx_hrow #(.MUT(MUT), .FX(FX), .F12(F12)) u_hrow (
`else
                dsdv_svc_sx_hrow u_hrow (
`endif
                    .ck(ck), .rst(rst), .sid(sid), .hb(b[0]),
`ifdef OT_SVC_LSX
                    .l_i({hv, ht, ih[HW-6:0]}),
`else
                    .l_i(use_d ? {ld_v, g_leaf(ld_d, R, b)} : {l_v, g_leaf(l_d, R, b)}),
`endif
                    .gi_n(lgi[8*u + 4*b + 0]), .gi_e(lgi[8*u + 4*b + 1]), .gi_s(lgi[8*u + 4*b + 2]), .gi_w(lgi[8*u + 4*b + 3]),
                    .go_n(lgo[8*u + 4*b + 0]), .go_e(lgo[8*u + 4*b + 1]), .go_s(lgo[8*u + 4*b + 2]), .go_w(lgo[8*u + 4*b + 3]),
                    .si_n(lsi[8*u + 4*b + 0]), .si_e(lsi[8*u + 4*b + 1]), .si_s(lsi[8*u + 4*b + 2]), .si_w(lsi[8*u + 4*b + 3]),
                    .so_n(lso[8*u + 4*b + 0]), .so_e(lso[8*u + 4*b + 1]), .so_s(lso[8*u + 4*b + 2]), .so_w(lso[8*u + 4*b + 3]),
                    .rt_o(rrt[2*R + b]), .t_o(trt[b]), .fault(rflt[2*R + b]));
            end
            assign trt_r[R] = trt[0] | trt[1];
        end
    end endgenerate

    // ------------------------------------------------------------------ root beat / head tap: rows 0 / 1 re-aligned
    generate for (q = 0; q < 4; q = q + 1) begin : g_al
        wire [HW:0] a0, a1; wire [38:0] t;
        if (q < 2) begin : g_d
            reg v0, v1, tv; reg [HW-1:0] d0, d1; reg [37:0] td;
            always @(posedge ck or negedge rn) if (!rn) begin v0 <= 1'b0; v1 <= 1'b0; tv <= 1'b0; end
                else begin v0 <= rrt[2*q][HW]; v1 <= rrt[2*q + 1][HW]; tv <= trt_r[q][38]; end
            always @(posedge ck) begin d0 <= rrt[2*q][HW-1:0]; d1 <= rrt[2*q + 1][HW-1:0]; td <= trt_r[q][37:0]; end
            assign a0 = {v0, d0}; assign a1 = {v1, d1}; assign t = {tv, td};
        end else begin : g_w
            assign a0 = rrt[2*q]; assign a1 = rrt[2*q + 1]; assign t = trt_r[q];
        end
        assign rrt_v[2*q] = a0[HW]; assign rrt_v[2*q + 1] = a1[HW];
        for (j = 0; j < NH; j = j + 1) begin : g_rh
            assign rt_d[4*H + 32*H*q + 32*(2*j) +: 32] = a0[8 + 32*j +: 32];
            assign rt_d[4*H + 32*H*q + 32*(2*j + 1) +: 32] = a1[8 + 32*j +: 32];
            assign rt_d[H*q + 2*j] = a0[j]; assign rt_d[H*q + 2*j + 1] = a1[j];
        end
        assign rt_d[132*H + 5*q +: 5] = a0[HW-1 -: 5];
        assign rt_vv[2*q] = t[38]; assign rt_vv[2*q + 1] = t[38];
        assign t_tag[5*q +: 5] = t[37:33]; assign t_f[q] = t[32]; assign t_y[32*q +: 32] = t[31:0];
    end endgenerate

    // ------------------------------------------------------------------ slice-face lanes (sliced)
    generate for (f = 0; f < 4; f = f + 1) begin : g_face
        wire [3:0] gv, sv;
        for (q = 0; q < 2; q = q + 1) begin : g_qq
            wire [HW:0] g0 = face_gout[4*q + f][HW:0], g1 = face_gout[4*q + f][276 +: HW + 1];
            wire [HSW:0] s0 = face_sout[4*q + f][HSW:0], s1 = face_sout[4*q + f][HSW + 1 +: HSW + 1];
            assign gv[2*q] = g0[HW]; assign gv[2*q + 1] = g1[HW]; assign sv[2*q] = s0[HSW]; assign sv[2*q + 1] = s1[HSW];
            assign go_d[FW*f + 66*H + 5*q +: 5] = g0[HW-1 -: 5];
            assign so_d[FSW*f + 528 + 5*q +: 5] = s0[HSW-1 -: 5];
            for (j = 0; j < NH; j = j + 1) begin : g_h
                assign go_d[FW*f + 2*H + 32*H*q + 32*(2*j) +: 32] = g0[8 + 32*j +: 32];
                assign go_d[FW*f + 2*H + 32*H*q + 32*(2*j + 1) +: 32] = g1[8 + 32*j +: 32];
                assign go_d[FW*f + H*q + 2*j] = g0[j]; assign go_d[FW*f + H*q + 2*j + 1] = g1[j];
            end
            for (j = 0; j < 4; j = j + 1) begin : g_s
                assign so_d[FSW*f + 66*(2*j) + 64 + q] = s0[33*j + 32];
                assign so_d[FSW*f + 66*(2*j) + 32*q +: 32] = s0[33*j +: 32];
                assign so_d[FSW*f + 66*(2*j + 1) + 64 + q] = s1[33*j + 32];
                assign so_d[FSW*f + 66*(2*j + 1) + 32*q +: 32] = s1[33*j +: 32];
            end
        end
        assign go_v[f] = &gv; assign so_v[f] = &sv;
    end endgenerate

    // ------------------------------------------------------------------ sticky faults
    reg chk, lf;
    always @(posedge ck or negedge rn)
        if (!rn) begin chk <= 1'b0; lf <= 1'b0; end
        else begin
            chk <= (l_v && ld_v) || |gmiss || |smiss || |gboth || |sboth;
            if (chk) lf <= 1'b1;
        end
    assign rt_v = &rrt_v;
    assign t_v = &rt_vv;
    assign fault = (|rflt) | lf;
endmodule
`endif // OT_SVC_SX_SL
