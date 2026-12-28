`timescale 1ns/1ps
// Event bench: qfd_dv_s5_red2p1_st3_leaf against the as-built qfd_dv_s5_red2_leaf (HARD_PINREG 0).  L = IN+OUT, F = IN+STAT.
//   P1 red_we/red_addr/red_data == as-built delayed L edges
//   P2 fault == as-built fault delayed F edges
//   P3 rd_v == as-built rd_v (same edge)
//   P4 as-built busy -> busy (su8 idle never earlier)
//   P5 busy while a write is still to leave (as-built red_we in the last L edges or now)
//   P6 busy -> as-built busy within [IN+STAT+OUT edges back, 1 edge ahead] (bounded stretch)
//   P7 during a reset in mid traffic: red_we, busy and fault are 0
// +cycles=N +seed=S.  Parameters IN/OUT/STAT by -P / -G.
module tb;
    parameter integer IN = 3, OUT = 3, STAT = 3;
    localparam integer L = IN + OUT, F = IN + STAT, K = IN + STAT + OUT;
    reg ck = 0, rst_n = 0;
    reg [7:0] l_ov; reg [255:0] l_out; reg [1:0] l_red0; reg l_redsq0, l_last0; reg [23:0] l_raddr0;
    wire o_we, o_rdv, o_busy, o_fault; wire [23:0] o_addr; wire [31:0] o_data;
    wire n_we, n_rdv, n_busy, n_fault; wire [23:0] n_addr; wire [31:0] n_data;
    qfd_dv_s5_red2_leaf #(.HARD_PINREG(0)) u_old (.ck(ck), .rst_n(rst_n), .l_ov(l_ov), .l_out(l_out), .l_red0(l_red0), .l_redsq0(l_redsq0),
        .l_last0(l_last0), .l_raddr0(l_raddr0), .red_we(o_we), .red_addr(o_addr), .red_data(o_data), .rd_v(o_rdv), .busy(o_busy), .fault(o_fault));
    qfd_dv_s5_red2p1_st3_leaf #(.IN_STAGES(IN), .OUT_STAGES(OUT), .STAT_STAGES(STAT)) u_new (.ck(ck), .rst_n(rst_n), .l_ov(l_ov),
        .l_out(l_out), .l_red0(l_red0), .l_redsq0(l_redsq0), .l_last0(l_last0), .l_raddr0(l_raddr0), .red_we(n_we), .red_addr(n_addr),
        .red_data(n_data), .rd_v(n_rdv), .busy(n_busy), .fault(n_fault));
    localparam integer HD = 24;
    reg [HD-1:0] hwe = 0, hbusy = 0, hfault = 0; reg [55:0] hdat [0:HD-1];
    reg nbusy_d = 0;
    integer cyc = 0, warm = 0, ncyc = 4000, seed = 1, i, k, mode, gap = 0, burst = 0, hold = 24, iso = 0;
    integer e1 = 0, e2 = 0, e3 = 0, e4 = 0, e5 = 0, e6 = 0, e7 = 0, nwe = 0, nflt = 0, nfall = 0;
    reg orb;
    initial begin
        if (!$value$plusargs("cycles=%d", ncyc)) ncyc = 4000;
        if (!$value$plusargs("seed=%d", seed)) seed = 1;
        i = $urandom(seed);
        l_ov = 0; l_out = 0; l_red0 = 0; l_redsq0 = 0; l_last0 = 0; l_raddr0 = 0;
        repeat (6) @(posedge ck);
        #0.1 rst_n = 1;
        // one reset in mid traffic
        repeat (ncyc / 2) @(posedge ck);
        #0.1 rst_n = 0;
        repeat (8) @(posedge ck);
        #0.1 rst_n = 1; hold = 24;
    end
    always #0.5 ck = ~ck;
    // bursts of reduction words (segments ending in last), idle gaps, rare junk words
    always @(negedge ck) begin
        if (!rst_n || hold > 0) begin
            if (rst_n) hold = hold - 1;
            if (hold > 0) begin l_ov <= 0; l_red0 <= 0; l_last0 <= 0; end
            burst = 0; gap = 0; iso = 0;
        end else if (gap > 0) begin
            gap = gap - 1; l_ov <= 0; l_red0 <= 0; l_last0 <= 0;
        end else if (burst == 0) begin
            mode = $urandom % 8;
            burst = (mode < 4) ? 1 + ($urandom % 40) : 0;
            if (mode == 4 || mode == 5) begin   // one reduction word alone: the busy hand-over has no neighbour to hide behind
                burst = 1; iso = 1; l_ov <= 0; l_red0 <= 0; l_last0 <= 0;
            end else if (burst == 0) begin
                gap = 1 + ($urandom % 64);
                l_ov <= ($urandom % 8 == 0) ? $urandom : 0; l_red0 <= $urandom % 4; l_last0 <= $urandom % 2;
            end else begin l_ov <= 0; l_red0 <= 0; l_last0 <= 0; end
        end else begin
            burst = burst - 1;
            l_ov <= ($urandom % 4 == 0) ? 8'hff : $urandom; l_red0 <= 1 + ($urandom % 2) + (($urandom % 32 == 0) ? 1 : 0);
            l_last0 <= (burst == 0) || ($urandom % 9 == 0);
            if (iso != 0 && burst == 0) begin l_ov <= 8'hff; l_red0 <= 1; gap = 20 + ($urandom % 40); iso = 0; end
        end
        l_out <= {$urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom};
        l_redsq0 <= $urandom % 2; l_raddr0 <= $urandom;
    end
    always @(posedge ck) begin
        #0.2;
        cyc = cyc + 1;
        if (!rst_n) begin
            warm = 0; hwe = 0; hbusy = 0; hfault = 0; nbusy_d = 0;
            if (cyc > 6 && (n_we !== 1'b0 || n_busy !== 1'b0 || n_fault !== 1'b0)) begin
                e7 = e7 + 1; if (e7 < 5) $display("P7 reset MISMATCH cyc %0d we %b busy %b fault %b", cyc, n_we, n_busy, n_fault); end
        end else begin
            warm = warm + 1;
            if (warm > 24) begin
                if (n_we !== hwe[L-1] || (n_we === 1'b1 && {n_addr, n_data} !== hdat[L-1])) begin
                    e1 = e1 + 1; if (e1 < 5) $display("P1 write MISMATCH cyc %0d", cyc); end
                if (n_fault !== hfault[F-1]) begin e2 = e2 + 1; if (e2 < 5) $display("P2 fault MISMATCH cyc %0d", cyc); end
                if (n_rdv !== o_rdv) begin e3 = e3 + 1; if (e3 < 5) $display("P3 rd_v MISMATCH cyc %0d", cyc); end
                if (o_busy && n_busy !== 1'b1) begin e4 = e4 + 1; if (e4 < 5) $display("P4 busy NOT COVERED cyc %0d", cyc); end
                orb = o_we; for (k = 0; k < L; k = k + 1) orb = orb | hwe[k];
                if (orb && n_busy !== 1'b1) begin e5 = e5 + 1; if (e5 < 5) $display("P5 write pending without busy cyc %0d", cyc); end
                // busy of the previous edge: as-built busy K edges back .. now (= 1 edge ahead of that edge)
                orb = o_busy; for (k = 0; k <= K; k = k + 1) orb = orb | hbusy[k];
                if (nbusy_d && !orb) begin e6 = e6 + 1; if (e6 < 5) $display("P6 busy stretch cyc %0d", cyc); end
                nwe = nwe + o_we; nflt = nflt + o_fault; nfall = nfall + (hbusy[0] && !o_busy);
            end
            nbusy_d = n_busy;
            hwe = {hwe, o_we}; hbusy = {hbusy, o_busy}; hfault = {hfault, o_fault};
            for (i = HD-1; i > 0; i = i - 1) hdat[i] = hdat[i-1];
            hdat[0] = {o_addr, o_data};
        end
        if (cyc == ncyc) begin
            $display("RESULT cycles %0d IN %0d OUT %0d STAT %0d writes %0d fault_cycles %0d busy_falls %0d | P1 %0d P2 %0d P3 %0d P4 %0d P5 %0d P6 %0d P7 %0d",
                     ncyc, IN, OUT, STAT, nwe, nflt, nfall, e1, e2, e3, e4, e5, e6, e7);
            if (e1 + e2 + e3 + e4 + e5 + e6 + e7 == 0 && nwe > 20 && nfall > 5 && nflt > 0) $display("VERDICT PASS"); else $display("VERDICT FAIL");
            $finish;
        end
    end
endmodule
