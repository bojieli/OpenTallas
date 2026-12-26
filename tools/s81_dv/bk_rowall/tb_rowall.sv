`timescale 1ns/1ps
// Selection -> service slice -> HBM in the layout "every reading die holds every compressed row" (OT_BKSEL_ROWALL).
// Real blocks in a chain: dsdv_bk_selids (bk_sel), dsdv_sh_selr (seqhost), dsdv_svc_selq + dsdv_svc_att (service slice, unchanged), two
// ot_s81_hbm_pcc controllers with the timing-checking DRAM model.  NT slices (tiles) take the same selection.
// The DRAM holds rows 0 .. 131,071 as the layout says: 16-row group G = g / 16 on channel G[0], nine sectors from SB + 9 (G / 2), row k = g % 16 at
// bit 144 k; each row has its own value per slice.  Every selected rank must land with the value of ITS row.
// +SEL=0 random rows incl. 0 and 131,071  1 the last 512 rows  2 neighbours in runs of 16   +OV=1 one more row number, 131,072 (fault expected)
// +NEW=n the last n rows are not in the DRAM at the start: each is written by OWN_ROW frames (type 3) as the slices have them today.  One frame
// writes one whole 256-bit sector in every slice at the window base of CFG, so CFG points at the row's sector for that frame.  A row lies in one
// or two sectors, which it shares with up to two rows before it: the frame repeats those (+PREV=1: only one of them, must go wrong).  The frame's
// scale byte goes to 64 sectors further on, where only later rows will be written.  Select with +SEL=1 (the last 512 rows).
// +GAP=n n idle clocks after each such frame: without a pause a long run of rows overruns the 8-entry write queues (fault, see run.sh).
// +A=0 the job without the switch (today)   +POS=n die position in CFG   +K=n ranks
module tb_rowall;
    localparam integer V = 276, NT = 2; localparam [29:0] SB = 30'h20000;
    parameter integer LAT = 6;
    reg ck = 0; always #0.5 ck = ~ck; reg rn = 0;
    integer SEED = 1, SEL = 0, OV = 0, A = 1, POS = 0, K = 512, LIM = 131072, NEW = 0, PREV = 2, GAP = 0; longint wt0 = 0, wt1 = 0;
    reg [V-1:0] vo = 0; wire [V-1:0] eo; wire ef;
`ifdef OT_BKSEL_FLTSTOP
    wire stop;
`endif
    dsdv_bk_selids u_enc (.ck(ck), .rst(rn), .vo(vo), .o(eo),
`ifdef OT_BKSEL_FLTSTOP
        .stop(stop),
