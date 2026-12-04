`timescale 1ns/1ps
// tb_s81_kp4_lp_breg (S81 serdes redesign 12-03): exactness of the boundary-register form of the landed KP4 decoder.
// ot_s81_kp4_enc -> symbol-error channel -> two copies of ot_s81_kp4_dec_native_flat_lp on the same stream:
//   u_base = the kit form (OT_S81_KP4_CHN_OREG / _DLY_RQ / OT_S81_LPL_LOCALVLD off, module suffixed _base by the runner),
//   u_new  = all three on.  Required every cycle: q_* of u_new == q_* of u_base ONE cycle earlier; lock and the counters
//   equal on the SAME cycle.  A mid-stream reset repeats the run (compare windows closed around reset).
// Frames <= t must also come out exact against the beats sent (the compare is not vacuous).
module tb_s81_kp4_lp_breg;
    parameter integer MUT = 0;
    parameter integer NF = 150;
    reg clk = 0, rst_n = 0;
    always #0.41667 clk = ~clk;
    reg tx_v = 0; reg [511:0] tx_d = 0;
    wire p_v; wire [543:0] p_d; wire efault;
    ot_s81_kp4_enc u_e (.clk(clk), .rst_n(rst_n), .tx_v(tx_v), .tx_d(tx_d), .p_v(p_v), .p_d(p_d), .fault(efault));
    reg [543:0] ch_d = 0; reg ch_v = 0;
    wire bv, bf, bu, bl, nv, nf_, nu, nl; wire [511:0] bd, nd; wire [4:0] be, ne; wire [7:0] bs, ns;
    wire [31:0] bc, bx, br, nc_, nx, nr;
    ot_s81_kp4_dec_native_flat_lp_base u_base (.rst_n(rst_n), .p_v(ch_v), .p_d(ch_d), .q_v(bv), .q_d(bd), .q_first(bf), .q_unc(bu),
        .q_nerr(be), .q_seq(bs), .lock(bl), .n_corr(bc), .n_unc(bx), .n_relock(br), .ck_syn(clk), .ck_dly(clk), .ck_chn(clk), .ck_out(clk));
    ot_s81_kp4_dec_native_flat_lp #(.MUT(MUT)) u_new (.rst_n(rst_n), .p_v(ch_v), .p_d(ch_d), .q_v(nv), .q_d(nd), .q_first(nf_), .q_unc(nu),
        .q_nerr(ne), .q_seq(ns), .lock(nl), .n_corr(nc_), .n_unc(nx), .n_relock(nr), .ck_syn(clk), .ck_dly(clk), .ck_chn(clk), .ck_out(clk));
    integer f, b;
    reg [511:0] sent [0:(NF+64)*10]; integer nb = 0;
    reg run = 0;
    task automatic episode;
        integer i, j;
        begin
            run = 0; tx_v = 0; rst_n = 0; repeat (40) @(posedge clk); @(negedge clk); nb = 0; rst_n = 1; repeat (12) @(posedge clk);
            run = 1;
            for (i = 0; i < NF + 8; i = i + 1)
                for (j = 0; j < 10; j = j + 1) begin
                    @(negedge clk); tx_v = 1;
                    tx_d = {$urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom,
                            $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom};
                    sent[nb] = tx_d; nb = nb + 1;
                end
        end
    endtask
    // ---- channel: symbol errors per codeword
    integer cw_i = 0, wi = 0;
    reg [5439:0] emask = 0;
    task automatic draw(input integer n);
        integer m, p; reg used [0:543]; reg [9:0] ev;
        begin
            emask = 0;
            for (m = 0; m < 544; m = m + 1) used[m] = 0;
            m = 0;
            while (m < n) begin
                p = $urandom % 544;
                if (!used[p]) begin used[p] = 1; ev = 10'($urandom % 1023 + 1); emask[5439 - 10 * p -: 10] = ev; m = m + 1; end
            end
        end
    endtask
    always @(negedge clk) begin
        ch_v <= p_v;
        if (!rst_n) begin wi = 0; cw_i = 0; ch_d <= 0; end
        else if (p_v) begin
            if (wi % 10 == 0) draw((cw_i % 8 == 7) ? 16 + (cw_i / 8) % 7 : cw_i % 16);
            ch_d <= p_d ^ emask[5439 - 544 * (wi % 10) -: 544];
            if (wi % 10 == 9) cw_i = cw_i + 1;
            wi = wi + 1;
        end else ch_d <= 544'd0;
    end
    // ---- lockstep
    reg bv1, bf1, bu1; reg [511:0] bd1; reg [4:0] be1; reg [7:0] bs1;
    integer age = 0, cmp = 0, bad = 0, valid_beats = 0, frames = 0, unc = 0, corr_fr = 0, exact_beats = 0, wrong_beats = 0;
    integer cur_f = -1, ob = 0; reg cur_u = 0;
    always @(posedge clk) begin
        bv1 <= bv; bd1 <= bd; bf1 <= bf; bu1 <= bu; be1 <= be; bs1 <= bs;
        age <= rst_n ? age + 1 : 0;
        if (rst_n && age > 40) begin
            cmp = cmp + 1;
            if (nv !== bv1 || nf_ !== bf1 && bv1 || (bv1 && (nd !== bd1 || nu !== bu1 || ne !== be1 || ns !== bs1)) ||
                nl !== bl || nc_ !== bc || nx !== bx || nr !== br) begin
                bad = bad + 1;
                if (bad <= 6) $display("BREG_MISMATCH t=%0t v %b/%b first %b/%b nerr %h/%h seq %h/%h lock %b/%b corr %h/%h d_eq %b", $time, nv, bv1, nf_, bf1, ne, be1, ns, bs1, nl, bl, nc_, bc, nd === bd1);
            end
            if (nv) begin
                valid_beats = valid_beats + 1;
                if (nf_) begin frames = frames + 1; if (nu) unc = unc + 1; else if (ne != 0) corr_fr = corr_fr + 1; ob = 0; cur_u = nu; cur_f = (cur_f < 0 || !run) ? ns : cur_f + 1; end
                if (!cur_u && cur_f >= 0 && 10 * cur_f + ob < nb) begin if (nd === sent[10 * cur_f + ob]) exact_beats = exact_beats + 1; else wrong_beats = wrong_beats + 1; end
                ob = ob + 1;
            end
        end else if (!rst_n) cur_f = -1;
    end
    initial begin
        episode;
        episode;
        repeat (60) begin @(negedge clk); tx_d = 0; end
        if (bad == 0 && frames > NF && corr_fr > 0 && unc > 0 && exact_beats > 10 * NF && wrong_beats == 0)
            $display("BREG_LOCKSTEP PASS MUT=%0d compared=%0d valid_beats=%0d frames=%0d corrected_frames=%0d uncorrectable=%0d exact_beats=%0d wrong=%0d mismatches=%0d", MUT, cmp, valid_beats, frames, corr_fr, unc, exact_beats, wrong_beats, bad);
        else
            $display("BREG_LOCKSTEP FAIL MUT=%0d compared=%0d valid_beats=%0d frames=%0d corrected_frames=%0d uncorrectable=%0d exact_beats=%0d wrong=%0d mismatches=%0d", MUT, cmp, valid_beats, frames, corr_fr, unc, exact_beats, wrong_beats, bad);
        $finish;
    end
endmodule
