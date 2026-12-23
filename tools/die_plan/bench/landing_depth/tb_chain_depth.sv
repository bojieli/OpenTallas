// DIE-KV 12-23: per-type start-chain depth is absorbed by the strap K, not by a new schedule table.
// One logical crossing (logical K = KB, equal origins).  READER (receiver type) start chain depth R: its count origin is R clk edges
// later than the logical origin; WRITER (sender type) start chain depth W: its t_rst_n arrives W fclk edges later; the sender word
// carries its LOGICAL count (physical count + W).  The ring gets strap_k = KB - R + W (clock_landing_verify.strap_k, no raw term).
// Check: after the ring is armed, q at receiver LOGICAL count rl equals logical sender count rl - KB - 1, for every (R, W), and the
// stream of the (R,W) configuration is the same as the unchanged partner (R=0,W=0).  DELTA = mutant strap offset: must FAIL.
`timescale 1ns/1ps
module tb_chain_depth;
  localparam int W_ = 32;
  localparam int KB = `TBK;
  localparam int R = `TBR;
  localparam int WD = `TBWD;
  localparam int DELTA = `TBDELTA;
  logic clk = 0, fclk = 0, rst_n = 0, t_rst_n = 0;
  logic [W_-1:0] d = '0;
  wire [W_-1:0] q; wire ready, fault;
  ot_dp_clk_landing_cas #(.W(W_), .DEPTH(8)) dut (.fclk(fclk), .t_rst_n(t_rst_n), .clk(clk), .rst_n(rst_n), .rst_xn(1'b1),
                                                  .strap_k(7'(KB - R + WD + DELTA)), .d(d), .q(q), .ready(ready), .fault(fault));
  always #5 clk = ~clk;
  initial begin #3; forever #5 fclk = ~fclk; end
  // logical start event: clk edge cyc == 20; fclk edges counted from the same time
  int cyc = 0, fcnt = 0, sp = 0, rp = 0;
  logic start_f = 0;
  always @(posedge clk) begin
    #2; cyc++;
    if (cyc == 20) start_f = 1;               // logical origin
    if (cyc == 20 + R) rst_n = 1;             // reader start R clk edges later
    if (cyc == 20 + 1000) begin start_f = 0; rst_n = 0; end   // epoch end (not used by the check)
  end
  // sender: t_rst_n rises WD fclk edges after the logical origin; data = logical sender count = physical count + WD
  int fe = 0; bit started = 0;
  always @(posedge fclk) begin
    #1;
    if (start_f) fe++;
    if (start_f && fe == WD + 1) begin t_rst_n <= 1; started = 1; sp = 0; end
    else if (started) sp++;
    d <= W_'(started ? (sp + 1 + WD) : 0);    // word seen with the edge: physical count (sp+1) (+WD logical)
  end
  // receiver check: logical receiver count rl = (cyc - 20) ; q must equal rl - KB - 1 (words are the logical sender count)
  int cmp = 0, bad = 0, off0 = 0; bit have = 0;
  always @(posedge clk) begin
    #4;
    if (ready && !fault && cyc > 20 + 120 && cyc < 20 + 900) begin
      cmp++;
      if (!have) begin off0 = int'(q) - ((cyc - 20) - KB - 1); have = 1; end
      else if (int'(q) - ((cyc - 20) - KB - 1) != off0) bad++;     // the offset to the logical expectation must be constant
    end
    if (cyc == 20 + 1000) begin
      $display("TB_CHAIN_DEPTH K=%0d R=%0d W=%0d DELTA=%0d compared %0d nonconst %0d OFFSET %0d", KB, R, WD, DELTA, cmp, bad, off0);
      $finish;
    end
  end
endmodule
