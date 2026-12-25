`timescale 1ns/1ps
// Component bench of ot_pair_ctl_cdc.sv: two clocks of one frequency, phase drifting over DRIFT periods, package wire with
// random jitter (stands for the metastable outcome of a sample at the edge).  OLD = 1 is today's path: ot_dp_dly on both dies.
// Checked besides order and count: the receive date itself (wire 3.0 .. 3.144 periods -> 12.0 .. 13.144 periods after the launch edge),
// the length of the held strobe, and that the edge detection sits behind all SYNC synchroniser stages.
module tb_pair_ctl_cdc;
    parameter integer OLD = 0, N = 4000, SEED = 1;
    parameter real PH0 = 0.0, DRIFT = 1.0;          // phase of the ROM clock at the start, drift over the run (periods)
    localparam real T = 0.8334;
    localparam integer D = 5, HOLD = 4, SYNC = 3;
    reg ckk = 0, ckc = 0, run = 0; real ph = PH0; integer sd = SEED;
    always #(T/2.0) ckk = ~ckk;
    always @(ckk) if (run || !ckk) ckc <= #(ph * T) (ckk & run);
    // ---- KV side
    reg ep = 0, lr = 1; wire ep_q, lr_q; reg [D-1:0] eo = 0, lo = {D{1'b1}};
    ot_pair_strobe_tx #(.D(D), .HOLD(HOLD)) u_tx (.clk(ckk), .d(ep), .q(ep_q));
    always @(posedge ckk) begin eo <= {eo, ep}; lo <= {lo, lr}; end
    assign lr_q = lo[D-1];
    // ---- package wire, 3 periods plus jitter of +-60 ps
    reg ep_w = 0, lr_w = 1; wire ep_s = OLD ? eo[D-1] : ep_q;
    always @(ep_s) ep_w <= #(3.0*T + 0.06 + $dist_uniform(sd, -60, 60) / 1000.0) ep_s;
    always @(lr_q) lr_w <= #(3.0*T) lr_q;
    // ---- ROM side
    wire ep_n, lr_n; reg [D-1:0] er, lro;
    ot_pair_strobe_rx #(.D(D)) u_rx (.clk(ckc), .d(ep_w), .q(ep_n));
    ot_pair_rst_rx    #(.D(D)) u_rr (.clk(ckc), .d(lr_w), .q(lr_n));
    always @(posedge ckc) begin er <= {er, ep_w}; lro <= {lro, lr_w}; end
    wire ep_c = OLD ? er[D-1] : ep_n, lr_c = OLD ? lro[D-1] : lr_n;

    integer i, seen = 0, sent = 0, errs = 0, edges = 0, lmin = 1000000, lmax = 0, lat; real t0 = 0, tr = 0; reg armed = 0;
    always @(posedge ckc) begin
        edges <= edges + 1;
        if (armed && ep_c) begin
            seen = seen + 1; lat = $rtoi(($realtime - t0) / T * 100.0);
            if (lat < lmin) lmin = lat; if (lat > lmax) lmax = lat;
        end
    end
    always @(posedge lr_c) tr = $realtime;
    task err(input [8*48-1:0] s); begin errs = errs + 1; if (errs < 6) $display("ERR %0s at %0t", s, $realtime); end endtask
    // length of the strobe on the package wire, and synchroniser stages in front of the edge detection
    integer held = 0, e_s0 = 0;
    always @(posedge ckk) if (ep_q) held = held + 1;
    always @(posedge u_rx.g_b[0].sync_r[0]) e_s0 = $time > 0 ? n_c : 0;
    integer n_c = 0; always @(negedge ckc) n_c = n_c + 1;
    always @(posedge u_rx.g_b[0].rise) if (!OLD && armed && n_c - e_s0 != SYNC - 1) err("edge detection before the last synchroniser stage");
    integer e0;
    initial begin
        // 1. ROM clock not running: the reset is asserted and must be active without a clock edge
        repeat (3) @(negedge ckk); lr = 0; repeat (20) @(negedge ckk);
        if (edges != 0) err("clock ran too early");
        if (lr_c !== 1'b0) err("reset not active without a clock");
        // 2. KV releases the reset while the ROM clock still stands: no release may be seen
        lr = 1; repeat (20) @(negedge ckk);
        if (lr_c !== 1'b0) err("reset released without a clock");
        // 3. the clock starts: release after exactly D edges
        e0 = edges; run = 1; wait (lr_c === 1'b1); #0.01;
        if (edges - e0 != D) err("release not D edges after clock start");
        repeat (10) @(negedge ckk); armed = 1;
        repeat (20) @(negedge ckk); if (seen != 0) err("strobe without a cause");
        // 4. one strobe each, drifting phase
        for (i = 0; i < N; i = i + 1) begin
            ph = PH0 + DRIFT * i / N; repeat (HOLD + 8 + ($random(sd) & 7)) @(negedge ckk);
            seen = 0; held = 0; ep = 1; @(posedge ckk) t0 = $realtime; @(negedge ckk) ep = 0; sent = sent + 1;
            repeat (18) @(negedge ckk);
            if (seen != 1) begin err("strobe seen other than once"); end
            if (!OLD && held != HOLD) err("strobe not held HOLD cycles");
        end
        // 5. reset of the link in operation: active at once, also between clock edges, and no strobe from it
        seen = 0;
        for (i = 0; i < 50; i = i + 1) begin
            @(negedge ckk) lr = 0; @(negedge lr_w) #0.001 if (lr_c !== 1'b0) err("reset waits for a clock edge");
            repeat (16) @(negedge ckk); lr = 1; repeat (24) @(negedge ckk); if (lr_c !== 1'b1) err("reset not released");
        end
        if (seen != 0) err("reset made a strobe");
        $display("LAT min %0d max %0d (1/100 period, launch edge to ROM edge that reads q) sent %0d errs %0d", lmin, lmax, sent, errs);
        if (lmin < 1199 || lmax > 1315) err("receive date outside 12.0 .. 13.144 periods");
        if (errs == 0 && lmax - lmin <= 115) $display("PAIR_CTL_PASS"); else $display("PAIR_CTL_FAIL");
        $finish;
    end
endmodule
