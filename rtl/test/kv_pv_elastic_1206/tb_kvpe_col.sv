`timescale 1ns/1ps
// PV-ELASTIC 2026-12-06: lockstep bench of the elastic P.V column(s) against the calendar column(s).
//   shared: 8 real qkd_pv16_vport_b (OT_KV_PV_ELASTIC: lane valid out_vtag) on a V get-face model, requests from the REF
//           pair control tile; E model = a function of the published row tag and the head, through the real E valid
//           source cell qkd_pv_el_etag (one per port).
//   REF   : real ot_qwen_tp8_pv_wide_ctl_tbf + NCOL x the original ot_qwen_tp8_pv_col (8 bank tiles + join), wired as
//           the original pair (header, V, E and command on their calendar edges, 0 skew).  Column c = head c/8, V piece c%8.
//   DUT   : real ot_qwen_tp8_pv_wide_ctl_tbf #(EL_DRAIN, EL_JGO) + NCOL x (8 x (qkd_pv_el_front + unchanged bank tile) +
//           join), with an INDEPENDENT delay on every V half lane, every E half lane, every bank command and every
//           tree-sum face.  NCOL = 32 is the whole pair: the control tile checks all 32 column flags on its slot.
// PASS = for every context: all columns publish, y bit-identical (512 b per column), take count per bank identical, no fault.
// plusargs: seed, sk (max delay, edges), mode (0 random 0..sk per lane, 1 one random lane per bank = sk rest 0,
//           2 all lanes of half PB = sk rest 0, 3 V lanes sk E lanes 0, 4 E lanes sk V lanes 0, 5 = delays from the file
//           +lanes=FILE: per column 16 V, 16 E, 8 command, 8 tree-sum decimal numbers), emut (1 = E valid one edge after
//           its word), fia.
// COMPILED-RECEIVER form (kv_pv_receiver_regen.py outputs): define DEPSEL = every bank has the four table depths 32 / 64 /
//   128 / 256 as real fronts and the lane file selects one per bank (8 more numbers per column: 0..3), so one build serves
//   every depth table; ELDRAIN / ELJGO = the regen's EL_DRAIN / EL_JGO; CMDD = command trunk depth: every bank command AND
//   join_go arrive CMDD edges late (control tile TRUNK_D = CMDD), so V can be EARLY against the command as on the die
//   (lane files then give V = CMDD - early, E = CMDD + late, command = CMDD).  RTV = V round trip (FIA = RTV + 15): long
//   enough that init (16 edges, CMDD late) ends before the earliest V row, as the regen's init check requires on the die.
//   defines: LC (the die's LC bank tiles ot_qwen_tp8_pv_slice_lc_t with copy pins bcx), DEPTH, EDEPTH, PAIR, NCOL, FMUT (front MUT), VMUT (V port MUT; 9 = tag late), MAXD, ELD.
`ifndef DEPTH
 `define DEPTH 8
`endif
`ifndef EDEPTH
 `define EDEPTH 0
`endif
`ifndef PAIR
 `define PAIR 0
`endif
`ifndef NCOL
 `define NCOL 1
`endif
`ifndef FMUT
 `define FMUT 0
`endif
`ifndef VMUT
 `define VMUT 0
`endif
`ifdef LC
 `define KVPE_LC 1
 `define KVPE_BANK g_lc
`else
 `define KVPE_LC 0
 `define KVPE_BANK g_t
`endif
`ifndef MAXD
 `define MAXD 160
`endif
`ifndef ELD
 `define ELD 200
`endif
`ifndef ELDRAIN
 `define ELDRAIN `ELD
`endif
`ifndef ELJGO
 `define ELJGO `ELD
`endif
`ifndef RTV
 `define RTV 60
`endif
`ifndef CMDD
 `define CMDD 0
`endif
`ifdef DEPSEL
 `define KVPE_DUT g_sel.u_bank
`else
 `define KVPE_DUT u.`KVPE_BANK.u_bank
`endif
module kvpe_vdly #(parameter integer W=1,parameter integer MAXD=`MAXD)(input wire clk,input wire[W-1:0] d,input wire[8:0] n,output wire[W-1:0] q);
 // ring buffer (one write per edge; a shift line of MAXD stages per lane made the 32-column build hours long)
 reg[W-1:0] m[0:511];reg[8:0] wp=0;integer i;
 initial begin if(MAXD>511)$fatal(1,"kvpe_vdly MAXD");for(i=0;i<512;i=i+1)m[i]=0;end
 always @(posedge clk)begin m[wp]<=d;wp<=wp+1'b1;end
 wire[8:0] rp=wp-n;
 assign q=(n==0)?d:m[rp];