`endif
        .fault(ef));
    wire [291:0] hw, hwe; wire rf, qf; wire qv; wire [511:0] qd; reg [291:0] hp = 0; reg [V-1:0] vr = 0;
    always @(posedge ck) begin vr <= eo; hp <= hw; end
    dsdv_sh_selr u_rel (.ck(ck), .rn(rn), .v_sel(vr[0] && vr[3:1] == 0 && vr[20:13] == 8'hA5), .v(vr), .sd_w(292'd0), .sd_e(292'd0), .hw_w(hw), .hw_e(hwe), .fault(rf));
    dsdv_svc_selq u_selq (.ck(ck), .rn(rn), .hw(hp), .cq_v(1'b0), .hw_sel(), .q_v(qv), .q_d(qd), .fault(qf));
    reg tv = 0; reg [511:0] td = 0; reg aq = 0; reg [511:0] ad = 0;             // bench frames (CFG, WIN_LOAD) beside the selection
    always @(posedge ck) begin aq <= tv | qv; ad <= qv ? qd : td; end
    int gid [0:511]; bit seen [int];
    function automatic [143:0] val(input int g, input int t);
        bit [31:0] x; x = 32'(g) * 32'h9E3779B1 ^ (32'(t) * 32'h85EBCA6B); val = {16'(x >> 7), x, x ^ 32'h5bd1e995, 32'(g), ~x};
    endfunction
    int land_ok [0:NT-1], land_bad [0:NT-1], land_no [0:NT-1]; wire [NT-1:0] flt; wire [31:0] fc [0:NT-1]; wire [2*NT-1:0] viol; reg chk = 0, fill = 0;
    genvar t, p;
    generate for (t = 0; t < NT; t++) begin : s
        localparam int T = 3 + 6 * t;
        wire [681:0] rq; reg [1:0] rk = 0, wd = 0; wire [1:0] rv; wire [511:0] rdat; wire [33:0] rtag; wire [7:0] rbt;
        dsdv_svc_att #(.MUT(0), .PFIFO(64)) u (.clk(ck), .rst_n(rn), .sid(4'd5), .tile(4'(T)), .gd(8'd16), .pvs(10'd70), .root(1'b0), .q_v(aq), .q_d(ad), .hw_v(1'b0), .hw_d(291'd0),
            .qrq(rq), .qrk(rk), .qwd(wd), .qrv(rv), .qr_data(rdat), .qr_tag(rtag), .qr_beat(rbt), .l_v(), .l_d(), .pv_ov(), .pv_od(), .sm_st(), .sm_kind(), .sm_jid(), .sm_rv(), .sm_rp(), .sm_rj(), .sm_rd(),
            .go_o(), .tjob_o(), .done(), .tagj(), .hcr(), .hack(), .fault(flt[t]), .fault_code(fc[t]), .pio_o(), .pvo_o(), .jc_o(), .st_o(), .allq_o());
        for (p = 0; p < 2; p++) begin : g
            reg [340:0] pi [0:LAT-1]; reg [276:0] po [0:LAT-1]; reg [255:0] dl [0:LAT-1]; reg [LAT-1:0] cc; reg [340:0] ff [$]; reg hv = 0; reg [340:0] hr = 0; reg hv_q = 0; reg [340:0] hq = 0;
            wire rdy, rvv, drv; wire [16:0] tg; wire [3:0] bt; wire [255:0] dt, dw, drd; wire [2:0] cmd; wire [3:0] bk; wire [20:0] row; wire [4:0] col; wire [31:0] ds;
            initial begin for (int i = 0; i < LAT; i++) begin pi[i] = 0; po[i] = 0; dl[i] = 0; end cc = 0; end
            always @(posedge ck) begin
                pi[0] <= rn ? rq[341*p +: 341] : '0; for (int i = 1; i < LAT; i++) begin pi[i] <= pi[i-1]; po[i] <= po[i-1]; dl[i] <= dl[i-1]; end
                if (pi[LAT-1][0]) ff.push_back(pi[LAT-1]);
                if (hv && rdy) hv = 0;
                if (!hv && ff.size() != 0) begin hr = ff.pop_front(); hv = 1; end
                cc <= {cc[LAT-2:0], hv_q && rdy}; rk[p] <= cc[LAT-1]; po[0] <= {rvv, tg, bt, 255'd0}; dl[0] <= dt;
            end
            always @(negedge ck) begin hv_q <= hv; hq <= hr; end
            ot_s81_hbm_pcc c (.clk(ck), .rst_n(rn), .q_v(hv_q), .q_rdy(rdy), .q_addr(hq[31:2]), .q_len(hq[35:32]), .q_tag(hq[52:36]), .q_we(hq[1]), .q_wdata(hq[340:85]), .q_wstrb(hq[84:53]),
                .wr_done(), .r_v(rvv), .r_rdy(1'b1), .r_tag(tg), .r_beat(bt), .r_data(dt), .d_cmd(cmd), .d_bank(bk), .d_row(row), .d_col(col), .d_wdata(dw), .d_wstrb(ds), .d_rv(drv), .d_rdata(drd), .n_ref(), .n_rd());
            ot_s81_hbm3e_dev_bm d (.clk(ck), .rst_n(rn), .d_cmd(cmd), .d_bank(bk), .d_row(row), .d_col(col), .d_wdata(dw), .d_wstrb(ds), .d_rv(drv), .d_rdata(drd), .viol(viol[2*t+p]), .viol_code());
            assign rv[p] = po[LAT-1][276] && rn; assign rtag[17*p +: 17] = po[LAT-1][275:259]; assign rbt[4*p +: 4] = po[LAT-1][258:255]; assign rdat[256*p +: 256] = dl[LAT-1];
            // the layout, written straight into the DRAM: the whole 16-row group of every selected row
            always @(posedge fill) for (int r = 0; r < 512; r++) if (gid[r] < LIM && ((gid[r] >> 4) & 1) == p) begin
                bit [2303:0] b; for (int k = 0; k < 16; k++) b[144*k +: 144] = (gid[r] & ~15) + k < LIM - NEW ? val((gid[r] & ~15) + k, T) : 144'({5{32'hdeadbeef}});   // rows not written yet
                for (int c9 = 0; c9 < 9; c9++) d.mem[longint'(SB) + 9 * (gid[r] >> 5) + c9] = b[256*c9 +: 256];
            end
        end
        always @(posedge chk) begin
            land_ok[t] = 0; land_bad[t] = 0; land_no[t] = 0;
            for (int r = 0; r < K; r++) if (!u.pres[r]) land_no[t]++; else if (u.land[r][143:0] === val(gid[r], T)) land_ok[t]++; else land_bad[t]++;
        end
    end endgenerate
    task automatic fr(input [511:0] w); #0.2 tv = 1; td = w; @(posedge ck); #0.2 tv = 0; td = '0; endtask
    task automatic beat(input [V-1:0] w); #0.2 vo = w; @(posedge ck); #0.2 vo = '0; endtask
    initial begin
        reg [511:0] h, w; reg [V-1:0] b; reg [185:0] cp; int r, ne; bit good;
        void'($value$plusargs("SEED=%d", SEED)); void'($value$plusargs("SEL=%d", SEL)); void'($value$plusargs("OV=%d", OV)); void'($value$plusargs("A=%d", A)); void'($value$plusargs("POS=%d", POS)); void'($value$plusargs("K=%d", K)); void'($value$plusargs("NEW=%d", NEW)); void'($value$plusargs("PREV=%d", PREV)); void'($value$plusargs("GAP=%d", GAP)); void'($urandom(SEED));
        r = 0;
        if (SEL == 1) for (r = 0; r < 512; r++) gid[r] = LIM - 512 + r;
        else begin
            if (SEL == 0) begin gid[0] = 0; gid[1] = LIM - 1; seen[0] = 1; seen[LIM-1] = 1; r = 2; end
            while (r < 512) begin int g; g = $urandom % LIM; if (SEL == 2) g = g & ~15; if (!seen.exists(g)) for (int k = 0; k < (SEL == 2 ? 16 : 1); k++) begin seen[g+k] = 1; gid[r] = g + k; r++; end end
        end
        gid.sort(); if (OV != 0) begin for (r = 0; r < K - 1; r++) gid[r] = gid[r + 1]; gid[K-1] = LIM; end
        #0.1 fill = 1; repeat (6) @(posedge ck); #0.2 rn = 1; repeat (40) @(posedge ck);
        wt0 = $time;
        for (int g = LIM - NEW; g < LIM; g++) for (int j = (144 * (g & 15)) >> 8; j <= (144 * (g & 15) + 143) >> 8; j++) begin
            h = '0; h[511:508] = 4'd12; h[503] = 1; h[29:0] = SB + 30'(9 * (g >> 5) + j); h[32] = 1; h[54] = 1; h[57] = 1; h[56:55] = 2'(POS); fr(h);
            h = '0; h[511:508] = 4'd3; h[503] = 1; h[491:480] = 12'd16; h[479:459] = 21'((g >> 4) & 1); fr(h);
            for (int x = 0; x < 16; x++) begin
                bit [2303:0] y; y = {72{$urandom}}; for (int k = 0; k <= (g & 15); k++) if ((g & 15) - k <= PREV) y[144*k +: 144] = val((g & ~15) + k, x);
                fr({248'({8{$urandom}}), 8'($urandom), y[256*j +: 256]});
            end
            repeat (GAP) @(negedge ck);
        end
        wt1 = $time;
        h = '0; h[511:508] = 4'd12; h[503] = 1; h[29:0] = 30'h1000; h[32] = 1; h[31:30] = 0; h[54] = 1; h[57] = 1; h[56:55] = 2'(POS); fr(h);
        h = '0; h[511:508] = 4'd2; h[503] = 1; h[29:0] = SB; h[98:89] = 10'(K); h[502:495] = 8'h21; fr(h); repeat (4) @(posedge ck);
        cp = '0; cp[7:0] = 8'h5C; cp[10:8] = 3; cp[40:31] = 10'(K); cp[68:61] = 8'h40; cp[72:69] = 4'd1; cp[73] = A != 0; b = '0; b[0] = 1; b[21 +: 186] = cp; beat(b); repeat (3) @(posedge ck);
        for (int i = 0; i < K; i += 16) begin
            w = '0; w[511:508] = 3; w[507:500] = 8'h40; for (int e = 0; e < 16; e++) begin w[320+e] = i + e < K; w[20*e +: 20] = i + e < K ? 20'(gid[i+e]) : 20'($urandom); end
            b = '0; b[0] = 1; b[3:1] = 5; b[275:20] = w[255:0]; beat(b); repeat ($urandom % 3) @(posedge ck); b[6] = 1; b[275:20] = w[511:256]; beat(b); repeat ($urandom % 3) @(posedge ck);
        end
        repeat (24000) @(posedge ck); #0.2 chk = 1; #0.2; ne = 0; for (int i = 0; i < NT; i++) ne += land_ok[i];
        good = ne == NT * K && !ef && !rf && !qf && flt == 0 && viol == 0;
        $display("ROWALL %s switch %0d position %0d select %0d ranks %0d over %0d: slice A right %0d wrong %0d missing %0d, slice B right %0d wrong %0d missing %0d, new rows %0d in %0d clocks, fault encoder %b relay %b entry %b slices %b %08x dram %b",
            good ? "PASS" : "FAIL", A, POS, SEL, K, OV, land_ok[0], land_bad[0], land_no[0], land_ok[1], land_bad[1], land_no[1], NEW, wt1 - wt0, ef, rf, qf, flt, fc[0], viol);
        $finish;
    end
endmodule
