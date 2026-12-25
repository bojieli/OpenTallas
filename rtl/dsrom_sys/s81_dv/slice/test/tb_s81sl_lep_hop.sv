`timescale 1ns/1ps
// Stage-hop edges of the s_0N lep, measured: ring beats on ro -> pair A out -> looped back into pair B -> mu_rt / ri.  Every number is a
// difference of sampling edges (the posedge that captures the value), so it adds to die lane cycles.
//   +LD: edges on every lo_v / lo_d and on the credit back (0..7), the K <-> N landing beside the lane tiles (ot_s81_mu72_lnland: 3 each way).
//   +LEAD0 / +LEAD: mu_c this many edges before the first beat of window 0 / of every later window (+W windows, +GAP idle edges between).
// Prints LEP_HOP with the edges, the tagged beats that came back with the right tag, and the sticky fault.
module tb_lep_hop;
    integer LEAD0 = 4, LEAD = 1, W = 2, GAP = 0, LD = 0;
    localparam integer NB = 80, T0 = 100;
    reg clk = 0, rst_n = 0; always #1 clk = ~clk;
    reg [1103:0] ro = 0; reg [33:0] mu_c = 0; wire [1103:0] ri; wire [31:0] rt; wire flt, wv; wire [1103:0] wd;
    wire [3:0] lov, lir; wire [552:0] lod [0:3];
    reg [1107:0] dq [0:7]; reg [1:0] cq [0:7]; integer q;
    always @(posedge clk) begin
        dq[0] <= {lov[1:0], lod[1], lod[0]}; cq[0] <= rst_n ? lir[3:2] : 2'b0;
        if (!rst_n) dq[0][1107:1106] <= 2'b0;
        for (q = 1; q < 8; q++) begin dq[q] <= dq[q-1]; cq[q] <= cq[q-1]; if (!rst_n) begin dq[q][1107:1106] <= 2'b0; cq[q] <= 2'b0; end end
    end
    wire [1107:0] di = LD == 0 ? {lov[1:0], lod[1], lod[0]} : dq[LD-1]; wire [1:0] ci = LD == 0 ? lir[3:2] : cq[LD-1]; wire [1:0] rxv, rxvb; wire [275:0] ca, cb; wire [512:0] ql;
    ot_s81sl_lep_mu_ab_idxq #(.CRED(12), .DR(12), .DT(512), .IN_PIPE(1), .NATIVE32(1), .NB(NB), .RX_SRAM(1), .SRAM(1)) u (
        .clk(clk), .rst_n(rst_n), .ro(ro), .ri(ri),
        .lo0_v(lov[0]), .lo0_r(ci[0]), .lo0_d(lod[0]), .lo1_v(lov[1]), .lo1_r(ci[1]), .lo1_d(lod[1]),
        .lo2_v(lov[2]), .lo2_r(1'b0), .lo2_d(lod[2]), .lo3_v(lov[3]), .lo3_r(1'b0), .lo3_d(lod[3]),
        .li0_v(1'b0), .li0_r(lir[0]), .li0_d(553'd0), .li1_v(1'b0), .li1_r(lir[1]), .li1_d(553'd0),
        .li2_v(di[1106]), .li2_r(lir[2]), .li2_d(di[552:0]), .li3_v(di[1107]), .li3_r(lir[3]), .li3_d(di[1105:553]),
        .rxv(rxv), .rxvb(rxvb), .sl_f(1'b0), .l0_f(3'd0), .l1_f(3'd0), .l2_f(3'd0), .l3_f(3'd0),
        .mu_c(mu_c), .mu_rt(rt), .ml_wv(wv), .ml_wd(wd), .ml_rv(1'b0), .ml_rd(1104'd0), .ml_f(1'b0),
        .tl(276'd0), .ca(ca), .cb(cb), .tm(276'd0), .qc(258'd0), .ql(ql), .fault(flt));
    integer cyc = 0, i, e_mc = -1, e_ro = -1, e_lo = -1, e_rt = -1, e_ri = -1, good = 0, last = -1, sent = 0;
    initial begin
        void'($value$plusargs("LEAD0=%d", LEAD0)); void'($value$plusargs("LEAD=%d", LEAD)); void'($value$plusargs("W=%d", W)); void'($value$plusargs("LD=%d", LD)); void'($value$plusargs("GAP=%d", GAP));
    end
    always @(posedge clk) begin
        cyc <= cyc + 1; rst_n <= cyc >= 20; ro <= 0; mu_c <= 0;
        // values set at edge n are sampled at edge n + 1
        for (i = 0; i < W; i++) begin
            if (cyc + 1 == T0 + i * (NB + GAP) - (i == 0 ? LEAD0 : LEAD)) mu_c <= {21'(100 + i), 10'd5, 1'b0, 1'b0, 1'b1};
            if (cyc + 1 >= T0 + i * (NB + GAP) && cyc + 1 < T0 + i * (NB + GAP) + NB) begin ro <= 1104'(cyc) << 32; ro[3:0] <= 4'b0011; sent <= sent + 1; end
        end
        if (rst_n) begin
            if (mu_c[0] && e_mc < 0) e_mc <= cyc;
            if (ro[0] && e_ro < 0) e_ro <= cyc;
            if (lov[0] && e_lo < 0) e_lo <= cyc;
            if (rt[31] && e_rt < 0) e_rt <= cyc;
            if (ri[0] && e_ri < 0) e_ri <= cyc;
            if (rt[31]) begin last <= cyc; if (rt[30:21] == 10'd5 && rt[20:0] == 21'(100 + good / NB)) good <= good + 1; end
        end
        if (cyc == T0 + 2 * W * (NB + GAP) + 200) begin
            $display("LEP_HOP ld=%0d lead0=%0d lead=%0d gap=%0d mu_c_to_ro=%0d ro_to_lo=%0d li_to_rt=%0d li_to_ri=%0d last_rt_after_first=%0d sent=%0d good=%0d fault=%0d %s", LD, LEAD0, LEAD, GAP,
                     e_ro - e_mc, e_lo - e_ro, e_rt - e_lo, e_ri - e_lo, last - e_rt, sent, good, flt, (good == sent && sent == W * NB && !flt) ? "OK" : "BAD");
            $finish;
        end
    end
endmodule
