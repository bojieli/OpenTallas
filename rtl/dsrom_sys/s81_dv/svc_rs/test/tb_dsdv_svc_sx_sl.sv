`timescale 1ns/1ps
// S81U-SVC 2026-10-17: exact bench of the score exchange of the 16 regional service slices (2 x 8 grid, sid = 2 col +
// row, abutted faces) against the GOLDEN q.k reduction of dsfd_svc_c: the balanced heap tree over the 16 TD = 32 tile
// partials in dim order, written exactly as the attention engine's lane tree (ot_hdc_v41x_attn_s g_node, S = 16:
// node i = node 2i+1 + node 2i+2, leaves at S-1+t; equal to the D = 128 quadrant trees + svch_comb (Q0+Q1)+(Q2+Q3)),
// with the same ot_hdc_v41x_qaddf (LAT FX, F12) and flags delay(fa | fb) | adder fault.
// Stimulus: NB beats, random FP32 partials (cancellation-heavy exponents, zeros, subnormals, inf, NaN), sparse flags,
// a random valid pattern shared by all slices; slice s's engine share injects beat b at cycle T0 + slot(b) +
// sx_role_off(s) (the compiled start offsets).  Checks: every root beat (16 heads x 4 rows, flags, tag) == golden in
// order; every slice's SM tap == golden head = its tile; beat counts; no fault.
// RD-SVC-HI: sliced exchange (dsdv_svc_sx_sl) against the golden AND in lockstep against dsdv_svc_sx (miter: every
// root beat / head tap of the sliced array equals the unsliced array's exactly 1 cycle later, every cycle, all slices).
// Beats are >= 2 cycles apart (the engine pacer contract).  TB_B2B = negative control: beats back to back.
module tb_dsdv_svc_sx_sl;
`include "dsdv_svc_rs_roles.svh"
    `ifdef OT_SVC_H8
    localparam integer H = 8;
`else
    localparam integer H = 16;
`endif
    `ifdef SX_SMALL
    localparam integer NB = 64;
`else
    localparam integer NB = 600;
`endif
    localparam integer W = H*132+20, N = 4*H, FX = 5;
`ifdef DSDV_SX_MUT_ORDER
`ifdef OT_SVC_H8
`include "dsdv_svc_sx_roles_mut_order_h8.svh"
`else
`include "dsdv_svc_sx_roles_mut_order.svh"
`endif
`else
`ifdef OT_SVC_H8
`ifdef SX_LX
`include "dsdv_svc_sx_roles_lx_h8.svh"   // RTL-STAGES: link-extra ROM (same offsets the hrow reads)
`else
`include "dsdv_svc_sx_roles_h8.svh"
`endif
`else
`ifdef SX_LX
`include "dsdv_svc_sx_roles_lx.svh"
`else
`include "dsdv_svc_sx_roles.svh"
`endif
`endif
`endif
`ifdef SX_FMASK
`include "dsdv_svc_rs_faces.svh"
`endif
`ifndef MUT
`define MUT 0
`endif
`ifndef MUT_SL
`define MUT_SL 0
`endif
`ifndef SX_TAIL
`define SX_TAIL 200   // drain window after the last source beat; RTL-STAGES depths need more (sx_bench.sh sets it)
`endif
    reg ck = 0, rst = 0;
    always #0.5 ck = ~ck;
    integer seed = 1, order_mut = 0;
    // ---------------- stimulus ----------------
    reg [W-1:0] beat [0:NB-1][0:15];
    integer slot_c [0:NB-1];
    integer pdrop=0;
    function automatic [31:0] rfp(input integer sd);
        integer k; reg [31:0] v;
        k = $urandom % 100;
        v = $urandom;
        if (k < 3) rfp = {v[31], 31'd0};
        else if (k < 5) rfp = {v[31], 8'd0, v[22:0]};
        else if (k < 6) rfp = {v[31], 8'hff, 23'd0};
        else if (k < 7) rfp = {v[31], 8'hff, 1'b1, v[21:0]};
        else rfp = {v[31], 8'(120 + ($urandom % 14)), v[22:0]};
    endfunction
    initial begin
        integer b, t, i, c;
        if (!$value$plusargs("seed=%d", seed)) seed = 1;
        void'($value$plusargs("order=%d", order_mut));
        void'($value$plusargs("pdrop=%d", pdrop));
        void'($urandom(seed));
        c = 0;
        for (b = 0; b < NB; b++) begin
`ifdef TB_B2B
            c += 1;
