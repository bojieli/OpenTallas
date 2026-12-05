`timescale 1ns/1ps
// Scenario bench for qkd_hbm_boot_pc; prints one RES line per scenario.  Compared across default / phased builds.
module tb_qkd_hbm_boot_phased;
 reg ck=0;always #5 ck=~ck;
 reg rn=0,start=0;wire[287:0]es;reg[260:0]er=0;
 wire busy,done,ok;wire[3:0]cause;reg[255:0]mem=0;
 integer corrupt_rd=0,ue=0,hard=0,stall=0,lat=1,nwrite=0,nread=0,rdn=0,wait_ck,pend=0,pw=0,pr=0;
 qkd_hbm_boot_pc #(.TIMEOUT(400))dut(.ck(ck),.rst_n(rn),.start(start),.bank(5'd3),.col(5'd2),.row(19'd0),.es(es),.er(er),.busy(busy),.done(done),.ok(ok),.cause(cause));
 reg[255:0]rd_data;
 always @(posedge ck)begin
  er<=0;
  if(pend>0)begin pend<=pend-1;
   if(pend==1)begin er[259]<=pw;if(pr)begin er[0]<=1;er[256:1]<=rd_data;er[258]<=(ue!=0);end if(hard)er[260]<=1;end
  end
  if(es[0]&&!stall)begin
   pend<=lat;pw<=es[286];pr<=!es[286];
   if(es[286])begin mem<=es[256:1];nwrite<=nwrite+1;end
   else begin rdn<=rdn+1;nread<=nread+1;rd_data<=mem^((corrupt_rd==0)?256'b0:(corrupt_rd==3)?256'b1:(rdn+1==corrupt_rd)?256'b1:256'b0);end
  end
 end
 task run(input[255:0]name);
  begin
   nwrite=0;nread=0;rdn=0;pend=0;
   @(negedge ck);start=1;@(negedge ck);start=0;
   wait_ck=0;
   while(!busy&&wait_ck<100)begin @(negedge ck);wait_ck=wait_ck+1;end
   while(busy&&wait_ck<20000)begin @(negedge ck);wait_ck=wait_ck+1;end
   repeat(40)@(negedge ck);
   $display("RES %0s done=%b ok=%b cause=%0d nwrite=%0d nread=%0d",name,done,ok,cause,nwrite,nread);
  end
 endtask
 integer l;
 initial begin
  repeat(3)@(negedge ck);rn=1;repeat(3)@(negedge ck);
  for(l=1;l<=4;l=l+3)begin
   lat=l;corrupt_rd=0;ue=0;hard=0;stall=0;
   $display("LAT %0d",l);
   run("good");
   corrupt_rd=3;run("corrupt_all");
   corrupt_rd=1;run("corrupt_phase0");
   corrupt_rd=2;run("corrupt_phase1");
   corrupt_rd=0;ue=1;run("ue");
   ue=0;hard=1;run("hard_err");
   hard=0;stall=1;run("stall");
   stall=0;run("good_again");
  end
  $finish;
 end
 initial begin #100000000;$display("RES WATCHDOG");$finish;end
endmodule
