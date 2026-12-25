`timescale 1ns/1ps
// OT_SVC_CORE_COPY: the tile with per-core input copies and senders (ot_s81c_attn_tile_hc_h8_rt2 with OT_SVC_CORE_COPY) against the tile with
// one register per tile (the same file without the option, renamed _ref by the script; PAIR 3 and, one reset edge later, PAIR 0).  The copy form gets the
// controls and the operand bus 1 + BD edges earlier and the load word BD edges earlier (BD = stages of OT_SVC_CC_W), as the
// engine drives it.  Every cycle
// after reset ov / oflt must be equal, and oy whenever ov.  A warm reset enters the cores BD edges later in the copy form (it
// walks the list): the first BD + 3 cycles after rst_n falls are not compared, only counted (in_reset).  Build with OT_SVC_CORE_COPY_MUT = 1..4, 6, 7: must report FAIL;
// 5 (a sender missing) has the same function and must PASS here: the register count catches it.
module tb_s81c_tile_core_copy;
 reg clk=0;always#0.5 clk=~clk;
 reg rst_n=0,rst_d=0;
 reg ld_v=0,ld_mode=0,ld_w2v=0,iv=0;reg[2:0]ld_bank=0,ibank=0;reg[7:0]ld_grp=0;reg[1023:0]ld_w=0;reg[575:0]ib=0;
 localparam integer BD=(`OT_SVC_CC_W==0)?0:$rtoi($log10(`OT_SVC_CC_W)+1e-9)+1;
 // delay lines: h[k] = the stimulus k edges ago.  Copy form: controls h[0], load word h[1]; as-built form: all h[1+BD]
 localparam integer CW=3+1+3+3+8+576;
 reg[CW-1:0]hc[1:BD+1];reg[1023:0]hw[1:BD+1];
 wire[CW-1:0]c0={ld_v,ld_mode,ld_w2v,iv,ld_bank,ibank,ld_grp,ib};
 always@(posedge clk)begin rst_d<=rst_n;hc[1]<=c0;hw[1]<=ld_w;for(integer i=2;i<=BD+1;i++)begin hc[i]<=hc[i-1];hw[i]<=hw[i-1];end end
 wire v1,m1,t1,i1;wire[2:0]b1,k1;wire[7:0]g1;wire[575:0]d1;wire[1023:0]w1=hw[BD+1];
 assign {v1,m1,t1,i1,b1,k1,g1,d1}=hc[BD+1];
 wire ro,co,zo;wire[255:0]ry,cy,zy;wire[7:0]rf,cf,zf;
 ot_s81c_attn_tile_hc_h8_ref #(.PAIR(3)) u_ref(.clk(clk),.rst_n(rst_n),.ld_v(v1),.ld_mode(m1),.ld_bank(b1),.ld_grp(g1),.ld_w(w1),.ld_w2v(t1),.iv(i1),.ibank(k1),.ib(d1),.ov(ro),.oy(ry),.oflt(rf));
 ot_s81c_attn_tile_hc_h8_ref #(.PAIR(0)) u_asb(.clk(clk),.rst_n(rst_d),.ld_v(v1),.ld_mode(m1),.ld_bank(b1),.ld_grp(g1),.ld_w(w1),.ld_w2v(t1),.iv(i1),.ibank(k1),.ib(d1),.ov(zo),.oy(zy),.oflt(zf));
 ot_s81c_attn_tile_hc_h8_rt2 u_cc(.clk(clk),.rst_n(rst_n),.ld_v(ld_v),.ld_mode(ld_mode),.ld_bank(ld_bank),.ld_grp(ld_grp),.ld_w(hw[1]),.ld_w2v(ld_w2v),.iv(iv),.ibank(ibank),.ib(ib),.ov(co),.oy(cy),.oflt(cf));
 reg[31:0]xs;integer cyc=0,err=0,zerr=0,nov=0,nz=0,nfl=0,nb2b=0,seed=1,ncyc=16000,phase,blk,nrst=0,pl=0,win=0,inrst=0;
 function automatic[31:0]rnd(input integer dummy);reg[31:0]x;begin x=xs;x=x^(x<<13);x=x^(x>>17);x=x^(x<<5);xs=x;rnd=x;end endfunction
 initial begin void'($value$plusargs("seed=%d",seed));void'($value$plusargs("cycles=%d",ncyc));xs=32'h9e3779b9^(seed*32'h85ebca6b);end
 always@(posedge clk)begin
  cyc<=cyc+1;if(cyc==3)rst_n<=1;
  phase=(cyc>=80)?(cyc-80)%160:-1;blk=(cyc>=80)?(cyc-80)/160:0;
  if(cyc==941||cyc==4107||cyc==9333)begin rst_n<=0;nrst<=nrst+1;win<=BD+4;end else if(win>0)win<=win-1;
  if(cyc==1010||cyc==4175||cyc==9410)rst_n<=1;
  ld_v<=((phase>=0&&phase<8)||(phase>=80&&phase<=86&&phase%2==0));ld_mode<=phase>=80&&phase<=86;ld_w2v<=blk%7!=3;
  ld_bank<=3'(blk%5);ld_grp<=8'(phase>=80?phase-80:phase);
  if(cyc==700||cyc==5000)begin ld_v<=1;ld_mode<=1;ld_grp<=8'd1;end
  // after cycle 12000: loads at random edges and groups, also into the replay slot (sticky fault path)
  if(cyc>12000)begin ld_v<=rnd(0)%4==0;ld_mode<=rnd(0)%2==0;ld_grp<=8'(rnd(0)%8);ld_w2v<=rnd(0)%2==0;ld_bank<=3'(rnd(0)%5);end
  for(integer i=0;i<32;i++)ld_w[32*i+:32]<=rnd(0);
  iv<=(((phase>=16&&phase<24)||(phase>=86&&phase<=93))&&blk!=5)||(cyc>12000&&rnd(0)%3==0);
  ibank<=(cyc>12000)?3'(rnd(0)%5):3'(blk%5);
  for(integer i=0;i<18;i++)ib[32*i+:32]<=rnd(0);
  if(cyc>20)begin
   if(win>0)begin if(ro!==co||rf!==cf)inrst++;end
   else if(ro!==co||rf!==cf||(ro&&ry!==cy))begin err++;if(err<=3)$display("CORE_COPY mismatch cyc%0d ov%b/%b f%02x/%02x",cyc,ro,co,rf,cf);end
   if(ro!==zo||rf!==zf||(ro&&ry!==zy))zerr++;
   if(ro)begin nov++;if(ry!=0)nz++;end
   if(rf!=0)nfl++;if(ld_v&&v1)nb2b++;if(ld_v&&ld_mode)pl++;
  end
  if(cyc==ncyc)begin
   $display("CORE_COPY seed=%0d cycles=%0d warm_resets=%0d ov=%0d nonzero=%0d loads_b2b=%0d p_loads=%0d fault_cycles=%0d ref_vs_asbuilt=%0d mismatches=%0d in_reset=%0d",seed,ncyc,nrst,nov,nz,nb2b,pl,nfl,zerr,err,inrst);
   if(err==0&&zerr==0&&nov>1000&&nz>100&&nfl>10&&pl>200)$display("CORE_COPY PASS");else $display("CORE_COPY FAIL");$finish;
  end
 end
endmodule
