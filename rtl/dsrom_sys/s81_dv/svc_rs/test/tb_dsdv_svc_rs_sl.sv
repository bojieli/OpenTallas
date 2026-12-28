`timescale 1ns/1ps
// RD-SVC-LO-RS transaction equivalence of the sliced tree tiles against the as-built hop timing (5 cycles a hop).
// dn: root -> node 1 -> node 2.  ro: node 2 -> node 1 -> entry node 0.  Every word must arrive unchanged, in order,
// exactly N + 2 cycles after the full-width tree would deliver it (CONTRACT.md); bursts of 2 (dn: SEL pair / P header)
// and 3 (ro: SO gather beat) included, spaced by the queue.
// FAULTS planted: FLIP (one data bit of one phit on a link), DROP (one phit), FAST (burst of 5, contract broken),
// MUTQ (pacing queue absent).  A planted run PASSES this bench's check only if it prints FAIL.
module tb_dsdv_svc_rs_sl;
    parameter integer N = 4, FLIP = 0, DROP = 0, FAST = 0, MUTQ = 0, WORDS = 600;
    parameter integer HD = 8, HWB = 8;              // host-write pacer depth; longest hw burst (the 8-credit window)
    localparam integer QL = (512 + N - 1) / N, HL = (291 + N - 1) / N, DW = QL + HL + 2;
    localparam integer LW = (513 + N - 1) / N, RW = LW + 1;
    reg ck = 0; always #1 ck = !ck;
    reg rn = 0;
    integer cyc = 0; always @(posedge ck) cyc <= cyc + 1;
    function automatic [815:0] rnd();
        for (int i = 0; i < 26; i++) rnd = {rnd[783:0], $urandom};
    endfunction
    // ---------------------------------------------------------------- dn
    reg [804:0] src = 0;
    wire [804:0] cw [0:2]; wire [4*DW-1:0] dno [0:2], dni [0:2]; wire [2:0] dflt;
    reg hit_f = 0, hit_d = 0;
    assign dni[0] = '0;
    genvar n;
    generate for (n = 1; n < 3; n++) begin : g_l
        reg [DW-1:0] w;
        always @* begin
            w = dno[n-1][0 +: DW];
            if (n == 2 && FLIP && !hit_f && cyc > 1500 && w[QL]) w[3] = !w[3];
            if (n == 2 && DROP && !hit_d && cyc > 1500 && w[QL]) w[QL] = 1'b0;
        end
        assign dni[n] = {{(3*DW){1'b0}}, w};
    end endgenerate
    always @(posedge ck) begin
        if (FLIP && cyc > 1500 && dno[1][QL]) hit_f <= 1'b1;
        if (DROP && cyc > 1500 && dno[1][QL]) hit_d <= 1'b1;
    end
    generate for (n = 0; n < 3; n++) begin : g_d
        dsdv_svc_rs_dnsl #(.N(N), .MUT(n == 0 ? MUTQ : 0), .FM_DI(4'h1), .FM_DO(4'h1), .HD(HD)) u (.ck(ck), .rn(rn),
            .par(n == 0 ? 3'd0 : 3'd1), .chm(4'h1), .src(n == 0 ? src : 805'd0), .dn_i(dni[n]), .dn_o(dno[n]),
            .cs_w(cw[n]), .fault(dflt[n]));
    end endgenerate
    // expected queues (cycle, word) per node and stream
    reg [511:0] eq [0:2][0:4095]; integer eqc [0:2][0:4095]; integer qn = 0, qi [0:2];
    reg [290:0] eh [0:2][0:4095]; integer ehc [0:2][0:4095]; integer hn = 0, hi [0:2];
    // ---------------------------------------------------------------- ro (node 0 = entry)
    reg [2:0] av = 0; reg [512:0] ad [0:2];
    wire [4*RW-1:0] roo [0:2], rii [0:2]; wire [2:0] rflt, rmv; wire [512:0] rmd [0:2];
    generate for (n = 0; n < 2; n++) begin : g_rl
        assign rii[n] = {{(3*RW){1'b0}}, roo[n+1][0 +: RW]};
    end endgenerate
    assign rii[2] = '0;
    generate for (n = 0; n < 3; n++) begin : g_r
        dsdv_svc_rs_rosl #(.N(N), .ENTRY(n == 0), .MUT(MUTQ), .FM_RI(4'h1), .FM_RO(4'h1)) u (.ck(ck), .rn(rn),
            .par(3'd1), .chr(n == 2 ? 4'h0 : 4'h1), .pf(4'h0), .pwin(1'b0), .a_v(av[n]), .a_d(ad[n]), .pp_v(1'b0),
            .pp_d(513'd0), .gw_v(1'b0), .gw_d(513'd0), .ri(rii[n]), .ro(roo[n]), .rm_v(rmv[n]), .rm_d(rmd[n]),
            .fault(rflt[n]));
    end endgenerate
    reg [512:0] ew [0:4095]; integer ewc [0:4095]; integer wn = 0, wi = 0, err = 0;
    always @(negedge ck) if (rn) begin
        for (int t = 0; t < 3; t++) begin
            if (cw[t][0] === 1'b1) begin
                if (qi[t] >= qn || cw[t][512:1] !== eq[t][qi[t]] || cyc != eqc[t][qi[t]]) err++;
                qi[t]++;
            end
            if (cw[t][513] === 1'b1) begin
                if (hi[t] >= hn || cw[t][804:514] !== eh[t][hi[t]] || cyc != ehc[t][hi[t]]) err++;
                hi[t]++;
            end
        end
        if (rmv[0] === 1'b1) begin
            if (wi >= wn || rmd[0] !== ew[wi] || cyc != ewc[wi]) err++;
            wi++;
        end
    end
    // a burst of b words leaves one serializer word every N cycles: word k starts max(k N, k) after the first
    task automatic dn_burst(input integer b, input bit hwpart);
        integer c0;
        reg [815:0] r;
        c0 = cyc;
        for (int k = 0; k < b; k++) begin
            r = rnd();
            src = '0;
            if (!hwpart) begin
                src[512:1] = r[511:0]; src[0] = 1'b1;
                for (int t = 0; t < 3; t++) begin eq[t][qn] = r[511:0]; eqc[t][qn] = c0 + k*N + 5*t + N + 3; end
                qn++;
            end else begin
                src[804:514] = r[290:0]; src[513] = 1'b1;
                for (int t = 0; t < 3; t++) begin eh[t][hn] = r[290:0]; ehc[t][hn] = c0 + k*N + 5*t + N + 3; end
                hn++;
            end
            @(negedge ck);
        end
        src = '0;
        repeat (b*N + $urandom % 6) @(negedge ck);
    endtask
    task automatic ro_burst(input integer node, input integer b);
        integer c0; reg [815:0] r;
        c0 = cyc;
        for (int k = 0; k < b; k++) begin
            r = rnd();
            av[node] = 1'b1; ad[node] = r[512:0];
            ew[wn] = r[512:0]; ewc[wn] = c0 + k*N + 5*node + 1 + N + 2; wn++;
            @(negedge ck);
        end
        av = 0;
        repeat (b*N + 20 + $urandom % 6) @(negedge ck);
    endtask
    initial begin
        for (int t = 0; t < 3; t++) begin qi[t] = 0; hi[t] = 0; ad[t] = 0; end
        repeat (4) @(negedge ck); rn = 1; repeat (8) @(negedge ck);
        fork
            for (int w = 0; w < WORDS; w++) begin
                bit h; h = ($urandom % 3) == 0;
                dn_burst(FAST ? 5 : (h && w % 8 == 0) ? HWB : 1 + $urandom % 2, h);
            end
            for (int w = 0; w < WORDS/4; w++) ro_burst($urandom % 3, FAST ? 5 : 1 + $urandom % 3);
        join
        repeat (100) @(negedge ck);
        $display("N=%0d FLIP=%0d DROP=%0d FAST=%0d MUTQ=%0d dn q %0d/%0d/%0d of %0d hw %0d/%0d/%0d of %0d ro %0d of %0d mismatch %0d dnfault %b rofault %b",
                 N, FLIP, DROP, FAST, MUTQ, qi[0], qi[1], qi[2], qn, hi[0], hi[1], hi[2], hn, wi, wn, err, dflt, rflt);
        $display("%s", (err == 0 && dflt == 0 && rflt == 0 && qi[0] == qn && qi[1] == qn && qi[2] == qn && hi[2] == hn &&
                        wi == wn && qn > 0 && hn > 0 && wn > 0) ? "PASS" : "FAIL");
        $finish;
    end
endmodule
