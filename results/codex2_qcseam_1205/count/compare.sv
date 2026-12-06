`timescale 1ps/1ps
module compare;
  localparam int T=833, W=545, K=10;
  reg fclk=0, clk=0, ts=0, rs=0;
  reg [W-1:0] data=0;
  wire [W-1:0] oldq,newq;
  wire r0,r1,e0,e1;
  integer offset,extra;
  wire [5:0] oldk=K;
  wire [5:0] newk=K+extra;
  ot_dp_clk_landing_cas #(.W(W),.DEPTH(4),.STATUS_REG(1),.WFALL(1),.WREG(1),.DSREP(8),.RSTREP(19),.PLACEREP(1)) oldring
    (.fclk(fclk),.clk(clk),.rst_n(rs),.t_rst_n(ts),.strap_k(oldk),.rst_xn({19{rs}}),.d(data),.q(oldq),.ready(r0),.fault(e0));
  ot_dp_clk_landing_cas #(.W(W),.DEPTH(4),.STATUS_REG(1),.WFALL(0),.WREG(1),.DSREP(8),.RSTREP(19),.PLACEREP(1)) newring
    (.fclk(fclk),.clk(clk),.rst_n(rs),.t_rst_n(ts),.strap_k(newk),.rst_xn({19{rs}}),.d(data),.q(newq),.ready(r1),.fault(e1));
  function automatic [W-1:0] word(input integer n);
    integer i; reg [31:0] h;
    begin
      for(i=0;i<W;i=i+1) begin
        h=(n+17*i+1)*32'h9e3779b9;
        word[i]=h[(i%31)];
      end
    end
  endfunction
  initial begin
    if (!$value$plusargs("offset=%d",offset) || !$value$plusargs("extra=%d",extra)) $fatal;
  end
  integer j;
  initial begin
    #20000;
    for(j=-16;j<128;j=j+1) begin
      fclk=1;
      #1;
      ts = j>=0; data=word(j);
      #415; fclk=0; #417;
    end
  end
  reg [W-1:0] prev;
  integer i,compared=0;
  initial begin
    #1;
    #(20000+16*T-1+offset-K*T-10*T);
    for(i=-10;i<110;i=i+1) begin
      rs=(i>=0); #1; clk=1; #1;
      if (i>=35) begin
        if (e0!==0 || e1!==0 || r0!==1 || r1!==1)
          $fatal(1,"status offset=%0d extra=%0d i=%0d old=%b/%b new=%b/%b",offset,extra,i,r0,e0,r1,e1);
        if (oldq!==word(i-K+1)) $fatal(1,"old word i=%0d offset=%0d",i,offset);
        if (newq!==(extra?prev:oldq)) $fatal(1,"new word i=%0d offset=%0d extra=%0d",i,offset,extra);
        compared=compared+1;
      end
      prev=oldq;
      #415; clk=0; #416;
    end
    $display("PASS offset=%0d extra=%0d checked_words=%0d",offset,extra,compared);
    $finish;
  end
endmodule
