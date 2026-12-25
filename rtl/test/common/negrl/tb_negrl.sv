`timescale 1ns/1ps
// Launch (posedge, random) -> {direct | relay} -> capture (posedge).  Same-cycle equality is the contract (latency +0).
module tb_negrl;
 reg clk=0; always #5 clk=~clk;
 localparam W=64;
 reg [W-1:0] lau, cap_dir, cap_rel, cap_pos; wire [W-1:0] rel_q; wire [W-1:0] pos_q;
 ot_dp_negrl #(.W(W)) u_n(.clk(clk), .d(lau), .q(rel_q));
`ifdef CTRL_POS
 // control: a rising-edge relay (latency +1) must FAIL
 reg [W-1:0] pr; always @(posedge clk) pr <= lau; assign pos_q = pr;
`else
 assign pos_q = rel_q;
`endif
`ifdef CTRL_TWO
 // control: two falling-edge relays in series (latency +1) must FAIL
 wire [W-1:0] q2; ot_dp_negrl #(.W(W)) u_n2(.clk(clk), .d(rel_q), .q(q2));
 wire [W-1:0] use_q = q2;
`else
 wire [W-1:0] use_q = pos_q;
`endif
 integer cyc=0, err=0, i; reg [W-1:0] x;
 always @(posedge clk) begin
   cap_dir <= lau; cap_rel <= use_q;
   if (cyc>3 && cap_dir !== cap_rel) err <= err+1;
   cyc <= cyc+1;
   lau <= {$urandom,$urandom};
 end
 initial begin
   lau=0; cap_dir=0; cap_rel=0;
   repeat(20000) @(posedge clk);
   #1 $display("NEGRL cycles=%0d err=%0d %s", cyc, err, err==0 ? "PASS" : "FAIL");
   $finish;
 end
endmodule
