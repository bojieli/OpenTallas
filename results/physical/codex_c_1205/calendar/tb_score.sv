`timescale 1ns/1ps
module tb;
  reg clk=0, rst=0, issue=0; always #1 clk=~clk;
  reg [10:0] address=0;
  // Distinct words for each issued address at the score-return cut. The input
  // clock ranks model the calibrated R5f latency; no FP arithmetic is modeled.
  localparam BASE_SCD=4+$clog2(128)*7+6+15+4+2+2;
  reg [10:0] age[0:BASE_SCD];
  integer i;
  always @(posedge clk) begin
    age[0]<=address; for(i=1;i<=BASE_SCD;i=i+1) age[i]<=age[i-1];
  end
  wire [10:0] ontime=age[BASE_SCD-4], late=age[BASE_SCD];
  wire [127:0] words[0:3]; wire [11:0] addr[0:3]; wire [3:0] valid;
  for(genvar s=0;s<4;s=s+1) begin
    wire [10:0] lo = s==3 ? late : ontime;
    wire [10:0] hi = s==0 ? ontime : late;
    score_join #(.HXK(s>=2?19:15)) dut (.clk(clk),.rc(rst),.rsc(rst),.c_g(1'b0),.k_issue(issue),
      .c_pidx(address),.ts0_sc({21'h11,lo,21'h10,lo}),.ts1_sc({21'h13,hi,21'h12,hi}),
      .ts0_gf(2'b0),.ts0_sf(2'b0),.ts1_sf(2'b0),.ts1_gf(2'b0),.sc_data(words[s]),.sc_valid(valid[s]),.sc_addr(addr[s]));
  end
  integer n=0,bad[0:3],checks[0:3],s,h;
  initial begin for(s=0;s<4;s=s+1)begin bad[s]=0;checks[s]=0;end end
  always @(negedge clk) begin
    for(s=0;s<4;s=s+1) if(valid[s]===1'b1) begin
      checks[s]=checks[s]+1;
      for(h=0;h<4;h=h+1)
        if(words[s][32*h+:11] !== addr[s][10:0]) bad[s]=bad[s]+1;
    end
    n=n+1;
    rst=(n>=5);
    issue=(n>=12 && n<412 && (n%7!=0));
    address=(n*13+19)%2048;
    if(n==520)begin
      for(s=0;s<4;s=s+1) $display("variant=%0d score_writes=%0d wrong_head_words=%0d",s,checks[s],bad[s]);
      if(checks[0]<300 || bad[0] || bad[1]!=2*checks[1] || bad[2]!=2*checks[2] || bad[3]) $fatal(1,"score/address check");
      $finish;
    end
  end
endmodule
