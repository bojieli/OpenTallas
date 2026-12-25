`timescale 1ns/1ps
// KV link master (ot_qwen_d2d_recovery_sfm, RECOVER_BY_RESET) after a link fault, against a model of the host (run_pair_link_recover.sh).
// Host model, from qkd_host_lifecycle.sv and the prompt core: request = recovery_active && links_drained; the rising edge of the request
// starts the full reset (link and ROM die) and a new boot; reset seen and trained are taken only while drained and in that order; then the
// recovery ends.  LAT = edges each way between host and link.  Checked: one full reset per fault, the recovery ends, the bump to the ROM die
// stays high, one strobe per boot, the link runs again.  RECOVER = 0 is the old behaviour and must fail.  RND = 1: random inputs, bump and strobes only.
module tb_pair_link_recover;
    parameter integer RECOVER = 1, RND = 0, SEED = 1, LAT = 80, NFAULT = 3;
    reg ck = 0; always #1 ck = ~ck;
    integer t = 0, err = 0, low = 0, strobes = 0, boots = 0, resets = 0, sd = SEED, k;
    reg por = 0, rst_n = 0, ab = 0, boot = 0, bq = 0, txv = 0, rxv = 0, rq_r = 0, clr_r = 0; reg up_m = 1;
    wire fep, flr, prst, lu, dr, seen, rt, rec; wire [7:0] tf;
    wire up = up_m & prst;     // the PHY goes down with its reset, as the real one does
    // host model
    reg act = 0, ws = 0, wt = 0, rq_q = 0, start = 0; integer seq = 0, ends = 0;
    reg [LAT-1:0] d_dr = 0, d_se = 0, d_rt = 0, d_rq = 0, d_cl = 0;
    wire h_dr = d_dr[LAT-1], h_se = d_se[LAT-1], h_rt = d_rt[LAT-1];
    wire h_rq = act & h_dr, fire = act & h_dr & ws & wt;
    always @(posedge ck) begin
        d_dr <= {d_dr, dr}; d_se <= {d_se, seen}; d_rt <= {d_rt, rt}; d_rq <= {d_rq, h_rq}; d_cl <= {d_cl, fire}; rq_q <= h_rq;
        if (start) begin act <= 1; ws <= 0; wt <= 0; end
        if (h_rq) ws <= ws | h_se; if (h_rq & ws) wt <= wt | h_rt;
        if (fire) begin act <= 0; ends <= ends + 1; end
    end
    wire rq = RND ? rq_r : d_rq[LAT-1], clr = RND ? clr_r : d_cl[LAT-1];
    ot_qwen_d2d_recovery_sfm #(.MASTER(1), .EPOCH_LRST(1), .RECOVER_BY_RESET(RECOVER)) dut (.ck(ck), .por_n(por), .rst_n(rst_n), .abort(ab),
        .fault_cause(8'h04), .end_fault(1'b0), .p_tx_up(up), .p_tx_v(txv), .p_rx_v(rxv), .reset_req(rq), .recovery_clear(clr), .boot_begin(boot),
        .fwd_epoch_i(1'b0), .fwd_epoch_o(fep), .fwd_link_rst_n(flr), .phy_rst_n(prst), .epoch_begin(), .epoch(), .link_up(lu),
        .links_drained(dr), .link_reset_seen(seen), .retrained(rt), .transport_fault(tf), .recovering(rec), .recovery_cycles(), .epoch_begin_c());
    task chk(input ok, input [8*48-1:0] m); if (ok !== 1'b1) begin err = err + 1; if (err < 9) $display("ERR t=%0d %0s", t, m); end endtask
    always @(posedge ck) begin
        t <= t + 1; if (por && flr !== 1'b1) low <= low + 1; if (rst_n && fep) strobes <= strobes + 1;
    end
    // the host's full reset: link and ROM die low together, boot 700 edges after the release
    always @(negedge ck) if (!RND && por) begin
        if (h_rq && !rq_q) begin seq = 1; resets = resets + 1; end
        if (seq != 0) begin
            seq = seq + 1; rst_n = !(seq > 7 && seq < 60); boot = seq == 760; if (seq == 760) boots = boots + 1; if (seq == 761) seq = 0;
        end
    end
    initial begin
        repeat (5) @(negedge ck); por = 1;
        if (!RND) begin
            repeat (10) @(negedge ck); rst_n = 1; repeat (20) @(negedge ck); boot = 1; boots = 1; @(negedge ck); boot = 0;
            repeat (20) @(negedge ck); chk(lu, "link up after boot"); chk(!dr && !seen && !rt, "no report without a fault");
            for (k = 1; k <= NFAULT; k = k + 1) begin
                txv = 1; repeat (5) @(negedge ck); ab = 1; @(negedge ck); ab = 0; txv = 0; repeat (60) @(negedge ck);
                chk(!lu && tf == 8'h04 && dr && rec, "stopped, fault visible, drained"); chk(strobes == k, "no strobe while stopped");
                start = 1; @(negedge ck); start = 0; repeat (4000) @(negedge ck);
                chk(resets == k, "exactly one full reset per fault"); chk(ends == k && !act, "host recovery ended"); chk(lu && tf == 0, "link runs again");
                chk(strobes == k + 1 && strobes == boots, "one strobe per boot"); chk(!dr && !seen && !rt, "report withdrawn");
            end
            chk(low == 0, "bump to the ROM die stayed high");
        end else begin
            repeat (200000) begin
                @(negedge ck); rst_n = ($random(sd) & 4095) != 0; bq = boot; boot = ($random(sd) & 63) == 0; if (boot && !bq) boots = boots + 1;
                ab = ($random(sd) & 127) == 0; rq_r = $random(sd); clr_r = $random(sd); up_m = ($random(sd) & 31) != 0; txv = ($random(sd) & 15) == 0; rxv = ($random(sd) & 15) == 0;
            end
            chk(low == 0, "bump to the ROM die stayed high"); chk(strobes > 20 && strobes <= boots, "strobes only from boots");
        end
        $display("PAIR_LINK_RECOVER_%s recover=%0d rnd=%0d lat=%0d low=%0d strobes=%0d boots=%0d resets=%0d ends=%0d errs=%0d", err ? "FAIL" : "PASS", RECOVER, RND, LAT, low, strobes, boots, resets, ends, err); $finish;
    end
endmodule
