`timescale 1ps/1ps
module trial #(parameter ID=0,T=1,L=0,H=0,S0=0,S1=0)(input clk,input integer tick);
  reg [255:0] v;
  reg [22:0] bc;
  reg [5:0] bcx;
  reg [31:0] e;
  wire [255:0] vo;
  wire [22:0] bco;
  wire [5:0] bcxo;
  wire [31:0] eo;
  kv_pv_e_align #(.TARGET(T),.LO_PAD(L),.HI_PAD(H)) fixed(
    .clk(clk),.v(v),.bc(bc),.bcx(bcx),.e(e),.vo(vo),.bco(bco),.bcxo(bcxo),.eo(eo));
  function automatic [31:0] tag(input integer slot,input integer channel);
    reg [31:0] x;
    begin
      x=(slot+1)*32'h9e3779b9+ID*32'h7f4a7c15+channel*32'h6c8e9cf5;
      x=x^(x>>16);
      x=x*32'h45d9f3b;
      tag=x^(x>>16);
    end
  endfunction
  function automatic [255:0] vec(input integer n);
    for(integer j=0;j<8;j++) vec[32*j+:32]=tag(n,j);
  endfunction
  function automatic [22:0] command(input integer n);
    command=23'(tag(n,8));
  endfunction
  function automatic [5:0] copies(input [22:0] c);
    copies={{3{c[18]}},{3{c[17]}}};
  endfunction
  function automatic [15:0] operand(input integer n,input integer halfnum);
    operand=16'(tag(n,9+halfnum));
  endfunction
  integer n;
  reg [15:0] prior_lo;
  always @(posedge clk) begin
    v<=vec(tick);
    bc<=command(tick);
    bcx<=copies(command(tick));
    e<={operand(tick-S1,1),operand(tick-S0,0)};
    prior_lo<=eo[15:0]; // one additional real pipeline stage on just E low
    #1;
    n=tick-T;
    if(n>=2) begin
      if({vo,bco,bcxo,eo}!== {vec(n),command(n),copies(command(n)),operand(n,1),operand(n,0)})
        $fatal(1,"aligned bank %0d tick %0d does not match",ID,tick);
      if(prior_lo===operand(n,0) && eo[15:0]===operand(n-1,0))
        $fatal(1,"test stream aliased on bank %0d tick %0d",ID,tick);
      if(n==2) begin
        if(prior_lo!==operand(n-1,0)) $fatal;
      end
    end
  end
  integer mutants=0;
  always @(negedge clk) if(tick>=T+2 && prior_lo!==eo[15:0]) mutants=mutants+1;
  final if(mutants<20) $fatal(1,"one-stage mutant escaped, bank %0d",ID);
endmodule
module tb;
  reg clk=0;
  always begin #416 clk=1; #417 clk=0; end
  integer tick=0;
  // BANK_TRIALS
  initial begin
    for(tick=0;tick<TARGET_FOR_RUN+34;tick=tick+1) begin
      @(negedge clk); #1;
    end
    $display("512 banks, 1024 E halfwords, 32 tagged 317-bit V/E/BC/BCX words per bank, TARGET=TARGET_FOR_RUN; one-cycle E mutants observed");
    $finish;
  end
endmodule
