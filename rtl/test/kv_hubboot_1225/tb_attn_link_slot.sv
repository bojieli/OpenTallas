`timescale 1ns/1ps
// The attention tile of hub_C with its CMD / Q records and its TX slots as the pair link sends them: both leave the d2d end on the
// cycles of the compiled link calendar and travel RXN / TXN register stages (counted in the bound netlists, not taken from the
// compiler).  The tile compares every slot with its own expectation (qkd_native_attention_static_ctl), so a compiler that leaves
// a lane out shows up as a fault here.  C0 / S0 / T0 = pin cycle of CMD, RESULT beat 0 and STATUS at the d2d end; R0 = cycle on
// which the tile's run pin rises.  Tile and legal stimulus as in tb_attn_status_late.sv, which makes its slots from the tile's own age.
module tb_attn_link_slot;
 reg ck=0;always #5 ck=~ck;
 integer C0=646,S0=0,T0=0,R0=0,RXN=0,TXN=0,SD=290,PAD=1023,ZADD=134,XADD=75,CTX=300,DQK=154,RL=294,LAG=149,FIX=340,PG=176,g=0;
 reg rst_n=0;reg [109:0] ictl=0;reg [533:0] fin=0;
 reg [548:0] rxp[0:511];reg [9:0] txp_[0:511];integer i;
 reg rs=0;reg [547:0] rp=0;reg sl=0;reg [3:0] sk=0;reg [4:0] sb=0;
 always @(posedge ck)begin rxp[0]<={rs,rp};txp_[0]<={sl,sk,sb};for(i=1;i<512;i=i+1)begin rxp[i]<=rxp[i-1];txp_[i]<=txp_[i-1];end end
 wire [548:0] rq=(RXN==0)?{rs,rp}:rxp[RXN-1];wire [9:0] tq=(TXN==0)?{sl,sk,sb}:txp_[TXN-1];
 wire txv;wire [547:0] txo;
 wire [110:0] cx={1'(PAD>>10),10'(FIX),9'(SD),10'(PG),8'd24,8'd0,8'd26,8'd0,10'(XADD),10'(ZADD),10'(PAD),9'(RL),10'(LAG)};
 qkd_kvs_attn_fl_r18 #(.RETIRE_STATIC(1)) u(.ck(ck),.rst_n(rst_n),.ufs_WS(1'b0),.ufs_WN(1'b0),.ufs_ES(1'b0),.ufs_EN(1'b0),
  .ufh(1'b0),.ufp0(1'b0),.ufp1(1'b0),.uff(1'b0),.ufk_WS(1'b0),.ufk_WN(1'b0),.ufk_ES(1'b0),.ufk_EN(1'b0),
  .d2d__srx({521'd0,rq[548]}),.d2d__rx_payload(rq[547:0]),.d2d__att_tx_slot(tq[9]),.d2d__att_tx_kind(tq[8:5]),.d2d__att_tx_beat(tq[4:0]),.fin(fin),
  .attn__tx_valid(txv),.attn__tx_payload(txo),.pvst(),.pvfst(),.ahs(),.prg(),.acal_WS(),.acal_WN(),.acal_ES(),.acal_EN(),.arh(),.i_ctl(ictl),.cfg_x(cx));
 wire busy=u.u_core.u_attn.ctl.busy;wire [15:0] age=u.u_core.u_attn.ctl.age,txf=u.u_core.u_attn.ctl.tx_first,last=u.u_core.u_attn.ctl.last;
 wire flt=u.u_core.u_attn.ctl.fault,sf=u.u_core.u_attn.ctl.slot_fault_o,rf=u.u_core.u_attn.ctl.record_fault,run=u.u_core.u_attn_root.running,sq=u.u_core.u_attn_root.start_qk;
 wire [15:0] ep=u.u_core.u_attn.ctl.ep;wire [5:0] ly=u.u_core.u_attn.ctl.layer;wire [17:0] pos=u.u_core.u_attn.ctl.pos;   // the loaded command
 wire [15:0] rage=u.u_core.u_attn_root.age,rep=u.u_core.u_attn_root.ep,rt=u.u_core.u_attn_face.res_t;
 function [511:0] bv(input integer b);integer w;begin for(w=0;w<16;w=w+1)bv[32*w+:32]=32'h9e3779b9*(b+1)^(w<<9);end endfunction
 integer ra,nres=0,nst=0,cmdage=-1,slotage=-1,sfa=-1,rfa=-1,resg=-1;
 always @(negedge ck)begin rs=0;rp=0;sl=0;sk=0;sb=0;fin=0;ictl[35]=0;g=g+1;
  if(g>=C0&&g<=C0+32)begin rs=1;rp=(g==C0)?{5'd0,4'd1,ly,ep,5'd0,{493'd0,5'd0,pos[12:0],1'b1}}:{5'd0,4'd2,ly,ep,5'(g-C0-1),bv(g-C0-1)};end
  if(g>=S0&&g<S0+32)begin sl=1;sk=4'd3;sb=5'(g-S0);end
  if(g==T0)begin sl=1;sk=4'd4;end
  if(g==R0)ictl[35]=1;
  if(run&&!sq&&(rage+16'd1)>=rt&&(rage+16'd1-rt)<16'd32)begin ra=rage+1-rt;fin={bv(ra),rep,5'(ra),1'b1};end
 end
 always @(posedge ck)if(rst_n)begin
  if(txv&&txo[542:539]==4'd3)begin if(nres==0)resg=g;nres=nres+1;end if(txv&&txo[542:539]==4'd4)nst=nst+1;
  if(busy&&rq[548]&&cmdage<0)cmdage=age;if(busy&&tq[9]&&slotage<0)slotage=age;
  if(sf&&sfa<0)sfa=age;if(rf&&rfa<0)rfa=age;end
 initial begin
  if($value$plusargs("C0=%d",C0))begin end if($value$plusargs("S0=%d",S0))begin end if($value$plusargs("T0=%d",T0))begin end if($value$plusargs("R0=%d",R0))begin end
  if($value$plusargs("RXN=%d",RXN))begin end if($value$plusargs("TXN=%d",TXN))begin end if($value$plusargs("SD=%d",SD))begin end if($value$plusargs("PAD=%d",PAD))begin end if($value$plusargs("CTX=%d",CTX))begin end
  if($value$plusargs("RL=%d",RL))begin end
  ictl[7:0]=8'd0;ictl[15:8]=8'd55;ictl[23:16]=8'(DQK);{ictl[109],ictl[31:24]}=9'd340;ictl[32]=1;ictl[33]=1;
  ictl[49:36]=14'(CTX);ictl[65:50]=16'h0b01;ictl[83:66]=18'd100;ictl[89:84]=6'd7;ictl[108:91]=18'd19;
  repeat(4)@(negedge ck);rst_n=1;
  while(g<C0-60)@(negedge ck);#1 ictl[90]=1;@(negedge ck);#1 ictl[90]=0;repeat(16)@(negedge ck);#1 ictl[34]=1;@(negedge ck);#1 ictl[34]=0;
  while(g<T0+TXN+200)@(negedge ck);
  $display("LINK_SLOT %0s rx=%0d tx=%0d cmd_age=%0d slot_age=%0d tx_first=%0d end=%0d results=%0d status=%0d slot_fault_age=%0d record_fault_age=%0d result_cycle=%0d",
   (nres==32&&nst==1&&!flt)?"PASS":(sfa>=0&&rfa<0)?"SLOT_FAULT":"BROKEN",RXN,TXN,cmdage,slotage,txf,last,nres,nst,sfa,rfa,resg);
  $finish;end
endmodule
