`timescale 1ns/1ps
// PV-ELASTIC 2026-12-06: unit bench of qkd_pv_el_front (fast; the column lockstep bench is tb_kvpe_col.sv).
// A walk source sends NB blocks of 16 rows (the last one LASTN rows) alternating between the bank's two halves, first
// half = HI, back to back at one row per edge, every lane through its own delay (DV0/DV1/DE0/DE1 edges); two commands.
// Checks every take: order, a, first, swap = 0, V word, E word, total count, pass-through bits, no fault.
// KVPE_FRONT PASS|FAIL.  Parameters by -P: DEPTH HI MUT DV0 DV1 DE0 DE1 ETL (1 = E valid one edge after its word).
module tb;
 parameter integer DEPTH=8,EDEPTH=0,VLATE=0,HI=0,MUT=0,DV0=0,DV1=0,DE0=0,DE1=0,ETL=0,NB=5,LASTN=7;
 localparam integer MAXD=300;
 reg clk=0,rst_n=0;always #5 clk=~clk;
 reg[129:0] sv[0:1];reg[17:0] se[0:1];reg[1:0] et_q[0:1];reg[22:0] bc=0;
 reg[129:0] pvq[0:1][0:MAXD];reg[17:0] peq[0:1][0:MAXD];
 integer i,j;
 wire[31:0] dvn[0:1],den[0:1];
 assign dvn[0]=DV0;assign dvn[1]=DV1;assign den[0]=DE0;assign den[1]=DE1;
 always @(posedge clk)for(j=0;j<2;j=j+1)begin
  pvq[j][0]<=sv[j];peq[j][0]<=se[j];et_q[j]<=se[j][17:16];
  for(i=1;i<=MAXD;i=i+1)begin pvq[j][i]<=pvq[j][i-1];peq[j][i]<=peq[j][i-1];end
 end
 wire[129:0] va=pvq[0][DV0+VLATE],vb=pvq[1][DV1+VLATE];   // VLATE: both V lanes later (E early against V)
 wire[17:0] ea0=peq[0][DE0],eb0=peq[1][DE1];
 wire[17:0] ea=ETL?{et_q[0],se[0][15:0]}:ea0,eb=ETL?{et_q[1],se[1][15:0]}:eb0;
 wire[255:0] ov;wire[31:0] oe;wire[22:0] oc;wire sf;wire[5:0] ocx;
 integer nx=0;reg p17=0;
 always @(posedge clk)if(rst_n)begin   // copy pins equal their command bits on every edge at the bank side
  if(ocx!=={{3{oc[18]}},{3{oc[17]}}})err=err+1;
  if(oc[17]!==p17)nx=nx+1;p17=oc[17];
 end
 qkd_pv_el_front #(.DEPTH(DEPTH),.HI(HI),.MUT(MUT),.EDEPTH(EDEPTH)) dut(.clk(clk),.rst_n(rst_n),.pv2({vb[127:0],va[127:0]}),.pvt2({vb[129:128],va[129:128]}),
  .pe2({eb[15:0],ea[15:0]}),.pet2({eb[17:16],ea[17:16]}),.bc(bc),.bank_fault(1'b0),.bcx({{3{bc[18]}},{3{bc[17]}}}),.o_bcx(ocx),.o_pv2(ov),.o_pe2(oe),.o_bc(oc),.sf(sf));
 function automatic [127:0] fv(input integer c,input integer k,input integer a);fv={4{32'(c*1000003+k*4099+a*17+1)*32'h9e3779b1}};endfunction
 function automatic [15:0] fe(input integer c,input integer k,input integer a);fe=16'((c*7919+k*263+a*29+5)*40503);endfunction
 integer err=0,c,k,a,n,xk,xa,got,cmdn=0,total=0,hh,sent;
 always @(posedge clk)if(rst_n&&oc[1])begin
  if(oc[0]!==1'b0||oc[6:3]!==4'(xa)||oc[2]!==(xk==0)||ov[127:0]!==fv(cmdn,xk,xa)||oe[15:0]!==fe(cmdn,xk,xa))err=err+1;
  got=got+1;total=total+1;
  if(xa==15)begin xa=0;xk=xk+1;end else xa=xa+1;
 end
 always @(posedge clk)if(rst_n&&oc[22:12]!==11'h2a5&&oc[22:12]!==11'd0)err=err+1;
 initial begin
  for(j=0;j<2;j=j+1)begin sv[j]=0;se[j]=0;for(i=0;i<=MAXD;i=i+1)begin pvq[j][i]=0;peq[j][i]=0;end end
  repeat(8)@(negedge clk);rst_n=1;repeat(8)@(negedge clk);
  for(c=0;c<2;c=c+1)begin
   cmdn=c;xk=0;xa=0;got=0;sent=0;
   for(i=0;i<16;i=i+1)begin bc=0;bc[7]=1;bc[11:8]=4'(i);@(negedge clk);end
   bc=0;bc[22:12]=11'h2a5;repeat(4)@(negedge clk);
   for(k=0;k<NB;k=k+1)begin
    hh=(k&1)^HI;n=(k==NB-1)?LASTN:16;
    for(a=0;a<n;a=a+1)begin
     sv[hh]={2'd1<<HI,fv(c,k,a)};se[hh]={2'd1<<HI,fe(c,k,a)};
     sv[1-hh]={2'd2>>HI,128'hdead};se[1-hh]={2'd2>>HI,16'hbeef};   // the port's row for the OTHER bank: must be ignored
     sent=sent+1;@(negedge clk);
    end
   end
   sv[0]=0;sv[1]=0;se[0]=0;se[1]=0;
   repeat(MAXD+40)@(negedge clk);
   if(got!=sent)begin err=err+1;$display("  cmd %0d takes %0d of %0d",c,got,sent);end
  end
  if(sf!==1'b0)begin err=err+1;$display("  front fault");end
  $display("KVPE_FRONT depth=%0d hi=%0d mut=%0d dv=%0d,%0d de=%0d,%0d etl=%0d takes=%0d errors=%0d %s",DEPTH,HI,MUT,DV0,DV1,DE0,DE1,ETL,total,err,
   (err==0&&nx>=3&&total==2*(16*(NB-1)+LASTN))?"PASS":"FAIL");
  $finish;
 end
endmodule
