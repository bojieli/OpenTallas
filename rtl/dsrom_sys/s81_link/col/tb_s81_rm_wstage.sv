`timescale 1ns/1ps
// S81-SERDES2 12-09: bench of ot_s81_rate_match_rt (col/ot_pdie_serdes_col.sv) for the OT_S81_SERDES_RM_WSTAGE form.
//  (1) data check: async clocks 9/7 ns, 3 warm resets, every written word comes out complete, in order, fault 0.
//  (2) DIRECTED pointer-timing check: at every rclk edge, every entry the first synchroniser stage (dut.wp_g1) already announces
//      must hold the pushed word (a pointer published before its memory commit is caught; the data check alone does not see it,
//      the two synchroniser flops absorb the extra cycle).  Needs the form's own wp_g1 / mem names (hierarchical).
module tb_s81_rm_wstage;
  reg wclk=0, rclk=0, wrst_n=0, rrst_nc=0; reg [7:0] rrst_nd=0;
  reg w_v=0; reg [511:0] w_d=512'd2;
  wire [511:0] r_d; wire fault;
  ot_s81_rate_match_rt #(.NRD(8)) dut(.wclk(wclk),.wrst_n(wrst_n),.w_v(w_v),.w_d(w_d),.rclk(rclk),.rrst_nc(rrst_nc),.rrst_nd(rrst_nd),.r_d(r_d),.fault(fault));
  parameter WP=9, RP=7; integer seed=1, sent=0, got=0, bad=0, pbad=0, rounds=0, pubk=0, pubabs=0, k=0;
  reg [511:0] q[0:99999]; reg [511:0] nw; reg gen=0;
  always #(WP/2.0) wclk=~wclk; always #(RP/2.0) rclk=~rclk;
  function [511:0] mk(input integer n); integer i; reg [511:0] r; begin
    for (i=0;i<16;i=i+1) r[i*32+:32] = {$random(seed)} ^ (n*32'h9E3779B1) ^ i; r[1]=1'b0; r[0]=1'b1; mk=r; end endfunction
  function [3:0] g2b(input [3:0] g); g2b = {g[3], g[3]^g[2], g[3]^g[2]^g[1], g[3]^g[2]^g[1]^g[0]}; endfunction
  always @(posedge wclk) if (wrst_n) begin
    if (gen && ($random(seed)&3)==0) begin nw = mk(sent); w_v<=1; w_d<=nw; q[sent]=nw; sent<=sent+1; end else begin w_v<=0; w_d<=512'd2; end
  end
  always @(posedge rclk) if (rrst_nc && rrst_nd==8'hff) begin
    if (!(r_d[1] && !r_d[0])) begin if (r_d!==q[got]) begin bad=bad+1; if (bad<4) $display("MISMATCH word %0d", got); end got=got+1; end
  end
  // directed pointer-timing check
  always @(posedge rclk) if (rrst_nc && gen) begin
    k = g2b(dut.wp_g1);
    while (pubk != k) begin
      pubk = (pubk + 1) & 15; pubabs = pubabs + 1;
      if (dut.mem[(pubk-1)&7] !== q[pubabs-1]) begin pbad = pbad + 1; if (pbad<4) $display("POINTER announced before commit: word %0d", pubabs-1); end
    end
  end
  task rst; begin gen=0; wrst_n=0; rrst_nc=0; rrst_nd=0; repeat(70) @(posedge wclk); #1 wrst_n=1; pubk=0; pubabs=0; repeat(4) @(posedge rclk); rrst_nc=1; rrst_nd=8'hff; end endtask
  initial begin
    for (rounds=0; rounds<3; rounds=rounds+1) begin
      rst; sent=0; got=0; gen=1; repeat(20000) @(posedge wclk);
      gen=0; repeat(300) @(posedge wclk);
      if (got!==sent) begin bad=bad+1; $display("COUNT sent=%0d got=%0d", sent, got); end
      if (fault) begin bad=bad+1; $display("FAULT"); end
    end
    if (bad==0 && pbad==0) $display("TB_S81_RM_WSTAGE PASS data_bad=0 pointer_bad=0");
    else $display("TB_S81_RM_WSTAGE FAIL data_bad=%0d pointer_bad=%0d", bad, pbad);
    $finish;
  end
endmodule
