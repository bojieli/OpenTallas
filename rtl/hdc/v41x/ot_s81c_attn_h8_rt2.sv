`timescale 1ns/1ps
// R5 conservative H8 candidate: serialize each RT4/PWORDS2 input into two
// original RT2/PWORDS2 loads, preserving the signed H16 head macro unchanged.
// Valid SVC calendar: P loads every2clocks, no other load in the replay slot.
// Generic inter-job ILV Q/P load collisions need an explicitly priced queue;
// they are detected here. The original scalar32-term reduction is unchanged.
module ot_s81c_h8_rt2_load (
 input wire clk,rst_n,ld_v,ld_mode,input wire[2:0]ld_bank,input wire[7:0]ld_grp,
 input wire[1023:0]ld_w,input wire ld_w2v,
 output wire out_v,out_mode,
 output wire[2:0]out_bank,output wire[7:0]out_grp,output wire[1023:0]out_w,
 output wire out_w2v,output reg fault
);
 reg pending;reg[511:0]second;reg[2:0]bank;reg[7:0]group_second;
 // One H8word contains4rows×8heads. Expand to two old H16words, each2rows×16heads.
 // Only original head macros0..7 are instantiated; empty upper-head fields stayinternal.
 function automatic[1023:0]expand(input[511:0]x);
  expand=0;
  for(integer row=0;row<4;row++)for(integer h=0;h<8;h++)
   expand[16*(16*row+h)+:16]=x[16*(8*row+h)+:16];
 endfunction
 wire bad_group=ld_mode&&(ld_grp[0]||ld_grp>8'd6);
 assign out_v=pending||(ld_v&&!bad_group);
 assign out_mode=pending||ld_mode;
 assign out_bank=pending?bank:ld_bank;
 assign out_grp=pending?group_second:(ld_mode?{ld_grp[6:0],1'b0}:ld_grp);
 assign out_w=pending?expand(second):(ld_mode?expand(ld_w[511:0]):ld_w);
 // Every live H8word expands into two complete old2row words. Invalid tail
 // rows remain masked by the native V-row pad bits, as before.
 assign out_w2v=(pending||ld_mode)?1'b1:ld_w2v;
 always@(posedge clk)begin
  if(!rst_n)begin pending<=0;fault<=0;end
  else begin
   if(ld_v&&(pending||bad_group))fault<=1;
   pending<=!pending&&ld_v&&ld_mode&&!bad_group&&ld_w2v;
  end
  if(ld_v&&ld_mode&&!pending)begin second<=ld_w[1023:512];bank<=ld_bank;group_second<={ld_grp[6:0],1'b0}+8'd2;end
 end
endmodule

// PAIR (HARD-S81-SVC-1 11-13, COORD ruling after the band place + GRT; 0 = as built, names unchanged):
//   1 = the reset and the load word are registered once per CORE PAIR inside the tile: four copies of the CTLA sender
//       (u_load_stage for cores 0-1, g_pr[1..3].u_ls for cores 2-3 / 4-5 / 6-7; same inputs, same edge, so NO cycle
//       moves) and one reset register per pair in front of that pair's sender and cores, plus one in front of
//       u_expand.  Every consumer sees the reset exactly one edge later than as built (rst_n is held >= 64 clk).
//       Outline, pins and the signed head macro are unchanged.
//   2 = bench negative control: the sender of pair 3 never sees a load.
//   4 = as 3 plus one input register stage PER CORE in front of that core's sender and issue pins (load line, load
//       group / valid, iv / ibank / ib): the unregistered CTLA controls (out_grp / out_w2v lead the data by one edge)
//       now start at a register beside the core and keep their one-edge lead.  Every core input moves by exactly one
//       edge, so the tile's outputs leave ONE EDGE LATER with unchanged internal timing (the parent adds 1 to its tags);
//       the per-core reset is registered twice (one edge later than at 3) so reset and stream stay aligned.
//   3 = as 1 but once per CORE (8 senders, 8 reset registers): the core takes ld_w / ld_wp on its west face, so each
//       sender belongs in its own core's west street (band kit v4: per-pair senders had to cross a core).
// OT_SVC_CORE_COPY (SVC-RTL 12-25, default off): the last registers in front of the eight head cores stand once PER
// CORE, and a list of BD register stages, each shared by 4, 2 or 1 cores, stands between them and the tile's middle.  Without it the
// operand bus (ib, 576 bits), iv, ibank, the load group and ld_w2v cross the whole tile from ONE register per tile.
// No cycle moves: ot_s81_svc_attn_s taps the transposer bundle, iv and the load controls 1 + BD relay stages earlier
// (a_k - 1 - BD, at least 1) and the load word BD stages earlier (a_k - BD); the stages taken away there stand here.
//   ld_v, ld_mode, ld_bank, ld_grp, ld_w2v, iv, ibank, ib : 1 + BD edges EARLIER than without the option
//   ld_w                                                  : BD edges EARLIER
//   rst_n -> cores: 2 + BD edges behind the tile's reset register (1 without the option), equal for all cores and tiles
// It contains the per-core senders and resets of OT_S81C_TILE_CORE; TILE_PAIR / TILE_CORE change nothing with it.
// OT_SVC_CC_W   the stage list, plain decimal: one digit 4, 2 or 1 (cores per register) per stage from the middle outwards,
//               at most 6 digits, BD = their number; 0 (default) = only the core copies.  E.g. 44411.
// OT_SVC_CC_MASK 8 bits, bit g = the branch of core g: 240 = 0-3 / 4-7 (default), 204 = {0,1,4,5} / {2,3,6,7}.  At width 2
//               the pairs are the first two and the last two cores of a branch.
// Names (n = stage, L = lowest core of the group, p = core): g_ob.g_s[n].g_g[L].u_op (580 operands), g_lb.g_s[n].g_g[L].u_lc
// (14 load controls) / u_lw (512) / g_x[p].u_lx (32 per core); g_in[p].u_op / u_lc = the core copy; u_load_stage (core 0),
// g_pr[p].g_c.u_ls (549) the sender; g_rst.g_s[n].g_g[L].u_rb, g_rst.g_k[p].u_rp the reset.
// OT_S81C_TILE_SELCOPY (default off, only with OT_SVC_CORE_COPY, 0 cycles): the half select of the load word and the held upper half once
//               per branch, one select register per 64 word bits; see g_sel below.  591 registers more per tile.
// Registers per tile: 9,152 for core copies, senders and resets; + 2,470 / 4,684 / 9,112 per stage of width 4 / 2 / 1.
// Negative controls: OT_SVC_CORE_COPY_MUT = 1 core 3 takes the operands without its register, 2 the load group of core 3
// without its register, 3 the load word's half select not delayed with the word, 4 the sender of core 5 one edge late,
// 5 the sender of core 5 missing (same function: only the register count shows it), 6 / 7 (BD > 0) core 5 takes the
// operands / the load controls one stage early, 8 (BD > 0) core 5 has one stage less for everything, 9 the operands of
// branch 1 (cores with mask bit 1) one edge late, 10 the output mask of the reset entry missing.
`ifndef OT_SVC_CORE_COPY_MUT
`define OT_SVC_CORE_COPY_MUT 0
`endif
`ifndef OT_SVC_CC_W
`define OT_SVC_CC_W 0
`endif
`ifndef OT_SVC_CC_MASK
`define OT_SVC_CC_MASK 240
`endif
module ot_s81c_attn_tile_hc_h8_rt2 #(parameter integer PAIR = 0) (
 input wire clk,rst_n,ld_v,ld_mode,input wire[2:0]ld_bank,input wire[7:0]ld_grp,
 input wire[1023:0]ld_w,input wire ld_w2v,iv,input wire[2:0]ibank,input wire[575:0]ib,
 output wire ov,output wire[255:0]oy,output wire[7:0]oflt
);
`ifdef OT_S81C_TILE_SELCOPY
`ifndef OT_SVC_CORE_COPY
 OT_S81C_TILE_SELCOPY_needs_OT_SVC_CORE_COPY u_bad_selcopy();   // no such module = compile error in every tool