endmodule
// One column: REF = original column, DUT = 8 x (front + bank tile) + join with a delay per lane.
module kvpe_column(
 input wire clk,rst_n,clr,emut,input wire[59:0] cmdR,cmdD,
 input wire[1023:0] pv,input wire[15:0] vt,       // per V port k: this column's 128-b piece and its valid pair
 input wire[127:0] pe,                            // per port: the E word on the calendar edge (REF)
 input wire[127:0] ed,input wire[15:0] et,        // per port: the E word and valid pair out of qkd_pv_el_etag (DUT)
 input wire[143:0] dV,dE,input wire[71:0] dC,input wire[23:0] dT,input wire[15:0] dS,   // dS: table depth bucket per bank (DEPSEL)
   // delays: 9 b per V / E half lane and command, 3 b per tree sum
 output wire[511:0] yR,output wire yvR,cfR,output wire[511:0] yD,output wire yvD,cfD,output wire[7:0] sfD,
 output reg[127:0] nR,nD                          // takes per bank since clr
);
 genvar l;
 wire[4095:0] tsD;wire jgo;
 kvpe_vdly #(.W(1)) djg(clk,cmdD[31],9'(`CMDD),jgo);   // join_go rides the command trunk
 ot_qwen_tp8_pv_col #(.RESET_PIN(1),.LC(`KVPE_LC)) colR(.clk(clk),.rst_n(rst_n),.pv(pv),.pe(pe),.cmd(cmdR),.y(yR),.y_valid(yvR),.fault(cfR));
 generate for(l=0;l<8;l=l+1)begin:g_bank
  localparam integer PA=l,PB=l^4;
  wire[22:0] bc0,bc;wire[5:0] bcx0,bcx;
  assign bc0={cmdD[30:15],cmdD[14:11],(l<4)?cmdD[9]:cmdD[10],cmdD[1+l],cmdD[0]};
  assign bcx0={{3{cmdD[26]}},{3{cmdD[25]}}};
  wire[129:0] va,vb;wire[17:0] ea,eb,eas,ebs;wire[511:0] ts0;
  reg[1:0] eta_q,etb_q;always @(posedge clk)begin eta_q<=et[2*PA+:2];etb_q<=et[2*PB+:2];end
  assign eas={emut?eta_q:et[2*PA+:2],ed[16*PA+:16]};
  assign ebs={emut?etb_q:et[2*PB+:2],ed[16*PB+:16]};
  kvpe_vdly #(.W(130)) dva(clk,{vt[2*PA+:2],pv[128*PA+:128]},dV[18*l+:9],va);
  kvpe_vdly #(.W(130)) dvb(clk,{vt[2*PB+:2],pv[128*PB+:128]},dV[18*l+9+:9],vb);
  kvpe_vdly #(.W(18)) dea(clk,eas,dE[18*l+:9],ea);
  kvpe_vdly #(.W(18)) deb(clk,ebs,dE[18*l+9+:9],eb);
  kvpe_vdly #(.W(29)) dc(clk,{bcx0,bc0},dC[9*l+:9],{bcx,bc});
`ifdef DEPSEL
  wire[255:0] fv[0:3];wire[31:0] fe[0:3];wire[22:0] fc[0:3];wire[5:0] fx[0:3];wire[3:0] fs;wire bf;
  wire[1:0] sel=dS[2*l+:2];
  genvar dd;
  for(dd=0;dd<4;dd=dd+1)begin:g_f
   qkd_pv_el_front #(.DEPTH(32<<dd),.HI(l>>2),.MUT(`FMUT)) f(.clk(clk),.rst_n(rst_n),
    .pv2({vb[127:0],va[127:0]}),.pvt2({vb[129:128],va[129:128]}),.pe2({eb[15:0],ea[15:0]}),.pet2({eb[17:16],ea[17:16]}),
    .bc(bc),.bank_fault(bf),.bcx(bcx),.o_bcx(fx[dd]),.o_pv2(fv[dd]),.o_pe2(fe[dd]),.o_bc(fc[dd]),.sf(fs[dd]));
  end
  assign sfD[l]=fs[sel];
  begin:g_sel
