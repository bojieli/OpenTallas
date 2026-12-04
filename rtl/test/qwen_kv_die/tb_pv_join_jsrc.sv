`timescale 1ns/1ps
// Lock-step: ot_qwen_tp8_pv_join_t (operands held) vs ot_qwen_tp8_pv_join_col_jsrc #(JSRC) delayed by B cycles.
// STRICT 1: a DUT pair input carries its word ONLY in the cycle (and half) the static schedule selects it, noise in
// every other cycle.  STRICT 0: held words, as the real pair registers.  MUT_LATE 1 must FAIL.
module tb_pv_join_jsrc;
 parameter integer JSRC=1,STRICT=1,MUT_LATE=0,OPS=120;
 localparam integer B=(JSRC==0)?0:(JSRC==1)?1:5;
 reg clk=0,rst_n=0; always #1 clk=~clk;
 reg[1023:0] h[0:3],d[0:3],r[0:3]; reg go=0,go_pre=0; reg[7:0] sf=0;
 wire[511:0] a,b; wire av,bv,af,bf;
 ot_qwen_tp8_pv_join_t #(.J_LAT(7),.RESET_PIN(1)) ref_dut(.clk(clk),.rst_n(rst_n),.ts0(r[0]),.ts1(r[1]),.ts2(r[2]),.ts3(r[3]),
  .join_go(go),.sf(sf),.y(a),.y_valid(av),.fault(af));
 ot_qwen_tp8_pv_join_col_jsrc #(.JSRC(JSRC),.MUT_LATE(MUT_LATE)) dut(.clk(clk),.rst_n(rst_n),.ts0(d[0]),.ts1(d[1]),.ts2(d[2]),
  .ts3(d[3]),.go_pre(go_pre),.join_go(go),.sf(sf),.y(b),.y_valid(bv),.fault(bf));
 reg[511:0] ay[0:7]; reg avd[0:7];
 integer yerr=0,errors=0,checks=0,valids=0,i,j,k,op,t,gap,x;
 function [31:0] fp(input integer dummy);
  reg[31:0] u; integer e;
  begin u=$urandom; e=110+({$urandom}%31); fp={u[31],e[7:0],u[22:0]}; end
 endfunction
 // select offset (cycle S + n) of pair k, half hf
 function integer nsel(input integer pk,input integer hf);
  case(pk)
   0:nsel=(JSRC==1)?0:0+hf;
   1:nsel=(JSRC==1)?2:3+hf;
   2:nsel=(JSRC==1)?2:4+hf;
   default:nsel=(JSRC==1)?4:7+hf;
  endcase
 endfunction
 // drive the cycle at offset c from the legacy join_go cycle S (c = -1 is the go_pre cycle)
 task drive(input integer c);
  integer pk,w;
  begin
   go_pre=(c==-1); go=(c==0);
   for(pk=0;pk<4;pk=pk+1)begin
    r[pk]=h[pk];
    if(STRICT==0||JSRC==0)d[pk]=h[pk];
    else begin
     for(w=0;w<32;w=w+1)d[pk][32*w+:32]=fp(0);   // finite noise: a wrong select shows in y, not as a NaN fault
     if(c==nsel(pk,0))d[pk][511:0]=h[pk][511:0];
     if(c==nsel(pk,1))d[pk][1023:512]=h[pk][1023:512];
    end
   end
  end
 endtask
 task step;
  integer q;
  begin
   @(negedge clk);
   for(q=7;q>0;q=q-1)begin ay[q]=ay[q-1];avd[q]=avd[q-1];end
   ay[0]=a;avd[0]=av;
   checks=checks+1;
   if(bv!==avd[B])begin errors=errors+1;if(errors<6)$display("MISMATCH y_valid ref(-%0d)=%b dut=%b t=%0t",B,avd[B],bv,$time);end
   if(bv===1'b1&&avd[B]===1'b1)begin
    valids=valids+1;
    if(b!==ay[B])begin yerr=yerr+1;errors=errors+1;if(errors<6)$display("MISMATCH y op=%0d ref=%h dut=%h",op,ay[B][63:0],b[63:0]);end
   end
   if(sf==0&&(bf!==1'b0||af!==1'b0))begin errors=errors+1;if(errors<6)$display("MISMATCH fault ref=%b dut=%b t=%0t",af,bf,$time);end
  end
 endtask
 initial begin
  for(k=0;k<8;k=k+1)begin ay[k]=0;avd[k]=0;end
  for(k=0;k<4;k=k+1)begin h[k]=0;d[k]=0;r[k]=0;end
  repeat(8)@(negedge clk); rst_n=1; repeat(40)@(negedge clk);
  for(k=0;k<8;k=k+1)begin ay[k]=0;avd[k]=0;end
  for(op=0;op<OPS;op=op+1)begin
   for(k=0;k<4;k=k+1)for(j=0;j<32;j=j+1)h[k][32*j+:32]=fp(0);
   if(op%20==0)$display("op %0d errors %0d",op,errors);
   gap=34+({$urandom}%12);
   for(t=-1;t<gap;t=t+1)begin drive(t);step;end
  end
  // sticky bank fault reaches both fault ports
  sf=8'h08; repeat(2)@(negedge clk); sf=0; repeat(4)@(negedge clk);
  checks=checks+1; if(af!==1'b1||bf!==1'b1)begin errors=errors+1;$display("MISMATCH sf fault ref=%b dut=%b",af,bf);end
  if(valids<OPS)begin errors=errors+1;$display("MISMATCH valid observations %0d of %0d",valids,OPS);end
  if(errors)$display("PV_JOIN_JSRC FAIL JSRC=%0d STRICT=%0d MUT_LATE=%0d errors=%0d y_errors=%0d checks=%0d valid=%0d",JSRC,STRICT,MUT_LATE,errors,yerr,checks,valids);
  else $display("PV_JOIN_JSRC PASS JSRC=%0d STRICT=%0d MUT_LATE=%0d extra_cycles=%0d checks=%0d valid=%0d",JSRC,STRICT,MUT_LATE,B,checks,valids);
  $finish;
 end
endmodule
