`timescale 1ns/1ps
// KV link master (ot_qwen_d2d_recovery_sfm) after a link fault, with the host asking for a link reset and a recovery clear all the time
// (run_pair_link_lock.sh).  Rule checked: no link reset without a die reset.  With LINK_RST_LOCK = 1 the link must stay stopped with the
// fault visible, never lower the bump to the ROM die and never send a new epoch strobe, until rst_n; then one boot starts it again.
// LINK_RST_LOCK = 0 is the old behaviour and must fail.  RND = 1: random inputs, only the bump and the strobe count are checked.
module tb_pair_link_lock;
    parameter integer LOCK = 1, RND = 0, SEED = 1;
    reg ck = 0; always #1 ck = ~ck;
    integer t = 0, err = 0, low = 0, strobes = 0, boots = 0, sd = SEED;
    reg rst_n = 0, ab = 0, boot = 0, bq = 0, rq = 0, clr = 0, txv = 0, rxv = 0; reg up_m = 1;
    wire fep, flr, prst, lu, dr, seen, rt, rec; wire [7:0] tf;
    wire up = up_m & prst;     // the PHY goes down with its reset, as the real one does
    ot_qwen_d2d_recovery_sfm #(.MASTER(1), .EPOCH_LRST(1), .LINK_RST_LOCK(LOCK)) dut (.ck(ck), .por_n(1'b1 & (t > 2)), .rst_n(rst_n), .abort(ab),
        .fault_cause(8'h04), .end_fault(1'b0), .p_tx_up(up), .p_tx_v(txv), .p_rx_v(rxv), .reset_req(rq), .recovery_clear(clr), .boot_begin(boot),
        .fwd_epoch_i(1'b0), .fwd_epoch_o(fep), .fwd_link_rst_n(flr), .phy_rst_n(prst), .epoch_begin(), .epoch(), .link_up(lu),
        .links_drained(dr), .link_reset_seen(seen), .retrained(rt), .transport_fault(tf), .recovering(rec), .recovery_cycles(), .epoch_begin_c());
    task chk(input ok, input [8*40-1:0] m); if (ok !== 1'b1) begin err = err + 1; if (err < 9) $display("ERR t=%0d %0s", t, m); end endtask
    always @(posedge ck) begin
        t <= t + 1; if (t > 4 && flr !== 1'b1) low <= low + 1; if (rst_n && fep) strobes <= strobes + 1;
    end
    initial begin
        if (!RND) begin
            repeat (10) @(negedge ck); rst_n = 1; repeat (20) @(negedge ck); boot = 1; @(negedge ck); boot = 0;
            repeat (20) @(negedge ck); chk(lu, "link up after boot"); chk(strobes == 1, "one strobe for one boot"); chk(tf == 0, "no fault yet");
            txv = 1; repeat (5) @(negedge ck); ab = 1; @(negedge ck); ab = 0; txv = 0; rq = 1; clr = 1;
            repeat (3000) @(negedge ck);
            chk(!lu, "link stays down after a fault"); chk(tf == 8'h04, "fault stays visible"); chk(dr, "link reports drained"); chk(rec, "link reports recovery");
            chk(low == 0, "bump to the ROM die stayed high"); chk(strobes == 1, "no new epoch without a die reset");
            boot = 1; repeat (3) @(negedge ck); boot = 0; repeat (50) @(negedge ck); chk(!lu && strobes == 1, "a boot request alone does not restart");
            rst_n = 0; repeat (40) @(negedge ck); rst_n = 1; rq = 0; clr = 0; repeat (5) @(negedge ck); chk(tf == 0, "die reset clears the fault");
            boot = 1; @(negedge ck); boot = 0; repeat (20) @(negedge ck); chk(lu, "link runs again after the die reset"); chk(strobes == 2, "one strobe for the second boot");
        end else begin
            repeat (200000) begin
                @(negedge ck); rst_n = ($random(sd) & 4095) != 0; bq = boot; boot = ($random(sd) & 63) == 0; if (boot && !bq) boots = boots + 1;
                ab = ($random(sd) & 127) == 0; rq = $random(sd); clr = $random(sd); up_m = ($random(sd) & 31) != 0; txv = ($random(sd) & 15) == 0; rxv = ($random(sd) & 15) == 0;
            end
            chk(low == 0, "bump to the ROM die stayed high"); chk(strobes > 20 && strobes <= boots, "strobes only from boots");
        end
        $display("PAIR_LINK_LOCK_%s lock=%0d rnd=%0d seed=%0d low=%0d strobes=%0d errs=%0d", err ? "FAIL" : "PASS", LOCK, RND, SEED, low, strobes, err); $finish;
    end
endmodule
