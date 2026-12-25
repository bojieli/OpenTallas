`timescale 1ns/1ps
// PAIR-ELASTIC 2026-12-06: the latency-insensitive receive on EVERY slot-control form (+define+OT_PAIR_ELASTIC):
//   ot_qwen_static_slot_ctl (base), _s (safe5), _s7 (safe7, compute bound master), _sf (safe_fo), _sfm (KV bound master),
//   _sfm3.  One random receive stimulus (the TX side idle) drives all six; every cycle the five variant forms must equal
//   the base form on rx_v / rx_flit / fault_cause / epoch_abort, and the base form is checked against a scoreboard:
//   every compiled read returns the payload of its slot two edges after rx_expect_v (rx_v on the second edge), whatever the arrival lead (0..LEAD).
// Stimulus: N frames, slot = frame index mod 64, valid CRC; frame i is on the pins A_i and read at R_i = A_i + lead_i
// (leads random 0..LEAD, reads strictly ordered, at most one frame and one read per cycle).
// MUT (frame number MUTAT): 0 none; 1 read one edge BEFORE arrival; 2 bad CRC; 3 stale epoch; 4 frame sent twice;
//   5 frame dropped; 6 slot renumbered.  With MUT != 0 the run must abort and never deliver a wrong payload.
module tb_slot_ctl_elastic_forms;
    parameter integer SEED = 1, N = 400, LEAD = 40, MUT = 0, MUTAT = 137;
    localparam integer FW = 548, CW = 16, PW = FW + 19 + CW, NG = 13, T = 16 * N + 400;
    reg ck = 0; always #0.4167 ck = ~ck;
    reg rst_n = 0, eb = 0;
    wire [7:0] epoch = 8'h2a;
    // ---- schedule
    reg          a_v [0:T-1]; reg [PW-1:0] a_f [0:T-1];
    reg          r_v [0:T-1]; reg [5:0] r_s [0:T-1]; reg [FW-1:0] r_d [0:T-1];
    function automatic [FW-1:0] pay(input integer i);
        integer k; reg [575:0] w; begin for (k = 0; k < 18; k = k + 1) w[k*32 +: 32] = 32'h9e3779b9 * (i * 131 + k * 17 + SEED + 1); pay = w[FW-1:0]; end
    endfunction
    reg [FW+18:0] cb; wire [CW-1:0] cq; ot_qwen_crc_parallel #(.DW(FW+19), .CW(CW)) u_c (.d(cb), .q(cq));
    task automatic mk(input integer i, input [7:0] ep, input [5:0] slot, input flip, output [PW-1:0] f);
        begin cb = {1'b0, ep, 1'b0, 1'b1, 2'b00, slot, pay(i)}; #0; f = {cq, cb}; if (flip) f[77] = ~f[77]; end
    endtask
    integer i, t, a, r, lead, seed, extra;
    reg [PW-1:0] f;
    initial begin
        seed = SEED;
        for (t = 0; t < T; t = t + 1) begin a_v[t] = 0; r_v[t] = 0; a_f[t] = 0; r_s[t] = 0; r_d[t] = 0; end
        a = 20; r = 20;
        for (i = 0; i < N; i = i + 1) begin
            a = a + 1 + (($urandom(seed) % 4 == 0) ? $urandom(seed) % 12 : 0);       // bursts and gaps
            lead = $urandom(seed) % (LEAD + 1);
            if (a + lead <= r) lead = r + 1 - a;                                       // reads strictly ordered
            if (lead > 60) begin a = r + 1 - 60; lead = 60; end                        // never more than 60 early
            r = a + lead;
            if (MUT == 1 && i == MUTAT) begin r_v[a - 1] = 1; r_s[a - 1] = i[5:0]; r_d[a - 1] = pay(i); r = a - 1; end
            else begin r_v[r] = 1; r_s[r] = i[5:0]; r_d[r] = pay(i); end
            mk(i, (MUT == 3 && i == MUTAT) ? epoch - 8'd1 : epoch, (MUT == 6 && i == MUTAT) ? i[5:0] + 6'd1 : i[5:0], MUT == 2 && i == MUTAT, f);
            if (!(MUT == 5 && i == MUTAT)) begin a_v[a] = 1; a_f[a] = f; end
            if (MUT == 4 && i == MUTAT) begin a = a + 1; a_v[a] = 1; a_f[a] = f; end
        end
    end
    // ---- drive
    integer cyc = 0; always @(posedge ck) cyc <= cyc + 1;
    reg p_v = 0, e_v = 0; reg [PW-1:0] p_f = 0; reg [5:0] e_s = 0;
    always @(negedge ck) begin
        p_v <= rst_n && cyc + 1 < T ? a_v[cyc + 1] : 1'b0; p_f <= cyc + 1 < T ? a_f[cyc + 1] : {PW{1'b0}};
        e_v <= rst_n && cyc + 1 < T ? r_v[cyc + 1] : 1'b0; e_s <= cyc + 1 < T ? r_s[cyc + 1] : 6'd0;
    end
    // ---- the six forms (TX side idle: no write, no read, PHY up)
    wire [5:0] v; wire [6*FW-1:0] d; wire [6*8-1:0] fc; wire [5:0] ab;
    wire [NG-1:0] hk; wire [16*NG-1:0] he;
`define RXP .epoch(epoch), .wr_v(1'b0), .wr_observed_v(1'b0), .wr_slot(6'd0), .q_data({FW{1'b0}}), .rd_v(1'b0), .rd_slot(6'd0), \
            .rx_expect_v(e_v), .rx_expect_slot(e_s), .p_tx_up(1'b1), .p_tx_v(), .p_tx_flit(), .p_rx_v(p_v), .p_rx_flit(p_f)
    ot_qwen_static_slot_ctl      u0 (.clk(ck), .rst_n(rst_n), .epoch_begin(eb), `RXP, .rx_v(v[0]), .rx_flit(d[0*FW +: FW]),
                                     .epoch_abort(ab[0]), .fault_cause(fc[0 +: 8]), .rx_kill());
    ot_qwen_static_slot_ctl_s    u1 (.clk(ck), .rst_n(rst_n), .eb_k({4{eb}}), `RXP, .rx_v(v[1]), .rx_flit(d[1*FW +: FW]),
                                     .epoch_abort(ab[1]), .fault_cause(fc[8 +: 8]));
    ot_qwen_static_slot_ctl_s7   u2 (.clk(ck), .rst_n({8{rst_n}}), .eb_k({13{eb}}), .wr_slot_d(6'd0), `RXP, .rx_v(v[2]),
                                     .rx_flit(d[2*FW +: FW]), .epoch_abort(ab[2]), .epoch_abort_w(), .fault_cause(fc[16 +: 8]));
    ot_qwen_static_slot_ctl_sf   u3 (.clk(ck), .rst_n(rst_n), .eb_c({8{eb}}), `RXP, .rx_v(v[3]), .rx_v_nx(), .rx_flit(d[3*FW +: FW]),
                                     .epoch_abort(ab[3]), .ab_c(), .fault_cause(fc[24 +: 8]));
    ot_qwen_static_slot_ctl_sfm  u4 (.clk(ck), .rst_n(rst_n), .eb_c({8{eb}}), `RXP, .rx_v(v[4]), .rx_v_nx(), .rx_flit(d[4*FW +: FW]),
                                     .epoch_abort(ab[4]), .ab_c(), .fault_cause(fc[32 +: 8]));
    ot_qwen_static_slot_ctl_sfm3 #(.NG(NG)) u5 (.clk(ck), .rst_n(rst_n), .eb_c({12{eb}}), `RXP, .rx_v(v[5]), .rx_v_nx(),
                                     .rx_flit(d[5*FW +: FW]), .hk_c(hk), .he_c(he), .epoch_abort(ab[5]), .ab_c(), .fault_cause(fc[40 +: 8]));
    // ---- checks
    integer errs = 0, got = 0, wrong = 0, k, aborted_at = -1; reg live = 0;
    wire [FW-1:0] d0 = d[0 +: FW];
    always @(posedge ck) if (live) begin
        for (k = 1; k < 6; k = k + 1)
            if (v[k] !== v[0] || ab[k] !== ab[0] || fc[8*k +: 8] !== fc[0 +: 8] || (v[0] && d[k*FW +: FW] !== d0)) begin
                errs = errs + 1; if (errs < 6) $display("ERR form %0d differs from base at cyc %0d: v %b/%b ab %b/%b fc %h/%h", k, cyc, v[k], v[0], ab[k], ab[0], fc[8*k +: 8], fc[0 +: 8]); end
        // sfm3 STATUS header copies must follow the delivered word
        if (v[5] && (he !== {NG{d[5*FW + 517 +: 16]}})) begin errs = errs + 1; if (errs < 6) $display("ERR sfm3 he_c at %0d", cyc); end
        // sfm: all 13 abort copies agree, also the west ones that OT_KV_SYSC_WEST_ABORT_CRC_EARLY builds from the early CRC compare
        if (u4.abc !== {13{u4.abc[0]}}) begin errs = errs + 1; if (errs < 6) $display("ERR sfm abort copies differ at cyc %0d: %b", cyc, u4.abc); end
        if (v[0]) begin
            if (cyc < 1 || !r_v[cyc - 1] || d0 !== r_d[cyc - 1]) begin wrong = wrong + 1; if (wrong < 4) $display("ERR wrong / unplanned payload at cyc %0d", cyc); end
            else got = got + 1;
        end
        if (cyc >= 1 && r_v[cyc - 1] && !v[0] && !ab[0] && aborted_at < 0) begin errs = errs + 1; if (errs < 6) $display("ERR read without data, no abort, cyc %0d", cyc); end
        if (ab[0] && aborted_at < 0) aborted_at = cyc;
    end
    initial begin
        repeat (4) @(negedge ck); rst_n = 1; repeat (3) @(negedge ck); eb = 1; @(negedge ck); eb = 0; live = 1;
        repeat (T - 12) @(negedge ck);
        $display("FORMS seed %0d N %0d lead 0..%0d mut %0d : delivered %0d wrong %0d form-mismatch/err %0d abort_at %0d cause %02h",
                 SEED, N, LEAD, MUT, got, wrong, errs, aborted_at, fc[7:0]);
        if (MUT == 0 ? (errs == 0 && wrong == 0 && got == N && aborted_at < 0) : (errs == 0 && wrong == 0 && aborted_at >= 0))
            $display("FORMS_PASS"); else $display("FORMS_FAIL");
        $finish;
    end
endmodule
