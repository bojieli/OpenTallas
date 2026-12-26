`timescale 1ns/1ps
module tb_hub_glue; parameter integer ML=0, EN=1, MF=0;
 reg ck=0,rst=0,por=0;always #1 ck=~ck;reg[12:0] f=0;reg fi=0,arm=1;wire fo;integer e=0,i,k,n=0;
 qkd_kv_flush_lock #(.EN(EN),.MUT(ML)) l(.ck(ck),.rst_n(rst),.arm(arm),.f(f),.flush_in(fi),.flush_out(fo));
 reg[35:0] nn;reg[59:0] rq=0;wire[47:0] er;qkd_kv_er_launch u(.ck(ck),.n(nn),.rq(rq),.er(er));
 reg[14:0] h[0:3][0:1023];integer cy=0;reg[14:0] x;
 reg ok=0,lf=0;reg[17:0] fld=0,age=0;wire of;qkd_kv_fia_check #(.MUT(MF)) c(.ck(ck),.por_n(por),.ok(ok),.field(fld),.age(age),.i_fault(lf),.o_fault(of));
 task chk(input c0,input[8*40-1:0] s);if(!c0)begin e=e+1;$display("  bad: %0s",s);end endtask
 task fc(input[8:0] f1,f0,a1,a0,input bad);begin por=0;ok=0;repeat(3)@(negedge ck);por=1;repeat(6)@(negedge ck);fld={f1,f0};age=0;ok=1;repeat(300)@(negedge ck);
  chk(!of,"early age compare");age={a1,a0};repeat(900)@(negedge ck);chk(of==bad,"age compare");end endtask
 initial begin
  // lock: every input alone, 2 edges, held; reset level kept; reset pulse dropped; flush_in without register
  for(i=0;i<13;i=i+1)begin rst=0;f=0;repeat(3)@(negedge ck);rst=1;repeat(4)@(negedge ck);chk(!fo,"idle");
   f[i]=1;@(negedge ck);f=0;chk(!fo,"one edge");@(negedge ck);chk(fo==(EN!=0),"two edges");repeat(20)@(negedge ck);chk(fo==(EN!=0),"held");end
  rst=0;f=0;repeat(3)@(negedge ck);f[5]=1;@(negedge ck);f=0;@(negedge ck);rst=1;repeat(6)@(negedge ck);chk(!fo,"pulse inside reset");
  rst=0;f[7]=1;repeat(3)@(negedge ck);rst=1;repeat(3)@(negedge ck);f=0;repeat(3)@(negedge ck);chk(fo==(EN!=0),"level after release");
  rst=0;f=0;arm=0;repeat(3)@(negedge ck);rst=1;repeat(3)@(negedge ck);f=13'h1fff;repeat(9)@(negedge ck);f=0;repeat(3)@(negedge ck);arm=1;repeat(5)@(negedge ck);chk(!fo,"pulse in boot");
  arm=0;f[3]=1;repeat(5)@(negedge ck);chk(!fo,"not armed");arm=1;repeat(3)@(negedge ck);chk(fo==(EN!=0),"level at arming");
  rst=0;f=0;repeat(3)@(negedge ck);rst=1;@(negedge ck);fi=1;#0.1;chk(fo,"flush_in now");fi=0;#0.1;chk(!fo,"flush_in off");
  // launch: 4 ports with different delays, 0 and 511 included
  nn={9'd511,9'd0,9'd300,9'd37};repeat(12)@(negedge ck);
  for(cy=0;cy<3000;cy=cy+1)begin for(k=0;k<4;k=k+1)begin rq[15*k+:15]=15'($urandom);h[k][cy%1024]=rq[15*k+:15];end @(posedge ck);#0.1;
   for(k=0;k<4;k=k+1)begin i=cy+1-int'(nn[9*k+:9])-5;if(i>=0)begin x=h[k][i%1024];chk({er[4+11*k+:11],er[k]}=={x[13:10],x[7:1],x[0]},"launch");n=n+1;end end @(negedge ck);end
  fc(9'd104,9'd360,9'd104,9'd360,0);fc(9'd104,9'd360,9'd360,9'd104,1);fc(9'd104,9'd360,9'd104,9'd104,1);fc(9'd360,9'd104,9'd360,9'd104,0);
  $display("HUB_GLUE %s errs=%0d launch words=%0d ML=%0d EN=%0d MF=%0d",e==0?"PASS":"FAIL",e,n,ML,EN,MF);$finish;end
endmodule
