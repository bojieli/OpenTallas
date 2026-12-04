`timescale 1ns/1ps
// Construct (c) ring form: k = 3 loop (address reg, memory core, accumulate reg) with P added stages, L = 3 + P slots,
// N chains, chain-private memory words {chain, addr}.  Reference per chain: the same loop with P = 0 and that chain alone.
// Equality: for every chain, the state of iteration n equals the reference's iteration n.
module dc_tb_ring #(parameter integer L = 3, parameter integer N = 1, parameter integer P = 0, parameter integer FIRST = 0,
                    parameter integer MUTW = 0, parameter integer ITER = 60) (input wire ck, input wire rst_n);
    wire [2:0] slot3; wire sv;
    localparam integer CW = (L <= 2) ? 1 : $clog2(L);
    wire [CW-1:0] slot;
    ot_dc_ilv_sched #(.L(L), .N(N)) u_s (.ck(ck), .rst_n(rst_n), .slot(slot), .slot_v(sv));
    integer age = 0;
    always @(posedge ck) if (rst_n) age <= age + 1;
    wire        fb_v; wire [18:0] fb;                     // {chain[2:0], state[15:0]}
    wire        ent_v = (age < L) ? (sv && rst_n) : fb_v;
    wire [2:0]  ent_c = (age < L) ? 3'(FIRST + slot) : fb[18:16];
    wire [15:0] ent_s = (age < L) ? 16'h1000 + 16'(ent_c) * 16'h0357 : fb[15:0];
    integer itn [0:7]; reg [15:0] got [0:7][0:ITER-1]; reg [15:0] stim [0:7][0:ITER-1];
    reg [15:0] x = 0;
    // the producer of the iteration input is statically scheduled: it knows the slot, not the tag in the ring
    wire [2:0] pc = 3'(FIRST + slot);
    wire       pv = sv && rst_n;
    always @(negedge ck) x = (itn[pc] < ITER) ? stim[pc][itn[pc]] : 16'd0;
    // stage 1: address register
    reg v1; reg [2:0] c1; reg [15:0] s1, x1; reg [6:0] aq;
    // stage 2: memory core
    reg v2; reg [2:0] c2; reg [15:0] s2, x2; wire [15:0] rd;
    // stage 3: accumulate (reduction order inside a chain unchanged)
    reg v3; reg [2:0] c3; reg [15:0] s3;
    wire [2:0] wc = MUTW ? c3 + 3'd1 : c3;                // mutant: write lands in the neighbouring chain's words
    tb_dc_slowmem #(.AW(7)) u_mem (.clk(ck), .r_ce_in(v1), .r_addr_in(aq), .rd_out(rd), .w_ce_in(v3),
        .w_addr_in({wc, s3[7:4]}), .wd_in(s3 ^ 16'h0f0f));
    always @(posedge ck or negedge rst_n)
        if (!rst_n) begin v1 <= 0; v2 <= 0; v3 <= 0; end
        else begin v1 <= ent_v; v2 <= v1; v3 <= v2; end
    always @(posedge ck) begin
        c1 <= ent_c; s1 <= ent_s; x1 <= x; aq <= {ent_c, ent_s[3:0]};
        c2 <= c1; s2 <= s1; x2 <= x1;
        c3 <= c2; s3 <= {s2[14:0], s2[15]} + rd + x2;
    end
    ot_dc_ilv_delay #(.W(19), .P(P)) u_d (.ck(ck), .rst_n(rst_n), .i_v(v3), .i({c3, s3}), .o_v(fb_v), .o(fb));
    integer j, n_iter = 0;
    initial for (j = 0; j < 8; j = j + 1) itn[j] = 0;
    always @(posedge ck) if (rst_n) begin
        if (pv && itn[pc] < ITER) itn[pc] <= itn[pc] + 1;
        if (v3 && out_n[c3] < ITER) begin got[c3][out_n[c3]] = s3; out_n[c3] = out_n[c3] + 1; n_iter = n_iter + 1; end
    end
    integer out_n [0:7];
    initial for (j = 0; j < 8; j = j + 1) out_n[j] = 0;
endmodule
module tb;
    localparam integer ITER = 60, K = 3, P = `DC_P, L = K + P, N = `DC_N;
    reg ck = 0; always #0.5 ck = ~ck;
    reg rst_n = 0;
    integer c, i, bad = 0, cyc0, cycN;
    reg [15:0] stim [0:7][0:ITER-1];
    // DUT delay line may be built wrong by the mutant DC_PX (stages that do not match the slot schedule)
    dc_tb_ring #(.L(L), .N(N), .P(P + `DC_PX), .MUTW(`DC_MUTW), .ITER(ITER)) u_dut (.ck(ck), .rst_n(rst_n));
    genvar g;
    for (g = 0; g < N; g = g + 1) begin : g_ref
        dc_tb_ring #(.L(K), .N(1), .P(0), .FIRST(g), .ITER(ITER)) u (.ck(ck), .rst_n(rst_n));
        integer a, b;
        initial begin
            #1;
            for (b = 0; b < ITER; b = b + 1) begin u.stim[g][b] = stim[g][b]; u_dut.stim[g][b] = stim[g][b]; end
        end
        initial begin
            wait (rst_n); repeat (ITER * (L + K) + 40) @(negedge ck);
            if (u.out_n[g] != ITER || u_dut.out_n[g] != ITER) bad = bad + 1;
            for (a = 0; a < ITER; a = a + 1)
                if (u_dut.got[g][a] !== u.got[g][a] || ^u.got[g][a] === 1'bx) bad = bad + 1;
        end
    end
    integer t = 0, tlast = 0;
    always @(posedge ck) if (rst_n) begin t <= t + 1; if (u_dut.v3 && u_dut.n_iter < N * ITER) tlast <= t; end
    initial begin
        for (c = 0; c < 8; c = c + 1) for (i = 0; i < ITER; i = i + 1) stim[c][i] = $urandom;
        repeat (4) @(negedge ck); rst_n = 1;
        repeat (ITER * (L + K) + 60) @(negedge ck);
        $display("%s ring k=%0d P=%0d N=%0d iters=%0d dut_clocks=%0d (one chain at k: %0d for %0d) bad=%0d",
                 bad ? "FAIL" : "PASS", K, P, N, u_dut.n_iter, tlast + 1, K * ITER, ITER, bad);
        $finish;
    end
endmodule
