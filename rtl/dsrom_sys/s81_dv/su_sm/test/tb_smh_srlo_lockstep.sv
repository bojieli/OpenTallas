`timescale 1ns/1ps
// SVC-RTL 12-25: OT_SVC_SRLO (own last stations per core) against the same softmax cluster without it, every output equal in every
// cycle, through resets.  f = SRL only, m = + OT_SVC_SRLO, x = m + OT_SVC_SRLO_MUT (must differ).  run_smh_srlo.sh builds the three.
module tb_smh_srlo_lockstep;
 reg clk=0,rst=0;always #1 clk=~clk;
 reg sv=0,pv=0,cv=0,csv=0;reg[6:0]nv=0;reg[2:0]lt=0;reg[31:0]scale=0,sink=0;reg[4:0]csi=0;reg[63:0]csd=0;reg[511:0]d=0;
 wire[2:0]ev,ov,dv;wire[511:0]e[0:2];wire[255:0]o[0:2];wire[7:0]f[0:2];
`define DUT(M,I) M #(.SRL(`T_SRL),.DOP(`T_SRL)) u_``I (.clk(clk),.rst_in(rst),.s_v(sv),.p_v(pv),.c_v(cv),.c_nv(nv),.c_lt(lt),.c_scale(scale),.c_sink(sink), \
  .cs_v(csv),.cs_i(csi),.cs_d(csd),.d(d),.e_v(ev[I]),.e_d(e[I]),.o_v(ov[I]),.o_d(o[I]),.den_v(dv[I]),.f(f[I]));
 `DUT(ot_s81_su_smh_fold2_f,0)
 `DUT(ot_s81_su_smh_fold2_m,1)
 `DUT(ot_s81_su_smh_fold2_x,2)
 integer bad=0,redc=0,ne=0,no=0,nd=0,cyc=0,seed,i,j,k,l;
 always @(negedge clk)begin cyc++;
  if({ev[1],ov[1],dv[1],f[1],e[1],o[1]}!=={ev[0],ov[0],dv[0],f[0],e[0],o[0]})begin if(bad<5)$display("DIFF cycle %0d",cyc);bad++;end
  if({ev[2],ov[2],dv[2],f[2],e[2],o[2]}!=={ev[0],ov[0],dv[0],f[0],e[0],o[0]})redc++;
  if(rst)begin ne+=32'(ev[0]);no+=32'(ov[0]);nd+=32'(dv[0]);end
 end
 task tick;begin @(posedge clk);#0.1;end endtask
 function automatic[31:0]val(input integer isscore,input integer k);
  if(isscore!=0&&k%17==0)val=32'hff800000;else val={1'($urandom),8'(isscore!=0?123+$urandom%5:118+$urandom%14),23'($urandom)};
 endfunction
 initial begin
  if(!$value$plusargs("seed=%d",seed))seed=1;i=$urandom(seed);
  repeat(4)tick;rst=1;repeat(40)tick;
  for(j=0;j<8;j++)begin
   nv=(j==0)?1:7'(2+$urandom%39);lt=0;while((1<<lt)<32'(nv))lt=lt+1;
   scale=32'h3e800000+($urandom%4<<20);sink=32'h3f000000+($urandom%8<<18);cv=1;tick;cv=0;repeat(8)tick;
   for(k=0;k<32'(nv);k++)begin for(l=0;l<16;l++)d[32*l+:32]=val(1,16*k+l);sv=1;tick;sv=0;repeat(3)tick;end
   if(j==3)begin repeat(20+$urandom%60)tick;rst=0;repeat(1+$urandom%70)tick;rst=1;repeat(60)tick;continue;end   // reset with work in flight
   repeat(600)tick;
   for(k=0;k<32;k++)begin csv=1;csi=5'(k);csd={32'h3f000000+($urandom%64<<16),32'h3e000000+($urandom%64<<15)};tick;end
   csv=0;repeat(8)tick;
   for(k=0;k<32;k++)begin for(l=0;l<16;l++)d[32*l+:32]=val(0,l);pv=1;tick;pv=0;tick;end
   if(j==5)begin repeat(15)tick;rst=0;tick;rst=1;repeat(60)tick;end   // one-cycle reset
   repeat(300)tick;
  end
  $display("BEATS e %0d o %0d den %0d cycles %0d diff %0d red %0d",ne,no,nd,cyc,bad,redc);
  if(bad==0&&redc>0&&ne>5&&no>100&&nd>3)$display("SRLO_LOCKSTEP PASS seed %0d",seed);else $display("SRLO_LOCKSTEP FAIL seed %0d",seed);
  $finish;
 end
endmodule
