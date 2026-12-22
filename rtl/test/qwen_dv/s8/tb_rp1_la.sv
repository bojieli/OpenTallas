`timescale 1ns/1ps
// SLE-CTL-RTL 12-22: qfd_dv_s8_rp1_la (look-ahead form) against qfd_dv_s8_rp1, cycle exact.
//   REF = PRE pad stages on chd_q[NC-1:0] and tw_* (the stages the kit removes) + qfd_dv_s8_rp1
//   DUT = qfd_dv_s8_rp1_la #(PRE, NC) reading those bits PRE cycles early
// Both drive their own pair of qfd_dv_s8_crh_rp1 tables (lo / hi halves) that are also read, so a write followed by a
// read of the same entry is compared at the table output.  Every output is compared twice per cycle, also across
// asynchronous reset pulses.  rp1 has no ready / valid back pressure: a stall is an idle gap inside an epoch.
// The run fails when a class of traffic was not seen (the PASS line prints the counts).
module tb_rp1_la;
 parameter integer PRE=2;
 parameter integer NC=536;
 parameter integer CYC=6000;
 parameter integer SEED=1;
 reg ck=0;always #5 ck=~ck;
 reg rst_n=0;
 // ---- one generated word per cycle, PRE cycles ahead of the aligned time
 reg[115:0]g_cmd=0;reg[1037:0]g_chd=0;reg g_we=0;reg[1:0]g_kind=0;reg[23:0]g_addr=0;reg[1023:0]g_data=0;
 reg[7:0]g_re=0;reg[191:0]g_ra=0;
 // aligned copies (PRE stages): what rp1 reads; for the early bits this IS the removed pad
 reg[115:0]a_cmd[0:PRE-1];reg[1037:0]a_chd[0:PRE-1];reg a_we[0:PRE-1];reg[1:0]a_kind[0:PRE-1];
 reg[23:0]a_addr[0:PRE-1];reg[1023:0]a_data[0:PRE-1];reg[7:0]a_re[0:PRE-1];reg[191:0]a_ra[0:PRE-1];
 integer j;
 initial for(j=0;j<PRE;j=j+1)begin a_cmd[j]=0;a_chd[j]=0;a_we[j]=0;a_kind[j]=0;a_addr[j]=0;a_data[j]=0;a_re[j]=0;a_ra[j]=0;end
 always @(posedge ck)begin
  a_cmd[0]<=g_cmd;a_chd[0]<=g_chd;a_we[0]<=g_we;a_kind[0]<=g_kind;a_addr[0]<=g_addr;a_data[0]<=g_data;a_re[0]<=g_re;a_ra[0]<=g_ra;
  for(j=1;j<PRE;j=j+1)begin a_cmd[j]<=a_cmd[j-1];a_chd[j]<=a_chd[j-1];a_we[j]<=a_we[j-1];a_kind[j]<=a_kind[j-1];
   a_addr[j]<=a_addr[j-1];a_data[j]<=a_data[j-1];a_re[j]<=a_re[j-1];a_ra[j]<=a_ra[j-1];end
 end
 wire[115:0]cmd=a_cmd[PRE-1];wire[1037:0]chd=a_chd[PRE-1];
 wire[1037:0]chd_dut;
 generate if(NC<1038)begin:g_mix assign chd_dut={chd[1037:NC],g_chd[NC-1:0]};end
 else begin:g_allearly assign chd_dut=g_chd;end endgenerate
 // ---- REF
 wire[115:0]r_cc;wire[1037:0]r_ch;wire r_we,r_f;wire[1:0]r_kind;wire[23:0]r_addr;wire[1023:0]r_data;
 qfd_dv_s8_rp1 u_ref(.ck(ck),.rst_n(rst_n),.cmd_q(cmd),.chd_q(chd),.tw_we(a_we[PRE-1]),.tw_kind(a_kind[PRE-1]),
  .tw_addr(a_addr[PRE-1]),.tw_data(a_data[PRE-1]),.ctl_cmd(r_cc),.ctl_chd(r_ch),.vtw_we(r_we),.vtw_kind(r_kind),
  .vtw_addr(r_addr),.vtw_data(r_data),.fault(r_f),.w519_cp(89'd0),.w518_cp(89'd0));
 // ---- DUT
 wire[115:0]d_cc;wire[1037:0]d_ch;wire d_we,d_f;wire[1:0]d_kind;wire[23:0]d_addr;wire[1023:0]d_data;
 qfd_dv_s8_rp1_la #(.PRE(PRE),.PRE_NC(NC)) dut(.ck(ck),.rst_n(rst_n),.cmd_q(cmd),.chd_q(chd_dut),.tw_we(g_we),.tw_kind(g_kind),
  .tw_addr(g_addr),.tw_data(g_data),.ctl_cmd(d_cc),.ctl_chd(d_ch),.vtw_we(d_we),.vtw_kind(d_kind),
  .vtw_addr(d_addr),.vtw_data(d_data),.fault(d_f));
 // ---- tables behind both
 wire[511:0]r_lo,r_hi,d_lo,d_hi;genvar g;
 generate for(g=0;g<16;g=g+1)begin:g_h
  assign r_lo[32*g+:32]=r_data[64*g+:32];assign r_hi[32*g+:32]=r_data[64*g+32+:32];
  assign d_lo[32*g+:32]=d_data[64*g+:32];assign d_hi[32*g+:32]=d_data[64*g+32+:32];end endgenerate
 wire[255:0]r_ql,r_qh,d_ql,d_qh;wire r_fl,r_fh,d_fl,d_fh;
 wire[7:0]re=a_re[PRE-1];wire[191:0]ra=a_ra[PRE-1];
 qfd_dv_s8_crh_rp1 rcl(.ck(ck),.rst_n(rst_n),.cr_re(re),.cr_addr(ra),.q(r_ql),.tw_we(r_we),.tw_kind(r_kind),.tw_addr(r_addr),.tw_d(r_lo),.fault(r_fl));
 qfd_dv_s8_crh_rp1 rch(.ck(ck),.rst_n(rst_n),.cr_re(re),.cr_addr(ra),.q(r_qh),.tw_we(r_we),.tw_kind(r_kind),.tw_addr(r_addr),.tw_d(r_hi),.fault(r_fh));
 qfd_dv_s8_crh_rp1 dcl(.ck(ck),.rst_n(rst_n),.cr_re(re),.cr_addr(ra),.q(d_ql),.tw_we(d_we),.tw_kind(d_kind),.tw_addr(d_addr),.tw_d(d_lo),.fault(d_fl));
 qfd_dv_s8_crh_rp1 dch(.ck(ck),.rst_n(rst_n),.cr_re(re),.cr_addr(ra),.q(d_qh),.tw_we(d_we),.tw_kind(d_kind),.tw_addr(d_addr),.tw_d(d_hi),.fault(d_fh));
 // ---- compare
 integer n=0,flush=0,nerr=0;
 integer c_rope=0,c_b2b=0,c_tw=0,c_coll=0,c_fault=0,c_arm=0,c_arm_next=0,c_rst=0,c_ninth=0,c_stall=0,c_wr_rd=0,c_rdhit=0,c_same=0;
 task cmp(input[127:0]where);begin
  if(flush>=PRE+2)begin
   if(r_cc!==d_cc || r_ch!==d_ch || r_we!==d_we || r_kind!==d_kind || r_addr!==d_addr || r_data!==d_data || r_f!==d_f
      || r_ql!==d_ql || r_qh!==d_qh || r_fl!==d_fl || r_fh!==d_fh)begin
    nerr=nerr+1;
    if(nerr<6)$display("MISMATCH %0s cycle %0d: cc %b ch %b we %b/%b kind %h/%h addr %h/%h data %b fault %b/%b q %b %b",where,n,
     r_cc===d_cc,r_ch===d_ch,r_we,d_we,r_kind,d_kind,r_addr,d_addr,r_data===d_data,r_f,d_f,r_ql===d_ql,r_qh===d_qh);
   end
  end
 end endtask
 // traffic census on the REF (aligned) side
 reg p_w=0,p_arm=0,p_armed=0;reg[23:0]last_wa=0;reg[9:0]last_base=10'h3ff;reg[2:0]wr_age=7;integer idle=0;
 wire ref_w=u_ref.rp_w;
 always @(posedge ck)if(rst_n && flush>=PRE+2)begin
  if(ref_w)begin c_rope<=c_rope+1;if(p_w)c_b2b<=c_b2b+1;if(p_arm)c_arm_next<=c_arm_next+1;
   if(idle>=20)c_stall<=c_stall+1;last_wa<=r_addr;wr_age<=0;end
  else if(wr_age!=7)wr_age<=wr_age+1;
  if(u_ref.rp_arm)idle<=ref_w?0:idle+1;else idle<=0;
  if(a_we[PRE-1] && !ref_w)c_tw<=c_tw+1;
  if(a_we[PRE-1] && ref_w)c_coll<=c_coll+1;
  if(r_f)c_fault<=c_fault+1;
  if(u_ref.c_rpa)begin c_arm<=c_arm+1;if(!u_ref.rp_arm)begin if(cmd[15:6]==last_base)c_same<=c_same+1;last_base<=cmd[15:6];end end
  if(!u_ref.rp_arm && p_armed && chd[519] && chd[518])c_ninth<=c_ninth+1;
  // a read of the entry written at most 6 cycles ago (table write latency is inside crh)
  if(re[0] && wr_age<7 && ra[13:4]==last_wa[9:0])c_wr_rd<=c_wr_rd+1;
  if(re[0])c_rdhit<=c_rdhit+1;
  p_w<=ref_w;p_arm<=u_ref.c_rpa;p_armed<=u_ref.rp_arm;
 end
 // ---- stimulus
 integer seed,k,l,r,tk=0,sid=3,phase=0,ph_left=0,base=16;
 reg[511:0]payload;
 task idle_word;begin g_cmd=0;g_chd=0;g_we=0;g_kind=0;g_addr=0;g_data=0;g_re=0;g_ra=0;end endtask
 task rnd_payload;begin for(l=0;l<16;l=l+1)payload[32*l+:32]=$random(seed);end endtask
 task step;begin @(posedge ck);#2;cmp("after edge");@(negedge ck);cmp("mid cycle");n=n+1;if(flush<1000)flush=flush+1;end endtask
 task do_setid(input integer s);begin idle_word;g_cmd[0]=1;g_cmd[3:1]=7;g_cmd[7:4]=s;sid=s;step;idle_word;end endtask
 task set_arm(input integer bs,input integer dst);begin g_cmd=0;g_cmd[0]=1;g_cmd[115:112]=dst;g_cmd[3:1]=0;g_cmd[5:4]=1;g_cmd[15:6]=bs;tk=0;base=bs;end endtask
 task set_beat(input integer kk);begin rnd_payload;g_chd={$random(seed),$random(seed),$random(seed),$random(seed),$random(seed),$random(seed),$random(seed),$random(seed),
   $random(seed),$random(seed),$random(seed),$random(seed),$random(seed),$random(seed),$random(seed),$random(seed),$random(seed)};
  g_chd[519:518]=2'b11;g_chd[517:515]=0;g_chd[514:512]=kk;g_chd[511:0]=payload;end endtask
 task set_read(input integer bs,input integer bank);begin g_re=8'd1;g_ra=0;g_ra[3]=bank;g_ra[13:4]=bs;end endtask
 task pulse_reset;begin #3;rst_n=0;c_rst=c_rst+1;repeat(2)step;#7;rst_n=1;tk=0;repeat(3)step;do_setid(sid);end endtask
 initial begin
  seed=SEED;idle_word;
  // power-up: the reset-less stages of both sides are flushed while reset is still held (the tables keep a sticky fault)
  repeat(PRE+6)step;rst_n=1;repeat(PRE+6)step;
  // ---------------- directed
  do_setid(3);step;
  // (1) the tb_rp1_crh sequence: arm, eight spaced beats, ninth forwarded
  set_arm(16,15);step;idle_word;step;
  for(k=0;k<8;k=k+1)begin set_beat(k);step;idle_word;step;end
  set_beat(0);step;idle_word;repeat(4)step;
  // (2) arm, then the eight beats in consecutive cycles, first beat in the cycle after the arm
  set_arm(17,3);step;idle_word;
  for(k=0;k<8;k=k+1)begin set_beat(k);step;end
  idle_word;repeat(3)step;
  // (3) the same entry written twice back to back, each write followed at once by reads of that entry (both banks)
  for(r=0;r<2;r=r+1)begin
   set_arm(20,15);step;idle_word;
   for(k=0;k<8;k=k+1)begin set_beat(k);set_read(20+k/2,k%2);step;end
   idle_word;
   for(k=0;k<8;k=k+1)begin idle_word;set_read(20+k/2,k%2);step;end
  end
  idle_word;repeat(3)step;
  // (4) stall inside an epoch (long idle gap), a tw write in the gap, then resume
  set_arm(24,15);step;idle_word;
  for(k=0;k<4;k=k+1)begin set_beat(k);step;end
  idle_word;repeat(30)step;
  g_we=1;g_kind=2;g_addr=24'h123456;for(l=0;l<32;l=l+1)g_data[32*l+:32]=$random(seed);step;idle_word;repeat(30)step;
  for(k=4;k<8;k=k+1)begin set_beat(k);step;end
  idle_word;repeat(3)step;
  // (5) faults: arm while armed, wrong beat index, tw write on a rope beat; arm and beat in the same cycle
  set_arm(28,15);step;set_arm(29,15);step;idle_word;
  set_beat(5);step;set_beat(1);g_we=1;g_kind=1;g_addr=24'h000c1d;step;idle_word;
  set_arm(30,15);set_beat(0);step;idle_word;repeat(2)step;
  // (6) reset in the middle of an epoch, then a clean epoch
  set_arm(32,15);step;idle_word;set_beat(0);step;set_beat(1);step;idle_word;
  pulse_reset;
  set_arm(32,15);step;idle_word;for(k=0;k<8;k=k+1)begin set_beat(k);step;end idle_word;repeat(3)step;
  // ---------------- random
  for(k=0;k<CYC;k=k+1)begin
   idle_word;
   if(ph_left==0)begin phase=$unsigned($random(seed))%8;ph_left=20+$unsigned($random(seed))%200;end
   ph_left=ph_left-1;
   // phases: 0-3 mixed, 4 dense beats, 5 stall (no beats), 6 tw heavy, 7 raw noise on every input
   r=$unsigned($random(seed))%1000;
   if(r<3)begin g_cmd[0]=1;g_cmd[3:1]=7;sid=$unsigned($random(seed))%16;g_cmd[7:4]=sid;end
   else if(r<60)set_arm(16+$unsigned($random(seed))%8,($unsigned($random(seed))%4==0)?15:(($unsigned($random(seed))%8==0)?$unsigned($random(seed))%16:sid));
   else if(r<120)begin g_cmd={$random(seed),$random(seed),$random(seed),$random(seed)};end
   r=$unsigned($random(seed))%1000;
   if(phase!=5 && r<((phase==4)?900:300))begin
    set_beat(($unsigned($random(seed))%24==0)?$unsigned($random(seed))%8:tk);tk=(tk+1)%8;
   end else if(r>=950)begin set_beat(tk);g_chd[519:518]=1+$unsigned($random(seed))%2;end
   else if(r>=900)begin set_beat(tk);g_chd[519:518]=0;end
   r=$unsigned($random(seed))%1000;
   if(r<((phase==6)?700:150))begin g_we=1;g_kind=$random(seed);g_addr=$random(seed);
    if($unsigned($random(seed))%2)begin g_kind=1;g_addr=0;g_addr[11:10]=$random(seed);g_addr[9:0]=16+$unsigned($random(seed))%12;end
    for(l=0;l<32;l=l+1)g_data[32*l+:32]=$random(seed);end
   else if(r<300)begin for(l=0;l<32;l=l+1)g_data[32*l+:32]=$random(seed);g_kind=$random(seed);g_addr=$random(seed);end
   if($unsigned($random(seed))%3==0)set_read(16+$unsigned($random(seed))%12,$unsigned($random(seed))%2);
   if(phase==7)begin
    g_cmd={$random(seed),$random(seed),$random(seed),$random(seed)};
    for(l=0;l<33;l=l+1)g_chd[32*l+:32]=$random(seed);
    g_we=$random(seed);g_kind=$random(seed);g_addr=$random(seed);
   end
   step;
   if($unsigned($random(seed))%1500==0)pulse_reset;
  end
  idle_word;repeat(PRE+8)step;
  $display("COUNTS rope %0d b2b %0d arm %0d arm_then_beat %0d tw %0d collide %0d fault %0d ninth %0d stall %0d reset %0d same_entry %0d wr_then_rd %0d reads %0d cycles %0d",
   c_rope,c_b2b,c_arm,c_arm_next,c_tw,c_coll,c_fault,c_ninth,c_stall,c_rst,c_same,c_wr_rd,c_rdhit,n);
  if(nerr!=0)begin $display("FAIL rp1_la PRE=%0d NC=%0d: %0d mismatching compare(s)",PRE,NC,nerr);$fatal(1);end
  if(c_rope<200 || c_b2b<50 || c_arm<50 || c_arm_next<2 || c_tw<200 || c_coll<5 || c_fault<20 || c_ninth<5 || c_stall<2
     || c_rst<2 || c_same<2 || c_wr_rd<10 || c_rdhit<200)begin
   $display("FAIL rp1_la PRE=%0d NC=%0d: a traffic class was not exercised",PRE,NC);$fatal(1);end
  $display("PASS rp1_la PRE=%0d NC=%0d seed %0d: all outputs and table reads equal to rp1 in every cycle",PRE,NC,SEED);
  $finish;
 end
endmodule
