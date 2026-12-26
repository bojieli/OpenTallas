`timescale 1ns/1ps
// KV-HG 2026-12-25: all lane numbers of hub_C together (COORD: one bench with all of them, not each alone).
// Boot image 10 -> qkd_kv_hub_boot_ext -> both pair control tiles (FIRST_INPUT_AGE, TRUNK_D, FLAG_D, JOIN_GO), the E read launch
// (E_DLY) and the result pads (RH_PAD), with real control tile, bank slices, join and result header.
// Every lane outside hub_C is a plain delay of a random length (+seed); the boot values are computed from these lengths by the
// rules below, nothing is searched.  One column per pair; banks +late=mask commit their sum one edge late.  JOIN_GO is 3 in every run.
// Reference: the same tile, slices and join with zero trunk and flag lanes and the pads left out.
//   header at the tile   H = RQ + VP + RL                     same for the 8 ports of a pair;  FIRST_INPUT_AGE = H + CF
//   (no pad in hub_C: RET_PAD is reserved, the loader refuses anything but 0).  +dr=N: all return lanes N registers longer than the plan knows
//   V word at the bank   RQ + VP + VB = H + TRUNK_D           (the plan's own lane, no pad in hub_C)
//   E word at the bank   E_DLY + FE + EL = H + TRUNK_D
//   results of 2 pairs   H + TRUNK_D + JOIN_GO + RH + F + RH_PAD equal for all 8 half chains (pvfin SKEW 0)
// "skew" = V word at the bank minus (header at the tile + TRUNK_D), measured on the lanes, smallest and largest of 16 ports.
// +f=N +d=D: field N is loaded with its value + D (red control: every field must matter).
module dlr #(parameter integer W=1)(input wire ck,input wire[9:0] n,input wire[W-1:0] d,output reg[W-1:0] q);
 reg[W-1:0] m[0:1023];reg[9:0] p=0;always @(posedge ck)begin m[p]<=d;p<=p+1'b1;q<=(n==1)?d:m[p-(n-10'd1)];end endmodule
module tb_hub_lanes;
`include "kv_hub_boot_fields.svh"
 localparam integer NF=KVHB_NF,F6=3,F8=5;
 reg ck=0;always #1 ck=~ck; reg por_n=0,rst_n=0,start=0;reg[13:0] ctx=0;reg[15:0] ep=0;integer cyc=0;always @(posedge ck)cyc<=cyc+1;
 // ---- lanes ----
 reg[9:0] RQ[0:15],VP[0:15],RL[0:15],VB[0:15],EL[0:15],RH[0:7],TD[0:1],FD[0:1];integer H[0:1],JG[0:1];reg[7:0] late=0;
 integer v[0:NF-1];integer CF=1,TX=-3,miss=-1;integer od,seed,i,j,p,mx,fi,fd,TT,dr=0;integer hc[0:15],vc[0:15],s0,s1;
 function automatic integer rnd(input integer lo,hi);rnd=lo+($unsigned($random(seed))%(hi-lo+1));endfunction
 // ---- boot ----
 reg[142:0] pr=0;reg[3:0] tg=0;reg rdy=0;wire[10*NF-1:0] f;wire ok,bad,ofault;wire[142:0] opr;
 qkd_kv_hub_boot_ext #(.NF(NF),.FMIN(KVHB_MIN),.FMAX(KVHB_MAX),.FSGN(KVHB_SGN)) x(.ck(ck),.por_n(por_n),.i_pr(pr),.i_target(tg),.i_ready(rdy),.i_fault(1'b0),
  .i_epoch(16'd0),.i_digest(64'd0),.o_pr(opr),.o_target(),.o_ready(),.o_fault(ofault),.o_epoch(),.o_digest(),.f(f),.ok(ok),.bad(bad));
 function automatic [11:0] enc(input integer q);reg[10:0] a;begin a={1'b1,10'(q)};enc={~^a,a};end endfunction
 function automatic [9:0] fld(input integer n);fld=f[10*n+:10];endfunction
 function automatic [127:0] hv(input[13:0] t);reg[31:0] a;begin a=32'(t)*32'h9E3779B1+32'h1234567;hv={a^32'h5a5a1111,a*32'd7,a>>3^a,a};for(int b=0;b<16;b=b+1)if(hv[8*b+:7]==7'h7f)hv[8*b]=1'b0;end endfunction   // never the E4M3 NaN code: the product unit faults on it
 function automatic [15:0] he(input[13:0] t);reg[31:0] a;begin a=32'(t)*32'h85EBCA6B+32'd77;he={a[31],6'h1f,a[30],a[29:22]};end endfunction
 wire[1:0] flt,rv;wire[4:0] rb[0:1];wire[15:0] re[0:1];wire[511:0] rd[0:1];wire[15:0] oa[0:1];wire[1:0] yv,yrv,bsy;wire[511:0] yr[0:1];wire[1:0] rflt;
 genvar g,k,b;
 generate for(g=0;g<2;g=g+1)begin:P
  // ======== device under test ========
  wire[7:0] qv,iv;wire[111:0] qt,it;wire[127:0] ie;wire[59:0] cmd,cmdt;wire[15:0] oe;wire y_v,sfa;wire[511:0] y;wire cvb,cfb;wire[1023:0] pv;wire[127:0] pe;
  ot_qwen_tp8_pv_wide_ctl_tbfl #(.RESET_PIN(1)) ctl(.clk(ck),.rst_n(rst_n),.cfg_fia(9'(fld(KVHB_FIRST_INPUT_AGE_pair0+g))),.cfg_trunk(fld(KVHB_TRUNK_D_pair0+g)),
   .cfg_flag(fld(KVHB_FLAG_D_pair0+g)),.cfg_join(4'(fld(KVHB_JOIN_GO_pair0+g))),.pair_id(1'(g)),.start(start),.context_len(ctx),.epoch(ep),
   .in_valid(iv),.in_t(it),.in_epoch(ie),.req_valid(qv),.req_t(qt),.cmd(cmd),.col_valid({32{cvb}}),.col_fault({32{cfb}}),.out_epoch(oe),.fault(flt[g]),.busy(bsy[g]),.out_age(oa[g]));
  dlr #(60) dc(ck,TD[g],cmd,cmdt);dlr #(2) dfl(ck,FD[g],{y_v,sfa},{cvb,cfb});
  for(k=0;k<8;k=k+1)begin:K
   localparam integer I=4*(g+2*(k/4))+k%4;
   wire a_v,h_v,b_v,l_v,l2_v;wire[13:0] a_t,b_t,l_t,l2_t;wire[29:0] h_d;
   dlr #(15) q(ck,RQ[I]+VP[I],{qv[k],qt[14*k+:14]},{a_v,a_t});              // request lane + V port
   dlr #(31) r(ck,RL[I],{a_v,a_t,a_v?ep:16'hdead},{h_v,h_d});               // return lane
   assign iv[k]=h_v;assign it[14*k+:14]=h_d[29:16];assign ie[16*k+:16]=h_d[15:0];
   always @(negedge ck)if(rst_n)begin if(h_v===1&&hc[I]<0)hc[I]=cyc;if(b_v===1&&vc[I]<0)vc[I]=cyc;end
   dlr #(15) w(ck,VB[I],{a_v,a_t},{b_v,b_t});assign pv[128*k+:128]=b_v?hv(b_t):128'h0badc0de0badc0de0badc0de0badc0de;
   qkd_kv_lane_ring #(.W(15),.NB(9)) el(ck,9'(fld(KVHB_E_DLY_WS_0+I)),{qv[k],qt[14*k+:14]},{l_v,l_t});
   dlr #(15) z(ck,EL[I],{l_v,l_t},{l2_v,l2_t});assign pe[16*k+:16]=l2_v?he(l2_t):16'h4bad;
  end
  wire[4095:0] ts,tl,tm;wire[7:0] sf;reg[4095:0] tq;always @(posedge ck)tq<=ts;
  for(b=0;b<8;b=b+1)begin:B localparam integer A=b,C=b^4;
   ot_qwen_tp8_pv_slice_t #(.RESET_PIN(1)) s(.clk(ck),.rst_n(rst_n),.pv2({pv[128*C+:128],pv[128*A+:128]}),.pe2({pe[16*C+:16],pe[16*A+:16]}),
    .bc({cmdt[30:15],cmdt[14:11],(b<4)?cmdt[9]:cmdt[10],cmdt[1+b],cmdt[0]}),.ts(ts[512*b+:512]),.fault(sf[b]));
   assign tm[512*b+:512]=late[b]?tq[512*b+:512]:ts[512*b+:512];end
  ot_qwen_tp8_pv_join_t #(.RESET_PIN(1)) jn(.clk(ck),.rst_n(rst_n),.ts0(tm[1023:0]),.ts1(tm[2047:1024]),.ts2(tm[3071:2048]),.ts3(tm[4095:3072]),.join_go(cmdt[31]),.sf(sf),.y(y),.y_valid(y_v),.fault(sfa));
  assign yv[g]=y_v;
  // 32 beats behind the join's valid: beats 0..15 on the a chains, 16..31 on the b chains
  reg[5:0] bt=6'd32;reg[511:0] yh;always @(posedge ck)if(y_v)begin bt<=0;yh<=y;end else if(bt<32)bt<=bt+1'b1;
  wire[511:0] yb=yh^{16{27'd0,bt[4:0]}};wire va=bt<16,vb=bt>=16&&bt<32;
  wire[257:0] c[0:3],l[0:3],r[0:3];
  assign c[0]={bt==0,va,yb[255:0]};assign c[1]={bt==0,va,yb[511:256]};assign c[2]={1'b0,vb,yb[255:0]};assign c[3]={1'b0,vb,yb[511:256]};
  for(b=0;b<4;b=b+1)begin:R dlr #(258) d(ck,RH[4*g+b],c[b],l[b]);qkd_kv_lane_ring #(.W(258),.NB(6)) u(ck,6'(fld(KVHB_RH_PAD_pair0_a0+4*g+b)),l[b],r[b]);end
  qkd_pv_rs_hd_f #(.KV(32)) hd(.ck(ck),.a0(r[0]),.a1(r[1]),.b0(r[2]),.b1(r[3]),.a0v({31{r[0][256]}}),.a1v({31{r[1][256]}}),.a0t(r[0][257]),.a1t(r[1][257]),.ep(oe),
   .o_valid(rv[g]),.o_beat(rb[g]),.o_epoch(re[g]),.o_data(rd[g]));
  // ======== reference: same tile and tiles without lanes ========
  localparam integer LR=19;wire[7:0] sv,s2v;wire[111:0] st,s2t;wire[59:0] cr;wire rfa;wire[1023:0] rpv;wire[127:0] rpe;
  ot_qwen_tp8_pv_wide_ctl_tbfl #(.RESET_PIN(1)) rc(.clk(ck),.rst_n(rst_n),.cfg_fia(9'(LR+CF)),.cfg_trunk(10'd0),.cfg_flag(10'd0),.cfg_join(4'd2),.pair_id(1'(g)),.start(start),
   .context_len(ctx),.epoch(ep),.in_valid(s2v),.in_t(s2t),.in_epoch({8{ep}}),.req_valid(sv),.req_t(st),.cmd(cr),.col_valid({32{yrv[g]}}),.col_fault({32{rfa}}),.out_epoch(),.fault(rflt[g]),.busy(),.out_age());
  dlr #(120) rl(ck,10'(LR),{sv,st},{s2v,s2t});
  for(k=0;k<8;k=k+1)begin:RK assign rpv[128*k+:128]=hv(s2t[14*k+:14]);assign rpe[16*k+:16]=he(s2t[14*k+:14]);end
  ot_qwen_tp8_pv_col #(.RESET_PIN(1)) rco(.clk(ck),.rst_n(rst_n),.pv(rpv),.pe(rpe),.cmd(cr),.y(yr[g]),.y_valid(yrv[g]),.fault(rfa));
 end endgenerate
 // ---- checks ----
 reg[511:0] exp[0:1];integer nb[0:1],t0[0:1],ts,errs=0,ft=0,res=0,nr;reg[1:0] got;
 always @(posedge ck)for(int q=0;q<2;q=q+1)begin
  if(yrv[q])begin exp[q]<=yr[q];got[q]<=1;end
  if(rst_n&&(flt[q]||rflt[q]))ft=ft+1;
  if(rst_n&&rv[q])begin if(nb[q]==0)t0[q]=cyc;
   if(!got[q]||rb[q]!==5'(nb[q])||re[q]!==ep||rd[q]!==(exp[q]^{16{27'd0,5'(nb[q])}}))errs=errs+1;nb[q]=nb[q]+1;res=res+1;end end
 task job(input[13:0] c,input[15:0] e);begin ctx=c;ep=e;got=0;nb[0]=0;nb[1]=0;t0[0]=0;t0[1]=0;@(negedge ck);start=1;ts=cyc;@(negedge ck);start=0;repeat(2600)@(negedge ck);
  if(nb[0]!=32||nb[1]!=32||t0[0]!=t0[1]||t0[0]-ts!=int'(oa[0])+TT)errs=errs+1;
  if(errs!=0&&fi<0)$display("  job %0d beats %0d %0d time %0d %0d out_age %0d %0d TT %0d fault %b ref %b",c,nb[0],nb[1],t0[0]-ts,t0[1]-ts,oa[0],oa[1],TT,flt,rflt);end endtask
 initial begin
  if(!$value$plusargs("seed=%d",seed))seed=1;if($value$plusargs("dr=%d",dr))begin end if($value$plusargs("cf=%d",CF))begin end if($value$plusargs("tx=%d",TX))begin end if($value$plusargs("miss=%d",miss))begin end if(!$value$plusargs("f=%d",fi))fi=-1;if(!$value$plusargs("d=%d",fd))fd=0;if(!$value$plusargs("late=%h",late))late=0;if(!$value$plusargs("ord=%d",od))od=-1;
  for(i=0;i<16;i=i+1)begin hc[i]=-1;vc[i]=-1;end
  for(i=0;i<NF;i=i+1)v[i]=0;v[KVHB_STATUS_DELAY]=280;
  for(p=0;p<2;p=p+1)begin TD[p]=rnd(100,125);FD[p]=rnd(90,190);JG[p]=3;H[p]=0;
   for(i=0;i<16;i=i+1)if((i/4)%2==p)begin RQ[i]=rnd(40,70);VP[i]=rnd(100,110);if(RQ[i]+VP[i]>H[p])H[p]=RQ[i]+VP[i];end H[p]=H[p]+rnd(60,80);
   for(i=0;i<16;i=i+1)if((i/4)%2==p)RL[i]=H[p]-RQ[i]-VP[i];end       // DQ and RT of the ports even out the round trip
  // both pairs end together: the shorter one gets a later first input age (longer common pads would do the same)
  mx=0;for(p=0;p<2;p=p+1)for(j=0;j<4;j=j+1)begin RH[4*p+j]=rnd(88,125);if(H[p]+TD[p]+JG[p]+RH[4*p+j]+F6>mx)mx=H[p]+TD[p]+JG[p]+RH[4*p+j]+F6;end
  for(p=0;p<2;p=p+1)begin v[0+p]=H[p]+CF;v[2+p]=TD[p];v[4+p]=FD[p];v[6+p]=JG[p];
   for(j=0;j<4;j=j+1)v[13+4*p+j]=mx-(H[p]+TD[p]+JG[p]+RH[4*p+j]+F6);
   for(i=0;i<16;i=i+1)if((i/4)%2==p)begin VB[i]=H[p]+TD[p]-RQ[i]-VP[i];EL[i]=($test$plusargs("longe"))?rnd(1,30):rnd(130,220);v[21+i]=H[p]+TD[p]-F8-EL[i];RL[i]=RL[i]+dr;end end
  TT=mx-(H[0]+TD[0]+JG[0])+6+TX;
  for(i=0;i<NF;i=i+1)if(v[i]<0||v[i]>511||(i>=13&&i<21&&v[i]>63)||(i>=37&&i<53&&v[i]>63)||(i>=21&&i<37&&v[i]>511))begin $display("HUB_LANES RANGE seed=%0d field %0d = %0d",seed,i,v[i]);$finish;end
  if(fi>=0)begin if(v[fi]+fd<0)fd=-fd;v[fi]=v[fi]+fd;end
  repeat(8)@(negedge ck);por_n=1;repeat(8)@(negedge ck);
  for(j=0;j<96;j=j+1)begin i=(j==od)?j+1:(j==od+1&&od>=0)?j-1:j;   // +ord=N: words N and N + 1 swapped
   pr=0;pr[74]=1;pr[73:64]=10'(i);if(i<95)begin if(2*i<NF)pr[51:40]=enc(v[2*i]);if(2*i+1<NF)pr[63:52]=enc(v[2*i+1]);end tg=(j==miss)?4'd0:4'd10;@(negedge ck);pr=0;tg=0;repeat(2)@(negedge ck);end
  repeat(1200)@(negedge ck);rst_n=1;repeat(40)@(negedge ck);
  job(14'd1000,16'h1111);job(14'd300,16'h2222);job(14'd2049,16'h3333);
  s0=9999;s1=-9999;for(i=0;i<16;i=i+1)begin j=vc[i]-hc[i]-int'(TD[(i/4)%2]);if(j<s0)s0=j;if(j>s1)s1=j;end
  $display("HUB_LANES %s skew=%0d..%0d seed=%0d late=%h field=%0d d=%0d ok=%b bad=%b fia=%0d,%0d beats=%0d errs=%0d faults=%0d",(ok&&!bad&&errs==0&&ft==0&&res==192)?"PASS":"FAIL",s0,s1,seed,late,fi,fd,ok,bad,v[0],v[1],res,errs,ft);$finish;end
endmodule
