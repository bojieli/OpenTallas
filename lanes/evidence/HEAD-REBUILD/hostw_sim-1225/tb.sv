`timescale 1ps/1ps
module tb;
 localparam [63:0] ID=64'h5A17_0C10_CC5E_0001; localparam [47:0] HE=48'd64, CE=48'd96;
 reg ck=0,arst=0,start=0; always #500 ck=~ck;
 reg fv=0; reg[552:0] fd=0; wire ctx; wire[47:0] be;
 wire [553:0] fr={fv,fd};
`ifdef NET
 `include "net_bind.svh"
`else
 ot_s81hd_host_w_core `ifdef REALP #(.LOCAL_STAGE(5),.LOCAL_RANK(1),.PHASE_BOUND(1),.CLOCK_RESET_ID(ID),.BOOT_HEADER_EDGE(HE),.BOOT_COMMIT_EDGE(CE)) `endif
  dut(.ck(ck),.rst_n(arst),.start_i(start),.coll_i0(514'd0),.coll_o0(),.h_tx_i(277'd0),.h_rx_o(),.l1_rx_i(558'd0),.l1_tx_o());
 initial begin force dut.g_l0s.l0s_v=fv; force dut.g_l0s.l0s_d=fd; end
 assign ctx=dut.ctxv; assign be=dut.boot_edge;
 wire [7:0] hf=dut.hbc_fault; wire [10:0] mf={dut.u_mux.fault[13:11],dut.u_mux.fault[7:0]}; wire [3:0] pend=dut.u_hbc.g_hbc.u_loader.g_hbc.pending; wire seen=dut.u_hbc.g_hbc.u_loader.g_hbc.body_seen;
`endif
 reg [511:0] body,hd,cm; wire [31:0] crc; dsdv_hostb_crc512 u_c(.d(body),.q(crc));
 localparam [63:0] PG=64'h1122_3344_5566_7788;
 reg [7:0] st; reg [1:0] rk; reg [63:0] id; reg [47:0] he,ce; integer set,seenctx=0,firstctx=-1,n,xs=0; reg badcrc=0;
 task mk; begin
  body=0; body[163:100]=PG; body[211:164]=48'd1000; body[259:212]=48'd1000+(ce-(he+4))+48'd5+48'd20; body[271:260]=16; body[281:272]=417; body[289:282]=4; body[297:290]=4;
  body[345:298]=body[259:212]+416*16+4+10; body[393:346]=body[345:298]+100; body[441:394]=body[345:298]+20; body[489:442]=body[345:298]+40; body[497:490]=8'd3; body[499:498]=2'd1; #2;
  hd=0; hd[31:0]=32'h31434248; hd[35:32]=1; hd[39:36]=0; hd[47:40]=st; hd[49:48]=rk; hd[81:66]=512; hd[113:82]=crc^badcrc; hd[177:114]=id; hd[241:178]=PG; hd[289:242]=he+4;
  cm=hd; cm[39:36]=1; cm[65:50]=1; cm[81:66]=0; cm[289:242]=ce; cm[113:82]=crc; end endtask
 task put(input [511:0] p); begin fd=0; fd[552]=1; fd[3:0]=7; fd[527:16]=p; fv=1; end endtask
 integer cyc=0;
 always @(posedge ck) begin #10; cyc=cyc+1;
  if(ctx===1'bx && arst && cyc>60) xs=xs+1;
  if(ctx===1'b1) begin seenctx=seenctx+1; if(firstctx<0) firstctx=be; end
  fv=0; fd=0;
  if(arst && be===he) put(hd); else if(arst && be===he+4) put(body); else if(arst && be===ce) put(cm);
  #10 if($test$plusargs("trace")) $display("T %0d ctx %b mux %b pend %b seen %b",be,ctx,mf,pend,seen); end
 initial begin
  if(!$value$plusargs("set=%d",set)) set=0;
  he=HE; ce=CE; st=5; rk=1; id=ID;
  case(set) 1: badcrc=1; 2: begin st=8'd255; rk=2'd0; id=64'd0; end 3: begin st=8'd255; rk=2'd3; id=64'd0; end 4: id=ID+1; 5: st=6; endcase
  mk; repeat(30) @(posedge ck); #100 arst=1; start=1; repeat(220) @(posedge ck); #100;
  $display("RESULT set %0d boot_edge %0d ctx_now %b ctx_high_cycles %0d first_edge %0d x_cycles %0d fault %b pending %b",set,be,ctx,seenctx,firstctx,xs,hf,pend); $finish; end
endmodule