`else
            c += (($urandom % 4) == 0) ? 2 + ($urandom % 3) : 2;
`endif
            slot_c[b] = c;
            for (t = 0; t < 16; t++) begin
                beat[b][t][W-1 -: 16] = 16'(b);
                beat[b][t][W-17 -: 4] = 4'(b * 7 + 3);
                for (i = 0; i < N; i++) begin
                    `ifdef SX_PASSES
                    beat[b][t][N + 32*i +: 32] = ((t / 8 == b / (NB/2)) && (i % H == t % H)) ? {1'b0,8'd127,7'(t+i+b),16'd0} : 32'd0;
`else
                    beat[b][t][N + 32*i +: 32] = rfp(0);
`endif
                    `ifdef SX_PASSES
                    beat[b][t][i] = 0;
`else
                    beat[b][t][i] = (($urandom % 50) == 0);
`endif
                end
            end
        end
    end
    // ---------------- 16 slices ----------------
    wire [3:0] gi_v [0:15], go_v [0:15], si_v [0:15], so_v [0:15];
    wire [4*(W/2)-1:0] gi_d [0:15], go_d [0:15]; wire [4*538-1:0] si_d [0:15], so_d [0:15];
    wire [15:0] rt_v, t_v, flt; wire [W-1:0] rt_d [0:15];
    wire [19:0] t_tag [0:15]; wire [127:0] t_y [0:15]; wire [3:0] t_f [0:15];
    reg [15:0] l_v; reg [W-1:0] l_d [0:15];
    genvar s, f;
`ifdef OT_SVC_LSX
    // per-half-row valid / tag as dsdv_svc_rs g_lsx gives them: half 2 r + b carries row r's tag
    reg [7:0] l_vh [0:15]; reg [39:0] l_th [0:15];
    always @* for (int i = 0; i < 16; i++) begin
        l_vh[i] = {8{l_v[i]}};
        for (int h = 0; h < 8; h++) l_th[i][5*h +: 5] = l_d[i][132*H + 5*(h/2) +: 5];
    end
`define TB_LSX(s) .l_vh(l_vh[s]), .l_th(l_th[s]),
`else
`define TB_LSX(s)
`endif
    function automatic integer nb(input integer sd, input integer fc);   // neighbour sid over face fc, -1 none
        integer r, c;
        r = sd % 2; c = sd / 2;
        case (fc)
            0: nb = (r == 0) ? 2*c + 1 : -1;
            1: nb = (c < 7) ? 2*(c+1) + r : -1;
            2: nb = (r == 1) ? 2*c : -1;
            default: nb = (c > 0) ? 2*(c-1) + r : -1;
        endcase
    endfunction
    generate for (s = 0; s < 16; s = s + 1) begin : g_s
        for (f = 0; f < 4; f = f + 1) begin : g_f
            localparam integer NBS = nb(s, f), OF = (f + 2) % 4;
            if (NBS >= 0) begin : g_c
                assign gi_v[s][f] = go_v[NBS][OF]; assign gi_d[s][(W/2)*f +: W/2] = go_d[NBS][(W/2)*OF +: W/2];
                assign si_v[s][f] = so_v[NBS][OF]; assign si_d[s][538*f +: 538] = so_d[NBS][538*OF +: 538];
            end else begin : g_e
                assign gi_v[s][f] = 1'b0; assign gi_d[s][(W/2)*f +: W/2] = '0;
                assign si_v[s][f] = 1'b0; assign si_d[s][538*f +: 538] = '0;
            end
        end
`ifdef SX_FMASK
        // S81-P9-FACE: every slice built as its port variant's core (role-derived gather / scatter face masks,
        // dsdv_svc_rs_faces.svh rs_fmask = svc_rs_faces.py); the result must equal the all-faces build bit for bit
