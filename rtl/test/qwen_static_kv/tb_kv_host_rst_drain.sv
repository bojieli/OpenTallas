`timescale 1ns/1ps
// whole renewed reset: REAL role wrapper + sequencer + counter + glue + two REAL link adapters. Lanes, PHY, HBM check: models.
module tb_kv_host_rst_drain;
 parameter integer HM=0;     // host: 0 stops STOPD cycles after the request, 1 drained before, 2 never stops, 3 pauses PAUSE cycles then sends again
 parameter integer STOPD=300, PAUSE=1400, MUT=0, LAT=223, L_LINK=80, L_UP=74, L_RX=120, L_HBM=60, L_GO=30, L_DONE=60, HCHK=400, QLIM=65536, W=128;
 reg clk=0; always #0.4 clk=~clk; reg por_n=0, srq=0, hrst=0;
 wire chost,clr,chbm,go,cdie,rdy,bf; wire [3:0] bs,be; wire [31:0] bc; wire lr,die,sok,dto; wire [1:0] clu; reg [1:0] lu=0; reg [7:0] done=0;
 wire ktv; reg krx=0; wire rxs;
 qkd_host_rst_role_pins #(.NL(2),.ND(8)) u_rst(.clk(clk),.por_n(por_n),.soft_rst(srq),.die_id(3'd0),.link_up(clu),.boot_done(done),.boot_ok(done),
  .host_rst_n(chost),.link_rst_n(clr),.hbm_rst_n(chbm),.boot_go(go),.die_rst_n(cdie),.sys_ready(rdy),.boot_fault(bf),.boot_state(bs),.boot_err(be),.boot_cycles(bc));
 qkd_hubwi_rst_glue #(.QLIM(QLIM),.MUT(MUT)) u_g(.clk(clk),.por_n(por_n),.core_link_rst_n(clr),.core_die_rst_n(cdie),.link_up(lu),.tx_v(ktv),.rx_v(rxs),
  .link_rst_n(lr),.die_rst_n(die),.start_ok(sok),.core_link_up(clu),.drain_timeout(dto));
 // lanes
 reg [255:0] dl=0,du=0,dh=0,dg=0,dd=0,rxl=0; reg [31:0] up=0,hc=0; reg run=0,dn=0; reg kphy=0;
 assign rxs=krx;
 always @(posedge clk) begin dl<={dl,lr}; kphy<=dl[L_LINK-1]; up<=kphy?up+1:0; du<={du,(up>16)}; lu<={2{du[L_UP-1]}};
  dh<={dh,chbm}; dg<={dg,go}; dd<={dd,dn}; done<={8{dd[L_DONE-1]}};
  if(!dh[L_HBM-1]) begin run<=0;dn<=0;hc<=0; end else if(dg[L_GO-1]) begin run<=1;hc<=0; end else if(run) begin hc<=hc+1; if(hc>=HCHK) begin dn<=1;run<=0; end end end
 // link: host tx-up follows the KV receiver
 reg [LAT:0] kud=0; always @(posedge clk) kud<={kud,kphy}; wire hup=kphy&&kud[LAT-1]; wire kup=hup;
 reg hv=0,kv=0,en=0,krcr=0,hrcr=0,hrx=0; reg [W-1:0] hd=0,kd=0; reg [2:0] cr=4,kc=4; wire hcr,kcr,krv,hrv,htv,hf,kf; wire [W-1:0] krd,hrd; wire [W+18:0] htf,ktf; reg [W+18:0] hrf=0,krf=0;
 reg [(W+20)*(LAT+L_RX)-1:0] h2k=0,k2h=0;
 always @(posedge clk) begin
  h2k<={h2k,htv,htf}; k2h<={k2h,ktv,ktf}; if(!kphy) begin h2k<=0; k2h<=0; end
  {krx,krf}<=h2k[(W+20)*(LAT+L_RX-1)+:(W+20)]; {hrx,hrf}<=k2h[(W+20)*(LAT+L_RX-1)+:(W+20)]; end
 ot_qfd_link_adapter #(.W(W),.RXD(512),.SRAM(0),.PINREG(1),.NG(1)) H(.clk(clk),.rst_n(hrst),.c_v(hv),.c_d(hd),.c_cr(hcr),.r_v(hrv),.r_d(hrd),.r_cr(hrcr),.tx_up(hup),.tx_v(htv),.tx_flit(htf),.rx_v(hrx),.rx_flit(hrf),.fault(hf));
 ot_qfd_link_adapter #(.W(W),.RXD(512),.SRAM(0),.PINREG(1),.NG(1)) K(.clk(clk),.rst_n(chost),.c_v(kv),.c_d(kd),.c_cr(kcr),.r_v(krv),.r_d(krd),.r_cr(krcr),.tx_up(kup),.tx_v(ktv),.tx_flit(ktf),.rx_v(krx),.rx_flit(krf),.fault(kf));
 integer sent=0,got=0,ech=0,gap=0,hlow=0,minh=1<<30,dlow=0,mind=1<<30,early=0,t0=0,cyc=0,trdy=0,rstt=0; reg [W-1:0] ex=0;
 always @(posedge clk) begin cyc<=cyc+1;
  hv<=0; if(hrst&&en&&cr!=0) begin hv<=1; hd<=sent; sent<=sent+1; end cr<=!hrst?4:cr-((hrst&&en&&cr!=0)?1:0)+(hcr?1:0);
  krcr<=krv; if(krv) begin got<=got+1; if(krd!==ex) gap<=gap+1; ex<=krd+1; end hrcr<=hrv; if(hrv) ech<=ech+1;
  kv<=0; if(krv&&kc!=0) begin kv<=1; kd<=krd; end kc<=!chost?4:kc-((krv&&kc!=0)?1:0)+(kcr?1:0);
  if(!chbm) hlow<=hlow+1; else begin if(hlow!=0&&hlow<minh) minh<=hlow; hlow<=0; end
  if(!die) dlow<=dlow+1; else begin if(dlow!=0&&dlow<mind) mind<=dlow; dlow<=0; end
  if(rdy&&sok&&!die) early<=early+1; if(rdy&&sok&&trdy==0) trdy<=cyc; if(!lr&&rstt==0) rstt<=cyc;
 end
 task rep(input [127:0] w); $display("%0s admitted %0d fault %0d | words %0d/%0d echo %0d gaps %0d | link fault host %0d KV %0d | timeout flag %0d | link reset after %0d, admission after %0d | HBM low %0d, blocks low %0d, early %0d | %0s",
  w,rdy&&sok,bf,got,sent,ech,gap,hf,kf,dto,rstt-t0,trdy-t0,minh,mind,early,(rdy&&sok&&!bf&&got==sent&&ech==sent&&gap==0&&!hf&&!kf&&early==0&&minh>=512&&mind>=512)?"PASS":"FAIL"); endtask
 initial begin repeat(8)@(posedge clk); por_n<=1; hrst<=1; repeat(12)@(posedge clk); wait(rdy&&sok); repeat(20)@(posedge clk); en<=1; repeat(3000)@(posedge clk);
  if(HM==1) begin en<=0; repeat(3000)@(posedge clk); end
  @(posedge clk) minh=1<<30; mind=1<<30; trdy=0; rstt=0; t0=cyc; srq<=1; @(posedge clk) srq<=0;
  if(HM==0) begin repeat(STOPD)@(posedge clk); en<=0; end
  if(HM==3) begin en<=0; repeat(PAUSE)@(posedge clk); en<=1; end
  repeat(HM==2?80000:9000)@(posedge clk); en<=0; repeat(4000)@(posedge clk); en<=1; repeat(500)@(posedge clk); en<=0; repeat(4000)@(posedge clk); rep("RENEWED"); $finish; end
 initial begin #400000 $display("TIME LIMIT"); $finish; end
endmodule
