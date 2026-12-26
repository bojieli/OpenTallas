`timescale 1ns/1ps
// KV-PC 12-25 (PR for OT_KV_PC_SLICEPIPE).  NEW = qkd_host_pc_slice as compiled, REF = the same file with the switch off,
// modules renamed *_ref by tools/qwen_static_kv/run_pc_slicepipe.sh.
// one slice against a controller/DRAM model: boot check, then random landing reads/writes and host writes.
// scoreboard: each source's commands reach the controller in order and exact; every acknowledge, credit and read return
// comes back; no fault.  FAULTMODE 1: corrupt boot read-back -> boot_ok must stay 0 and boot_done rise;
// 2: controller fault after release -> boot_fault; 3: missing completion of a boot command -> boot_ok must stay 0.
module pcsl_side #(parameter integer NEW=0,SEED=1,N=20000,FM=0,LAT=12)(input wire ck,output reg done,output reg ok,output integer launched,output integer bootc,output integer nbo);
 reg[287:0]bq[0:15];   // boot commands in the order they reach the controller
 reg rst_n=0;reg boot_go=0;reg[290:0]fi=0;wire[290:0]fo;wire[31:0]co,ao;reg[287:0]land=0;wire[260:0]ler;wire[287:0]es;
 reg[260:0]er=0;reg cv=0,cw=0;wire all_ack,bd,bo,bf,fto;localparam[4:0]LPC=5'd9;
 generate if(NEW)begin:g
  qkd_host_pc_slice u(.ck_station(ck),.ck_static(ck),.ck_boot(ck),.ck_boot_test(ck),.host_rst_n(rst_n),.hbm_rst_n(rst_n),.boot_go(boot_go),.lpc(LPC),
   .fi(fi),.fo(fo),.ci(32'd0),.co(co),.ai(32'd0),.ao(ao),.fault_i(1'b0),.fault_o(fto),.land_es(land),.land_er(ler),.ctrl_es(es),.ctrl_er(er),
   .ctrl_completion_v(cv),.ctrl_completion_we(cw),.all_ack(all_ack),.boot_done(bd),.boot_ok(bo),.boot_fault(bf));
 end else begin:g
  qkd_host_pc_slice_ref u(.ck_station(ck),.ck_static(ck),.ck_boot(ck),.ck_boot_test(ck),.host_rst_n(rst_n),.hbm_rst_n(rst_n),.boot_go(boot_go),.lpc(LPC),
   .fi(fi),.fo(fo),.ci(32'd0),.co(co),.ai(32'd0),.ao(ao),.fault_i(1'b0),.fault_o(fto),.land_es(land),.land_er(ler),.ctrl_es(es),.ctrl_er(er),
   .ctrl_completion_v(cv),.ctrl_completion_we(cw),.all_ack(all_ack),.boot_done(bd),.boot_ok(bo),.boot_fault(bf));
 end endgenerate
 integer s=SEED,cyc=0,err=0,lc=4,hc=4,nl=0,nh=0,gl=0,gh=0,nlr=0,glr=0,nack=0,nca=0,nwr=0,nca2=0,occ=0,i,nb=0;
 reg[287:0]lq[0:65535],hq[0:65535];reg[255:0]rq[0:65535];
 reg[287:0]cq[0:255];integer due[0:255],cdue[0:255];reg[7:0]wp=0,kp=0,rp=0,dp=0;reg[255:0]mem[0:1023];
 reg[290:0]w;reg[9:0]ad;reg[255:0]bdat;reg rel=0;
 function[255:0]rw(input integer q);begin rw={$random(s),$random(s),$random(s),$random(s),$random(s),$random(s),$random(s),$random(s)};end endfunction
 initial begin done=0;ok=0;launched=0;bootc=0;nbo=0;repeat(8)@(negedge ck);rst_n=1;repeat(8)@(negedge ck);boot_go=1;@(negedge ck);boot_go=0;end
 task e(input[127:0]m);begin err=err+1;if(err<5)$display("NEW=%0d cyc %0d err %0s",NEW,cyc,m);end endtask
 always @(negedge ck)if(rst_n&&!done)begin cyc=cyc+1;
  if(FM==0&&(bf||fto))e("fault");
  if(bo&&!rel)begin rel=1;bootc=cyc;if(nb!=4)e("early ok");end
  // controller side
  er=0;er[256:1]=rw(0);cv=0;cw=$random(s);
  if(es[0])begin
   occ=occ+1;if(occ>4)e("credit overrun");
   if(!rel&&!bo)begin if(nbo<16)bq[nbo]=es;nbo=nbo+1;nb=nb+1;end
   else begin launched=launched+1;
    if(gh<nh&&es===hq[gh])gh=gh+1;else if(gl<nl&&es===lq[gl])gl=gl+1;else e("command");end
   cq[wp]=es;due[wp]=cyc+2+$unsigned($random(s))%4;cdue[wp]=cyc+LAT+$unsigned($random(s))%20;wp=wp+1;end
  if(kp!=wp&&cyc>=due[kp])begin er[259]=1;kp=kp+1;occ=occ-1;end
  if(rp!=kp&&cyc>=cdue[rp])begin ad={cq[rp][276+:5],cq[rp][281+:5]}^cq[rp][257+:10];
   if(cq[rp][286])mem[ad]=cq[rp][256:1];
   else begin er[0]=1;bdat=mem[ad];if(FM==1&&!rel)bdat[77]=!bdat[77];er[256:1]=bdat;if(rel)begin rq[nlr]=bdat;nlr=nlr+1;end end
   if(!(FM==3&&!rel&&rp==2))begin cv=1;cw=cq[rp][286];end rp=rp+1;end
  if(FM==2&&cyc==N/2)er[260]=1;
  // returns
  if(ler[0])begin glr=glr+1;end   // return data is not connected at the core
  if(ler[259])lc=lc+1;if(co[LPC])hc=hc+1;if(all_ack)nack=nack+1;if(ao[LPC])nca=nca+1;
  // sources, only after release
  land=0;fi=0;
  if(rel&&FM==0||rel&&FM==2)begin
   if(cyc<N&&lc>0&&$unsigned($random(s))%100<45)begin land={1'b0,1'b0,29'd0,rw(0),1'b1};land[285:257]=$random(s);land[286]=$random(s);land[287]=land[286];lq[nl]=land;nl=nl+1;lc=lc-1;if(land[286])nwr=nwr+1;end
   if(cyc<N&&hc>0&&$unsigned($random(s))%100<45)begin w={rw(0),19'd0,5'd0,5'd0,LPC,1'b1};w[34:6]=$random(s);fi=w;
    hq[nh]={1'b1,1'b1,w[10:6],w[15:11],w[34:16],w[290:35],1'b1};nh=nh+1;hc=hc-1;end
  end
  if(cyc==N+400)begin
   if(FM==0)begin if(gl!=nl||gh!=nh)e("lost");if(glr!=nlr)e("reads");if(nack!=nwr+nh)e("acks");if(nca!=nh)e("host acks");if(lc!=4||hc!=4)e("credits");ok=err==0&&launched>1000;end
   if(FM==1)ok=bd&&!bo&&launched==0;if(FM==2)ok=fto;if(FM==3)ok=!bo;
   $display("%s NEW=%0d FM=%0d seed=%0d boot_cycles=%0d launched=%0d land=%0d host=%0d reads=%0d acks=%0d rate=%0d/1000",ok?"PASS":"FAIL",NEW,FM,SEED,bootc,launched,gl,gh,glr,nack,launched*1000/(N-bootc));
   done=1;end
 end
endmodule
module tb_qkd_host_pc_slicepipe;parameter integer SEED=1,FM=0,LAT=12,SAME=0;reg ck=0;always #5 ck=~ck;wire d0,d1,o0,o1;integer a,b,c,d,n0,n1,i,bad=0;
 pcsl_side #(.NEW(0),.SEED(SEED),.FM(FM),.LAT(LAT))r(ck,d0,o0,a,b,n0);pcsl_side #(.NEW(1),.SEED(SEED),.FM(FM),.LAT(LAT))n(ck,d1,o1,c,d,n1);
 always @(posedge ck)if(d0&&d1)begin
  // the boot commands (pattern writes and their reads) are the same words in the same order
  if(n0!=n1)bad=bad+1;for(i=0;i<16&&i<n0;i=i+1)if(r.bq[i]!==n.bq[i])bad=bad+1;
  // SAME=1 (switch off): cycle for cycle the same result
  if(SAME&&(b!=d||a!=c))bad=bad+1;
  $display("%s seed=%0d FM=%0d boot_commands=%0d/%0d differing=%0d boot_cycles=%0d/%0d",o0&&o1&&!bad?"BENCH PASS":"BENCH FAIL",SEED,FM,n0,n1,bad,b,d);
  $finish;end
endmodule
