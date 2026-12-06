`timescale 1ns/1ps
// PV-ELASTIC 2026-12-06: lockstep bench of the elastic P.V column against the calendar column.
//   shared: 8 real qkd_pv16_vport_b (OT_KV_PV_ELASTIC: lane valid out_vtag) on a V get-face model, requests from the REF
//           pair control tile; E model = a function of the published row tag, valid on the header edge.
//   REF   : real ot_qwen_tp8_pv_wide_ctl_tbf + the original ot_qwen_tp8_pv_col (8 bank tiles + join), wired as the
//           original pair (header, V, E and command on their calendar edges, 0 skew).
//   DUT   : real ot_qwen_tp8_pv_wide_ctl_tbf #(EL_DRAIN, EL_JGO) + 8 x (qkd_pv_el_front + unchanged bank tile) + join,
//           with an INDEPENDENT delay on every V half lane, every E half lane, every bank command and every tree-sum face.
// PASS = for every context: both columns publish, y bit-identical (512 b), take count per bank identical, no fault anywhere.
// plusargs: seed, sk (max delay, edges), mode (0 random 0..sk per lane, 1 one random lane per bank = sk rest 0,
//           2 all lanes of half PB = sk rest 0, 3 V lanes sk E lanes 0, 4 E lanes sk V lanes 0), emut (1 = E valid one edge
//           after its word), fia.  defines: DEPTH, PAIR, FMUT (front MUT), VMUT (V port MUT; 9 = tag one edge late).
`ifndef DEPTH
 `define DEPTH 8
`endif
`ifndef PAIR
 `define PAIR 0
`endif
`ifndef FMUT
 `define FMUT 0
`endif
`ifndef VMUT
 `define VMUT 0
`endif
`ifndef MAXD
 `define MAXD 160
`endif
`ifndef ELD
 `define ELD 200
`endif
module kvpe_vdly #(parameter integer W=1,parameter integer MAXD=`MAXD)(input wire clk,input wire[W-1:0] d,input integer n,output wire[W-1:0] q);
 reg[W-1:0] p[1:MAXD];integer i;
 initial for(i=1;i<=MAXD;i=i+1)p[i]=0;
 always @(posedge clk)begin p[1]<=d;for(i=2;i<=MAXD;i=i+1)p[i]<=p[i-1];end
 assign q=(n==0)?d:p[n];
