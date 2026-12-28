`timescale 1ns/1ps
`default_nettype none
// S81-SAFE-FIX/SH (2026-10-19): ot_dsdv_walk_issue -- the dsdv_sh_sq calendar issuer rebuilt as an ORDERED WALKER over
// SRAM, replacing ot_dsdv_fixed_issue's associative calendar (SAFE-DESIGN item 5: the 128 x 76-b calendar sat in 9,728
// flops, every row compared against both contexts' ages every edge (512 x 24-b compares) and folded through 10 x 31-b
// 128-row AND-OR trees; the leaf was wire-bound: trial GRT overflow 285,158 at 48 % util, M2 106 %).
//
// Calendar contract (compiler: tools/s81_dv/dv_layer_compile.py finish(); checked by the boot seal scan, code 3):
//   * rows i < length are in non-decreasing issue order with AT MOST TWO rows on one edge (KIT and END included; END
//     is the last row, alone on its edge); one row per engine per edge (as before, code 9);
//   * per engine, the done cycle is strictly increasing in row order (fixed per-engine done latency satisfies it);
//   * at most 8 commands of one engine outstanding (issued, done not yet checked) per context (= the svc tag queue's
//     depth in dsdv_sh_sq); a ninth is a run-time fault (code 10).
// For every calendar that meets the contract the issue / KIT / END / command / completion-check edges, payloads and fault
// codes are those of ot_dsdv_fixed_issue (lock-step vs ot_s81_fixed_issue in tb_dsdv_seq_host).
//
// Structure (no runtime-indexed flop array, no row-parallel compare):
//   * the calendar is written by the PW words into TWO identical 1R1W SRAM copies (one read port per context; the caller
//     instantiates ot_sram_1r1w_128x256 x 2) as ROW PAIRS: word w = {row 2w + 1 [151:76], row 2w [75:0]}, written with
//     a field mask; the boot seal scan reads copy 0, one row an edge, as before (S0 read / S1 accumulate / F check);
//   * per context: the current pair word CW (index k), the next word NW (k + 1) in a register, and a half pointer h;
//     the SRAM read port holds word k + 2 and feeds only NW (no logic behind the macro output).  The next row A = CW[h] and the one after it B = (h ? NW.lo : CW.hi): A issues when age == A.issue, B with it
//     when B.issue == age too (two rows an edge, any alignment); CW <= NW <= rd (address k + 3) once both halves are used,
//     so one pair read an edge always keeps up.  Word 0 is kept from the seal scan (W0) and an idle context reads word 1,
//     so an accept loads CW / NW at once.  The seal scan row is registered once (S0b) before its checks;
//   * per context and present engine: an 8-deep FIFO of {done 24, op 7} pushed at issue, checked (one edge after
//     age == done, as dm_q was) against the registered completion {dv_q, dt_q} and popped.
// MUT is not used here (dsdv_sh_sq instantiates the issuer with MUT 0).
module ot_dsdv_walk_issue #(
 parameter integer NOPS=128, NENG=5, STAGE=0, OP_BASE=0,
 parameter [NENG-1:0] ENG_PRESENT=5'b10111,
 parameter integer QD=8,
 // S81 T30 REPEAT COMMAND (RPT 0 = the walker as before, 128 rows).  RPT 1: 256 rows, and an engine 0 / 1 row may stand for
 // n commands: arg[15:9] = n - 1, arg[21:16] = period, arg[23:22] = template step (0 none, 1 = field at payload bit 33,
 // 2 = bit 60).  Command k (0 .. n-1) issues at issue + k * period, completes at done + k * period, carries the row's tag,
 // and its arg is {step, 6'd0, k, arg[8:0]} (dsdv_sh_vc adds k to the template field).  At most NR open runs per context
 // and engine (a fifth: code 10); END while a run is open: code 10.  The calendar contract above holds for every command.
 parameter integer RPT=0,
 parameter integer NR=4,
 parameter integer AW=(RPT!=0)?8:7
)(
 input wire clk,rst_n,
 input wire pw_v,input wire[AW-1:0]pw_a,input wire[27:0]pw_d,
 input wire[AW:0]prog_len,
 input wire job_v,input wire[9:0]job_user,input wire[20:0]job_pos,job_tok,
 output wire job_rdy,output wire busy,
 output reg job_done,job_kdone,output reg done_slot,output reg[20:0]kit_tok,
 output reg[NENG-1:0]cmd_v,output reg[NENG*84-1:0]cmd_d,
 input wire[NENG-1:0]engine_available,dn_v,
 input wire[NENG*8-1:0]dn_tag,
 output wire fault,output reg[3:0]fault_code,
 output reg[31:0]st_jobs,st_cmds,
 output wire[1:0]phase,
 // calendar SRAM copies (caller-instantiated 1R1W, read latency 1)
 output wire cal_w_ce,output wire[6:0]cal_w_addr,output wire[151:0]cal_wd,cal_wm,
 output wire[6:0]cal_r_addr0,cal_r_addr1,
 input wire[151:0]cal_rd0,cal_rd1
);
 localparam integer QA=$clog2(QD);
 localparam integer LW=AW+1,CK=AW-1;
 // the sealed header: {length, ...}; with RPT bit 17 is the ninth length bit
 wire[AW:0]hlen;generate if(RPT!=0)begin:g_hl assign hlen={pw_d[17],pw_d[16:9]};end else begin:g_hs assign hlen=pw_d[16:9];end endgenerate
 wire hz=(RPT!=0)?pw_d[24:18]!=0:pw_d[24:17]!=0;
 reg[2:0]loaded[0:NOPS-1];
 reg[LW-1:0]length_q;reg[1:0]phase_q,start_phase_q;
 reg begun,sealed,cfg_fault,run_fault,has_kit,validating;
 reg[LW-1:0]scan_index,scan_native;reg scan_bad;reg[1:0]scan_ends,scan_kits;
 reg[23:0]scan_max_done,scan_end_cycle,scan_kit_cycle;
 reg scan_first,scan_eq;reg[3:0]scan_pe;reg[23:0]scan_pi;reg[NENG-1:0]scan_seen;reg[23:0]scan_ld[0:NENG-1];
 reg[1:0]active;reg next_slot;
 reg[9:0]users[0:1];reg[20:0]positions[0:1],tokens[0:1];
 reg[23:0]age[0:1],agp[0:1];reg[1:0]actp;
 reg[151:0]cw[0:1],nwr[0:1],w0;reg[CK-1:0]ck[0:1],ck2[0:1],ck3[0:1];reg[1:0]hh;
 reg[NENG-1:0]dv_q;reg[NENG*8-1:0]dt_q;
 assign busy=|active;assign job_rdy=!active[next_slot];
 assign fault=cfg_fault|run_fault;assign phase=phase_q;
 integer i,s,e,r,end_count,kit_count,n,max_done;
 reg bad;reg[23:0]end_cycle,kit_cycle;
 reg[3:0]eng;
 reg sc_v,sc_last,sc_in,sc_fin,sc_r,sc_in0,sc_last0,sc_i1;reg[2:0]sc_ld,sc_ld0;
 reg[NOPS-1:0]sc_oh;reg[2:0]rd_ld;
 reg[4:0]rf_q;reg f6,f7,f9,f10;
 reg sc_half;reg[75:0]sc_row;                  // S1 row: the copy-0 pair read (S0), registered (S0b), then checked (S1)
 // seal scan: per-engine done order against the earlier rows (scan_seen / scan_ld)
 wire ord_bad=sc_row[27:24]<NENG&&scan_seen[sc_row[27:24]]&&sc_row[75:52]<=scan_ld[sc_row[27:24]];
 // ---- seal, RPT 1: END must also lie after the LAST done of every repeat run, done + (n-1)*period.  The product is taken
 // from the checked row (sc_row) and added one edge later, so the final check waits one edge (fin).
 wire fin,fin_pend,rp_late;
 generate if(RPT!=0)begin:g_seal
  reg pv,fin1;reg[12:0]prod;reg[23:0]pdone;reg[24:0]rmax;
  wire[24:0]last={1'b0,pdone}+{12'd0,prod};
  always @(posedge clk)begin
   pv<=sc_v&&sc_in&&sc_row[27:24]<2&&sc_row[15:9]!=0;pdone<=sc_row[75:52];
   prod<={6'd0,sc_row[15:9]}*{7'd0,sc_row[21:16]};
   if(do_seal)rmax<=25'd0;else if(pv&&last>rmax)rmax<=last;
  end
  always @(posedge clk or negedge rst_n)if(!rst_n)fin1<=1'b0;else fin1<=sc_fin;
  assign fin=fin1;assign fin_pend=fin1;assign rp_late=rmax>={1'b0,scan_end_cycle};
 end else begin:g_noseal
  assign fin=sc_fin;assign fin_pend=1'b0;assign rp_late=1'b0;
 end endgenerate
 // ---- the walker: A = the next row, B = the row after it; hitA / hitB = they issue on this edge
 wire[151:0]nw[0:1];assign nw[0]=cal_rd0;assign nw[1]=cal_rd1;   // SRAM out -> nwr only
 wire[75:0]ra[0:1],rb[0:1];wire[1:0]hit,hitb;wire[3:0]heng[0:1],beng[0:1];wire[AW-1:0]opa[0:1],opb[0:1];wire[1:0]adv;
 genvar gs;
 generate for(gs=0;gs<2;gs=gs+1)begin:g_hit
  assign ra[gs]=hh[gs]?cw[gs][151:76]:cw[gs][75:0];
  assign rb[gs]=hh[gs]?nwr[gs][75:0]:cw[gs][151:76];
  assign heng[gs]=ra[gs][27:24];assign beng[gs]=rb[gs][27:24];
  // TOOL-RETIME 3.18 (S81-INT-R3-SEQHOST 11-29, late select, 0 cycles): the walker is a one-cycle recurrence (hh -> ra/rb
  // mux -> 24-b age compare -> hit/hitb -> adv -> cw/nwr/hh and the SRAM read address), so no pipeline stage can enter it
  // without halving the issue rate.  Both hh alternatives are compared in parallel straight from cw / nwr and hh selects
  // the 1-bit results last; the 76-b ra/rb mux leaves the compare path.  Same function as
  //   hit=active&&age==ra[51:28]; hitb=hit&&ra[27:24]!=15&&rb[51:28]==ra[51:28]; adv=hh?hit:hitb  (ra/rb as above).
  wire h0=active[gs]&&age[gs]==cw[gs][51:28];         // hh=0: ra=cw[75:0],   rb=cw[151:76]
  wire h1=active[gs]&&age[gs]==cw[gs][127:104];       // hh=1: ra=cw[151:76], rb=nwr[75:0]
  wire b0=h0&&cw[gs][27:24]!=4'd15&&cw[gs][127:104]==cw[gs][51:28];
  wire b1=h1&&cw[gs][103:100]!=4'd15&&nwr[gs][51:28]==cw[gs][127:104];
  assign hit[gs]=hh[gs]?h1:h0;
  assign hitb[gs]=hh[gs]?b1:b0;
  assign opa[gs]={ck[gs],hh[gs]};assign opb[gs]={ck[gs],hh[gs]}+AW'(1);
  assign adv[gs]=hh[gs]?h1:b0;                        // both halves of CW used -> CW <= N
 end endgenerate
 wire[15:0]ue[0:1];wire[1:0]dup_in;
 generate for(gs=0;gs<2;gs=gs+1)begin:g_ue
  assign ue[gs]=(hit[gs]?(16'd1<<heng[gs]):16'd0)|(hitb[gs]?(16'd1<<beng[gs]):16'd0);
  assign dup_in[gs]=hitb[gs]&&heng[gs]==beng[gs]&&heng[gs]<14;
 end endgenerate
 wire do_accept=job_v&&!(!sealed||cfg_fault||active[next_slot]||prog_len!=length_q||((phase_q+2'd1)!=start_phase_q));
 wire[1:0]acc={do_accept&&next_slot,do_accept&&!next_slot};
 wire[1:0]ends={hit[1]&&heng[1]==4'd15,hit[0]&&heng[0]==4'd15};
 // next read address (pair word): active next edge -> k_next + 1, idle -> 0 (word 0 ready for an accept); scan owns copy 0
 wire[CK-1:0]rw0=acc[0]?CK'(2):(active[0]&&!ends[0])?(adv[0]?ck3[0]:ck2[0]):CK'(1);
 wire[CK-1:0]rw1=acc[1]?CK'(2):(active[1]&&!ends[1])?(adv[1]?ck3[1]:ck2[1]):CK'(1);
 assign cal_r_addr0=validating?7'(scan_index[AW-1:1]):7'(rw0);
 assign cal_r_addr1=7'(rw1);
 // ---- completion FIFOs {done 24, op 7}, one per context and present engine (QD deep, flat ring buffers)
 wire[NENG-1:0]chk0,chk1,good0,good1,bad0,bad1,full0,full1;
 wire[NENG-1:0]legit_done=good0|good1;
 wire f8w=|(bad0|bad1);
 genvar fs,fe;
 generate for(fs=0;fs<2;fs=fs+1)begin:g_fs for(fe=0;fe<NENG;fe=fe+1)begin:g_fe
  if(ENG_PRESENT[fe])begin:g_q
   reg[QD*31-1:0]q;reg[QA-1:0]w,r;reg[QA:0]n;
   wire[30:0]h=q[r*31+:31];
   wire c=actp[fs]&&agp[fs]!=24'hffffff&&n!=0&&h[30:7]==agp[fs];
   wire ok=dv_q[fe]&&dt_q[8*fe+:8]=={1'(fs),h[6:0]};
   wire pa=hit[fs]&&heng[fs]==4'(fe),pb=hitb[fs]&&beng[fs]==4'(fe);
   wire pr;wire[30:0]pr_d;
   if(RPT!=0&&fe<2)begin:g_pr assign pr=rp_fire[fs*2+fe],pr_d=rp_done[fs*2+fe];end
   else begin:g_np assign pr=1'b0,pr_d=31'd0;end
   wire ps=pa|pb|pr;
   wire fl=n==QD[QA:0];
   always @(posedge clk)begin
    if(acc[fs])begin w<=0;r<=0;n<=0;end
    else begin
     if(ps&&!fl)begin q[w*31+:31]<=pa?{ra[fs][75:52],7'(opa[fs]+OP_BASE)}:pb?{rb[fs][75:52],7'(opb[fs]+OP_BASE)}:pr_d;w<=w+1'b1;end
     if(c)r<=r+1'b1;
     n<=n+((ps&&!fl)?1'b1:1'b0)-(c?1'b1:1'b0);
    end
   end
   if(fs==0)begin assign chk0[fe]=c;assign good0[fe]=c&&ok;assign bad0[fe]=c&&!ok;assign full0[fe]=fl;end
   else begin assign chk1[fe]=c;assign good1[fe]=c&&ok;assign bad1[fe]=c&&!ok;assign full1[fe]=fl;end
  end else begin:g_n
   if(fs==0)begin assign chk0[fe]=0;assign good0[fe]=0;assign bad0[fe]=0;assign full0[fe]=0;end
   else begin assign chk1[fe]=0;assign good1[fe]=0;assign bad1[fe]=0;assign full1[fe]=0;end
  end
 end end endgenerate
// ---- repeat runs (RPT): per context and V engine NR slots; a slot counts down to its next command
 wire[3:0]rp_fire,rp_more,rp_over,rp_dup;wire[30:0]rp_done[0:3];wire[23:0]rp_arg[0:3];wire[6:0]rp_op[0:3];
 generate if(RPT!=0)begin:g_rpt
  genvar xs,xe,xn;
  for(xs=0;xs<2;xs=xs+1)begin:g_c for(xe=0;xe<2;xe=xe+1)begin:g_e
   localparam integer X=2*xs+xe;
   reg[NR-1:0]v;reg[5:0]cnt[0:NR-1],per[0:NR-1];reg[6:0]left[0:NR-1],kk[0:NR-1],tag[0:NR-1];reg[23:0]dn[0:NR-1];reg[10:0]base[0:NR-1];
   // the walker's row for this engine on this edge, if it opens a run
   wire oa=hit[xs]&&heng[xs]==4'(xe)&&ra[xs][15:9]!=0;
   wire ob=hitb[xs]&&beng[xs]==4'(xe)&&rb[xs][15:9]!=0;
   wire op=oa|ob;
   wire[75:0]orow=oa?ra[xs]:rb[xs];wire[AW-1:0]oidx=oa?opa[xs]:opb[xs];
   wire[NR-1:0]free=~v;wire[NR-1:0]take=free&(~free+1'b1);
   wire[NR-1:0]due;
   for(xn=0;xn<NR;xn=xn+1)begin:g_due assign due[xn]=v[xn]&&active[xs]&&cnt[xn]==0;end
   assign rp_fire[X]=|due;
   assign rp_more[X]=|v;
   assign rp_over[X]=op&&!(|free);
   assign rp_dup[X]=(due&(due-1'b1))!=0;
   reg[30:0]d_o;reg[23:0]a_o;reg[6:0]t_o;integer j;
   always @*begin d_o=0;a_o=0;t_o=0;for(j=0;j<NR;j=j+1)if(due[j])begin
     d_o=d_o|{dn[j],tag[j]};a_o=a_o|{base[j][10:9],6'd0,kk[j],base[j][8:0]};t_o=t_o|tag[j];end end
   assign rp_done[X]=d_o;assign rp_arg[X]=a_o;assign rp_op[X]=t_o;
   integer i4;
   always @(posedge clk or negedge rst_n)
    if(!rst_n)v<=0;
    else for(i4=0;i4<NR;i4=i4+1)begin
     if(acc[xs])v[i4]<=1'b0;
     else if(op&&take[i4])v[i4]<=1'b1;
     else if(due[i4]&&left[i4]==7'd1)v[i4]<=1'b0;
    end
   integer i5;
   always @(posedge clk)for(i5=0;i5<NR;i5=i5+1)begin
    if(op&&take[i5])begin
     per[i5]<=orow[21:16];cnt[i5]<=orow[21:16]-6'd1;left[i5]<=orow[15:9];kk[i5]<=7'd1;
     dn[i5]<=orow[75:52]+24'(orow[21:16]);base[i5]<={orow[23:22],orow[8:0]};tag[i5]<=7'(oidx+OP_BASE);
    end else if(due[i5])begin
     cnt[i5]<=per[i5]-6'd1;left[i5]<=left[i5]-7'd1;kk[i5]<=kk[i5]+7'd1;dn[i5]<=dn[i5]+24'(per[i5]);
    end else if(v[i5]&&active[xs])cnt[i5]<=cnt[i5]-6'd1;
   end
  end end
 end else begin:g_norpt
  genvar xz;
  for(xz=0;xz<4;xz=xz+1)begin:g_z assign rp_done[xz]=31'd0;assign rp_arg[xz]=24'd0;assign rp_op[xz]=7'd0;end
  assign rp_fire=4'd0;assign rp_more=4'd0;assign rp_over=4'd0;assign rp_dup=4'd0;
 end endgenerate
 `ifndef SYNTHESIS
 initial begin
  if((RPT==0?NOPS>128:NOPS!=256)||NOPS<2||NENG<1||NENG>14||STAGE<0||STAGE>127||OP_BASE<0||(RPT==0?OP_BASE+NOPS>128:OP_BASE!=0))$fatal(1,"invalid native S81 issuer shape");
 end
 `endif
 always @(posedge clk or negedge rst_n)begin
  if(!rst_n)begin
   length_q<=0;phase_q<=0;start_phase_q<=0;begun<=0;sealed<=0;cfg_fault<=0;run_fault<=0;
   validating<=0;scan_index<=0;scan_native<=0;scan_bad<=0;scan_ends<=0;scan_kits<=0;scan_max_done<=0;scan_end_cycle<=0;scan_kit_cycle<=0;
   active<=0;next_slot<=0;has_kit<=0;job_done<=0;job_kdone<=0;done_slot<=0;kit_tok<=0;
   fault_code<=0;st_jobs<=0;st_cmds<=0;dv_q<=0;dt_q<=0;actp<=0;
   sc_v<=0;sc_last<=0;sc_in<=0;sc_fin<=0;rf_q<=0;sc_r<=0;sc_in0<=0;sc_last0<=0;
  end else begin
   phase_q<=phase_q+1'b1;dv_q<=dn_v;dt_q<=dn_tag;actp<=active;
   job_done<=0;job_kdone<=0;
   if(pw_v)begin
    if(busy||validating||sc_r||sc_v||sc_fin||fin_pend)begin cfg_fault<=1;if(fault_code==0)fault_code<=1;end
    else if(pw_d[27:26]==3)begin
     if(pw_a!=0||hz||pw_d[6:0]!=7'(STAGE)||hlen==0||hlen>NOPS)begin
      cfg_fault<=1;sealed<=0;if(fault_code==0)fault_code<=2;
     end else if(!pw_d[25])begin
      begun<=1;sealed<=0;length_q<=hlen;start_phase_q<=pw_d[8:7];
     end else begin
      validating<=1;sealed<=0;scan_index<=0;scan_native<=0;scan_ends<=0;scan_kits<=0;
      scan_max_done<=0;scan_end_cycle<=0;scan_kit_cycle<=0;
      scan_bad<=!begun||length_q!=hlen||start_phase_q!=pw_d[8:7]||prog_len!=length_q;
     end
    end else if(!begun||pw_a>=NOPS)begin cfg_fault<=1;if(fault_code==0)fault_code<=4;end
    else begin
     sealed<=0;
     if(pw_d[27:26]==2&&pw_d[25:24]!=0)begin cfg_fault<=1;if(fault_code==0)fault_code<=4;end
    end
   end
   // S0: the copy-0 read of row scan_index (address = scan_index while validating)
   sc_r<=validating;sc_v<=sc_r;sc_fin<=sc_v&&sc_last;sc_in<=sc_in0;sc_last<=sc_last0;
   if(validating)begin
    sc_in0<=scan_index<length_q;sc_last0<=scan_index==NOPS-1;
    if(scan_index==NOPS-1)validating<=0;else scan_index<=scan_index+1'b1;
   end
   // S1: the row's checks (original + walker order: issue non-decreasing, <= 2 rows an edge on different engines,
   // per-engine done strictly increasing)
   if(sc_v)begin
    bad=scan_bad;end_count=scan_ends;kit_count=scan_kits;n=scan_native;
    max_done=scan_max_done;end_cycle=scan_end_cycle;kit_cycle=scan_kit_cycle;
    if(sc_in)begin
     if(sc_ld!=3'b111)bad=1;
     if(!scan_first&&(sc_row[51:28]<scan_pi||(sc_row[51:28]==scan_pi&&(scan_eq||sc_row[27:24]==scan_pe))))bad=1;
     if(ord_bad)bad=1;
     eng=sc_row[27:24];
     if(eng==15)begin end_count=end_count+1;end_cycle=sc_row[51:28];if(sc_row[75:52]!=0||sc_row[23:0]!=0)bad=1;end
     else if(eng==14)begin kit_count=kit_count+1;kit_cycle=sc_row[51:28];if(sc_row[75:52]!=0||sc_row[23:0]!=0)bad=1;end
     else if(eng>=NENG||!ENG_PRESENT[eng])bad=1;
     else begin
      n=n+1;if(sc_row[75:52]<=sc_row[51:28])bad=1;
      // a repeat row: period >= 1 and a known step; a single row of a V engine has no period and no step
      if(RPT!=0&&eng<2&&(sc_row[15:9]!=0?(sc_row[21:16]==0||sc_row[23:22]==2'd3):sc_row[23:16]!=0))bad=1;
      if(sc_row[75:52]>max_done)max_done=sc_row[75:52];
     end
    end
    scan_bad<=bad;scan_native<=LW'(n);scan_ends<=end_count>2?2'd3:2'(end_count);scan_kits<=kit_count>2?2'd3:2'(kit_count);
    scan_max_done<=24'(max_done);scan_end_cycle<=end_cycle;scan_kit_cycle<=kit_cycle;
   end
   if(fin)begin
    bad=scan_bad||scan_ends!=2'd1||scan_kits>2'd1||scan_native==0||scan_end_cycle<=scan_max_done||
        (scan_kits==2'd1&&scan_kit_cycle>=scan_end_cycle)||rp_late;
    sealed<=!bad&&!cfg_fault;has_kit<=scan_kits==2'd1;
    if(bad)begin cfg_fault<=1;if(fault_code==0)fault_code<=3;end
   end
   if(job_v)begin
    if(!do_accept)begin run_fault<=1;if(fault_code==0)fault_code<=5;end
    else begin active[next_slot]<=1;next_slot<=~next_slot;st_jobs<=st_jobs+1;end
   end
   // run-time faults: flags registered (rf_q), applied one edge later (priority 6 > 10 > 9 > 8 > 7 as before)
   f6=0;f7=0;f9=0;f10=0;
   if(|rf_q)begin run_fault<=1;if(fault_code==0)fault_code<=rf_q[0]?4'd6:rf_q[4]?4'd10:rf_q[3]?4'd9:rf_q[2]?4'd8:4'd7;end
   for(s=0;s<2;s=s+1)if(active[s])begin
    if(age[s]==24'hffffff)f7=1;
    for(r=0;r<2;r=r+1)if(r==0?hit[s]:hitb[s])begin
     eng=r==0?heng[s]:beng[s];
     if(RPT!=0&&eng==15&&(rp_more[2*s]||rp_more[2*s+1]))f10=1;
     if(eng==15)begin active[s]<=0;job_done<=1;done_slot<=1'(s);if(!has_kit)begin job_kdone<=1;kit_tok<=tokens[s];end end
     else if(eng==14)begin job_kdone<=1;kit_tok<=tokens[s];end
     else if(eng<NENG&&ENG_PRESENT[eng])begin
      if(!engine_available[eng])f9=1;
      if(s==0?full0[eng]:full1[eng])f10=1;
     end
     else f10=1;
    end
   end
   // duplicate issue: one engine twice on one edge (A / B of a context, or both contexts)
   if(|(ue[0]&ue[1]&16'(ENG_PRESENT))||dup_in[0]||dup_in[1])f9=1;
   if(RPT!=0)begin
    for(s=0;s<4;s=s+1)begin
     if(rp_over[s])f10=1;
     if(rp_fire[s]&&!engine_available[s%2])f9=1;
     if(rp_fire[s]&&(s<2?full0[s%2]:full1[s%2]))f10=1;
     if(rp_dup[s]||(rp_fire[s]&&(ue[0][s%2]||ue[1][s%2])))f9=1;
    end
    if((rp_fire[0]&&rp_fire[2])||(rp_fire[1]&&rp_fire[3]))f9=1;
   end
   f6=|(dv_q&~legit_done);
   rf_q<={f10,f9,f8w,f7,f6};
   n=0;for(e=0;e<NENG;e=e+1)if(cmd_v[e])n=n+1;
   st_cmds<=st_cmds+n;
  end
 end
 // ---- datapath state without reset (written before read, as in ot_dsdv_fixed_issue)
 wire pw_busy=busy||validating||sc_r||sc_v||sc_fin;
 wire pw_hdr_bad=pw_a!=0||hz||pw_d[6:0]!=7'(STAGE)||hlen==0||hlen>NOPS;
 wire do_begin=pw_v&&!pw_busy&&pw_d[27:26]==3&&!pw_hdr_bad&&!pw_d[25];
 wire do_write=pw_v&&!pw_busy&&pw_d[27:26]!=3&&begun&&pw_a<NOPS;
 wire do_seal=pw_v&&!pw_busy&&pw_d[27:26]==3&&!pw_hdr_bad&&pw_d[25];
 wire[75:0]wd76=pw_d[27:26]==2'd0 ? {50'd0,pw_d[25:0]}:pw_d[27:26]==2'd1 ? {24'd0,pw_d[25:0],26'd0}:{pw_d[23:0],52'd0};
 wire[75:0]wm76=pw_d[27:26]==2'd0 ? {50'd0,{26{1'b1}}}:pw_d[27:26]==2'd1 ? {24'd0,{26{1'b1}},26'd0}:{{24{1'b1}},52'd0};
 assign cal_w_ce=do_write;assign cal_w_addr=7'(pw_a[AW-1:1]);
 assign cal_wd=pw_a[0]?{wd76,76'd0}:{76'd0,wd76};assign cal_wm=pw_a[0]?{wm76,76'd0}:{76'd0,wm76};
 integer i3;
 always @*begin rd_ld=0;for(i3=0;i3<NOPS;i3=i3+1)rd_ld=rd_ld|({3{sc_oh[i3]}}&loaded[i3]);end
 integer i2,s2;
 always @(posedge clk)begin
  if(do_begin)for(i2=0;i2<NOPS;i2=i2+1)loaded[i2]<=0;
  if(do_write)loaded[pw_a][pw_d[27:26]]<=1'b1;
  if(do_seal)sc_oh<={{(NOPS-1){1'b0}},1'b1};else if(validating)sc_oh<=sc_oh<<1;
  if(validating)begin sc_ld0<=rd_ld;sc_half<=scan_index[0];sc_i1<=scan_index==LW'(1);end
  sc_ld<=sc_ld0;sc_row<=sc_half?cal_rd0[151:76]:cal_rd0[75:0];
  if(sc_r&&sc_i1)w0<=cal_rd0;                    // word 0 (rows 0 / 1): an accept loads it into CW
  if(do_seal)scan_first<=1'b1;
  if(sc_v&&sc_in)begin
   scan_first<=1'b0;scan_pi<=sc_row[51:28];scan_pe<=sc_row[27:24];scan_eq<=!scan_first&&sc_row[51:28]==scan_pi;
   if(sc_row[27:24]<NENG)begin scan_seen[sc_row[27:24]]<=1'b1;scan_ld[sc_row[27:24]]<=sc_row[75:52];end
  end
  if(do_seal)scan_seen<=0;
  for(s2=0;s2<2;s2=s2+1)begin
   agp[s2]<=age[s2];
   if(acc[s2])begin
    age[s2]<=0;cw[s2]<=w0;nwr[s2]<=nw[s2];ck[s2]<=CK'(0);ck2[s2]<=CK'(2);ck3[s2]<=CK'(3);hh[s2]<=1'b0;
    users[s2]<=job_user;positions[s2]<=job_pos;tokens[s2]<=job_tok;
   end else if(active[s2])begin
    age[s2]<=age[s2]+1'b1;
    if(adv[s2])begin cw[s2]<=nwr[s2];nwr[s2]<=nw[s2];ck[s2]<=ck[s2]+CK'(1);ck2[s2]<=ck3[s2];ck3[s2]<=ck3[s2]+CK'(1);end
    if(hit[s2]&&!hitb[s2])hh[s2]<=~hh[s2];
   end
  end
 end
 // commands: straight from the walker's current rows
 // a V engine row's first command carries k = 0 and no period
 function automatic[23:0]first(input integer eng_i,input[23:0]a);
  first=(RPT!=0&&eng_i<2)?{a[23:22],13'd0,a[8:0]}:a;
 endfunction
 genvar ge;
 generate for(ge=0;ge<NENG;ge=ge+1)begin:g_command
  wire a0=ENG_PRESENT[ge]&&hit[0]&&heng[0]==4'(ge),b0=ENG_PRESENT[ge]&&hitb[0]&&beng[0]==4'(ge);
  wire a1=ENG_PRESENT[ge]&&hit[1]&&heng[1]==4'(ge),b1=ENG_PRESENT[ge]&&hitb[1]&&beng[1]==4'(ge);
  wire p0,p1;wire[83:0]pd0,pd1;
  if(RPT!=0&&ge<2)begin:g_p
   assign p0=rp_fire[ge],p1=rp_fire[2+ge];
   assign pd0={1'b0,users[0],positions[0],tokens[0],rp_arg[ge],rp_op[ge]};
   assign pd1={1'b1,users[1],positions[1],tokens[1],rp_arg[2+ge],rp_op[2+ge]};
  end else begin:g_np assign p0=1'b0,p1=1'b0,pd0=84'd0,pd1=84'd0;end
  always @(posedge clk or negedge rst_n)begin
   if(!rst_n)cmd_v[ge]<=0;
   else cmd_v[ge]<=a0|b0|a1|b1|p0|p1;
  end
  always @(posedge clk)
   cmd_d[84*ge+:84]<=({84{a0}}&{1'b0,users[0],positions[0],tokens[0],first(ge,ra[0][23:0]),7'(opa[0]+OP_BASE)})|
                      ({84{b0}}&{1'b0,users[0],positions[0],tokens[0],first(ge,rb[0][23:0]),7'(opb[0]+OP_BASE)})|
                      ({84{a1}}&{1'b1,users[1],positions[1],tokens[1],first(ge,ra[1][23:0]),7'(opa[1]+OP_BASE)})|
                      ({84{b1}}&{1'b1,users[1],positions[1],tokens[1],first(ge,rb[1][23:0]),7'(opb[1]+OP_BASE)})|
                      ({84{p0}}&pd0)|({84{p1}}&pd1);
 end endgenerate
endmodule
`default_nettype wire
