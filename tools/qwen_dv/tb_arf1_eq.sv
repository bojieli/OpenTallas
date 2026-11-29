`timescale 1ns/1ps
// QC-R3-FW: OT_ARF_RDOWN (registered arf_last, down counter) vs original arf_cnt==arf_wm1: cycle-exact equivalence of
// ch_dn_o, cmd_q and pc_bad under random arm/re-arm/frame/reset traffic (same terminal count, same cycles).
module tb_arf1_eq;
 reg ck=0;always #5 ck=~ck;
 reg rst=0;reg[115:0]cmd=0;reg[1094:0]own=0,pass=0;
 wire[1094:0]oa,ob;wire[115:0]qa,qb;wire ba,bb;
 qfd_dv_s8_fdn_arf1 a(.ck(ck),.rst_n(rst),.cmd_i(cmd),.cmd_q(qa),.ch_dn_i(1038'd0),.chu_q(pass),.own_ch(own),.ch_dn_o(oa),.pc_bad(ba),.agu_q(10'd0),.ag_own(10'd0));
 qfd_dv_s8_fdn_arf1_rd b(.ck(ck),.rst_n(rst),.cmd_i(cmd),.cmd_q(qb),.ch_dn_i(1038'd0),.chu_q(pass),.own_ch(own),.ch_dn_o(ob),.pc_bad(bb),.agu_q(10'd0),.ag_own(10'd0));
 integer n,errs=0,arms=0,lasts=0;
 reg [31:0] r;
 always @(negedge ck) if(n>0) begin
   if(oa!==ob || qa!==qb || ba!==bb) begin errs=errs+1; if(errs<5) $display("MISMATCH t=%0t oa^ob=%h bad %b %b",$time,oa^ob,ba,bb); end
   if(oa[1094]===1'b1 && oa[1060]===1'b1) lasts=lasts+1;
 end
 initial begin
  n=0;repeat(2)@(posedge ck);rst=1;repeat(3)@(posedge ck);
  for(n=1;n<20000;n=n+1) begin
   @(posedge ck);#1;
   r=$urandom; cmd=0; own=0; pass=0;
   own[1094:548]={r[0],$urandom,r[1],r[2],$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom};
   pass[1094:548]={$urandom,$urandom,$urandom};
   case(r[9:4])
    0,1: begin cmd[0]=1;cmd[3:1]=7;cmd[7:4]=$urandom%4; end
    2,3,4,5,6,7: begin cmd[0]=1;cmd[115:112]=($urandom%3==0)?4'd15:4'd3;cmd[3:1]=0;cmd[5:4]=$urandom;
          cmd[22:7]=($urandom%4==0)?16'd1:(($urandom%3==0)?16'd2:($urandom%7));cmd[54:23]=$urandom;arms=arms+1; end
    8: begin rst=0; end
    default: ;
   endcase
   if(!rst && r[10]) rst=1;
   if(r[19:11]<260) own[1094]=1;
  end
  if(n<0)$finish;
  if(errs!=0) begin $display("FAIL arf eq errs=%0d",errs);$fatal(1,"ARF eq"); end
  if(lasts<100) $fatal(1,"ARF eq vacuous lasts=%0d",lasts);
  $display("PASS ARF RDOWN eq 20k cycles arms=%0d last-beats=%0d",arms,lasts);$finish;
 end
endmodule
