`timescale 1ns/1ps
// CONG-ARCH KV-JSRC 12-04 (default off; no existing module edited, nothing instantiates these yet; equivalence PENDING at
// the die/calendar level).  Source-side operand select for the P.V column join (ot_qwen_tp8_pv_join_t).
//
// ot_qwen_tp8_pv_join_t takes 4 x 1,024 b (one per bank pair) but reads only ONE pair per cycle: operands (tb0,tb1) at
// join age 0, (tb2,tb3) at age 1, (tb4,tb5) at 2, (tb6,tb7) at 3.  The pair tree sums are registers that hold from the
// last tree commit to the next token, so the select can sit at the source: each pair gates its word onto a registered
// OR-bus.  Two chains, one from each side of the join: far pair station -> near pair station -> join pin (the core ORs
// the two chain ends at its input flops).  Chain A = pairs 0 (far), 1 (near); chain B = pairs 2 (far), 3 (near).
//
// JSRC 0: today's join (4 x 1,024 b, join_go).
// JSRC 1: W = 1,024 per chain end (one pair per cycle); join internal schedule unchanged; y 1 cycle later.
// JSRC 2: W = 512 per chain end (one operand per cycle); L5 issues at ages 1,3,5,7 (J_OUT 3L+3 -> 3L+7); y 5 cycles later.
// go_pre = join_go one cycle EARLY (S - 1, S = the cycle legacy join_go is high).  The control tile's FLAG_D must grow
// by the same 1 / 5 cycles (column flags and y return later); not part of this file.
module ot_qwen_tp8_pv_join_col_jsrc #(parameter integer JSRC=0, MUT_LATE=0)(
 input wire clk,rst_n,
 input wire[1023:0] ts0,ts1,ts2,ts3,   // pair (bank 2k, bank 2k+1) tree sums, as ot_qwen_tp8_pv_join_t
 input wire go_pre,                    // JSRC 1/2
 input wire join_go,                   // JSRC 0
 input wire[7:0] sf,
 output wire[511:0] y,output wire y_valid,output wire fault
);
 generate if(JSRC==0)begin:g_legacy
  ot_qwen_tp8_pv_join_t #(.J_LAT(7),.RESET_PIN(1)) u_join(.clk(clk),.rst_n(rst_n),.ts0(ts0),.ts1(ts1),.ts2(ts2),.ts3(ts3),
   .join_go(join_go),.sf(sf),.y(y),.y_valid(y_valid),.fault(fault));
 end else begin:g_src
  localparam integer W=(JSRC==1)?1024:512;
  // select offsets n (select flop high in cycle S + n), pairs 0..3: {lo, hi}
  localparam integer N0L=0,N0H=(JSRC==1)?0:1;
  localparam integer N1L=(JSRC==1)?2:3,N1H=(JSRC==1)?2:4;
  localparam integer N2L=(JSRC==1)?2:4,N2H=(JSRC==1)?2:5;
  localparam integer N3L=(JSRC==1)?4:7,N3H=(JSRC==1)?4:8;
  wire[8:0] pre;wire go_q;
  ot_qwen_tp8_pv_jsrc_seq u_seq(.clk(clk),.rst_n(rst_n),.go_pre(go_pre),.pre(pre),.join_go_q(go_q));
  wire pre2l,pre2h;
  if(MUT_LATE!=0)begin:g_mut                 // bench negative control: pair 2 selected one cycle late
   reg l,h;
   always @(posedge clk)begin l<=pre[N2L];h<=pre[N2H];end
   assign pre2l=l;assign pre2h=h;
  end else begin:g_nom
   assign pre2l=pre[N2L];assign pre2h=pre[N2H];
  end
  wire[W-1:0] q0,q1,q2,q3;
  ot_qwen_tp8_pv_jsrc_tap #(.W(W)) u_tap0(.clk(clk),.rst_n(rst_n),.ts(ts0),.pre_lo(pre[N0L]),.pre_hi(pre[N0H]),.bin({W{1'b0}}),.bout(q0));
  ot_qwen_tp8_pv_jsrc_tap #(.W(W)) u_tap1(.clk(clk),.rst_n(rst_n),.ts(ts1),.pre_lo(pre[N1L]),.pre_hi(pre[N1H]),.bin(q0),.bout(q1));
  ot_qwen_tp8_pv_jsrc_tap #(.W(W)) u_tap2(.clk(clk),.rst_n(rst_n),.ts(ts2),.pre_lo(pre2l),.pre_hi(pre2h),.bin({W{1'b0}}),.bout(q2));
  ot_qwen_tp8_pv_jsrc_tap #(.W(W)) u_tap3(.clk(clk),.rst_n(rst_n),.ts(ts3),.pre_lo(pre[N3L]),.pre_hi(pre[N3H]),.bin(q2),.bout(q3));
  ot_qwen_tp8_pv_join_src_t #(.W(W),.J_LAT(7),.RESET_PIN(1)) u_join(.clk(clk),.rst_n(rst_n),.tsa(q1),.tsb(q3),
   .join_go(go_q),.sf(sf),.y(y),.y_valid(y_valid),.fault(fault));
 end endgenerate
endmodule

// Static select sequencer: pre[n] is high one cycle before the select flops of offset n.
module ot_qwen_tp8_pv_jsrc_seq(
 input wire clk,rst_n,go_pre,
 output wire[8:0] pre,output wire join_go_q
);
 reg[7:0] sr;
 always @(posedge clk or negedge rst_n)if(!rst_n)sr<=8'd0;else sr<={sr[6:0],go_pre};
 assign pre={sr,go_pre};
 assign join_go_q=sr[1];
endmodule

// One bus station beside a pair: gate the pair's registered word (W = 1,024: both banks on pre_lo; W = 512: bank 2k on
// pre_lo, bank 2k+1 on pre_hi), OR it onto the incoming chain, register.  One kept select copy per 64 bus bits.
module ot_qwen_tp8_pv_jsrc_tap #(parameter integer W=1024)(
 input wire clk,rst_n,
 input wire[1023:0] ts,input wire pre_lo,pre_hi,
 input wire[W-1:0] bin,
 output reg[W-1:0] bout
);
 generate if(W!=1024 && W!=512)begin:g_bad ot_qwen_tp8_pv_jsrc_tap_W_must_be_1024_or_512 u_trap(); end endgenerate
 wire[W-1:0] nxt;
 genvar c;
 generate for(c=0;c<W/64;c=c+1)begin:g_c
  if(W==1024)begin:g_pair
   (* keep = "true", dont_touch = "true" *) reg s;
   always @(posedge clk or negedge rst_n)if(!rst_n)s<=1'b0;else s<=pre_lo;
   assign nxt[64*c+:64]=bin[64*c+:64]|({64{s}}&ts[64*c+:64]);
  end else begin:g_half
   (* keep = "true", dont_touch = "true" *) reg sl,sh;
   always @(posedge clk or negedge rst_n)if(!rst_n)begin sl<=1'b0;sh<=1'b0;end else begin sl<=pre_lo;sh<=pre_hi;end
   assign nxt[64*c+:64]=bin[64*c+:64]|({64{sl}}&ts[64*c+:64])|({64{sh}}&ts[512+64*c+:64]);
  end
 end endgenerate
 always @(posedge clk)bout<=nxt;
endmodule

// ot_qwen_tp8_pv_join_t with a W-bit operand port per chain end (same adder set, node registers, slots and output).
module ot_qwen_tp8_pv_join_src_t #(parameter integer W=1024, J_LAT=7, RESET_PIN=1)(
 input wire clk,rst_n,input wire[W-1:0] tsa,tsb,
 input wire join_go,input wire[7:0] sf,
 (* keep = "true" *) output reg[511:0] y,output reg y_valid,output reg fault
);
 wire local_rst_n;
 generate if(RESET_PIN)begin:g_reset_pin
  (* keep *)reg rst_q;
  always @(posedge clk)rst_q<=rst_n;
  assign local_rst_n=rst_q;
 end else begin:g_reset_legacy
  assign local_rst_n=rst_n;
 end endgenerate
 localparam integer SER=(W==512)?1:0;
 localparam integer J_OUT=SER?3*J_LAT+7:3*J_LAT+3;
 localparam integer A60=SER?J_LAT+3:J_LAT+1;       // L6_0 issue
 localparam integer A61=SER?J_LAT+7:J_LAT+3;       // L6_1 issue
 localparam integer A70=SER?2*J_LAT+7:2*J_LAT+3;   // L7 issue
 localparam integer WX0=SER?J_LAT+1:J_LAT;         // xr <= L5_0
 localparam integer WX1=SER?J_LAT+5:J_LAT+2;       // xr <= L5_2
 localparam integer WY=SER?2*J_LAT+3:2*J_LAT+1;    // yr <= L6_0
 reg[W-1:0] t_r;reg go_r;reg[7:0] sf_r;
 always @(posedge clk)t_r<=tsa|tsb;                // the two chain ends are never non-zero together
 always @(posedge clk or negedge local_rst_n)if(!local_rst_n)begin go_r<=0;sf_r<=0;end else begin go_r<=join_go;sf_r<=sf;end
 reg jrun;reg[4:0] jage;reg[511:0] xr,yr;wire[511:0] ja,jb;
 wire[511:0] jy;wire[15:0] jv;wire[31:0] jerr;
 wire nrun=go_r?1'b1:(jrun&&jage!=5'(J_OUT));
 wire[4:0] nage=go_r?5'd0:(jrun?jage+5'd1:jage);
 reg nt,nx,ny;                                     // next slot: L5 (port operands), L6 (xr,jy), L7 (yr,jy)
 always @*begin
  nt=1'b0;nx=1'b0;ny=1'b0;
  if(nrun)begin
   nt=SER?(nage<5'd8&&nage[0]):(nage<5'd4);
   nx=(nage==5'(A60))||(nage==5'(A61));
   ny=(nage==5'(A70));
  end
 end
 wire[511:0] opa,opb;
 generate if(W==512)begin:g_ser
  (* keep = "true", dont_touch = "true" *) reg[15:0] hold_we;
  reg[511:0] hold;
  integer i;
  always @(posedge clk or negedge local_rst_n)
   if(!local_rst_n)hold_we<=16'd0;else hold_we<={16{nrun&&nage<5'd8&&!nage[0]}};
  always @(posedge clk)for(i=0;i<16;i=i+1)if(hold_we[i])hold[32*i+:32]<=t_r[32*i+:32];
  assign opa=hold;assign opb=t_r[511:0];
 end else begin:g_par
  assign opa=t_r[511:0];assign opb=t_r[W-1:W-512];
 end endgenerate
 wire[15:0] jissue;
 genvar g;
 generate for(g=0;g<16;g=g+1)begin:g_join
  (* keep = "true", dont_touch = "true" *) reg iss,sat,sax,say,sbt,sbj;
  always @(posedge clk or negedge local_rst_n)
   if(!local_rst_n)begin iss<=0;sat<=0;sax<=0;say<=0;sbt<=0;sbj<=0;end
   else begin iss<=nt||nx||ny;sat<=nt;sax<=nx;say<=ny;sbt<=nt;sbj<=nx||ny;end
  assign jissue[g]=iss;
  assign ja[32*g+:32]=({32{sat}}&opa[32*g+:32])|({32{sax}}&xr[32*g+:32])|({32{say}}&yr[32*g+:32]);
  assign jb[32*g+:32]=({32{sbt}}&opb[32*g+:32])|({32{sbj}}&jy[32*g+:32]);
  ot_hdc_fp32_add_lat #(.LAT(J_LAT),.DRST(0)) u_add(.clk(clk),.rst_n(local_rst_n),.valid_in(jissue[g]),
   .a(ja[32*g+:32]),.b(jb[32*g+:32]),.y(jy[32*g+:32]),.err(jerr[2*g+:2]),.valid_out(jv[g]));
 end endgenerate
 // adder results: L5 at issue + J_LAT, L6 at A60/A61 + J_LAT, L7 at J_OUT
 wire jexp=jrun&&(jage==J_LAT+(SER?1:0)||jage==J_LAT+(SER?3:1)||jage==J_LAT+(SER?5:2)||jage==J_LAT+(SER?7:3)||
                  jage==A60+J_LAT||jage==A61+J_LAT||jage==J_OUT);
 wire bad=(|sf_r)||(jv!={16{jexp}})||(jexp&&(|jerr))||(go_r&&jrun);
 (* keep = "true", dont_touch = "true" *) reg[511:0] y_hold;
 (* keep = "true", dont_touch = "true" *) reg fault_hold;
 always @(posedge clk or negedge local_rst_n)begin
  if(!local_rst_n)begin jrun<=0;jage<=0;y_valid<=0;fault<=0;fault_hold<=0;end
  else begin
   if(bad)fault_hold<=1;
   fault<=fault_hold|bad;
   y_valid<=jrun&&jage==J_OUT;
   if(go_r)begin jrun<=1;jage<=0;end
   else if(jrun)begin jage<=jage+1'b1;if(jage==J_OUT)jrun<=0;end
  end
 end
 always @(posedge clk)begin
  if(jrun&&jage==WX0)xr<=jy;
  if(jrun&&jage==WX1)xr<=jy;
  if(jrun&&jage==WY)yr<=jy;
  if(jrun&&jage==J_OUT)y_hold<=jy;
  y<=(jrun&&jage==J_OUT)?jy:y_hold;
 end
endmodule
