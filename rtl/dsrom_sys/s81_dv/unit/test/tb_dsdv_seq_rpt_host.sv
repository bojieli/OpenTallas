`timescale 1ns/1ps
// host words 0x10 / 0x11 through dsdv_sh_lk with OT_S81_SH_REPEAT: the eighth row bit d[103] and the ninth length bit d[40]
module tb_lk;
 reg ck=0;always #0.5 ck=~ck;reg rst_n=0;reg[514:0]f=0;wire[36:0]pw;wire[9:0]pl;integer e=0,i,np=0,nl=0;reg[7:0]a;reg[8:0]len;reg[27:0]d;reg[511:0]x;
 dsdv_sh_lk u(.ck(ck),.rst_n(rst_n),.f_host(f),.pw_o(pw),.pl_o(pl));
 task automatic send(input[7:0]idx,input[511:0]body);begin @(negedge ck);f={2'd0,body,1'b1};f[8:1]=idx;@(negedge ck);f=0;end endtask
 reg[36:0]gp;reg[9:0]gl;always@(negedge ck)begin if(pw[36])begin gp=pw;np=np+1;end if(pl[9])begin gl=pl;nl=nl+1;end end
 initial begin repeat(5)@(negedge ck);rst_n=1;repeat(30)@(negedge ck);
  for(i=0;i<64;i=i+1)begin a=i<4?8'(127+i):8'($urandom);len=i<4?9'(254+i):9'($urandom);d=28'($urandom);
   x=0;x[103:96]=a;x[59:32]=d;send(8'h10,x);repeat(20)@(negedge ck);if(gp!=={1'b1,a,d})e=e+1;
   x=0;x[40:32]=len;send(8'h11,x);repeat(20)@(negedge ck);if(gl!=={1'b1,len})e=e+1;end
  $display("LK words %0d/%0d, wrong %0d %s",np,nl,e,(e==0&&np==64&&nl==64)?"PASS":"FAIL");$finish;end
endmodule
