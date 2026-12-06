`timescale 1ps/1ps
module pv_replay_delay #(parameter integer W=1,D=1)(
  input wire clk, input wire [W-1:0] d, output wire [W-1:0] q
);
  if(D==0) assign q=d;
  else begin:g_pipe
    reg [W-1:0] pipe [0:D-1];
    always @(posedge clk) begin
      pipe[0]<=d;
      for(integer i=1;i<D;i++) pipe[i]<=pipe[i-1];
    end
    assign q=pipe[D-1];
  end
endmodule

module tb_early_e;
  reg clk=0, rst_n=0, active=0;
  always begin #416 clk=1; #417 clk=0; end
  integer cycle=0, mismatches=0, checks=0, mode=0;
  reg [521:0] write_ep [0:3][0:7];

  function automatic [63:0] eword(input integer stack, physical_owner, row, quad);
    for(integer i=0;i<4;i++)
      eword[16*i+:16]=16'(stack*16384+physical_owner*2048+row*32+quad*4+i+1);
  endfunction

  function automatic [10:0] address(input [13:0] t);
    address={t[12:9],t[6:0]};
  endfunction

  function automatic [1023:0] vword(input [13:0] t);
    for(integer i=0;i<64;i++) vword[16*i+:16]=16'(t)^16'(i*997);
  endfunction

  wire [14:0] out_tag[0:15];
  wire [255:0] e_data[0:3];
  wire [43:0] e_addr[0:3];
  wire [3:0] e_valid[0:3];

  // GENERATED STACKS AND RECEIVERS

  initial begin
    if(!$value$plusargs("mode=%d",mode)) mode=0;
    for(integer s=0;s<4;s++) for(integer o=0;o<8;o++) write_ep[s][o]=0;
    repeat(16) @(negedge clk);
    rst_n=1;
    repeat(16) @(negedge clk);
    for(integer t=0;t<64;t++) begin
      for(integer s=0;s<4;s++) for(integer o=0;o<8;o++) begin
        write_ep[s][o][0]=1'b1;
        write_ep[s][o][1]=1'(t/32);
        write_ep[s][o][5:2]=4'((t/2)%16);
        write_ep[s][o][9:6]={1'(t%2),3'(o)};
        for(integer k=0;k<8;k++) write_ep[s][o][10+64*k+:64]=eword(s,o,t,k);
      end
      @(negedge clk);
    end
    for(integer s=0;s<4;s++) for(integer o=0;o<8;o++) write_ep[s][o]=0;
    repeat(20) @(negedge clk);
    active=1;
    for(cycle=0;cycle<64;cycle++) @(negedge clk);
    active=0;
    repeat(530) @(negedge clk);
    $display("E replay mode=%0d receiver_checks=%0d bad=%0d",mode,checks,mismatches);
    if(checks!=EXPECTED_CHECKS || (mode==0 && mismatches!=0) || (mode!=0 && mismatches==0)) $fatal(1);
    $finish;
  end
endmodule