`ifdef LC
   ot_qwen_tp8_pv_slice_lc_t #(.RESET_PIN(1),.G(4)) u_bank(.clk(clk),.rst_n(rst_n),.pv2(fv[sel]),.pe2(fe[sel]),.bc(fc[sel]),.bcx(fx[sel]),.ts(ts0),.fault(bf));
`else
   ot_qwen_tp8_pv_slice_t #(.RESET_PIN(1)) u_bank(.clk(clk),.rst_n(rst_n),.pv2(fv[sel]),.pe2(fe[sel]),.bc(fc[sel]),.ts(ts0),.fault(bf));
`endif
  end
`else
  ot_qwen_tp8_pv_slice_el_t #(.RESET_PIN(1),.DEPTH(`DEPTH),.HI(l>>2),.MUT(`FMUT),.EDEPTH(`EDEPTH),.LC(`KVPE_LC)) u(.clk(clk),.rst_n(rst_n),
   .pv2({vb[127:0],va[127:0]}),.pvt2({vb[129:128],va[129:128]}),.pe2({eb[15:0],ea[15:0]}),.pet2({eb[17:16],ea[17:16]}),
   .bc(bc),.bcx(bcx),.ts(ts0),.fault(sfD[l]));
`endif
  kvpe_vdly #(.W(512),.MAXD(4)) dt(clk,ts0,{6'd0,dT[3*l+:3]},tsD[512*l+:512]);
  always @(posedge clk)
   if(clr)begin nR[16*l+:16]<=0;nD[16*l+:16]<=0;end
   else begin
    if(colR.g_bank[l].`KVPE_BANK.u_bank.take)nR[16*l+:16]<=nR[16*l+:16]+1'b1;
    if(`KVPE_DUT.take)nD[16*l+:16]<=nD[16*l+:16]+1'b1;
   end
 end endgenerate
 ot_qwen_tp8_pv_join_t #(.RESET_PIN(1)) joinD(.clk(clk),.rst_n(rst_n),.ts0(tsD[1023:0]),.ts1(tsD[2047:1024]),.ts2(tsD[3071:2048]),
  .ts3(tsD[4095:3072]),.join_go(jgo),.sf(sfD),.y(yD),.y_valid(yvD),.fault(cfD));
endmodule
module tb;
 localparam integer RTV=`RTV,DQV=10,NCTX=10,NC=`NCOL;   // long V round trip: init (16 edges + command delay) ends before the first row
 reg clk=0,rst_n=0,start=0;reg[13:0] ctx=0;
 always #416 clk=~clk;
 integer seed,sk,mode,emut,fia;
 function automatic [127:0] vword(input [13:0] t,input integer g);
  integer i;reg[31:0] x;
  begin x=({18'd0,t}+32'(g*16411))*32'h9e3779b1+32'h7f4a7c15;
   for(i=0;i<16;i=i+1)begin x=x^(x<<13);x=x^(x>>17);x=x^(x<<5);vword[8*i+:8]=(x[14:8]==7'h7f)?{x[15],7'h7e}:x[15:8];end end   // never the E4M3 NaN code (the product unit fails closed on it)
 endfunction
 function automatic [15:0] eword(input [13:0] t,input integer hd);
  reg[31:0] x;
  begin x=({18'd0,t}+32'(hd*20011))*32'h85ebca6b+32'h1b873593;x=x^(x>>15);x=x*32'h2c1b3c6d;x=x^(x>>12);
   eword={x[20],8'h7f,x[6:0]}^{7'd0,x[9:8],7'd0};end      // bf16, |e| in [0.25, 2), both signs
 endfunction
 // ---- shared V ports + E valid source ----
 wire[7:0] rqv;wire[111:0] rqt;wire[7:0] hv;wire[111:0] ht;wire[127:0] he;wire[7:0] vpf;
 wire[1023:0] pvP[0:7];wire[15:0] vtP[0:7];wire[63:0] peP[0:7],edP[0:7];wire[7:0] etP[0:7];
 genvar k,l,h,c,g;
 generate for(k=0;k<8;k=k+1)begin:g_vp
  wire q0v,q1v,i0v,i1v,ov;wire[13:0] q0t,q1t,i0t,i1t,ot;wire[15:0] oe;
  wire[1023:0] d0,d1;
  for(g=0;g<8;g=g+1)begin:g_d assign d0[128*g+:128]=vword(i0t,g);assign d1[128*g+:128]=vword(i1t,g);end
  for(g=0;g<4;g=g+1)begin:g_e assign peP[k][16*g+:16]=eword(ot,g);end
  kvpe_vdly #(.W(15),.MAXD(RTV)) l0(clk,{q0v,q0t},9'(RTV),{i0v,i0t});
  kvpe_vdly #(.W(15),.MAXD(RTV)) l1(clk,{q1v,q1t},9'(RTV),{i1v,i1t});
  qkd_pv16_vport_b #(.MUT(`VMUT),.DQ(15),.RT((RTV>63)?RTV:63)) vp(.ck(clk),.rst_n(rst_n),.cfg_age({8'(DQV),8'(RTV)}),.pr_valid(rqv[k]),.pr_t(rqt[14*k+:14]),
   .vq0_valid(q0v),.vq0_t(q0t),.vq1_valid(q1v),.vq1_t(q1t),
   .in0_valid(i0v),.in0_vflag(1'b1),.in0_t(i0t),.in0_epoch(16'h5a17),.in0_d(d0),
   .in1_valid(i1v),.in1_vflag(1'b1),.in1_t(i1t),.in1_epoch(16'h5a17),.in1_d(d1),
   .out_valid(ov),.out_t(ot),.out_epoch(oe),.out_v_lo(pvP[k][511:0]),.out_v_hi(pvP[k][1023:512]),.out_vtag_lo(vtP[k][7:0]),.out_vtag_hi(vtP[k][15:8]),.fault(vpf[k]));
  assign hv[k]=ov;assign ht[14*k+:14]=ot;assign he[16*k+:16]=oe;
  qkd_pv_el_etag #(.N(1)) et(.ck(clk),.rst_n(rst_n),.response_v(ov),.response_addr({4'd0,ot[6:0]}),.response_data(peP[k]),
   .e_data(edP[k]),.e_tag(etP[k]));
 end endgenerate
 // ---- control tiles ----
 wire[59:0] cmdR,cmdD;wire[31:0] yvR,yvD,cfR,cfD;wire fR,fD,busyR,busyD;wire[15:0] oaR,oaD;
 wire[512*NC-1:0] yR,yD;wire[8*NC-1:0] sfD;
 ot_qwen_tp8_pv_wide_ctl_tbf #(.RESET_PIN(1)) ctlR(.clk(clk),.rst_n(rst_n),.cfg_fia(8'(fia)),.pair_id(1'(`PAIR)),.start(start),
  .context_len(ctx),.epoch(16'h5a17),.in_valid(hv),.in_t(ht),.in_epoch(he),.req_valid(rqv),.req_t(rqt),.cmd(cmdR),
  .col_valid(yvR),.col_fault(cfR),.out_epoch(),.fault(fR),.busy(busyR),.out_age(oaR));
 ot_qwen_tp8_pv_wide_ctl_tbf #(.RESET_PIN(1),.EL_DRAIN(`ELDRAIN),.EL_JGO(`ELJGO),.TRUNK_D(`CMDD)) ctlD(.clk(clk),.rst_n(rst_n),.cfg_fia(8'(fia)),.pair_id(1'(`PAIR)),.start(start),
  .context_len(ctx),.epoch(16'h5a17),.in_valid(hv),.in_t(ht),.in_epoch(he),.req_valid(),.req_t(),.cmd(cmdD),
  .col_valid(yvD),.col_fault(cfD),.out_epoch(),.fault(fD),.busy(busyD),.out_age(oaD));
 // ---- columns ----
 integer dV[0:16*NC-1],dE[0:16*NC-1],dC[0:8*NC-1],dT[0:8*NC-1],dS[0:8*NC-1];
 integer nR[0:8*NC-1],nD[0:8*NC-1];
 reg clr=0;
 generate
 for(c=NC;c<32;c=c+1)begin:g_tie assign yvR[c]=yvR[0];assign cfR[c]=1'b0;assign yvD[c]=yvD[0];assign cfD[c]=1'b0;end
 for(c=0;c<NC;c=c+1)begin:g_col
  localparam integer H=c/8,GS=c%8;
  wire[1023:0] pvC;wire[127:0] peC,edC;wire[15:0] vtC,etC;
  wire[143:0] dVp,dEp;wire[71:0] dCp;wire[23:0] dTp;wire[127:0] nRp,nDp;wire[15:0] dSp;
  for(k=0;k<8;k=k+1)begin:g_port
   assign pvC[128*k+:128]=pvP[k][128*GS+:128];assign peC[16*k+:16]=peP[k][16*H+:16];assign edC[16*k+:16]=edP[k][16*H+:16];
   assign vtC[2*k+:2]=vtP[k][2*GS+:2];assign etC[2*k+:2]=etP[k][2*H+:2];
   assign dCp[9*k+:9]=9'(dC[8*c+k]);assign dTp[3*k+:3]=3'(dT[8*c+k]);assign dSp[2*k+:2]=2'(dS[8*c+k]);
   always @*begin nR[8*c+k]=int'(nRp[16*k+:16]);nD[8*c+k]=int'(nDp[16*k+:16]);end
  end
  for(k=0;k<16;k=k+1)begin:g_ln assign dVp[9*k+:9]=9'(dV[16*c+k]);assign dEp[9*k+:9]=9'(dE[16*c+k]);end
  kvpe_column u(.clk(clk),.rst_n(rst_n),.clr(clr),.emut(emut!=0),.cmdR(cmdR),.cmdD(cmdD),.pv(pvC),.vt(vtC),.pe(peC),.ed(edC),.et(etC),
   .dV(dVp),.dE(dEp),.dC(dCp),.dT(dTp),.dS(dSp),.yR(yR[512*c+:512]),.yvR(yvR[c]),.cfR(cfR[c]),.yD(yD[512*c+:512]),.yvD(yvD[c]),.cfD(cfD[c]),
   .sfD(sfD[8*c+:8]),.nR(nRp),.nD(nDp));
 end endgenerate
 integer ctxs[0:NCTX-1];
 integer spread=0,nskew=0,dmax=0;   // largest lane-to-lane delay difference inside one bank; banks with any difference
 integer ci,i,j,w,err=0,runs=0,tot,fd,nrd;reg[512*NC-1:0] yRs,yDs,ylast;reg gR,gD;integer distinct=0;
 reg[1023:0] lanefile;
 task automatic lanes;
  integer b,pick,lo,hi;
  begin
   b=$urandom(seed);   // seed ONCE ($urandom(seed) reseeds on every call and would give every lane the same delay)
   if(mode==5)begin
    if(!$value$plusargs("lanes=%s",lanefile))begin $display("KVPE_COL BADCFG no +lanes");$finish;end
    fd=$fopen(lanefile,"r");if(fd==0)begin $display("KVPE_COL BADCFG lanes file");$finish;end
    nrd=0;
    for(b=0;b<NC;b=b+1)begin
     for(j=0;j<16;j=j+1)nrd=nrd+$fscanf(fd,"%d",dV[16*b+j]);
     for(j=0;j<16;j=j+1)nrd=nrd+$fscanf(fd,"%d",dE[16*b+j]);
     for(j=0;j<8;j=j+1)nrd=nrd+$fscanf(fd,"%d",dC[8*b+j]);
     for(j=0;j<8;j=j+1)nrd=nrd+$fscanf(fd,"%d",dT[8*b+j]);
