`timescale 1ns/1ps
// Fixed-calendar bridge from one DV beat leaf's 256b VM extension to the
// existing production D512 KV bank. One bank per die at s_3N leaf0, opt-in.
// Opcode15: a0=parameter row base, a1=operand row base, n=32;
// imm kind[3:0] (KV1/GK7),gain[5:4],jid[13:6],DRAIN_AGE[31:16].
// Two VM pair responses form one512b spine row on slot0; all other slots idle.
// Exactly26 KV events are stored independently, including both exponent masks.
// Output SRAM:16 banks x9 x32x64 hard macros, two occupied rows per bank.
// Drain uses four edges/event (read, latch, low256, high256),104edges total.
// DRAIN_AGE must be measured and priced by the compiler; no ready-driven issue.
//
// RTLGAP-SUKV 10-21 (G-L2-L20-HW), two opt-in parameters, both 0 by default (= the KV1/GK7 bridge above, unchanged):
//  CNIK=1  kinds 12 CN (compressor row, D512) and 13 IK (index key, D128) on the same bank (ot_s81sl_kv_bank CNIK=1).
//          Same command and calendar as KV: 10 parameter pairs (descriptor {eps[127:96], nbase[77:64], obase[13:0]},
//          cos lo/hi, sin lo/hi) + 64 operand pairs (32 rows of 16 FP32).  IK: operand rows 0..23 must be ZERO (the
//          hub contract: the D128 key sits on KVE48..63; a nonzero prefix word is a sticky fault).  Events a bank:
//          CN 3 (norm row nbase+b, QDQ row obase+b, raw codes/scales row obase+16+b), IK 2 on banks 0..3 (QDQ obase+b,
//          raw obase+4+b): CN 48 events / 192 drain edges, IK 8 / 32.
//  CP=1    kind 14 CP: the compressor gate-softmax pool (ot_s81sl_cmp_pool, its own fixed calendar on this port):
//          a0 = slot-0 (older) record base, a1 = slot-1 record base, n = 32, imm[13:4] = output base, rest 0.
// The leaf runs one job at a time (busy covers both engines); a command while busy is a sticky fault.
module ot_s81sl_kv_leaf #(
 parameter integer CNIK=0, CP=0, HARD_RQ=0, CP_MUT=0, CNIK_MUT=0,
 parameter integer KV_XMRG=0, KV_YBASE=0, // ot_s81sl_kv_bank XMRG / YBASE
 parameter integer KV_CPQ=3, // ot_s81sl_cmp_pool TQB: pool tag queue depth 2^KV_CPQ
 parameter [63:0] KV_XST=64'd0, // ot_s81sl_kv_bank XST: exit relay stages by quant block
 parameter [63:0] KV_KST=64'd0, // ot_s81sl_kv_bank KST: relay stages tap -> engine by quant block
 parameter [47:0] KV_XD=48'd0,  // ot_s81sl_kv_bank XD: extra relay stages by link family (0 = unchanged)
 parameter [11:0] KV_XD2=12'd0, // ot_s81sl_kv_bank XD2: [3:0] reduce fault, [7:4] rstd choice, [11:8] IK block exits (0 = unchanged)
 // KVLEAF 12-25: relay stages between the leaf memory, the KV control, the bank, the result store and the pool, a nibble
 // each (0 = unchanged netlist).  All are pure latency: reads answer by their valid, writes carry theirs.
 //   [3:0]   SIN  command + read data -> KV control       [7:4]   SOUT KV control -> leaf memory port, busy / done / fault
 //   [11:8]  DNX  KV control -> bank operand and job word (faults of the bank ride the same depth back)
 //   [15:12] RDX  result store: r stages on the read request, then a gated register a slot, an OR register a group of 4
 //           slots and r - 1 stages to the packet register = 2 r + 1 clocks more a job; 0 = the direct 16-way select
 //   [19:16] PIN  command + read data -> pool             [23:20] POUT pool -> leaf memory port, busy / done / fault
 //   [27:24] CTD  of the DNX stages, the last CTD of job word and row valid stand in the bank, a copy a tap (no clock)
 //   [31:28] STD  stages on the job constants of tap 0 to the quant blocks and on its fault bits (ot_s81sl_kv_bank)
 parameter [31:0] KV_SEAM=32'd0
)(
 input wire clk,rst_n,input wire c_v,input wire [159:0] c_d,
 output reg busy,done,output reg fault,
 output reg x_rv,output reg [9:0] x_ra,input wire x_qv,input wire [255:0] x_qd,
 output reg x_wv,output reg [9:0] x_wa,output reg [7:0] x_wm,output reg [255:0] x_wd
);
 localparam [3:0] K_KV=1,K_GK=7,K_CN=12,K_IK=13,K_CP=14;
 localparam integer SIN=KV_SEAM[3:0],SOUT=KV_SEAM[7:4],DNX=KV_SEAM[11:8],RDX=KV_SEAM[15:12],PIN=KV_SEAM[19:16],POUT=KV_SEAM[23:20],CTD=KV_SEAM[27:24],STD=KV_SEAM[31:28];
 localparam integer RDL=(RDX==0)?0:2*RDX+1;                       // clocks the store read takes more
 // port side (a_*): as the pins; KV control side (k_c_v .. k_x_qd below): SIN stages later
 wire k_c_v,k_x_qv;wire [159:0] k_c_d;wire [255:0] k_x_qd;
 ot_hdc_delay #(.W(2),.D(SIN),.RESET(1)) u_siv(.clk(clk),.rst_n(rst_n),.d({c_v,x_qv}),.q({k_c_v,k_x_qv}));
 ot_hdc_delay #(.W(160+256),.D(SIN)) u_sid(.clk(clk),.rst_n(rst_n),.d({c_d,x_qd}),.q({k_c_d,k_x_qd}));
 wire start=k_c_v && k_c_d[3:0]==15;
 wire [127:0] imm=k_c_d[159:32];
 wire [3:0] ck=imm[3:0];
 wire is_cn=(CNIK!=0)&&(ck==K_CN), is_ik=(CNIK!=0)&&(ck==K_IK), is_cp=(CP!=0)&&(ck==K_CP);
 wire norm_kind=(ck==K_KV)||is_cn||is_ik;                         // 5 parameter rows + 32 operand rows
 // the bank engine (KV / GK / CN / IK)
 reg kbusy,kdone,kfault;
 reg kx_rv;reg [9:0] kx_ra;reg kx_wv;reg [9:0] kx_wa;reg [7:0] kx_wm;reg [255:0] kx_wd;
 reg [15:0] age,drain_age;reg [9:0] pbase,ibase;
 reg [7:0] issued,received;reg [7:0] npairs;reg [3:0] kind;
 wire kstart;wire kok=!((!norm_kind && ck!=K_GK)||k_c_d[31:24]!=32||imm[31:16]<128 ||
       k_c_d[5:4]!=0 || k_c_d[15:14]!=0 || k_c_d[23:14]>896 ||
       k_c_d[13:4]>(norm_kind?1004:1020) || imm[127:32]!=0 || imm[15:14]!=0);
 assign kstart=start && !is_cp && !kbusy && kok;
 reg dn_st;reg [1:0] gsel;reg [7:0] jid;
 reg [15:0] dn_v;reg [8191:0] dn_d;reg [255:0] halfrow;
 wire bf,bn_st,bn_v0,bf0;wire [3:0] bn_kind;wire [1:0] bn_gsel;wire [7:0] bn_jid;wire [511:0] bn_d0;wire [15:0] bn_v;wire [8191:0] bn_d;
 generate if(DNX==0)begin:g_dn0
  assign bn_st=dn_st;assign bn_v=dn_v;assign bn_d=dn_d;assign bn_kind=kind;assign bn_gsel=gsel;assign bn_jid=jid;assign bf=bf0;
 end else begin:g_dnx                                               // only slot 0 of the operand bus is ever used
  ot_hdc_delay #(.W(2),.D(DNX-CTD),.RESET(1)) u_v(.clk(clk),.rst_n(rst_n),.d({dn_st,dn_v[0]}),.q({bn_st,bn_v0}));
  ot_hdc_delay #(.W(4+2+8),.D(DNX-CTD)) u_w(.clk(clk),.rst_n(rst_n),.d({kind,gsel,jid}),.q({bn_kind,bn_gsel,bn_jid}));
  ot_hdc_delay #(.W(512),.D(DNX)) u_d(.clk(clk),.rst_n(rst_n),.d(dn_d[511:0]),.q(bn_d0));
  ot_hdc_delay #(.W(1),.D(DNX),.RESET(1)) u_f(.clk(clk),.rst_n(rst_n),.d(bf0),.q(bf));
  assign bn_v={15'd0,bn_v0};assign bn_d={7680'd0,bn_d0};
 end endgenerate
 wire [15:0] ov;wire [223:0] oa;wire [255:0] om;wire [8191:0] od;
 wire bon,bid;
 ot_s81sl_kv_bank #(.CNIK(CNIK),.HARD_RQ(HARD_RQ),.XD(KV_XD),.KST(KV_KST),.XMRG(KV_XMRG),.YBASE(KV_YBASE),.XST(KV_XST),.CTD(CTD),.STD(STD),.XD2(KV_XD2),.CNIK_MUT(CNIK_MUT)) u_bank(.sk(clk),.rst_n(rst_n),.dn_st(bn_st),.dn_kind(bn_kind),.dn_gsel(bn_gsel),.dn_jid(bn_jid),
 .dn_v(bn_v),.dn_d(bn_d),.wq_v(ov),.wq_row(oa),.wq_mask(om),.wq_d(od),.fault(bf0),.online(bon),.input_done(bid));
 reg [1:0] count[0:15];
 reg [3:0] bank;reg [1:0] entry;reg [1:0] phase;reg draining;reg finishing;
 wire [575:0] rd[0:15];reg [575:0] packet;wire [575:0] rdm;
 wire [15:0] w_ce,r_ce,s_fault;wire [31:0] w_en,r_en;                    // write enable, read enable and entry at the slots
 // events a bank per kind (static): KV 2 on even banks and bank 7 / 15 else 1; CN 3; IK 2 on banks 0..3 else 0
 function automatic [1:0] nev(input [3:0] k,input [3:0] b);
  nev=(k==K_CN)?2'd3:(k==K_IK)?((b<4)?2'd2:2'd0):((b[0]==0||b[2:0]==7)?2'd2:2'd1);
 endfunction
 wire [3:0] lastbank=(kind==K_IK)?4'd3:4'd15;
 genvar b,w;
 generate for(b=0;b<16;b=b+1)begin:g_store
  wire [575:0] wd={34'd0,oa[14*b+:14],om[16*b+:16],od[512*b+:512]};
  for(w=0;w<9;w=w+1)begin:g_word
   ot_sram_1r1w2c_32x64_m1 u_m(.wclk(clk),.rclk(clk),
    .w_ce_in(w_ce[b]),.w_addr_in({3'd0,w_en[2*b+:2]}),.wd_in(wd[64*w+:64]),.w_mask_in(64'hffffffffffffffff),
    .r_ce_in(r_ce[b]),.r_addr_in({3'd0,r_en[2*b+:2]}),.rd_out(rd[b][64*w+:64]));
  end
 end endgenerate
 // sequencer strobes: read, capture, first and second write of a packet, last packet of the job; RDL clocks later at the packet
 wire lastentry=!(entry+2'd1<nev(kind,bank));
 wire [3:0] sq={draining && phase==3 && lastentry && bank==lastbank,draining && phase==3,draining && phase==2,draining && phase==1};
 wire [3:0] sqd;
 ot_hdc_delay #(.W(4),.D(RDL),.RESET(1)) u_sq(.clk(clk),.rst_n(rst_n),.d(sq),.q(sqd));
 generate if(RDX==0)begin:g_rd0
  assign rdm=rd[bank];assign r_en={16{entry}};assign s_fault=16'd0;
  for(b=0;b<16;b=b+1)begin:g_s
   assign w_en[2*b+:2]=count[b];assign w_ce[b]=kbusy && ov[b] && count[b]<nev(kind,b);assign r_ce[b]=draining && phase==0 && bank==b;
  end
 end else begin:g_rdx
  // the slots work in 4 groups (b mod 4, the groups the die seats side by side).  A group keeps its own copy of the slow job
  // state at every stage (ot_keep_regs.tcl holds the copies apart); a slot has its event count and its checks.
  wire [575:0] gq[0:3];wire [15:0] ce_l;wire [31:0] rn;
  ot_hdc_delay #(.W(16),.D(RDX),.RESET(1)) u_ce(.clk(clk),.rst_n(rst_n),.d({15'd0,draining && phase==0}<<bank),.q(ce_l));
  assign r_ce=ce_l;assign r_en=rn;
  for(b=0;b<4;b=b+1)begin:g_q
   wire [2303:0] grw;                                                // the four group reads (yosys: no g_s[w].gr from here)
   (* keep = 1 *) reg [2:0] js[1:RDX];(* keep = 1 *) reg [5:0] jd[1:RDX];
   wire kb_l=js[RDX][2],cl_l=js[RDX][1],ba_l=js[RDX][0];wire [1:0] en_l=jd[RDX][5:4];wire [3:0] kd_l=jd[RDX][3:0];
   integer s;
   always @(posedge clk or negedge rst_n)if(!rst_n)for(s=1;s<=RDX;s=s+1)js[s]<=0;else begin
    js[1]<={kbusy,kstart,received!=npairs || draining};for(s=2;s<=RDX;s=s+1)js[s]<=js[s-1];
   end
   always @(posedge clk)begin jd[1]<={entry,kind};for(s=2;s<=RDX;s=s+1)jd[s]<=jd[s-1];end
   for(w=0;w<4;w=w+1)begin:g_s
    localparam integer SL=4*w+b;
    reg sel;reg [575:0] gr;reg [1:0] cn;reg sf;                     // cn: events stored in this slot
    assign rn[2*SL+:2]=en_l;assign w_en[2*SL+:2]=cn;assign w_ce[SL]=ov[SL] && (kb_l && cn<nev(kd_l,SL));
    always @(posedge clk)gr<=sel?rd[SL]:576'd0;
    assign grw[576*w+:576]=gr;
    always @(posedge clk or negedge rst_n)if(!rst_n)begin sel<=0;cn<=0;sf<=0;end else begin
     sel<=r_ce[SL];
     if(cl_l)cn<=0;else if(ov[SL] && kb_l)cn<=cn+1;
     sf<=(ov[SL] && (!kb_l || ba_l || cn>=nev(kd_l,SL))) || (r_ce[SL] && cn!=nev(kd_l,SL));
    end
    ot_hdc_delay #(.W(1),.D(RDX),.RESET(1)) u_sf(.clk(clk),.rst_n(rst_n),.d(sf),.q(s_fault[SL]));
   end
   reg [575:0] qr;
   always @(posedge clk)qr<=grw[0+:576]|grw[576+:576]|grw[1152+:576]|grw[1728+:576];
   ot_hdc_delay #(.W(576),.D(RDX-1)) u_qd(.clk(clk),.rst_n(rst_n),.d(qr),.q(gq[b]));
  end
  assign rdm=gq[0]|gq[1]|gq[2]|gq[3];
 end endgenerate
 // IK zero prefix: operand pairs 0..47 (rows 0..23) after the 10 parameter pairs
 wire ik_prefix=(kind==K_IK)&&(received>=10)&&(received<58);
 integer i;
 always @(posedge clk or negedge rst_n)begin
  if(!rst_n)begin
   kbusy<=0;kdone<=0;kfault<=0;dn_st<=0;dn_v<=0;kx_rv<=0;kx_wv<=0;
   age<=0;drain_age<=0;issued<=0;received<=0;npairs<=0;kind<=0;gsel<=0;jid<=0;
   bank<=0;entry<=0;phase<=0;draining<=0;finishing<=0;
   for(i=0;i<16;i=i+1)count[i]<=0;
  end else begin
   kdone<=0;dn_st<=0;dn_v<=0;kx_rv<=0;kx_wv<=0;
   if(bf || (|s_fault))kfault<=1;
   if(k_c_v && kbusy)kfault<=1;
   if(start && !is_cp && !kbusy)begin
    // No generic opcode fallback; unsupported kind/shape or impossible calendar
    // fails visibly, rather than silently running a different norm shape.
    if(!kok)kfault<=1;
    else begin
     kbusy<=1;age<=0;drain_age<=imm[31:16];pbase<=k_c_d[13:4];ibase<=k_c_d[23:14];
     issued<=0;received<=0;npairs<=norm_kind?74:66;kind<=ck;gsel<=imm[5:4];jid<=imm[13:6];dn_st<=1;
     bank<=0;entry<=0;phase<=0;draining<=0;finishing<=0;
     for(i=0;i<16;i=i+1)count[i]<=0;
    end
   end
   if(kbusy)begin
    age<=age+1;
    if(finishing)begin kbusy<=0;kdone<=1;finishing<=0;end
    if(issued<npairs)begin
     kx_rv<=1;
     kx_ra<=issued<(kind!=K_GK?10:2)?pbase+2*issued:ibase+2*(issued-(kind!=K_GK?10:2));
     issued<=issued+1;
    end
    if(k_x_qv)begin
     if(received>=npairs)kfault<=1;
     else begin
      if(ik_prefix && k_x_qd!=0)kfault<=1;
      if(!received[0])halfrow<=k_x_qd;
      else begin dn_v<=16'h0001;dn_d<={7680'd0,k_x_qd,halfrow};end
      received<=received+1;
     end
    end
    if(RDX==0)for(i=0;i<16;i=i+1)if(ov[i])begin
     // Witness the in-place input/output lifetime obligation.
     if(received!=npairs || draining || count[i]>=nev(kind,i[3:0]))kfault<=1;
     count[i]<=count[i]+1;
    end
    if(age==drain_age)begin
     if(received!=npairs)kfault<=1;
     if(kind==K_GK)begin kbusy<=0;kdone<=1;end
     else begin draining<=1;bank<=0;entry<=0;phase<=0;end
    end
    if(draining)begin
     phase<=phase+1;
     if(RDX==0)begin                                               // no relays: the packet straight from the store
      if(phase==0 && count[bank]!=nev(kind,bank))kfault<=1;
      if(phase==1)packet<=rd[bank];
      if(phase==2 || phase==3)begin
       if(packet[541:528]>255)kfault<=1;
       kx_wv<=1;kx_wa<={packet[535:528],2'b00}+(phase==3?2:0);
       kx_wm<=phase==2?packet[519:512]:packet[527:520];
       kx_wd<=phase==2?packet[255:0]:packet[511:256];
      end
     end
     if(phase==3)begin
      if(entry+2'd1<nev(kind,bank))entry<=entry+1;
      else if(bank==lastbank)begin draining<=0;if(RDX==0)finishing<=1;end
      else begin bank<=bank+1;entry<=0;end
     end
    end
    if(RDX!=0)begin                                                // the packet, RDL clocks after its read strobe
     if(sqd[0])packet<=rdm;
     if(sqd[1] || sqd[2])begin
      if(packet[541:528]>255)kfault<=1;
      kx_wv<=1;kx_wa<={packet[535:528],2'b00}+(sqd[2]?2:0);
      kx_wm<=sqd[1]?packet[519:512]:packet[527:520];
      kx_wd<=sqd[1]?packet[255:0]:packet[511:256];
     end
     if(sqd[3])finishing<=1;
    end
   end else if(RDX==0 && (|ov))kfault<=1;
  end
 end
 // KV control -> port side, SOUT stages; kb_a = a KV job is on its way or running, as the port side sees it
 wire o_kbusy,o_kdone,o_kfault,o_rv,o_wv,kb_a,pb_a;wire [9:0] o_ra,o_wa;wire [7:0] o_wm;wire [255:0] o_wd;
 ot_hdc_delay #(.W(5),.D(SOUT),.RESET(1)) u_sov(.clk(clk),.rst_n(rst_n),.d({kbusy,kdone,kfault,kx_rv,kx_wv}),.q({o_kbusy,o_kdone,o_kfault,o_rv,o_wv}));
 ot_hdc_delay #(.W(10+10+8+256),.D(SOUT)) u_sod(.clk(clk),.rst_n(rst_n),.d({kx_ra,kx_wa,kx_wm,kx_wd}),.q({o_ra,o_wa,o_wm,o_wd}));
 wire a_start=c_v && c_d[3:0]==15, a_cp=(CP!=0)&&(c_d[35:32]==K_CP);
 generate if(SIN+SOUT==0)begin:g_kb0
  assign kb_a=kbusy;
 end else begin:g_kbx
  reg pend;
  always @(posedge clk or negedge rst_n)if(!rst_n)pend<=0;else pend<=(a_start && !a_cp) || (pend && !o_kbusy);
  assign kb_a=o_kbusy || pend;
 end endgenerate
 // the pool engine (CP=1)
 wire pbusy,pdone,pfault,px_rv,px_wv;wire [9:0] px_ra,px_wa;wire [7:0] px_wm;wire [255:0] px_wd;
 generate if(CP!=0)begin:g_cp
  wire [127:0] a_imm=c_d[159:32];
  wire pstart=a_start && a_cp && !kb_a && !pb_a;
  wire pbad=a_start && a_cp && (c_d[31:24]!=32 || a_imm[127:14]!=0 || a_imm[3:0]!=K_CP);
  wire [255:0] y32;wire [15:0] pa;
  wire p_st,p_qv,q_busy,q_done,q_fault,q_rv,q_wv;wire [9:0] p_b0,p_b1,p_ob,q_ra,q_wa;wire [7:0] q_wm;wire [255:0] p_qd,q_wd;
  ot_hdc_delay #(.W(2),.D(PIN),.RESET(1)) u_piv(.clk(clk),.rst_n(rst_n),.d({pstart && !pbad,x_qv && pbusy}),.q({p_st,p_qv}));
  ot_hdc_delay #(.W(30+256),.D(PIN)) u_pid(.clk(clk),.rst_n(rst_n),.d({c_d[13:4],c_d[23:14],a_imm[13:4],x_qd}),.q({p_b0,p_b1,p_ob,p_qd}));
  ot_s81sl_cmp_pool #(.TQB(KV_CPQ),.MUT(CP_MUT),.HARD((HARD_RQ>=2 && CP_MUT==0)?1:0)) u_pool(.clk(clk),.rst_n(rst_n),.start(p_st),.b0(p_b0),.b1(p_b1),
   .ob(p_ob),.busy(q_busy),.done(q_done),.fault(q_fault),.x_rv(q_rv),.x_ra(q_ra),.x_qv(p_qv),.x_qd(p_qd),
   .x_wv(q_wv),.x_wa(q_wa),.x_wm(q_wm),.x_wd(q_wd),.dbg_y32(y32),.dbg_age(pa));
  ot_hdc_delay #(.W(5),.D(POUT),.RESET(1)) u_pov(.clk(clk),.rst_n(rst_n),.d({q_busy,q_done,q_fault,q_rv,q_wv}),.q({pbusy,pdone,pfault,px_rv,px_wv}));
  ot_hdc_delay #(.W(10+10+8+256),.D(POUT)) u_pod(.clk(clk),.rst_n(rst_n),.d({q_ra,q_wa,q_wm,q_wd}),.q({px_ra,px_wa,px_wm,px_wd}));
  if(PIN+POUT==0)begin:g_pb0
   assign pb_a=pbusy;
  end else begin:g_pbx
   reg pend;
   always @(posedge clk or negedge rst_n)if(!rst_n)pend<=0;else pend<=(pstart && !pbad) || (pend && !pbusy);
   assign pb_a=pbusy || pend;
  end
  reg pcf;
  always @(posedge clk or negedge rst_n)if(!rst_n)pcf<=0;else if(pbad || (a_start && a_cp && (kb_a || pb_a)) ||
   (a_start && !a_cp && pb_a))pcf<=1;
  always @(*)begin
   busy=o_kbusy|pbusy;done=o_kdone|pdone;fault=o_kfault|pfault|pcf;
   x_rv=o_rv|px_rv;x_ra=pbusy?px_ra:o_ra;
   x_wv=o_wv|px_wv;x_wa=pbusy?px_wa:o_wa;x_wm=pbusy?px_wm:o_wm;x_wd=pbusy?px_wd:o_wd;
  end
 end else begin:g_nocp
  assign pbusy=0;assign pdone=0;assign pfault=0;assign px_rv=0;assign px_ra=0;assign px_wv=0;assign px_wa=0;
  assign px_wm=0;assign px_wd=0;assign pb_a=0;
  always @(*)begin
   busy=o_kbusy;done=o_kdone;fault=o_kfault;x_rv=o_rv;x_ra=o_ra;x_wv=o_wv;x_wa=o_wa;x_wm=o_wm;x_wd=o_wd;
  end
 end endgenerate
endmodule
