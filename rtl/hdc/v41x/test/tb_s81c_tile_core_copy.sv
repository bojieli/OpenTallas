`timescale 1ns/1ps
// OT_SVC_CORE_COPY: the tile with per-core input copies and senders (ot_s81c_attn_tile_hc_h8_rt2 with OT_SVC_CORE_COPY) against the
// as-built tile (the same file without the option, renamed _ref by the script, PAIR 0).  The copy form gets the controls and the
// operand bus 1 + BD edges earlier and the load word BD edges earlier (BD = stages of OT_SVC_CC_W), as the engine drives it.
// Reset as in the engine: the valid bits of the trunk stages clear at once, the tile's rst_n falls at once and rises one edge
// later; the first valid bit reaches the tile two edges after that.  ov must be equal in EVERY cycle and oy / oflt whenever ov, also
// during and after resets of 1 .. 77 cycles with operands in flight; oflt of a beat without ov is data of the core's last stage and
// is compared too, except from a reset on until 45 cycles after it, in the random part until 60 cycles after the last bank has been
// loaded again: until then it is computed from a bank that may differ (counted: fault_no_ov_at_reset).  Build with OT_SVC_CORE_COPY_MUT = 1..4, 9, 10 (and 6, 7, 8 with
// a list): must report FAIL; 5 (a sender missing) has the same function and must PASS here: the register count catches it.
// CONDITION of the option, not shown by this bench: every bank is loaded before its use after a reset.  A load inside the tile when
// the reset begins still reaches the bank in the copy form (the stages have no reset); as built it is killed.  The bench therefore
// reloads all banks after a reset (+norel=1 shows the difference).  In the design the engine guarantees it (ot_s81_svc_attn_s.sv):
// q.k issues only with q_cnt == H (qk_go), p.v only with iss_loaded (pv_go_raw); both count loads accepted since the reset, which
// clears q_cnt, held, pl_blk, pl_word, iss_blk and iss_c.  Its OT_ATTN_SETCHECK checker counts reads of a bank not loaded for the job.
module tb_s81c_tile_core_copy;
 reg clk=0;always#0.5 clk=~clk;
 reg rst_n=0,rst_t=0,rst_d=0,rst_e=0;
 reg ld_v=0,ld_mode=0,ld_w2v=0,iv=0;reg[2:0]ld_bank=0,ibank=0;reg[7:0]ld_grp=0;reg[1023:0]ld_w=0;reg[575:0]ib=0;
 localparam integer BD=(`OT_SVC_CC_W==0)?0:$rtoi($log10(`OT_SVC_CC_W)+1e-9)+1;
 // delay lines: h[k] = the stimulus k edges ago.  Copy form: controls h[0], load word h[1]; as-built form: all h[1+BD]
 localparam integer CW=3+1+3+3+8+576;
 wire[CW-1:0]hc[1:BD+1];reg[1023:0]hw[1:BD+1];
 always@(posedge clk or negedge rst_n)if(!rst_n)rst_t<=0;else rst_t<=1;
 always@(posedge clk)begin rst_d<=rst_t;rst_e<=rst_d&rst_t;end
 wire live=rst_n&rst_t&rst_e;wire[CW-1:0]cg={ld_v&live,ld_mode,ld_w2v,iv&live,ld_bank,ibank,ld_grp,ib};
 always@(posedge clk)begin hw[1]<=ld_w;for(integer i=2;i<=BD+1;i++)hw[i]<=hw[i-1];end
 for(genvar i=1;i<=BD+1;i++)begin:g_h
  wire[CW-1:0]d=(i==1)?cg:hc[(i==1)?1:i-1];reg lv,xv;reg[CW-1:0]r;
  always@(posedge clk or negedge rst_n)if(!rst_n)begin lv<=0;xv<=0;end else begin lv<=d[CW-1];xv<=d[CW-4];end
  always@(posedge clk)r<=d;
  assign hc[i]={lv,r[CW-2:CW-3],xv,r[CW-5:0]};
 end
 wire v1,m1,t1,i1;wire[2:0]b1,k1;wire[7:0]g1;wire[575:0]d1;wire[1023:0]w1=hw[BD+1];
 assign {v1,m1,t1,i1,b1,k1,g1,d1}=hc[BD+1];
 wire ro,co;wire[255:0]ry,cy;wire[7:0]rf,cf;
 ot_s81c_attn_tile_hc_h8_ref #(.PAIR(0)) u_ref(.clk(clk),.rst_n(rst_t),.ld_v(v1),.ld_mode(m1),.ld_bank(b1),.ld_grp(g1),.ld_w(w1),.ld_w2v(t1),.iv(i1),.ibank(k1),.ib(d1),.ov(ro),.oy(ry),.oflt(rf));
 ot_s81c_attn_tile_hc_h8_rt2 u_cc(.clk(clk),.rst_n(rst_t),.ld_v(ld_v&live),.ld_mode(ld_mode),.ld_bank(ld_bank),.ld_grp(ld_grp),.ld_w(hw[1]),.ld_w2v(ld_w2v),.iv(iv&live),.ibank(ibank),.ib(ib),.ov(co),.oy(cy),.oflt(cf));
 reg[31:0]xs;integer cyc=0,err=0,nov=0,nz=0,nfl=0,nb2b=0,seed=1,ncyc=16000,phase,blk,nrst=0,pl=0,nvr=0,erst=0,ev=0,hold=0,nfr=0,rel=80,norel=0,nowait=0,evb=0;
 integer rs[0:7]='{1085,2202,3331,4927,6532,9333,13000,14001};integer rn[0:7]='{1,2,1,5,3,77,1,4};
 function automatic[31:0]rnd(input integer dummy);reg[31:0]x;begin x=xs;x=x^(x<<13);x=x^(x>>17);x=x^(x<<5);xs=x;rnd=x;end endfunction
 initial begin void'($value$plusargs("seed=%d",seed));void'($value$plusargs("cycles=%d",ncyc));void'($value$plusargs("norel=%d",norel));void'($value$plusargs("nowait=%d",nowait));xs=32'h9e3779b9^(seed*32'h85ebca6b);end
 always@(posedge clk)begin
  cyc<=cyc+1;if(cyc==3)rst_n<=1;
  phase=(cyc>=80)?(cyc-80)%160:-1;blk=(cyc>=80)?(cyc-80)/160:0;
  // resets of 1, 2, 3, 5, 77 cycles while beats are in flight or just leaving (issue at phase 16 .. 23), 1 and 4 in the random part
  for(integer i=0;i<8;i++)begin if(cyc==rs[i])begin rst_n<=0;nrst<=nrst+1;if(ro||co)nvr<=nvr+1;end if(cyc==rs[i]+rn[i])rst_n<=1;end
  ld_v<=((phase>=0&&phase<8)||(phase>=80&&phase<=86&&phase%2==0));ld_mode<=phase>=80&&phase<=86;ld_w2v<=blk%7!=3;
  ld_bank<=3'(blk%5);ld_grp<=8'(phase>=80?phase-80:phase);
  if(cyc==700||cyc==5000)begin ld_v<=1;ld_mode<=1;ld_grp<=8'd1;end
  // after cycle 12000: loads at random edges and groups, also into the replay slot (sticky fault path)
  if(cyc>12000)begin ld_v<=rnd(0)%4==0;ld_mode<=rnd(0)%2==0;ld_grp<=8'(rnd(0)%8);ld_w2v<=rnd(0)%2==0;ld_bank<=3'(rnd(0)%5);end
  // After a reset in the random part every bank is loaded again before it is used, as every job of the engine does: a load that is
  // inside the tile when a reset begins still reaches the banks in the copy form (its valid bits are not reset), not as built.
  // +norel=1 shows exactly that: loads of bank 0 up to the reset at 13000, no load after it, then beats that read bank 0.  The data must
  // differ there and the valid bit must not (+nowait=1, control: the fixed beats of phase 16 .. 23 do not wait for the reload): PASS means equal when the banks are loaded before use, not identical after a reset.
  if(cyc>12000&&norel==0&&!(rst_n&rst_t&rst_e))rel<=0;else if(rel<80)rel<=rel+1;
  if(cyc>12000&&rel<80)begin ld_bank<=3'(rel/16);ld_w2v<=1;ld_v<=(rel%16<8)||(rel%2==0);ld_mode<=(rel%16>=8);ld_grp<=8'(rel%8);end
  for(integer i=0;i<32;i++)ld_w[32*i+:32]<=rnd(0);
  iv<=(((phase>=16&&phase<24)||(phase>=86&&phase<=93))&&blk!=5&&(cyc<=12000||rel>=80||nowait!=0))||(cyc>12000&&rnd(0)%3==0&&rel>=80);
  ibank<=(cyc>12000)?3'(rnd(0)%5):3'(blk%5);
  if(norel!=0&&cyc>12992&&cyc<13060)begin
   ld_v<=cyc<=13000;ld_mode<=0;ld_bank<=0;ld_grp<=8'(cyc%8);iv<=cyc>13010&&cyc<13040;ibank<=0;
  end
  for(integer i=0;i<18;i++)ib[32*i+:32]<=rnd(0);
  if(cyc>20)begin
   if(!rst_n)hold<=45;else if(cyc>12000&&norel==0&&rel<80)hold<=60;else if(hold>0)hold<=hold-1;
   if(ro!==co||(ro&&(ry!==cy||rf!==cf))||(rf!==cf&&rst_n&&hold==0))begin err++;if(!rst_e)erst++;if(ro!==co)ev++;else if(ro)evb++;if(err<=3)$display("CORE_COPY mismatch cyc%0d ov%b/%b f%02x/%02x",cyc,ro,co,rf,cf);end
   else if(rf!==cf)nfr++;
   if(ro)begin nov++;if(ry!=0)nz++;end
   if(rf!=0)nfl++;if(ld_v&&v1)nb2b++;if(ld_v&&ld_mode)pl++;
  end
  if(cyc==ncyc)begin
   $display("CORE_COPY seed=%0d cycles=%0d warm_resets=%0d ov=%0d nonzero=%0d loads_b2b=%0d p_loads=%0d fault_cycles=%0d mismatches=%0d (valid bit %0d, valid beats %0d, at a reset %0d) valid_at_reset=%0d fault_no_ov_at_reset=%0d",seed,ncyc,nrst,nov,nz,nb2b,pl,nfl,err,ev,evb,erst,nvr,nfr);
   if(nowait!=0)begin if(evb>0&&ev==0)$display("CORE_COPY NOWAIT_DIFF");else $display("CORE_COPY FAIL");end
   else if(norel!=0)begin if(err>0&&ev==0&&erst==0)$display("CORE_COPY NOREL_DIFF");else $display("CORE_COPY FAIL");end
   else if(err==0&&nrst==8&&nov>1000&&nz>100&&nfl>10&&pl>200)$display("CORE_COPY PASS");else $display("CORE_COPY FAIL");
   $finish;
  end
 end
endmodule