endmodule
module tb;
 localparam integer RTV=60,DQV=10,NCTX=10;   // long V round trip: init (16 edges + command delay) ends before the first row
 reg clk=0,rst_n=0,start=0;reg[13:0] ctx=0;
 always #416 clk=~clk;
 integer seed,sk,mode,emut,fia;
 function automatic [127:0] vword(input [13:0] t);
  integer i;reg[31:0] x;
  begin x={18'd0,t}*32'h9e3779b1+32'h7f4a7c15;
   for(i=0;i<16;i=i+1)begin x=x^(x<<13);x=x^(x>>17);x=x^(x<<5);vword[8*i+:8]=(x[14:8]==7'h7f)?{x[15],7'h7e}:x[15:8];end end   // never the E4M3 NaN code (the product unit fails closed on it)
 endfunction
 function automatic [15:0] eword(input [13:0] t);
  reg[31:0] x;
  begin x={18'd0,t}*32'h85ebca6b+32'h1b873593;x=x^(x>>15);x=x*32'h2c1b3c6d;x=x^(x>>12);
   eword={x[20],8'h7f,x[6:0]}^{7'd0,x[9:8],7'd0};end      // bf16, |e| in [0.25, 2), both signs
 endfunction
 // ---- shared V ports ----
 wire[7:0] rqv;wire[111:0] rqt;wire[7:0] hv;wire[111:0] ht;wire[127:0] he;wire[7:0] vpf;
 wire[1023:0] pvR;wire[127:0] peR;wire[15:0] vtg,etg;
 genvar k,l,h;
 generate for(k=0;k<8;k=k+1)begin:g_vp
  wire q0v,q1v,i0v,i1v,ov;wire[13:0] q0t,q1t,i0t,i1t,ot;wire[15:0] oe,tag;wire[511:0] vlo,vhi;
  kvpe_vdly #(.W(15),.MAXD(RTV)) l0(clk,{q0v,q0t},RTV,{i0v,i0t});
  kvpe_vdly #(.W(15),.MAXD(RTV)) l1(clk,{q1v,q1t},RTV,{i1v,i1t});
  qkd_pv16_vport_b #(.MUT(`VMUT),.DQ(15),.RT(63)) vp(.ck(clk),.rst_n(rst_n),.cfg_age({8'(DQV),8'(RTV)}),.pr_valid(rqv[k]),.pr_t(rqt[14*k+:14]),
   .vq0_valid(q0v),.vq0_t(q0t),.vq1_valid(q1v),.vq1_t(q1t),
   .in0_valid(i0v),.in0_vflag(1'b1),.in0_t(i0t),.in0_epoch(16'h5a17),.in0_d({8{vword(i0t)}}),
   .in1_valid(i1v),.in1_vflag(1'b1),.in1_t(i1t),.in1_epoch(16'h5a17),.in1_d({8{vword(i1t)}}),
   .out_valid(ov),.out_t(ot),.out_epoch(oe),.out_v_lo(vlo),.out_v_hi(vhi),.out_vtag(tag),.fault(vpf[k]));
  assign hv[k]=ov;assign ht[14*k+:14]=ot;assign he[16*k+:16]=oe;
  assign pvR[128*k+:128]=vlo[127:0];assign peR[16*k+:16]=eword(ot);
  assign vtg[2*k+:2]=tag[1:0];assign etg[2*k+:2]={ov&&ot[6],ov&&!ot[6]};
 end endgenerate
 // ---- REF: calendar column ----
 wire[59:0] cmdR,cmdD;wire[511:0] yR,yD;wire yvR,yvD,cfR,cfD,fR,fD,busyR,busyD;wire[15:0] oaR,oaD;
 ot_qwen_tp8_pv_wide_ctl_tbf #(.RESET_PIN(1)) ctlR(.clk(clk),.rst_n(rst_n),.cfg_fia(8'(fia)),.pair_id(1'(`PAIR)),.start(start),
  .context_len(ctx),.epoch(16'h5a17),.in_valid(hv),.in_t(ht),.in_epoch(he),.req_valid(rqv),.req_t(rqt),.cmd(cmdR),
  .col_valid({32{yvR}}),.col_fault({32{cfR}}),.out_epoch(),.fault(fR),.busy(busyR),.out_age(oaR));
 ot_qwen_tp8_pv_col #(.RESET_PIN(1)) colR(.clk(clk),.rst_n(rst_n),.pv(pvR),.pe(peR),.cmd(cmdR),.y(yR),.y_valid(yvR),.fault(cfR));
 // ---- DUT: elastic column, independent lane delays ----
 integer dV[0:15],dE[0:15],dC[0:7],dT[0:7];
 ot_qwen_tp8_pv_wide_ctl_tbf #(.RESET_PIN(1),.EL_DRAIN(`ELD),.EL_JGO(`ELD)) ctlD(.clk(clk),.rst_n(rst_n),.cfg_fia(8'(fia)),.pair_id(1'(`PAIR)),.start(start),
  .context_len(ctx),.epoch(16'h5a17),.in_valid(hv),.in_t(ht),.in_epoch(he),.req_valid(),.req_t(),.cmd(cmdD),
  .col_valid({32{yvD}}),.col_fault({32{cfD}}),.out_epoch(),.fault(fD),.busy(busyD),.out_age(oaD));
 wire[4095:0] tsD;wire[7:0] sfD;
 wire[16:0] eraw[0:7];wire[17:0] elane[0:7];
 generate for(k=0;k<8;k=k+1)begin:g_el
  reg[1:0] et_q;always @(posedge clk)et_q<=etg[2*k+:2];
  assign elane[k]={(emut!=0)?et_q:etg[2*k+:2],peR[16*k+:16]};
 end
 for(l=0;l<8;l=l+1)begin:g_bank
  localparam integer PA=l,PB=l^4;
  wire[22:0] bc0,bc;
  assign bc0={cmdD[30:15],cmdD[14:11],(l<4)?cmdD[9]:cmdD[10],cmdD[1+l],cmdD[0]};
  wire[129:0] va,vb;wire[17:0] ea,eb;wire[511:0] ts0;
  kvpe_vdly #(.W(130)) dva(clk,{vtg[2*PA+:2],pvR[128*PA+:128]},dV[2*l],va);
  kvpe_vdly #(.W(130)) dvb(clk,{vtg[2*PB+:2],pvR[128*PB+:128]},dV[2*l+1],vb);
  kvpe_vdly #(.W(18)) dea(clk,elane[PA],dE[2*l],ea);
  kvpe_vdly #(.W(18)) deb(clk,elane[PB],dE[2*l+1],eb);
  kvpe_vdly #(.W(23)) dc(clk,bc0,dC[l],bc);
  ot_qwen_tp8_pv_slice_el_t #(.RESET_PIN(1),.DEPTH(`DEPTH),.HI(l>>2),.MUT(`FMUT)) u(.clk(clk),.rst_n(rst_n),
   .pv2({vb[127:0],va[127:0]}),.pvt2({vb[129:128],va[129:128]}),.pe2({eb[15:0],ea[15:0]}),.pet2({eb[17:16],ea[17:16]}),
   .bc(bc),.ts(ts0),.fault(sfD[l]));
  kvpe_vdly #(.W(512),.MAXD(4)) dt(clk,ts0,dT[l],tsD[512*l+:512]);
 end endgenerate
 ot_qwen_tp8_pv_join_t #(.RESET_PIN(1)) joinD(.clk(clk),.rst_n(rst_n),.ts0(tsD[1023:0]),.ts1(tsD[2047:1024]),.ts2(tsD[3071:2048]),
  .ts3(tsD[4095:3072]),.join_go(cmdD[31]),.sf(sfD),.y(yD),.y_valid(yvD),.fault(cfD));
 // ---- take counters ----
 integer nR[0:7],nD[0:7],tot;
 generate for(l=0;l<8;l=l+1)begin:g_cnt
  always @(posedge clk)begin
   if(colR.g_bank[l].g_t.u_bank.take)nR[l]=nR[l]+1;
   if(g_bank[l].u.u_bank.take)nD[l]=nD[l]+1;
  end
 end endgenerate
 integer ctxs[0:NCTX-1];
 integer spread=0,nskew=0;   // largest lane-to-lane delay difference inside one bank; banks with any difference
 integer ci,i,j,w,err=0,runs=0,tR,tD,maxocc=0;reg[511:0] yRs,yDs,ylast;reg gR,gD;integer distinct=0;
 task automatic lanes;
  integer b,pick,lo,hi;
  begin
   b=$urandom(seed);   // seed ONCE ($urandom(seed) reseeds on every call and would give every lane the same delay)
   for(b=0;b<8;b=b+1)begin
    pick=$urandom%4;
    for(j=0;j<2;j=j+1)begin
     case(mode)
      0:begin dV[2*b+j]=$urandom%(sk+1);dE[2*b+j]=$urandom%(sk+1);end
      1:begin dV[2*b+j]=(pick==j)?sk:0;dE[2*b+j]=(pick==2+j)?sk:0;end
      2:begin dV[2*b+j]=j?sk:0;dE[2*b+j]=j?sk:0;end
      3:begin dV[2*b+j]=sk;dE[2*b+j]=0;end
      default:begin dV[2*b+j]=0;dE[2*b+j]=sk;end
     endcase
    end
    dC[b]=$urandom%((sk>40?40:sk)+1);dT[b]=$urandom%4;
    lo=dV[2*b];hi=dV[2*b];
    for(j=0;j<2;j=j+1)begin
     if(dV[2*b+j]<lo)lo=dV[2*b+j];if(dE[2*b+j]<lo)lo=dE[2*b+j];if(dV[2*b+j]>hi)hi=dV[2*b+j];if(dE[2*b+j]>hi)hi=dE[2*b+j];
    end
    if(hi-lo>spread)spread=hi-lo;if(hi-lo>0)nskew=nskew+1;
   end
  end
 endtask
 initial begin
  if(!$value$plusargs("seed=%d",seed))seed=1;
  if(!$value$plusargs("sk=%d",sk))sk=0;
  if(!$value$plusargs("mode=%d",mode))mode=0;
  if(!$value$plusargs("emut=%d",emut))emut=0;
  if(!$value$plusargs("fia=%d",fia))fia=RTV+DQV+7;
  if(sk>`MAXD||sk+24>`ELD)begin $display("KVPE_COL BADCFG sk=%0d",sk);$finish;end
  ctxs[0]=1;ctxs[1]=100;ctxs[2]=128;ctxs[3]=129;ctxs[4]=200;ctxs[5]=256;ctxs[6]=257;ctxs[7]=300;ctxs[8]=513;ctxs[9]=777;
  lanes;
  repeat(40)@(negedge clk);rst_n=1;repeat(40)@(negedge clk);
  for(ci=0;ci<NCTX;ci=ci+1)begin
   for(i=0;i<8;i=i+1)begin nR[i]=0;nD[i]=0;end
   ctx=14'(ctxs[ci]);gR=0;gD=0;start=1;@(negedge clk);start=0;
   for(w=0;w<4000&&!(gR&&gD&&!busyR&&!busyD);w=w+1)begin
    @(posedge clk);#1;
    if(yvR&&!gR)begin gR=1;yRs=yR;end
    if(yvD&&!gD)begin gD=1;yDs=yD;end
    @(negedge clk);
   end
   runs=runs+1;tot=0;
   if(!gR||!gD)begin err=err+1;$display("  ctx=%0d no result ref=%b dut=%b",ctxs[ci],gR,gD);end
   else if(yRs!==yDs||(^yRs)===1'bx)begin err=err+1;$display("  ctx=%0d y mismatch",ctxs[ci]);end
   for(i=0;i<8;i=i+1)begin tot=tot+nR[i];if(nR[i]!=nD[i])begin err=err+1;$display("  ctx=%0d bank %0d takes ref=%0d dut=%0d",ctxs[ci],i,nR[i],nD[i]);end end
   if(fR!==0||fD!==0||cfR!==0||cfD!==0||(|vpf)!==0||(|sfD)!==0)begin err=err+1;$display("  ctx=%0d fault ctlR=%b ctlD=%b colR=%b colD=%b vp=%b front=%b",ctxs[ci],fR,fD,cfR,cfD,vpf,sfD);end
   if(ci>0&&yRs!==ylast)distinct=distinct+1;
   ylast=yRs;
   if(ctxs[ci]>128*`PAIR&&tot==0)begin err=err+1;$display("  ctx=%0d vacuous (0 takes)",ctxs[ci]);end
   repeat(60)@(negedge clk);
   if(fR!==0||fD!==0)begin rst_n=0;repeat(40)@(negedge clk);rst_n=1;repeat(40)@(negedge clk);end
  end
  if(distinct<3)err=err+1;
  $display("KVPE_COL pair=%0d depth=%0d sk=%0d mode=%0d seed=%0d emut=%0d fmut=%0d vmut=%0d fia=%0d spread=%0d skewed_banks=%0d runs=%0d distinct=%0d errors=%0d %s",
   `PAIR,`DEPTH,sk,mode,seed,emut,`FMUT,`VMUT,fia,spread,nskew,runs,distinct,err,(err==0)?"PASS":"FAIL");
  $finish;
 end
endmodule
