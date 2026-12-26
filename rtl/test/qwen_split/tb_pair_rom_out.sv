`timescale 1ps/1ps
// ot_pair_rom_out: the pads fall without a clock, release on the clock, follow the HOST, never glitch; the link
// reset is low in every die reset and one edge behind its input otherwise; MUT 1 = clear path cut, 2 = no flush.
// The HOST level comes through a lane of 40 registers that keeps its old contents while the clock stands.
module tb_pair_rom_out;
    parameter integer MUT = 0;
    localparam integer STG = 6, FL = 256;
    reg clk = 0, run = 0, por_n = 1'bx, rom = 1'bx, ep = 0, lr = 1;
    always #416 if (run) clk = ~clk;
    wire ck_o, rst_o, ep_o, lr_o;
    ot_pair_rom_out #(.STG(STG), .FLUSH(MUT == 2 ? 1 : FL)) dut (.clk(clk), .ck_i(clk), .por_n_i(MUT == 1 ? 1'b1 : por_n), .rom_rst_n_i(lane[39]), .fwd_epoch_i(ep), .fwd_lrst_n_i(lr),
        .rom_ck_o(ck_o), .rom_rst_n_o(rst_o), .fwd_epoch_o(ep_o), .fwd_lrst_n_o(lr_o));
    reg [39:0] lane; always @(posedge clk) lane <= {lane[38:0], rom};
    integer bad = 0, n = 0, i, t_edge = 0; reg armed = 0;
    task chk(input ok, input [40*8-1:0] what); begin n = n + 1; if (ok !== 1'b1) begin bad = bad + 1; $display("BAD %0t %0s", $time, what); end end endtask
    always @(posedge clk) t_edge = $time;
    always @(rst_o) if (armed && rst_o === 1'b1) chk($time == t_edge, "release off the clock edge");
    always @(ck_o or ep_o or lr_o) begin #0; chk(ck_o === clk && ep_o === ep, "forwarded level"); chk(!(lr_o === 1'b1 && rst_o === 1'b0), "link reset high in die reset"); end
    reg lr_d = 0; always @(posedge clk) begin lr_d <= lr & rst_o; #1 if (por_n === 1'b1) chk(lr_o === (lr_d & rst_o), "link reset date"); end
    initial begin
        #1000 por_n = 0; #10 chk(rst_o === 1'b0 && lr_o === 1'b0, "low without any clock"); armed = 1;
        rom = 0; #5000 run = 1; repeat (12) @(negedge clk);
        por_n = 1; repeat (FL + 20) @(negedge clk); chk(rst_o === 1'b0, "stays low while the HOST holds");
        rom = 1; for (i = 1; i < STG + 40; i = i + 1) begin @(negedge clk); chk(rst_o === 1'b0, "released early"); end
        @(negedge clk); chk(rst_o === 1'b1, "release after STG edges");
        ep = 1; repeat (4) @(negedge clk); ep = 0; lr = 0; repeat (3) @(negedge clk); lr = 1;
        rom = 0; repeat (STG + 40) @(negedge clk); chk(rst_o === 1'b0, "HOST pulls it low");
        rom = 1; repeat (STG + 42) @(negedge clk); chk(rst_o === 1'b1, "second release");
        @(posedge clk) #100 run = 0; #3000 por_n = 0; #1 chk(rst_o === 1'b0 && lr_o === 1'b0, "falls with a stopped clock");
        #3000 por_n = 1; #3000 chk(rst_o === 1'b0, "no release without a clock");
        rom = 0; run = 1; repeat (FL + 60) begin @(negedge clk); chk(rst_o === 1'b0, "old lane level lets QC out"); end
        rom = 1; repeat (STG + 40) @(negedge clk); chk(rst_o === 1'b1, "third release");
        for (i = 0; i < 200; i = i + 1) begin #(($random & 1023) + 300) por_n = 0; #1 chk(rst_o === 1'b0, "async clear"); #(($random & 2047) + 100) por_n = 1; repeat (FL + 4) @(negedge clk); chk(rst_o === 1'b1, "release"); end
        $display("checks %0d bad %0d", n, bad); if (bad) $display("FAIL"); else $display("PASS"); $finish;
    end
endmodule
