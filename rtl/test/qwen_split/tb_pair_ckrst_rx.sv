`timescale 1ns/1ps
// ot_pair_ckrst_rx with a 149-stage synchronous relay chain behind it (the longest die chain).  Cases by plusargs:
//   +PH=<0..99> release phase in 1/100 period; +STOP=1 clock stopped before the second assertion, started again before the release;
//   +LATE=1 first clock edge only after the reset was asserted (power-up); +PULSE=1 a short assertion while the count runs.
// Checked: assertion without an edge, exact release date, every chain stage in reset at the release, >= 78 clocked edges in reset
// (DIE-HEAD-QC plan requirement).  -DOLD: the control, a synchronous relay on the pad as today.
module tb_pair_ckrst_rx;
    localparam integer N = 149, FLUSH = 512, SYNC = 3, MINLOW = 78; localparam real T = 0.8334;
    reg run = 1'b0, ck = 1'b0, rst_n = 1'b1; integer ph = 50, stop = 0, late = 0, pulse = 0, err = 0, rel; wire root, rst_o;
    always begin #(T / 2) if (run) ck = 1'b1; #(T / 2) ck = 1'b0; end
`ifdef OLD
    reg r; assign root = ck, rst_o = r; always @(posedge ck) r <= rst_n;
`else
    ot_pair_ckrst_rx #(.FLUSH(FLUSH), .SYNC(SYNC)) dut (.ck_pad_i(ck), .rst_n_pad_i(rst_n), .ck_root_o(root), .clk(root), .die_rst_n_o(rst_o));
`endif
    reg [N-1:0] ch; always @(posedge root) ch <= {ch[N-2:0], rst_o};          // no reset: starts unknown
    integer hi = 0, low = 0;
    always @(posedge root) begin
        if (rst_o === 1'b0) low <= low + 1;
        if (rst_o === 1'b1 && hi == 0) begin
            hi = 1; low <= 0;
            if (ch !== {N{1'b0}}) begin err = err + 1; $display("ERR chain not in reset at the release"); end
            if (low < MINLOW) begin err = err + 1; $display("ERR only %0d clocked edges in reset", low); end
        end
    end
    task automatic chk(input v, input [255:0] s); if (rst_o !== v) begin err = err + 1; $display("ERR %0s: %b", s, rst_o); end endtask
    task automatic wait_rel(output integer e); begin e = 0; while (rst_o !== 1'b1 && e < 2000) begin @(posedge root); #0.01 e = e + 1; end end endtask
    initial begin
        if ($value$plusargs("PH=%d", ph)) ; if ($value$plusargs("STOP=%d", stop)) ; if ($value$plusargs("LATE=%d", late)) ; if ($value$plusargs("PULSE=%d", pulse)) ;
        #1; if (!late) begin run = 1; #20; end
        rst_n = 1'b0; #0.05 chk(1'b0, "assert without a clock edge");
        #30 run = 1; #20;
        @(posedge ck); #(T * ph / 100.0) rst_n = 1'b1; wait_rel(rel);
        if (rel < FLUSH + SYNC || rel > FLUSH + SYNC + 1) begin err = err + 1; $display("ERR release after %0d edges", rel); end
        repeat (400) @(posedge root); #0.01 if (ch !== {N{1'b1}}) begin err = err + 1; $display("ERR chain not released"); end
        if (stop) begin @(negedge ck); #0.01 run = 0; #5; end
        rst_n = 1'b0; #0.05 chk(1'b0, "second assertion"); hi = 0; #7 run = 1;
        repeat (3) @(posedge ck); #(T * ph / 100.0) rst_n = 1'b1;                  // short: the block itself must stretch it
        if (pulse) begin repeat (100) @(posedge ck); #0.2 rst_n = 1'b0; #(T / 4) rst_n = 1'b1; end
        wait_rel(rel); if (rel < FLUSH + SYNC || rel > FLUSH + SYNC + 1) begin err = err + 1; $display("ERR second release after %0d edges", rel); end
        repeat (2) @(posedge root);
        $display("PAIR_CKRST_%s ph=%0d stop=%0d late=%0d pulse=%0d errs=%0d", err ? "FAIL" : "PASS", ph, stop, late, pulse, err); $finish;
    end
endmodule
