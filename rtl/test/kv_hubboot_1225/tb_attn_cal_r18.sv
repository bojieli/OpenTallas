`timescale 1ns/1ps
// KV-HG 2026-12-25: qkd_attn_cal_gen_r18 against r17 over all contexts 1..8192, go every edge.
// Reference: r17 with D_RL + D_RL_ADD and SERVICE_END + SERVICE_PAD as its own settings (sum <= 255), or qkd_attn_cal_gen_bw (9-bit
// D_RL) above that; PV_START + PV_LAG and R - PV_LAG on top.
// EXP_ADD is Z_ADD of the reference plus EXP on top.  HUB_PUB + 2 (HUB_RECIP + 75) and PV_START + R >= HUB_PUB + 2 with it are
// applied to the reference here, from the published law, not from the r18 text.  PUB_GAP: fault iff PV_START + R < HUB_PUB + gap.
// PV_START_FIX (FIX): PV_START = max(reference, 1024 + FIX), PV_START + R unchanged; held = contexts that wait for it.
module tb_attn_cal_r18;
 parameter integer Q=3,D=80,F=92,LAG=0,ADD=0,PAD=0,ZA=0,XA=0,PG=0,OFF=0,ERR=0,SDL=280,FIX=0,MUT=0;   // OFF: D_RL above the 9 bits of the reference: reference with S - OFF, its P0 / P1 later by OFF
 localparam integer S=D+ADD-OFF;localparam bit BIG=S>255;initial if(BIG&&ZA+XA!=0)$fatal(1,"the wide reference has no Z_ADD");
 reg ck=0,rst_n=0;always #1 ck=~ck;reg go=0;reg[13:0] T=0;reg[15:0] ep=0;
 wire[175:0] a,b,w;wire[15:0] ax,at,ae,ac,bx,bt,be,bc;wire ad,av,af,bd,bv,bf,wd,wf;
 qkd_attn_cal_gen_r17 #(.SERVICE_END(1777+PAD),.STATUS_DELAY(SDL),.ZB_ADD(ZA+XA)) u17(.ck(ck),.rst_n(rst_n),.cfg_cal({8'(F),8'(BIG?0:S),8'(Q)}),.go(go),.ctx_t(T),.epoch(ep),.cal(a),.rx_cmd(ax),.tx_first(at),.end_age(ae),.cal_epoch(ac),.done(ad),.valid(av),.fault(af));
 qkd_attn_cal_gen_bw #(.G3S2(1),.RX_CMD(2),.STRETCH(1),.SERVICE_END(1777+PAD)) ubw(.ck(ck),.rst_n(rst_n),.cfg_cal({8'(F),9'(S),8'(Q)}),.go(go),.ctx_t(T),.epoch(ep),.cal(w),.rx_cmd(),.tx_first(),.end_age(),.cal_epoch(),.done(wd),.valid(),.fault(wf));
 qkd_attn_cal_gen_r18 #(.MUT(MUT)) u18(.ck(ck),.rst_n(rst_n),.cfg_cal({8'(F),9'(D),8'(Q)}),.cfg_x({1'(PAD>>10),10'(FIX),9'(SDL),10'(PG),32'd0,10'(XA),10'(ZA),10'(PAD),9'(ADD),10'(LAG)}),.go(go),.ctx_t(T),.epoch(ep),.cal(b),.rx_cmd(bx),.tx_first(bt),.end_age(be),.cal_epoch(bc),.done(bd),.valid(bv),.fault(bf));
 integer t,errs=0,n=0,ff=0,ef=0,first=0,need=0,nT=0,x,held=0;wire[175:0] r=BIG?w:a;integer d,pvx,rx;
 integer df=0;reg[8*200-1:0] dn;initial begin if($value$plusargs("dump=%s",dn))df=$fopen(dn,"w");repeat(6)@(negedge ck);rst_n=1;repeat(8)@(negedge ck);
  for(t=1;t<=8204;t=t+1)begin go=t<=8192;T=14'(t);ep=16'(t);@(posedge ck);#0.1;
   if({ad,av,ax,at,ae,ac}!=={bd,bv,bx,bt,be,bc})errs=errs+1;
   if(bd&&df!=0)begin $fwrite(df,"%0d",t-9);for(int q=0;q<11;q=q+1)$fwrite(df," %0d",b[16*q+:16]);$fwrite(df,"\n");end
   if(ad)begin n=n+1;d=r[143:128]>=483?0:r[143:128]==482?1:2;pvx=int'(r[127:112])+d+LAG;rx=int'(r[175:160])-d-LAG;
    if(FIX!=0&&pvx<1024+FIX)begin rx=rx-(1024+FIX-pvx);pvx=1024+FIX;held=held+1;end
    if(b!=={16'(rx),16'(r[143:128]+OFF+ERR),16'(r[143:128]+OFF+ERR),16'(pvx),16'(r[111:96]+2),r[95:16],16'(r[15:0]+XA)})errs=errs+1;
    if((LAG>=0&&(BIG?wf:af))||rx<0||rx<int'(r[143:128])+OFF||(PG!=0&&pvx+rx<int'(r[111:96])+2+PG))begin if(!ef)first=t-10;ef=1;end
    if(bf!=ef[0])ff=ff+1;
    x=b[127:112]+b[143:128]+48+F;if(x>need)begin need=x;nT=t-10;end end   // service this context needs: PV_START + P0 + 48 + F_DLY
   @(negedge ck);end
  $display("ATTN_CAL_R18 %s Q=%0d D=%0d F=%0d LAG=%0d ADD=%0d PAD=%0d Z_ADD=%0d EXP_ADD=%0d PUB_GAP=%0d FIX=%0d held=%0d mut=%0d contexts=%0d errs=%0d fault_errs=%0d first context that does not fit=%0d need=%0d at T=%0d slot=%0d",
   (errs==0&&ff==0&&n==8192)?"PASS":"FAIL",Q,D,F,LAG,ADD,PAD,ZA,XA,PG,FIX,held,MUT,n,errs,ff,first,need,nT,1777+PAD);$finish;end
endmodule
