`timescale 1ns/1ps
// Unit bench of ot_s81_rxv_live: when does the lane's receive enable open?
module tb_s81_rxv_live;
    localparam integer L = 256;
    reg ck = 0, rs = 0, live = 0, en = 0; wire o; integer bad = 0, n, i;
    always #0.4165 ck = ~ck;
    ot_s81_rxv_live #(.LIVE(L)) dut (.ck(ck), .rs(rs), .live(live), .en_i(en), .en_o(o));
    task step(input integer k); repeat (k) @(negedge ck); endtask
    task chk(input logic want, input string s); if (o !== want) begin bad++; $display("WRONG %s: en_o %b, want %b", s, o, want); end endtask
    task restart; begin rs = 0; live = 0; en = 0; step(3); chk(0, "in reset"); rs = 1; en = 1; end endtask
    initial begin
        // 1: exact opening edge: live register + LIVE counted clocks
        restart; live = 1; n = 0; while (o !== 1 && n < 2*L) begin step(1); n++; end
        if (n != L + 1) begin bad++; $display("WRONG opening after %0d clocks, want %0d", n, L + 1); end
        // 2: stays open when the link drops later (retraining is the link layer's job, as before)
        live = 0; step(5); chk(1, "open, link dropped"); en = 0; step(5); chk(1, "open, en_i low");
        // 3: reset closes at once, without a clock edge
        #0.1 rs = 0; #0.05 chk(0, "reset without a clock edge");
        // 4: the partner comes up late: a fixed count from the own release would be open here
        restart; step(3*L); chk(0, "link not live yet"); live = 1; step(L - 1); chk(0, "LIVE-1 live clocks");
        // 5: one clock of link loss starts the count again
        restart; live = 1; step(L - 1); live = 0; step(1); live = 1; step(L - 2); chk(0, "count restarted"); step(10); chk(1, "open after the restarted count");
        // 6: endpoint still in reset
        restart; en = 0; live = 1; step(3*L); chk(0, "endpoint in reset");
        // 7: random link flaps, checked against a reference
        restart; n = 0; i = 0;
        repeat (20000) begin
            live = ($urandom_range(299) != 0); @(posedge ck); #0.05;
            if (i < L) i = n ? i + 1 : 0; n = live;
            if (o !== (i >= L)) begin bad++; if (bad < 9) $display("WRONG random: en_o %b, run %0d", o, i); end
            @(negedge ck);
            if ($urandom_range(1999) == 0) begin rs = 0; step(1); rs = 1; n = 0; i = 0; end
        end
        if (bad == 0) $display("PASS rxv_live"); else $display("FAIL rxv_live: %0d", bad); $finish;
    end
endmodule
