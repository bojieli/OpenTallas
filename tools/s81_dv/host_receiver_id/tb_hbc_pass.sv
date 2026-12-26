`timescale 1ns/1ps
// Host receiver switched on (ENABLE 1, ID_RECORD 1) but no host words: every ring word, in and out, must pass in the same clock as with
// ENABLE 0, and nothing may be reported.  +ctl=1 puts one kind-6 word in (control: must differ).  Start state random.
module tb_hbc_pass;
 reg ck=0,rn=0;always #0.5 ck=~ck;reg[1103:0]fp=0,lo=0;wire[1103:0]tl0,tl1,nr0,nr1;wire[514:0]fh0,fh1;wire f0,f1;wire[52:0]ks1;wire[2:0]kl1;
 reg[76:0]th=0;reg[53:0]tk=0;reg ar=0;integer t=0,bad=0,nv=0,ctl=0,rst2=0,i;
 dsdv_hostb_stage_hbc #(.VARIABLE_WORDS(1),.ALLOW_RELOAD(1),.RETURN_LOCAL(1)) a(.ck(ck),.rst_n(rn),.job_active(th[65]),.starter_armed(ar),
  .from_prev(fp),.local_ro(lo),.return_ro(lo),.status_t_host(th),.status_t_kd(tk),.to_local(tl0),.next_ro(nr0),.f_host(fh0),.ks_descriptor(),.ks_slot(),.fault(f0));
 dsdv_hostb_stage_hbc #(.ENABLE(1),.ID_RECORD(1),.VARIABLE_WORDS(1),.ALLOW_RELOAD(1),.RETURN_LOCAL(1)) b(.ck(ck),.rst_n(rn),.job_active(th[65]),
  .starter_armed(ar),.from_prev(fp),.local_ro(lo),.return_ro(lo),.status_t_host(th),.status_t_kd(tk),.to_local(tl1),.next_ro(nr1),.f_host(fh1),
  .ks_descriptor(ks1),.ks_slot(kl1),.fault(f1));
 initial begin void'($value$plusargs("ctl=%d",ctl));end
 always@(negedge ck)begin t=t+1;rn=t>40&&!(t>30000&&t<30040);
  for(i=0;i<35;i=i+1)begin fp[32*i+:32]=$urandom;lo[32*i+:32]=$urandom;end   // the last part is cut
  {ar,tk,th}={$urandom,$urandom,$urandom,$urandom,$urandom};
  fp[0]=(t%1000<300)?1'b1:(t%1000<600)?($urandom%8==0):1'b0;lo[0]=(t%700<200)?1'b1:($urandom%4==0);
  if(fp[3:1]==6)fp[3:1]=3'd7;if(ctl!=0&&t==20000)begin fp[0]=1;fp[3:1]=6;end
  if(!rn||t<60||(t>30000&&t<30060))begin fp[0]=0;lo[0]=0;end
 end
 always@(posedge ck)if(rn&&t>52&&!(t>30000&&t<30052))begin
  if(tl0[0]!==tl1[0]||(tl0[0]&&tl0!==tl1)||nr0[0]!==nr1[0]||(nr0[0]&&nr0!==nr1)||fh1[0]||f1||f0||ks1[52])begin bad<=bad+1;
   if(bad<3)$display("DIFF t %0d in %b/%b out %b/%b f_host %b fault %b/%b ks %b",t,tl0[0],tl1[0],nr0[0],nr1[0],fh1[0],f0,f1,ks1[52]);end
  nv<=nv+int'(tl0[0])+int'(nr0[0]);
  if(t>=60000)begin $display("HBC_PASS %s ring words %0d differences %0d",bad==0&&nv>10000?"PASS":"FAIL",nv,bad);$finish;end end
endmodule