`endif
`endif
`ifdef OT_SVC_CORE_COPY
 // ---- OT_SVC_CORE_COPY (SVC-RTL 12-25, default off): this body replaces the one below; see the header above.
 localparam integer MUT=`OT_SVC_CORE_COPY_MUT;
 // The stage list OT_SVC_CC_W, one decimal digit per stage from the tile's middle outwards: cores per register, 4, 2 or 1.
 localparam integer WL=`OT_SVC_CC_W;
 function automatic integer ndig(input integer x);
  ndig=0;for(integer i=0;i<9;i++)if(x>0)begin ndig=ndig+1;x=x/10;end
 endfunction
 localparam integer BD=ndig(WL);
 function automatic integer wid(input integer n);     // width of stage n, 1 .. BD
  wid=WL;for(integer i=0;i<BD-n;i++)wid=wid/10;wid=wid%10;
 endfunction
 localparam [7:0] MASK=8'(`OT_SVC_CC_MASK);            // bit g = the branch (group of four) of core g
 function automatic integer rnk(input integer g);     // position of core g inside its branch, 0 .. 3
  rnk=0;for(integer i=0;i<g;i++)if(MASK[i]==MASK[g])rnk=rnk+1;
 endfunction
 function automatic integer ld(input integer g,input integer w);   // lowest core of the group of core g at width w
  ld=g;for(integer i=7;i>=0;i--)if(MASK[i]==MASK[g]&&rnk(i)/w==rnk(g)/w)ld=i;
 endfunction
 // walks without an "if" level, so that the instance names stay short: next group (its lowest core), next core of a group
 function automatic integer nxl(input integer g,input integer w);
  nxl=8;for(integer i=7;i>g;i--)if(ld(i,w)==i)nxl=i;
 endfunction
 function automatic integer nxm(input integer g,input integer w);
  nxm=8;for(integer i=7;i>g;i--)if(ld(i,w)==ld(g,w))nxm=i;
 endfunction
 // Both walks as constant tables, 4 bits per core and stage: yosys folds a shifted constant in a loop step, but no function call.
 function automatic [191:0] walk(input integer m);
  walk=0;for(integer n=1;n<=BD&&n<=6;n++)for(integer g=0;g<8;g++)walk[4*(8*(n-1)+g)+:4]=(m!=0)?nxm(g,wid(n)):nxl(g,wid(n));
 endfunction
 localparam [191:0] NXL=walk(0),NXM=walk(1);
 function automatic integer okw(input integer dummy);
  okw=1;for(integer i=1;i<=BD;i++)if(wid(i)!=1&&wid(i)!=2&&wid(i)!=4)okw=0;
 endfunction
 if(PAIR>=4)begin:g_bad_pair $error("OT_SVC_CORE_COPY excludes OT_S81C_TILE_STAGE / OT_S81C_TILE_REACH");end
 if(BD>6||okw(0)==0)begin:g_bad_w $error("OT_SVC_CORE_COPY: OT_SVC_CC_W is a list of up to 6 digits 4, 2 or 1");end
 if($countones(MASK)!=4)begin:g_bad_mask $error("OT_SVC_CORE_COPY: OT_SVC_CC_MASK must put four cores on each branch");end
 // Reset: one register for the sequencer; the stages of the list; one per core for its sender and its core.
 wire rx;wire[7:0]rq;
 begin:g_rst
  ot_hdc_v41x_kreg #(.W(1),.R(0)) u_re(.clk(clk),.rst_n(1'b1),.d(rst_n),.q(rx));
  wire[8*(BD+1)-1:0]rc;
  assign rc[7:0]={8{rst_n}};
  for(genvar n=1;n<=BD;n++)begin:g_s
   for(genvar L=0;L<8;L=(NXL>>(4*(8*(n-1)+L)))&15)begin:g_g
    wire q;
    ot_hdc_v41x_kreg #(.W(1),.R(0)) u_rb(.clk(clk),.rst_n(1'b1),.d(rc[8*(n-1)+L]),.q(q));
    for(genvar p=L;p<8;p=(NXM>>(4*(8*(n-1)+p)))&15)begin:g_m assign rc[8*n+p]=q;end
   end
  end
  for(genvar p=0;p<8;p++)begin:g_k
   ot_hdc_v41x_kreg #(.W(1),.R(0)) u_rp(.clk(clk),.rst_n(1'b1),.d(rc[8*BD+p]),.q(rq[p]));
  end
 end
 // Controls: the sequencer of ot_s81c_h8_rt2_load, one edge ahead of the load word and without its data path.
 reg pending,af;reg[2:0]bank_s;reg[7:0]group_s;
 wire bad_group=ld_mode&&(ld_grp[0]||ld_grp>8'd6);
 wire av=pending||(ld_v&&!bad_group);wire am=pending||ld_mode;wire a2=(pending||ld_mode)?1'b1:ld_w2v;
 wire[2:0]ab=pending?bank_s:ld_bank;wire[7:0]ag=pending?group_s:(ld_mode?{ld_grp[6:0],1'b0}:ld_grp);
 always@(posedge clk)begin
  if(!rx)begin pending<=0;af<=0;end
  else begin
   if(ld_v&&(pending||bad_group))af<=1;
   pending<=!pending&&ld_v&&ld_mode&&!bad_group&&ld_w2v;
  end
  if(ld_v&&ld_mode&&!pending)begin bank_s<=ld_bank;group_s<={ld_grp[6:0],1'b0}+8'd2;end
 end
 // Load word, one edge behind its controls: the same half select, with the selects registered once.
 function automatic[1023:0]expand(input[511:0]x);
  expand=0;
  for(integer row=0;row<4;row++)for(integer h=0;h<8;h++)
   expand[16*(16*row+h)+:16]=x[16*(8*row+h)+:16];
 endfunction
`ifdef OT_S81C_TILE_SELCOPY
 // SVC-RTL 12-25 (opt-in with OT_SVC_CORE_COPY, 0 cycles): the half select and the held upper half once per branch, the select
 // registers per 64 bits of the word, the load enables of the held half per 64 bits.  As below, one pending / pend_q / mode_q
 // drives all 1,024 word bits of both branches.  Kept hierarchies: the flat synthesis merges equal registers of one module.
 // Names (b = branch, k = 64-bit group): g_sel[b].u_pd, g_sel[b].g_t[k].u_tk / u_s, g_sel[b].g_m[k].u_se.
 // Negative controls (OT_SVC_CORE_COPY_MUT): 3 as below for branch 1, 11 one select group (branch 1, bits 64 .. 127) one edge early,
 // 12 one group of the held half (branch 1, bits 192 .. 255 = the columns of cores 4 .. 7) never loaded.
 wire[2047:0]awb;
 wire pn=rx&&!pending&&ld_v&&ld_mode&&!bad_group&&ld_w2v;   // the next state of pending
 for(genvar b=0;b<2;b++)begin:g_sel
  wire pb;wire[511:0]sec;
  ot_hdc_v41x_kreg #(.W(1),.R(0)) u_pd(.clk(clk),.rst_n(1'b1),.d(pn),.q(pb));
  for(genvar k=0;k<8;k++)begin:g_t
   wire tk;
   ot_hdc_v41x_kreg #(.W(1),.R(0)) u_tk(.clk(clk),.rst_n(1'b1),.d(ld_v&&ld_mode&&!pb&&!(MUT==12&&b==1&&k==3)),.q(tk));
   ot_hdc_v41x_kreg #(.W(64),.R(0)) u_s(.clk(clk),.rst_n(1'b1),.d(tk?ld_w[512+64*k+:64]:sec[64*k+:64]),.q(sec[64*k+:64]));
  end
  wire[1023:0]e1=expand(sec),e0=expand(ld_w[511:0]);
  for(genvar k=0;k<16;k++)begin:g_m
   wire pq,mq;
   ot_hdc_v41x_kreg #(.W(2),.R(0)) u_se(.clk(clk),.rst_n(1'b1),.d({pb,ld_mode}),.q({pq,mq}));
   wire ps=((MUT==3&&b==1)||(MUT==11&&b==1&&k==1))?pb:pq;
   assign awb[1024*b+64*k+:64]=ps?e1[64*k+:64]:(mq?e0[64*k+:64]:ld_w[64*k+:64]);
  end
 end
`else
 reg pend_q,mode_q,take_q;reg[511:0]second;
 wire pend=(MUT==3)?pending:pend_q;
 always@(posedge clk)begin
  pend_q<=pending;mode_q<=ld_mode;take_q<=ld_v&&ld_mode&&!pending;
  if(take_q)second<=ld_w[1023:512];
 end
 wire[1023:0]aw=pend?expand(second):(mode_q?expand(ld_w[511:0]):ld_w);
`endif
 // Stages of the list.  Index 0 = the tile's middle, n = stage n; every core sees the register of its group, which has the
 // number of the group's lowest core.  Operands (north pins of the cores) and load controls / load word (west pins) are
 // separate registers.  Every copy is a kept-hierarchy register (ot_hdc_v41x_kreg): "(* keep *) reg" copies of one
 // signal are folded by the flat synthesis unless the kit names them.
 wire[580*8*(BD+1)-1:0]opc;wire[14*8*(BD+1)-1:0]lcc;wire[512*8*(BD+1)-1:0]lwc;wire[32*8*(BD+1)-1:0]lxc;
 for(genvar p=0;p<8;p++)begin:g_x0
  assign opc[580*p+:580]={iv,ibank,ib};assign lcc[14*p+:14]={av,am,a2,ab,ag};
`ifdef OT_S81C_TILE_SELCOPY
  localparam integer BO=MASK[p]?1024:0;
  assign lwc[512*p+:512]=awb[BO+:512];assign lxc[32*p+:32]={awb[BO+768+16*p+:16],awb[BO+512+16*p+:16]};
`else
  assign lwc[512*p+:512]=aw[511:0];assign lxc[32*p+:32]={aw[768+16*p+:16],aw[512+16*p+:16]};
`endif
 end
 begin:g_ob
  for(genvar n=1;n<=BD;n++)begin:g_s
   for(genvar L=0;L<8;L=(NXL>>(4*(8*(n-1)+L)))&15)begin:g_g
    wire[579:0]q;
    ot_hdc_v41x_kreg #(.W(580),.R(0)) u_op(.clk(clk),.rst_n(1'b1),.d(opc[580*(8*(n-1)+L)+:580]),.q(q));
    for(genvar p=L;p<8;p=(NXM>>(4*(8*(n-1)+p)))&15)begin:g_m assign opc[580*(8*n+p)+:580]=q;end
   end
  end
 end
 begin:g_lb
  for(genvar n=1;n<=BD;n++)begin:g_s
   for(genvar L=0;L<8;L=(NXL>>(4*(8*(n-1)+L)))&15)begin:g_g
    wire[13:0]c;wire[511:0]w;
    ot_hdc_v41x_kreg #(.W(14),.R(0)) u_lc(.clk(clk),.rst_n(1'b1),.d(lcc[14*(8*(n-1)+L)+:14]),.q(c));
    ot_hdc_v41x_kreg #(.W(512),.R(0)) u_lw(.clk(clk),.rst_n(1'b1),.d(lwc[512*(8*(n-1)+L)+:512]),.q(w));
    for(genvar p=L;p<8;p=(NXM>>(4*(8*(n-1)+p)))&15)begin:g_x
     ot_hdc_v41x_kreg #(.W(32),.R(0)) u_lx(.clk(clk),.rst_n(1'b1),.d(lxc[32*(8*(n-1)+p)+:32]),.q(lxc[32*(8*n+p)+:32]));   // core p's own 32 bits
     assign lcc[14*(8*n+p)+:14]=c;assign lwc[512*(8*n+p)+:512]=w;
    end
   end
  end
 end
 // Core copies: operands 580 and load controls 14 per core; the group and w2v lead the word by one edge, as today.
 wire[7:0]xv,xm,x2,yv;wire[8*3-1:0]xb,yb;wire[8*8-1:0]xg;wire[8*576-1:0]yi;
 for(genvar p=0;p<8;p++)begin:g_in
  localparam integer SO=((MUT==6||MUT==8)&&p==5&&BD>0)?BD-1:BD;   // MUT 6 / 7 / 8: core 5 one stage early
  localparam integer SL=((MUT==7||MUT==8)&&p==5&&BD>0)?BD-1:BD;
  wire[579:0]od;
  if(MUT==9&&MASK[p])begin:g_late reg[579:0]ol;always@(posedge clk)ol<=opc[580*(8*SO+p)+:580];assign od=ol;end
  else begin:g_ok assign od=opc[580*(8*SO+p)+:580];end
  wire[13:0]cd=lcc[14*(8*SL+p)+:14];
  wire[579:0]oq;wire[7:0]qg;
  ot_hdc_v41x_kreg #(.W(580),.R(0)) u_op(.clk(clk),.rst_n(1'b1),.d(od),.q(oq));
  ot_hdc_v41x_kreg #(.W(14),.R(0)) u_lc(.clk(clk),.rst_n(1'b1),.d(cd),.q({xv[p],xm[p],x2[p],xb[3*p+:3],qg}));
  assign xg[8*p+:8]=(MUT==2&&p==3)?cd[7:0]:qg;
  assign {yv[p],yb[3*p+:3],yi[576*p+:576]}=(MUT==1&&p==3)?od:oq;
 end
 // One load sender per core (the names of PAIR 3), 549 bits: valid, mode, bank and the 544 of the 1,024 word bits
 // that core p has pins for (ld_w = bits 511:0, ld_wp = 16 bits each from 512+16p and 768+16p, its two others are in ld_w).
 wire[7:0]sv,sm;wire[8*3-1:0]sb;wire[8*544-1:0]sw;
 for(genvar p=0;p<8;p++)begin:g_sd
  localparam integer SW=(MUT==8&&p==5&&BD>0)?BD-1:BD;
  wire[548:0]sd={xv[p]&rq[p],xm[p],xb[3*p+:3],lxc[32*(8*SW+p)+:32],lwc[512*(8*SW+p)+:512]};
 end
 ot_hdc_v41x_kreg #(.W(549),.R(0)) u_load_stage(.clk(clk),.rst_n(1'b1),.d(g_sd[0].sd),.q({sv[0],sm[0],sb[2:0],sw[543:0]}));
 for(genvar p=1;p<8;p++)begin:g_pr
  if(MUT==5&&p==5)begin:g_miss   // count check only: core 5 shares the sender of core 4
   assign sv[p]=sv[4];assign sm[p]=sm[4];assign sb[3*p+:3]=sb[14:12];
   assign sw[544*p+:512]=sw[544*4+:512];
   ot_hdc_v41x_kreg #(.W(32),.R(0)) u_wp(.clk(clk),.rst_n(1'b1),.d(g_sd[p].sd[543:512]),.q(sw[544*p+512+:32]));
  end else begin:g_c
   wire[548:0]d;
   if(MUT==4&&p==5)begin:g_late reg[548:0]dl;always@(posedge clk)dl<=g_sd[p].sd;assign d=dl;end
   else begin:g_ok assign d=g_sd[p].sd;end
   ot_hdc_v41x_kreg #(.W(549),.R(0)) u_ls(.clk(clk),.rst_n(1'b1),.d(d),.q({sv[p],sm[p],sb[3*p+:3],sw[544*p+:544]}));
  end
 end
 wire[7:0]hv,hf;
 for(genvar g=0;g<8;g++)begin:g_h
  // ld_wp = {w1 j1, w1 j0, w0 j1, w0 j0} of this core's column, as in the body below
  wire[63:0]wp={sw[544*g+528+:16],sw[544*g+512+:16],sw[544*g+256+16*g+:16],sw[544*g+16*g+:16]};
  ot_s81c_attn_hcore u_c(.clk(clk),.rst_n(rq[g]),.gid(8'(g)),.ld_v(sv[g]),.ld_mode(sm[g]),.ld_bank(sb[3*g+:3]),.ld_grp(xg[8*g+:8]),.ld_w(sw[544*g+:512]),.ld_wp(wp),.ld_w2v(x2[g]),.iv(yv[g]),.ibank(yb[3*g+:3]),.ib(yi[576*g+:576]),.ov(hv[g]),.oy(oy[32*g+:32]),.oflt(hf[g]));
 end
 reg[BD:0]af_q;always@(posedge clk)af_q<=(BD+1)'({af_q,af});   // the sequencer runs 1 + BD edges early: same fault cycle
 // The reset walks the list with the data, so the cores enter it BD + 1 edges later than as built.  Until then their valid bit
 // is cut here, from the edge on where the as-built cores clear it (with OT_S81C_HCORE_RST_TIMED two edges after rst_n), and so
 // is the late copy of the sequencer fault: ov is the as-built ov in every cycle, oflt wherever ov is 1 (it is data otherwise).
 reg[BD:0]rl;reg cut_v,cut_f;
 always@(posedge clk)begin rl<=(BD+1)'({rl,rst_n});cut_v<=&rl;cut_f<=&{rl,rst_n};end
`ifdef OT_S81C_HCORE_RST_TIMED
 wire kv=(MUT==10)|cut_v;
`else
 wire kv=(MUT==10)|(cut_v&cut_f&rst_n);
`endif
 assign ov=hv[0]&kv;assign oflt=hf|{8{af_q[BD]&((MUT==10)|cut_f)}};
`else
 // PAIR 5: five per-core input stages, placed along the source-to-core path.
 // All input lanes and the local reset move together; outputs leave five edges later.
 localparam integer INPUT_STAGES=(PAIR==5)?5:1;
 localparam integer NG=(PAIR>=3)?8:4;      // sender / reset groups
 wire rx;wire[7:0]rq;
 generate if(PAIR==3)begin:g_rst   // kept-hierarchy copies: "(* keep *) reg" alone is folded by the flat synthesis
  ot_hdc_v41x_kreg #(.W(1),.R(0)) u_re(.clk(clk),.rst_n(1'b1),.d(rst_n),.q(rx));
  for(genvar p=0;p<8;p++)begin:g_k
   ot_hdc_v41x_kreg #(.W(1),.R(0)) u_rp(.clk(clk),.rst_n(1'b1),.d(rst_n),.q(rq[p]));
  end
 end else if(PAIR!=0)begin:g_rst
  (* keep = "true" *) reg [INPUT_STAGES-1:0] re;
  (* keep = "true" *) reg[NG-1:0]rp;
  integer ri;
  always@(posedge clk)begin
   re[0]<=rst_n;
   for(ri=1;ri<INPUT_STAGES;ri=ri+1)re[ri]<=re[ri-1];
   rp<={NG{(PAIR>=4)?re[INPUT_STAGES-1]:rst_n}};
  end
  assign rx=re[0];assign rq=8'(rp);
 end else begin:g_rst0
  assign rx=rst_n;assign rq={8{rst_n}};
 end endgenerate
 wire av,am,a2,af;wire[2:0]ab;wire[7:0]ag;wire[1023:0]aw;
 ot_s81c_h8_rt2_load u_expand(.clk(clk),.rst_n(rx),.ld_v(ld_v),.ld_mode(ld_mode),.ld_bank(ld_bank),.ld_grp(ld_grp),.ld_w(ld_w),.ld_w2v(ld_w2v),.out_v(av),.out_mode(am),.out_bank(ab),.out_grp(ag),.out_w(aw),.out_w2v(a2),.fault(af));
 wire[7:0]sv,sm,s2;wire[8*3-1:0]sb;wire[8*8-1:0]sg;wire[8*1024-1:0]sw;
 // PAIR 4: per-core input stage (xv.. = the sender inputs of group p; yv / yb / yi = the issue pins of core p)
 wire[7:0]xv,xm,x2,yv;wire[8*3-1:0]xb,yb;wire[8*8-1:0]xg;wire[8*1024-1:0]xw;wire[8*576-1:0]yi;
 for(genvar p=0;p<8;p++)begin:g_in
  if(PAIR>=4)begin:g_r
   (* keep = "true" *) reg [INPUT_STAGES-1:0] qv,qm,q2,jv;
   (* keep = "true" *) reg[2:0]qb[0:INPUT_STAGES-1],jb[0:INPUT_STAGES-1];
   (* keep = "true" *) reg[7:0]qg[0:INPUT_STAGES-1];
   (* keep = "true" *) reg[1023:0]qw[0:INPUT_STAGES-1];
   (* keep = "true" *) reg[575:0]ji[0:INPUT_STAGES-1];
   integer si;
   always@(posedge clk)begin
    qv[0]<=av;jv[0]<=iv;qm[0]<=am;q2[0]<=a2;qb[0]<=ab;qg[0]<=ag;qw[0]<=aw;jb[0]<=ibank;ji[0]<=ib;
    for(si=1;si<INPUT_STAGES;si=si+1)begin
     qv[si]<=qv[si-1];jv[si]<=jv[si-1];qm[si]<=qm[si-1];q2[si]<=q2[si-1];
     qb[si]<=qb[si-1];qg[si]<=qg[si-1];qw[si]<=qw[si-1];jb[si]<=jb[si-1];ji[si]<=ji[si-1];
    end
   end
   assign xv[p]=qv[INPUT_STAGES-1];assign xm[p]=qm[INPUT_STAGES-1];assign x2[p]=q2[INPUT_STAGES-1];
   assign xb[3*p+:3]=qb[INPUT_STAGES-1];assign xg[8*p+:8]=qg[INPUT_STAGES-1];assign xw[1024*p+:1024]=qw[INPUT_STAGES-1];
   assign yv[p]=jv[INPUT_STAGES-1];assign yb[3*p+:3]=jb[INPUT_STAGES-1];assign yi[576*p+:576]=ji[INPUT_STAGES-1];
  end else begin:g_w
   assign xv[p]=av;assign xm[p]=am;assign x2[p]=a2;assign xb[3*p+:3]=ab;assign xg[8*p+:8]=ag;assign xw[1024*p+:1024]=aw;
   assign yv[p]=iv;assign yb[3*p+:3]=ibank;assign yi[576*p+:576]=ib;
  end
 end
 // Exactly the existing CTLA sender. No modification of the signed head macro.
 ot_s81c_hcore_load_stage u_load_stage(.clk(clk),.rst_n(rq[0]),.ld_v(xv[0]),.ld_mode(xm[0]),.ld_bank(xb[2:0]),.ld_grp(xg[7:0]),.ld_w(xw[1023:0]),.ld_w2v(x2[0]),.out_v(sv[0]),.out_mode(sm[0]),.out_bank(sb[2:0]),.out_grp(sg[7:0]),.out_w(sw[1023:0]),.out_w2v(s2[0]));
 for(genvar p=1;p<8;p++)begin:g_pr
  if(PAIR==3)begin:g_c   // kept: valid, mode, bank and the 544 word bits core p has pins for (the others are not registered)
   wire[1023:0]lw=xw[1024*p+:1024];wire[543:0]q;
   ot_hdc_v41x_kreg #(.W(549),.R(0)) u_ls(.clk(clk),.rst_n(1'b1),.d({xv[p]&rq[p],xm[p],xb[3*p+:3],lw[768+16*p+:16],lw[512+16*p+:16],lw[511:0]}),.q({sv[p],sm[p],sb[3*p+:3],q}));
   assign s2[p]=x2[p];assign sg[8*p+:8]=xg[8*p+:8];
   assign sw[1024*p+:1024]=1024'(q[511:0])|(1024'(q[527:512])<<(512+16*p))|(1024'(q[543:528])<<(768+16*p));
  end else if(PAIR!=0&&p<NG)begin:g_c
   (* keep = "true" *) ot_s81c_hcore_load_stage u_ls(.clk(clk),.rst_n(rq[p]),.ld_v((PAIR==2&&p==3)?1'b0:xv[p]),.ld_mode(xm[p]),.ld_bank(xb[3*p+:3]),.ld_grp(xg[8*p+:8]),.ld_w(xw[1024*p+:1024]),.ld_w2v(x2[p]),.out_v(sv[p]),.out_mode(sm[p]),.out_bank(sb[3*p+:3]),.out_grp(sg[8*p+:8]),.out_w(sw[1024*p+:1024]),.out_w2v(s2[p]));
  end else begin:g_s
   assign sv[p]=sv[0];assign sm[p]=sm[0];assign s2[p]=s2[0];assign sb[3*p+:3]=sb[2:0];assign sg[8*p+:8]=sg[7:0];assign sw[1024*p+:1024]=sw[1023:0];
  end
 end
 wire[7:0]hv,hf;
 for(genvar g=0;g<8;g++)begin:g_h
  localparam integer GI=(PAIR>=3)?g:g/2;   // this core's sender / reset group
  wire[63:0]wp;
  for(genvar w=0;w<2;w++)for(genvar j=0;j<2;j++)begin:g_wp
   assign wp[16*(2*w+j)+:16]=sw[1024*GI+w*512+16*(16*j+g)+:16];
  end
  ot_s81c_attn_hcore u_c(.clk(clk),.rst_n(rq[GI]),.gid(8'(g)),.ld_v(sv[GI]),.ld_mode(sm[GI]),.ld_bank(sb[3*GI+:3]),.ld_grp(sg[8*GI+:8]),.ld_w(sw[1024*GI+:512]),.ld_wp(wp),.ld_w2v(s2[GI]),.iv(yv[g]),.ibank(yb[3*g+:3]),.ib(yi[576*g+:576]),.ov(hv[g]),.oy(oy[32*g+:32]),.oflt(hf[g]));
 end
  wire af_out;
  generate if(PAIR>=4)begin:g_af
   reg[INPUT_STAGES-1:0]aq;
   integer ai;
   always@(posedge clk)begin
    aq[0]<=af;
    for(ai=1;ai<INPUT_STAGES;ai=ai+1)aq[ai]<=aq[ai-1];
   end
   assign af_out=aq[INPUT_STAGES-1];
  end else begin:g_af0
   assign af_out=af;
  end endgenerate
  assign ov=hv[0];assign oflt=hf|{8{af_out}};
`endif
endmodule