`ifdef DEPSEL
     for(j=0;j<8;j=j+1)nrd=nrd+$fscanf(fd,"%d",dS[8*b+j]);
`endif
    end
    $fclose(fd);
`ifdef DEPSEL
    if(nrd!=56*NC)begin $display("KVPE_COL BADCFG lanes file has %0d of %0d numbers",nrd,56*NC);$finish;end
`else
    if(nrd!=48*NC)begin $display("KVPE_COL BADCFG lanes file has %0d of %0d numbers",nrd,48*NC);$finish;end
`endif
   end
   for(b=0;b<8*NC;b=b+1)begin
    pick=$urandom%4;
    if(mode!=5)begin
     for(j=0;j<2;j=j+1)begin
      case(mode)
       0:begin dV[2*b+j]=$urandom%(sk+1);dE[2*b+j]=$urandom%(sk+1);end
       1:begin dV[2*b+j]=(pick==j)?sk:0;dE[2*b+j]=(pick==2+j)?sk:0;end
       2:begin dV[2*b+j]=j?sk:0;dE[2*b+j]=j?sk:0;end
       3:begin dV[2*b+j]=sk;dE[2*b+j]=0;end
       default:begin dV[2*b+j]=0;dE[2*b+j]=sk;end
      endcase
     end
     dC[b]=`CMDD+$urandom%((sk>40?40:sk)+1);dT[b]=$urandom%4;dS[b]=0;
    end
    lo=dV[2*b];hi=dV[2*b];
    for(j=0;j<2;j=j+1)begin
     if(dV[2*b+j]<lo)lo=dV[2*b+j];if(dE[2*b+j]<lo)lo=dE[2*b+j];if(dV[2*b+j]>hi)hi=dV[2*b+j];if(dE[2*b+j]>hi)hi=dE[2*b+j];
    end
    if(hi-lo>spread)spread=hi-lo;if(hi-lo>0)nskew=nskew+1;if(hi>dmax)dmax=hi;
    if(dC[b]>`CMDD+40||dC[b]<`CMDD||dT[b]>4||lo<0)begin $display("KVPE_COL BADCFG bank %0d command %0d / tree %0d delay",b,dC[b],dT[b]);$finish;end
   end
  end
 endtask
 initial begin
  if(!$value$plusargs("seed=%d",seed))seed=1;
  if(!$value$plusargs("sk=%d",sk))sk=0;
  if(!$value$plusargs("mode=%d",mode))mode=0;
  if(!$value$plusargs("emut=%d",emut))emut=0;
  if(!$value$plusargs("fia=%d",fia))fia=RTV+DQV+5;
  ctxs[0]=1;ctxs[1]=100;ctxs[2]=128;ctxs[3]=129;ctxs[4]=200;ctxs[5]=256;ctxs[6]=257;ctxs[7]=300;ctxs[8]=513;ctxs[9]=777;
  lanes;
  if(dmax>`MAXD||(`CMDD==0&&dmax+24>`ELDRAIN))begin $display("KVPE_COL BADCFG delay %0d (MAXD %0d ELD %0d)",dmax,`MAXD,`ELD);$finish;end
  repeat(40)@(negedge clk);rst_n=1;repeat(40)@(negedge clk);
  for(ci=0;ci<NCTX;ci=ci+1)begin
   clr=1;@(negedge clk);clr=0;
   ctx=14'(ctxs[ci]);gR=0;gD=0;start=1;@(negedge clk);start=0;
   for(w=0;w<9000&&!(gR&&gD&&!busyR&&!busyD);w=w+1)begin
    @(posedge clk);#1;
    if(yvR[0]&&!gR)begin gR=1;yRs=yR;if(yvR!==32'hffffffff)err=err+1;end
    if(yvD[0]&&!gD)begin gD=1;yDs=yD;if(yvD!==32'hffffffff)err=err+1;end
    @(negedge clk);
   end
   runs=runs+1;tot=0;
   if(!gR||!gD)begin err=err+1;$display("  ctx=%0d no result ref=%b dut=%b",ctxs[ci],gR,gD);end
   else if(yRs!==yDs||(^yRs)===1'bx)begin err=err+1;$display("  ctx=%0d y mismatch",ctxs[ci]);end
   for(i=0;i<8*NC;i=i+1)begin tot=tot+nR[i];if(nR[i]!=nD[i])begin err=err+1;$display("  ctx=%0d bank %0d takes ref=%0d dut=%0d",ctxs[ci],i,nR[i],nD[i]);end end
   if(fR!==0||fD!==0||(|cfR)!==0||(|cfD)!==0||(|vpf)!==0||(|sfD)!==0)begin err=err+1;$display("  ctx=%0d fault ctlR=%b ctlD=%b colR=%b colD=%b vp=%b front=%b",ctxs[ci],fR,fD,|cfR,|cfD,vpf,|sfD);end
   if(ci>0&&yRs!==ylast)distinct=distinct+1;
   ylast=yRs;
   if(ctxs[ci]>128*`PAIR&&tot==0)begin err=err+1;$display("  ctx=%0d vacuous (0 takes)",ctxs[ci]);end
   repeat(60)@(negedge clk);
   if(fR!==0||fD!==0)begin rst_n=0;repeat(40)@(negedge clk);rst_n=1;repeat(40)@(negedge clk);end
  end
  if(distinct<3)err=err+1;
  $display("KVPE_COL pair=%0d ncol=%0d depth=%0d edepth=%0d depsel=%0d eldrain=%0d eljgo=%0d cmdd=%0d sk=%0d mode=%0d seed=%0d emut=%0d fmut=%0d vmut=%0d fia=%0d spread=%0d skewed_banks=%0d dmax=%0d runs=%0d distinct=%0d errors=%0d %s",
   `PAIR,NC,`DEPTH,`EDEPTH,
`ifdef DEPSEL
   1,
`else
   0,
`endif
   `ELDRAIN,`ELJGO,`CMDD,sk,mode,seed,emut,`FMUT,`VMUT,fia,spread,nskew,dmax,runs,distinct,err,(err==0)?"PASS":"FAIL");
  $finish;
 end
endmodule