`ifdef SX_FMASK_MUT
        // negative control: the fold root (slice 9) loses one gather-in face its role reads -> the bench must FAIL
        localparam logic [39:0] FMS = rs_fmask(4'(s)) & ~((s == 9) ? (40'h1 << (24 + 1)) : 40'h0);
`else
        localparam logic [39:0] FMS = rs_fmask(4'(s));
`endif
        dsdv_svc_sx_sl #(.MUT(`MUT), .MUT_SL(`MUT_SL), .H(H), .FM_GI(FMS[27:24]), .FM_GO(FMS[31:28]), .FM_SI(FMS[35:32]), .FM_SO(FMS[39:36])) u (
            .ck(ck), .rst(rst), .sid(4'(s)), `TB_LSX(s) .l_v(l_v[s]), .l_d(l_d[s]),
`else
        `ifdef SX_PL
        dsdv_svc_sx_pl u (.ck(ck), .rst(rst), .sid(4'(s)), .l_v(l_v[s]), .l_d(l_d[s]),
`else
        dsdv_svc_sx_sl #(.MUT(`MUT), .MUT_SL(`MUT_SL), .H(H)) u (.ck(ck), .rst(rst), .sid(4'(s)), `TB_LSX(s) .l_v(l_v[s]), .l_d(l_d[s]),
`endif
`endif
            .gi_v(gi_v[s]), .gi_d(gi_d[s]), .go_v(go_v[s]), .go_d(go_d[s]),
            .si_v(si_v[s]), .si_d(si_d[s]), .so_v(so_v[s]), .so_d(so_d[s]),
            .rt_v(rt_v[s]), .rt_d(rt_d[s]), .t_v(t_v[s]), .t_tag(t_tag[s]), .t_y(t_y[s]), .t_f(t_f[s]), .fault(flt[s]));
    end endgenerate
    // ---------------- unsliced reference array and the miter ----------------
    wire [3:0] bgi_v [0:15], bgo_v [0:15], bsi_v [0:15], bso_v [0:15];
    wire [4*W-1:0] bgi_d [0:15], bgo_d [0:15]; wire [4*1076-1:0] bsi_d [0:15], bso_d [0:15];
    wire [15:0] brt_v, bt_v, bflt; wire [W-1:0] brt_d [0:15];
    wire [19:0] bt_tag [0:15]; wire [127:0] bt_y [0:15]; wire [3:0] bt_f [0:15];
    generate for (s = 0; s < 16; s = s + 1) begin : g_b
        for (f = 0; f < 4; f = f + 1) begin : g_f
            localparam integer NBS = nb(s, f), OF = (f + 2) % 4;
            if (NBS >= 0) begin : g_c
                assign bgi_v[s][f] = bgo_v[NBS][OF]; assign bgi_d[s][W*f +: W] = bgo_d[NBS][W*OF +: W];
                assign bsi_v[s][f] = bso_v[NBS][OF]; assign bsi_d[s][1076*f +: 1076] = bso_d[NBS][1076*OF +: 1076];
            end else begin : g_e
                assign bgi_v[s][f] = 1'b0; assign bgi_d[s][W*f +: W] = '0;
                assign bsi_v[s][f] = 1'b0; assign bsi_d[s][1076*f +: 1076] = '0;
            end
        end
        dsdv_svc_sx #(.H(H)) u (.ck(ck), .rst(rst), .sid(4'(s)), `TB_LSX(s) .l_v(l_v[s]), .l_d(l_d[s]),
            .gi_v(bgi_v[s]), .gi_d(bgi_d[s]), .go_v(bgo_v[s]), .go_d(bgo_d[s]),
            .si_v(bsi_v[s]), .si_d(bsi_d[s]), .so_v(bso_v[s]), .so_d(bso_d[s]),
            .rt_v(brt_v[s]), .rt_d(brt_d[s]), .t_v(bt_v[s]), .t_tag(bt_tag[s]), .t_y(bt_y[s]), .t_f(bt_f[s]), .fault(bflt[s]));
    end endgenerate
    reg [15:0] drt_v, dt_v; reg [W-1:0] drt_d [0:15]; reg [151:0] dt [0:15];
    integer merr = 0, mcmp = 0;
    always @(posedge ck) for (int i = 0; i < 16; i++) begin
        drt_v[i] <= brt_v[i]; drt_d[i] <= brt_d[i]; dt_v[i] <= bt_v[i]; dt[i] <= {bt_tag[i], bt_y[i], bt_f[i]};
        if (rst && cyc > 2) begin
            if (rt_v[i] !== drt_v[i] || (rt_v[i] === 1'b1 && rt_d[i] !== drt_d[i])) merr = merr + 1;
            if (t_v[i] !== dt_v[i] || (t_v[i] === 1'b1 && {t_tag[i], t_y[i], t_f[i]} !== dt[i])) merr = merr + 1;
            if (rt_v[i] === 1'b1 || t_v[i] === 1'b1) mcmp = mcmp + 1;
        end
    end

    // tile of each slice (from the role ROM head field)
    function automatic integer tile_of(input integer sd);
        reg [21:0] rr; rr = rs_role(4'(sd)); tile_of = rr[3:0];
    endfunction

    // ---------------- golden: the engine lane tree, S = 16 ----------------
    reg gv; reg [W-1:0] gl [0:15];
    wire [(2*16-1)*32*N-1:0] tn; wire [(2*16-1)*N-1:0] tf;
    genvar gs, gk;
    generate
        for (gs = 0; gs < 16; gs = gs + 1) begin : g_leaf
            for (gk = 0; gk < N; gk = gk + 1) begin : g_k
                assign tn[((15+gs)*N + gk)*32 +: 32] = gl[gs][N + 32*gk +: 32];
                assign tf[(15+gs)*N + gk] = gl[gs][gk];
            end
        end
        for (gs = 0; gs < 15; gs = gs + 1) begin : g_node
            for (gk = 0; gk < N; gk = gk + 1) begin : g_k
                wire [31:0] y; wire fa;
                ot_hdc_v41x_qaddf #(.LAT(FX), .F12(1)) u_a (.clk(ck), .rst_n(rst), .v(1'b1), .a(tn[((2*gs+1)*N + gk)*32 +: 32]),
                    .b(tn[((2*gs+2)*N + gk)*32 +: 32]), .y(y), .fault(fa));
                wire fdq;
                ot_hdc_v41x_dly #(.W(1), .D(FX)) u_fd (.clk(ck), .d(tf[(2*gs+1)*N + gk] | tf[(2*gs+2)*N + gk]), .q(fdq));
                assign tn[(gs*N + gk)*32 +: 32] = y; assign tf[gs*N + gk] = fdq | fa;
            end
        end
    endgenerate
    wire gov; wire [19:0] gtag;
    // S81-SVC-4 (11-08): the golden valid delay is a whole-vector shift in the bench.  ot_hdc_v41x_vdly at D = 20
    // (a for-loop of bit NBAs longer than --unroll-count 16) simulated as a ONE-cycle delay under Verilator 5.050:
    // gold rows were written from source + 1 with the empty tree output, so every root/tap check compared to 0.
    reg [4*FX-1:0] gvs;
    always @(posedge ck or negedge rst) if (!rst) gvs <= '0; else gvs <= {gvs[4*FX-2:0], gv};
    assign gov = gvs[4*FX-1];
    ot_hdc_v41x_dly #(.W(20), .D(4*FX)) u_gt (.clk(ck), .d(gl[0][W-1 -: 20]), .q(gtag));
    reg [W-1:0] gold [0:NB-1]; integer ng = 0;
    always @(posedge ck) if (gov) begin
        gold[ng][W-1 -: 20] <= gtag;
        for (int k = 0; k < N; k++) begin gold[ng][N + 32*k +: 32] <= tn[k*32 +: 32]; gold[ng][k] <= tf[k]; end
        ng <= ng + 1;
`ifdef SX_DBG
        if (ng < 3) $display("SX_DBG gold_write cyc=%0d ng=%0d gtag=%05x tn0=%08x tf=%08x", cyc, ng, gtag, tn[31:0], tf[N-1:0]);
`endif
    end
`ifdef SX_DBG
    always @(posedge ck) if (gv && cyc < T0 + 8) $display("SX_DBG src cyc=%0d gl0tag=%05x gl0h0=%08x", cyc, gl[0][W-1 -: 20], gl[0][N +: 32]);
    always @(posedge ck) if (rt_v != 0 && nr < 2) $display("SX_DBG root cyc=%0d nr=%0d ng=%0d gold_nr_tag=%05x", cyc, nr, ng, gold[nr][W-1 -: 20]);
`endif

    // ---------------- drive ----------------
    function automatic integer skew(input integer sd);   // SX_MUT_SKEW: slice 5's engine share starts one cycle late
`ifdef SX_MUT_SKEW
        skew = (sd == 5) ? 1 : 0;
`else
        skew = 0;
`endif
    endfunction
    integer cyc = 0; localparam integer T0 = 20;
    always @(posedge ck) cyc <= cyc + 1;
    always @(negedge ck) begin
        integer b, s2;
        gv = 1'b0; l_v = '0;
        for (b = 0; b < NB; b++) begin
            if (cyc == T0 + slot_c[b]) begin gv = 1'b1; for (s2 = 0; s2 < 16; s2++) gl[s2] = beat[b][s2]; end
            for (s2 = 0; s2 < 16; s2++)
                if (cyc == T0 + slot_c[b] + sx_role_off(s2) + skew(s2)) begin l_v[s2] = !(pdrop && tile_of(s2)/8 != b/(NB/2)); l_d[s2] = beat[b][(order_mut && tile_of(s2)==0)?2:(order_mut && tile_of(s2)==2)?0:tile_of(s2)]; end
        end
    end

    // ---------------- checks ----------------
    integer nr = 0, err = 0, nt [0:15], terr = 0;
    initial for (int i = 0; i < 16; i++) nt[i] = 0;
    always @(posedge ck) begin
        for (int s3 = 0; s3 < 16; s3++) begin
            if (rt_v[s3]) begin
                if (nr==0) $display("SX_EDGE first_root=%0d source_base=%0d declared_root_age=%0d",cyc,T0+slot_c[0],SX_ROLE_TROOT);
                if (nr >= ng || rt_d[s3] !== gold[nr]) begin
                    err = err + 1;
                    if (err <= 5) $display("MISMATCH root beat %0d slice %0d", nr, s3);
                    if(err<=2)$display("ROOT_DETAIL got_tag=%05x exp_tag=%05x got_flags=%08x exp_flags=%08x got_h0=%08x exp_h0=%08x got_h7=%08x exp_h7=%08x",rt_d[s3][W-1 -:20],gold[nr][W-1 -:20],rt_d[s3][N-1:0],gold[nr][N-1:0],rt_d[s3][N+:32],gold[nr][N+:32],rt_d[s3][N+32*7+:32],gold[nr][N+32*7+:32]);
                end
                nr = nr + 1;
            end
            if (t_v[s3]) begin
                integer hh, bb; reg [131:0] e;
                hh = tile_of(s3) % H; bb = nt[s3];
                if(bb==0)$display("SX_EDGE tap_sid=%0d first=%0d source_base=%0d",s3,cyc,T0+slot_c[0]);
                for (int r = 0; r < 4; r++) begin
                    e[32*r +: 32] = gold[bb][N + (r*H + hh)*32 +: 32]; e[128 + r] = gold[bb][r*H + hh];
                end
                if (bb >= ng || {t_f[s3], t_y[s3]} !== e || t_tag[s3] !== gold[bb][W-1 -: 20]) begin
                    terr = terr + 1;
                    if (terr <= 5) $display("MISMATCH tap slice %0d head %0d beat %0d", s3, hh, bb);
                end
                nt[s3] = nt[s3] + 1;
            end
        end
    end
    initial begin
        integer tot;
        rst = 0; repeat (5) @(posedge ck); rst = 1;
        wait (cyc > T0 + slot_c[NB-1] + `SX_TAIL);
        tot = 0; for (int i = 0; i < 16; i++) tot += nt[i];
        $display("SX_SL miter: %0d compared, %0d mismatches, reference fault %b", mcmp, merr, bflt);
        $display("SX root %0d/%0d beats (err %0d)  taps %0d/%0d (err %0d)  golden %0d  fault %b",
                 nr, NB, err, tot, 16*NB, terr, ng, flt);
        if (nr == NB && ng == NB && err == 0 && tot == 16*NB && terr == 0 && flt == 0 && merr == 0 && mcmp > 0 && bflt == 0) $display("SX_BENCH PASS");
        else $display("SX_BENCH FAIL");
        $finish;
    end
endmodule
