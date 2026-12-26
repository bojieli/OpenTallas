`timescale 1ns/1ps
// KV-PC 12-25 (PR for OT_KV_PC_SLICEPIPE), run by tools/qwen_static_kv/run_pc_slicepipe.sh.
// same inputs into the original and the pipelined static port; every output compared at its declared shift
module tb_qkd_host_static_pc_emback_p;
 parameter integer MUT=0,SEED=1,N=60000,BP=0;
 reg ck=0;always #5 ck=~ck;reg rst_n=0;
 reg[287:0]land=0,host=0;reg[260:0]er=0;reg cv=0,cw=0;
 wire[260:0]ler0,ler1;wire hc0,ha0,la0,hc1,ha1,la1,f0,f1;wire[287:0]es0,es1;
 qkd_host_static_pc_emback r(.ck(ck),.rst_n(rst_n),.land_es(land),.land_er(ler0),.host_es(host),.host_cr(hc0),.host_ack(ha0),
  .land_ack(la0),.ctrl_es(es0),.ctrl_er(er),.completion_v(cv),.completion_we(cw),.fault(f0));
 qkd_host_static_pc_emback_p #(.MUT(MUT))d(.ck(ck),.rst_n(rst_n),.land_es(land),.land_er(ler1),.host_es(host),.host_cr(hc1),
  .host_ack(ha1),.land_ack(la1),.ctrl_es(es1),.ctrl_er(er),.completion_v(cv),.completion_we(cw),.fault(f1));
 localparam ES=2,AK=3;   // command word +2, acknowledges +3
 reg[287:0]esd[0:ES];reg[AK:0]had,lad;
 integer s=SEED,i,err=0,lc=4,hcr=4,nl=0,nh=0,ne=0,na=0,cyc=0,phase;
 reg[7:0]cq[0:255];reg[7:0]cwp=0,crp=0;reg cwe[0:255];reg[31:0]due[0:255],cdue[0:255];reg[7:0]krp=0;
 function[287:0]rw(input integer dummy);begin rw={$random(s),$random(s),$random(s),$random(s),$random(s),$random(s),$random(s),$random(s),$random(s)};end endfunction
 reg[31:0]lat;integer pl,ph,pc;reg bpd=0;
 always @(posedge ck)begin
  esd[0]<=es0;for(i=1;i<=ES;i=i+1)esd[i]<=esd[i-1];had<={had,ha0};lad<={lad,la0};
 end
 always @(negedge ck)if(rst_n)begin cyc=cyc+1;
  phase=(cyc/500)%4;pl=phase==1?100:phase==2?10:50;ph=phase==1?100:phase==3?5:50;pc=phase==2?20:80;
  // checks (before new stimulus): values registered at the last edge
  if(cyc>8)begin
   if(es1[0]!==esd[ES-1][0]||(es1[0]&&es1!==esd[ES-1]))begin err=err+1;if(err<6)$display("ES %0d %h %h",cyc,es1,esd[ES-1]);end
   if({hc1,ler1[0],ler1[259]}!=={hc0,ler0[0],ler0[259]}||(ler1[0]&&ler1[258:1]!==ler0[258:1]))begin err=err+1;if(err<6)$display("CR %0d",cyc);end
   if({ha1,la1}!=={had[AK-1],lad[AK-1]})begin err=err+1;if(err<6)$display("ACK %0d %b %b",cyc,{ha1,la1},{had[AK-1],lad[AK-1]});end
   if(f0||f1)begin err=err+1;if(err<6)$display("FAULT %0d %b%b",cyc,f0,f1);end
  end
  if(ha1||la1)na=na+1;
  if(ler0[259])lc=lc+1;if(hc0)hcr=hcr+1;
  land=rw(0);host=rw(0);host[287:286]=3;land[0]=0;host[0]=0;
  if(lc>0&&$unsigned($random(s))%100<pl)begin land[0]=1;lc=lc-1;nl=nl+1;end
  if(hcr>0&&$unsigned($random(s))%100<ph)begin host[0]=1;hcr=hcr-1;nh=nh+1;end
  // controller: credit after 3.. cycles, ordered completion later
  if(es0[0])begin ne=ne+1;cwe[cwp]=es0[286];lat=cyc+3+$unsigned($random(s))%6;due[cwp]=lat;cdue[cwp]=lat+$unsigned($random(s))%30;cwp=cwp+1;end
  er=rw(0);er[260]=0;er[259]=0;er[0]=$random(s);
  if(krp!=cwp&&cyc>=due[krp]&&$unsigned($random(s))%100<pc)begin er[259]=1;krp=krp+1;end
  cv=0;cw=$random(s);
  // BP=1: one wrong completion, for a command that is open for some cycles already; it must raise the fault in both
  if(BP==1&&!bpd&&cyc>N-600&&crp!=krp&&cyc+5<cdue[crp]&&cyc>due[crp]+5)begin cv=1;cw=!cwe[crp];bpd=1;crp=crp+1;end
  else if(crp!=krp&&cyc>=cdue[crp])begin cv=1;cw=cwe[crp];crp=crp+1;end
  if(cyc==N)begin
   if(BP==1)$display("%s f0=%b f1=%b",(bpd&&f0&&f1)?"FAULT_BOTH":"FAULT_MISSED",f0,f1);
   else $display("%s MUT=%0d seed=%0d land=%0d host=%0d launched=%0d acks=%0d err=%0d",err==0&&ne>N/5?"PASS":"FAIL",MUT,SEED,nl,nh,ne,na,err);
   $finish;end
 end
 initial begin repeat(6)@(negedge ck);rst_n=1;end
endmodule
