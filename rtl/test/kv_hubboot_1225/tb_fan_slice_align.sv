// KV-HG 12-25: real sequencer, four Q stores and two fans per side with the plan's delays between them; every attention stack must see the pushed
// data of slice k with beat n.  Delays: P* programme data lane minus the sequencer's own 2, XV* x_v, Q* pop, WE* / EW* slice lanes to the other hub,
// A* aqm, C<stack> / D<stack><slice> depth behind the fan (stack 0 WS, 1 WN, 2 ES, 3 EN).
`timescale 1ns/1ps
module fsa_dl #(parameter W=1,D=0)(input wire ck,input wire [W-1:0] d,output wire [W-1:0] q);
 generate if(D==0) assign q=d; else begin reg [W-1:0] r[0:D-1]; integer i; initial for(i=0;i<D;i=i+1) r[i]=0; always @(posedge ck) begin r[0]<=d; for(i=1;i<D;i=i+1) r[i]<=r[i-1]; end assign q=r[D-1]; end endgenerate endmodule
module tb_fan_slice_align #(parameter PW=0,PE=0,XVW=0,XVE=0,QW=0,QE=0,WE0=0,WE1=0,EW2=0,EW3=0,AW=0,AE=0,C0=0,C1=0,C2=0,C3=0,D00=0,D01=0,D02=0,D03=0,D10=0,D11=0,D12=0,D13=0,D20=0,D21=0,D22=0,D23=0,D30=0,D31=0,D32=0,D33=0)(input wire ck);
 reg [15:0] t=0; reg rst_n=0; always @(posedge ck) begin t<=t+1; rst_n<=t>20; end
 wire req=t==200, lpr=t==180; wire qv=t>=202&&t<234; wire [15:0] bt=t-16'd202;
 function [127:0] w(input [4:0] b,input [1:0] s); w={8{3'd5,b,6'd9,s}}; endfunction
 wire [511:0] xd=qv?{w(bt[4:0],2'd3),w(bt[4:0],2'd2),w(bt[4:0],2'd1),w(bt[4:0],2'd0)}:512'h0;
 wire xv,qp; wire [27:0] fw,fe; wire [32:0] kw,ke; wire [92:0] tk; wire [9:0] kst; wire hs;
 qkd_seq_core_static_s #(.KVN_A0(32),.KP0(36),.LP_WIN(64)) c(.ck(ck),.rst_n(rst_n),.prg_req_v(req),.prg_req_pos(18'd99),.prg_q_v(qv),.prg_q_beat(bt[4:0]),.kvn_word_valid(1'b0),.kvn_word_tag(11'd0),.lp_run(lpr),.lp_layer(6'd3),.lp_ctx_t(14'd100),.svc_h(88'd0),.x_v(xv),.s_qpop(qp),.f_aqm_w(fw),.f_aqm_e(fe),.f_kc_w(kw),.f_kc_e(ke),.f_af_w(2'b0),.f_af_e(2'b0),.hs(hs),.ar_h(8'd0),.hf(1'b0),.tk(tk),.kst(kst));
 wire [255:0] xdw,xde; fsa_dl #(256,PW) a0(ck,xd[255:0],xdw); fsa_dl #(256,PE) a1(ck,xd[511:256],xde);
 wire vw,ve,pw,pe; fsa_dl #(1,XVW) a2(ck,xv,vw); fsa_dl #(1,XVE) a3(ck,xv,ve); fsa_dl #(1,QW) a4(ck,qp,pw); fsa_dl #(1,QE) a5(ck,qp,pe);
 wire [127:0] w0,w1,w2,w3,e0,e1,e2,e3,x0,x1,x2,x3;
 qkd_seq_xs_s s0(ck,rst_n,vw,xdw[127:0],pw,w0,e0); qkd_seq_xs_s s1(ck,rst_n,vw,xdw[255:128],pw,w1,e1);
 qkd_seq_xs_s s2(ck,rst_n,ve,xde[127:0],pe,w2,e2); qkd_seq_xs_s s3(ck,rst_n,ve,xde[255:128],pe,w3,e3);
 fsa_dl #(128,WE0) b0(ck,e0,x0); fsa_dl #(128,WE1) b1(ck,e1,x1); fsa_dl #(128,EW2) b2(ck,w2,x2); fsa_dl #(128,EW3) b3(ck,w3,x3);
 wire [27:0] mw,me; fsa_dl #(28,AW) c0(ck,fw,mw); fsa_dl #(28,AE) c1(ck,fe,me);
 wire [539:0] qw,qe; wire [32:0] k0,k1; wire o0,o1;
 qkd_seq_fan_s fW(ck,rst_n,mw,{x3,x2,w1,w0},33'd0,qw,k0,1'b0,o0); qkd_seq_fan_s fE(ck,rst_n,me,{e3,e2,x1,x0},33'd0,qe,k1,1'b0,o1);
 wire [539:0] a[0:3]; wire [539:0] f[0:3]; assign f[0]=qw; assign f[1]=qw; assign f[2]=qe; assign f[3]=qe;
 fsa_dl #(28,C0) g0(ck,f[0][539:512],a[0][539:512]); fsa_dl #(28,C1) g1(ck,f[1][539:512],a[1][539:512]); fsa_dl #(28,C2) g2(ck,f[2][539:512],a[2][539:512]); fsa_dl #(28,C3) g3(ck,f[3][539:512],a[3][539:512]);
 fsa_dl #(128,D00) h00(ck,f[0][127:0],a[0][127:0]);
 fsa_dl #(128,D01) h01(ck,f[0][255:128],a[0][255:128]);
 fsa_dl #(128,D02) h02(ck,f[0][383:256],a[0][383:256]);
 fsa_dl #(128,D03) h03(ck,f[0][511:384],a[0][511:384]);
 fsa_dl #(128,D10) h10(ck,f[1][127:0],a[1][127:0]);
 fsa_dl #(128,D11) h11(ck,f[1][255:128],a[1][255:128]);
 fsa_dl #(128,D12) h12(ck,f[1][383:256],a[1][383:256]);
 fsa_dl #(128,D13) h13(ck,f[1][511:384],a[1][511:384]);
 fsa_dl #(128,D20) h20(ck,f[2][127:0],a[2][127:0]);
 fsa_dl #(128,D21) h21(ck,f[2][255:128],a[2][255:128]);
 fsa_dl #(128,D22) h22(ck,f[2][383:256],a[2][383:256]);
 fsa_dl #(128,D23) h23(ck,f[2][511:384],a[2][511:384]);
 fsa_dl #(128,D30) h30(ck,f[3][127:0],a[3][127:0]);
 fsa_dl #(128,D31) h31(ck,f[3][255:128],a[3][255:128]);
 fsa_dl #(128,D32) h32(ck,f[3][383:256],a[3][383:256]);
 fsa_dl #(128,D33) h33(ck,f[3][511:384],a[3][511:384]);
 integer n[0:3]; integer ok[0:15]; integer st[0:3]; integer i,j; initial begin for(i=0;i<16;i=i+1) ok[i]=0; for(i=0;i<4;i=i+1) begin n[i]=0; st[i]=0; end end
 always @(posedge ck) begin
  for(j=0;j<4;j=j+1) begin if(a[j][539]) st[j]=t-200; if(a[j][518]) begin n[j]=n[j]+1; for(i=0;i<4;i=i+1) if(a[j][128*i+:128]===w(a[j][516:512],i[1:0])) ok[4*j+i]=ok[4*j+i]+1; end end
  if(t==700) begin for(j=0;j<4;j=j+1) $display("STACK %s beats %0d right %0d %0d %0d %0d start %0d",j==0?"WS":j==1?"WN":j==2?"ES":"EN",n[j],ok[4*j],ok[4*j+1],ok[4*j+2],ok[4*j+3],st[j]); $finish; end end
endmodule
