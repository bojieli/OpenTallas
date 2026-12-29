`timescale 1ns/1ps
// OT_S81SL_LEP_NAKED: stage-hop beats that leave without a user tag.  One end LEP (ot_s81sl_lep_mu_a), three users, NB beats each,
// one beat every 2 clocks, GAP clocks between users.  All commands LATE clocks late (negative = early).  +WIN=0: no command at all.
// Counts the beats whose tag on the link is missing or another user's.  EXP = expected fault.
module tb;
    localparam integer NB = 80;
    integer late = 0, gap = 0, kind = 2, win = 1, exp = 0;
    reg clk = 0, rst_n = 0; always #0.5 clk = ~clk;
    reg [1103:0] ro = 0; reg [33:0] mc = 0; wire f; wire [1:0] lv; reg [1:0] lr = 0; wire [552:0] d0, d1;
    ot_s81sl_lep_mu_a #(.SRAM(0), .NB(NB)) u (.clk(clk), .rst_n(rst_n), .ro(ro), .ri(), .lo0_v(lv[0]), .lo0_r(lr[0]), .lo0_d(d0),
        .lo1_v(lv[1]), .lo1_r(lr[1]), .lo1_d(d1), .li0_v(1'b0), .li0_r(), .li0_d(553'd0), .li1_v(1'b0), .li1_r(), .li1_d(553'd0),
        .rxv(), .sl_f(1'b0), .l0_f(3'd0), .l1_f(3'd0), .mu_c(mc), .mu_rt(), .ml_wv(), .ml_wd(), .ml_rv(1'b0), .ml_rd(1104'd0), .ml_f(1'b0), .fault(f));
    always @(posedge clk) lr <= lv;
    integer c = 0, i, n, wrong = 0, none = 0, sent = 0;
    // the frame on its way into the transmit FIFO: tag bit and user of every ring beat
    always @(posedge clk) if (rst_n && u.u.rov) begin
        sent = sent + 1;
        if (!u.u.fr[1045]) none = none + 1; else if (u.u.fr[1056:1047] != u.u.roq[29:20]) wrong = wrong + 1;
    end
    initial begin
        void'($value$plusargs("LATE=%d", late)); void'($value$plusargs("GAP=%d", gap)); void'($value$plusargs("KIND=%d", kind));
        void'($value$plusargs("WIN=%d", win)); void'($value$plusargs("EXP=%d", exp));
        repeat (20) @(posedge clk); rst_n <= 1; repeat (100) @(posedge clk);
        for (c = 0; c < 3 * (2 * NB + gap) + 400; c = c + 1) begin
            ro <= 1104'd0; mc <= 34'd0;
            for (i = 0; i < 3; i = i + 1) begin
                n = c - 100 - i * (2 * NB + gap);
                if (n >= 0 && n < 2 * NB && n % 2 == 0) begin ro[0] <= 1'b1; ro[3:1] <= 3'(kind); ro[29:20] <= 10'(i + 3); ro[60:40] <= 21'(n / 2); end
                if (win != 0 && n == late - 1) mc <= {21'(100 + i), 10'(i + 3), 3'b001};
            end
            @(posedge clk);
        end
        $display("RESULT late %0d gap %0d kind %0d win %0d: beats %0d untagged %0d wrong user %0d fault %0d %s", late, gap, kind, win, sent, none, wrong, f, f === (exp != 0) ? "PASS" : "FAIL");
        $finish;
    end
endmodule
