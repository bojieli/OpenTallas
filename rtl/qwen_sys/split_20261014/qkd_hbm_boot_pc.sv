`timescale 1ns/1ps
// Destructive cold-boot check of one explicitly reserved scratch sector.
// Connect behind the actual static-port arbiter while execution is held reset.
// A credit is command acceptance, never success: only returned read data can
// assert boot_ok. Writes and reads use the controller's ordered static queue.
// KV-PUB-R4 12-03: a die type selects CMPSPLIT=1 with verilog_defines OT_BOOT_CMPSPLIT (no parameter path through the
// slice wrappers); unset = 0.
`ifdef OT_BOOT_PHASED
// KV-PC-HUB 12-05 (opt-in, default OFF): phased boot self-test.  With verilog define OT_BOOT_PHASED the module below
// replaces the single-cycle qkd_hbm_boot_pc above (same ports, same instance name).  The control state (state / phase /
// ok / done / cause / timer / es) only advances on an enable that pulses once every PHN cycles (define OT_BOOT_PHASE_N,
// default 2; owner order 12-03: slow control may run on +1/+2 cycles).  Every endpoint input (start, er[260], er[259],
// er[0] with its UE / mismatch verdict) is captured into a sticky register on its own cycle, so no pulse is lost, and
// the timeout compare is registered; the next-state cone then is state + sticky bits + enable only.
// Result (ok / done / cause and the write / read sequence) equals the default; only the latency in cycles stretches.
// No SDC exception is needed (each term is a plain registered single-cycle path); a true multicycle form is not used.
// OT_BOOT_PHASED_MUT (bench only) skips the second pattern phase and must fail tools/qwen_kv_die/bench_hbm_boot_phased.sh.
`ifdef OT_BOOT_PHASE_N
 `define QKD_BOOT_PHN `OT_BOOT_PHASE_N
`else
 `define QKD_BOOT_PHN 2
`endif
module qkd_hbm_boot_pc #(parameter integer TIMEOUT=20000,MUT=0,CMPSPLIT=0,PHN=`QKD_BOOT_PHN)(
 input wire ck,rst_n,start,input wire[4:0]bank,col,input wire[18:0]row,
 output reg[287:0]es,input wire[260:0]er,
 output wire busy,output reg done,ok,output reg[3:0]cause);
 localparam IDLE=0,WR=1,WAIT_WR=2,RD=3,WAIT_RD=4,FIN=5;
 localparam integer TN=(TIMEOUT+PHN-1)/PHN;
 reg[2:0]state;reg phase;reg[31:0]timer;
 reg[4:0]bank_q,col_q;reg[18:0]row_q;
 reg[7:0]cnt;wire adv=(cnt>=PHN-1);
 reg s_start,s_err,s_wr,s_rd,s_bad,tmo_q;
 wire[255:0]pattern=phase?256'hfedcba9876543210_0011223344556677_8899aabbccddeeff_0123456789abcdef:
                             256'h0123456789abcdef_ffeeddccbbaa9988_7766554433221100_fedcba9876543210;
 wire mismatch=er[256:1]!=pattern;
 assign busy=state!=IDLE&&state!=FIN;
`ifdef OT_BOOT_PHASED_MUT
 localparam LASTPH=0;
`else
 localparam LASTPH=1;
`endif
 always @(posedge ck or negedge rst_n)begin
  if(!rst_n)begin es<=0;state<=IDLE;phase<=0;timer<=0;done<=0;ok<=0;cause<=0;bank_q<=0;col_q<=0;row_q<=0;
   cnt<=0;s_start<=0;s_err<=0;s_wr<=0;s_rd<=0;s_bad<=0;tmo_q<=0;end
  else begin
   es[0]<=0;
   cnt<=adv?8'd0:cnt+8'd1;
   tmo_q<=busy&&timer>=TN;
   if(adv)begin s_start<=0;s_err<=0;s_wr<=0;s_rd<=0;s_bad<=0;end
   if(start)s_start<=1;
   if(er[260])s_err<=1;
   if(er[259])s_wr<=1;
   if(er[0])begin s_rd<=1;s_bad<=er[258]||(mismatch&&MUT==0);end
   if(adv)begin
    if(busy)timer<=timer+1;
    if(busy&&s_err)begin done<=1;ok<=0;cause<=1;state<=FIN;end
    else if(busy&&tmo_q)begin done<=1;ok<=0;cause<=2;state<=FIN;end
    else case(state)
     IDLE,FIN:if(s_start)begin bank_q<=bank;col_q<=col;row_q<=row;state<=WR;phase<=0;timer<=0;done<=0;ok<=0;cause<=0;end
     WR:begin es<={1'b1,1'b1,bank_q,col_q,row_q,pattern,1'b1};state<=WAIT_WR;end
     WAIT_WR:if(s_wr)state<=RD;
     RD:begin es<={1'b0,1'b0,bank_q,col_q,row_q,256'b0,1'b1};state<=WAIT_RD;end
     WAIT_RD:if(s_rd)begin
      if(s_bad)begin done<=1;ok<=0;cause<=3;state<=FIN;end
      else if(phase==LASTPH)begin done<=1;ok<=1;state<=FIN;end
      else begin phase<=1;state<=WR;end
     end
     default:state<=IDLE;
    endcase
   end
  end
 end
endmodule
`else
`ifdef OT_BOOT_CMPSPLIT
 `define QKD_BOOT_CMPSPLIT_DFLT 1
`else
 `define QKD_BOOT_CMPSPLIT_DFLT 0
`endif
module qkd_hbm_boot_pc #(parameter integer TIMEOUT=20000,MUT=0,CMPSPLIT=`QKD_BOOT_CMPSPLIT_DFLT)(
 input wire ck,rst_n,start,input wire[4:0]bank,col,input wire[18:0]row,
 output reg[287:0]es,input wire[260:0]er,
 output wire busy,output reg done,ok,output reg[3:0]cause);
 localparam IDLE=0,WR=1,WAIT_WR=2,RD=3,WAIT_RD=4,FIN=5;
 reg[2:0]state;reg phase;reg[31:0]timer;
 reg[4:0]bank_q,col_q;reg[18:0]row_q;
 wire[255:0]pattern=phase?256'hfedcba9876543210_0011223344556677_8899aabbccddeeff_0123456789abcdef:
                             256'h0123456789abcdef_ffeeddccbbaa9988_7766554433221100_fedcba9876543210;
 // KV-C3PC-R4 12-03 (CMPSPLIT=1, zero cycles): compare the returned data with BOTH fixed patterns and pick the result
 // with the phase bit after the 256-bit reductions, instead of muxing 256 pattern bits by phase in front of them.
 wire mismatch;
 generate if(CMPSPLIT!=0)begin:g_cmpsplit
  (* keep *)wire neq_p0,neq_p1;
  assign neq_p0=er[256:1]!=256'h0123456789abcdef_ffeeddccbbaa9988_7766554433221100_fedcba9876543210;
  assign neq_p1=er[256:1]!=256'hfedcba9876543210_0011223344556677_8899aabbccddeeff_0123456789abcdef;
  assign mismatch=phase?neq_p1:neq_p0;
 end else begin:g_cmpmux
  assign mismatch=er[256:1]!=pattern;
 end endgenerate
 assign busy=state!=IDLE&&state!=FIN;
 always @(posedge ck or negedge rst_n)begin
  if(!rst_n)begin es<=0;state<=IDLE;phase<=0;timer<=0;done<=0;ok<=0;cause<=0;bank_q<=0;col_q<=0;row_q<=0;end
  else begin
   es[0]<=0;
   if(busy)timer<=timer+1;
   if(busy&&er[260])begin done<=1;ok<=0;cause<=1;state<=FIN;end
   else if(busy&&timer>=TIMEOUT)begin done<=1;ok<=0;cause<=2;state<=FIN;end
   else case(state)
    IDLE,FIN:if(start)begin bank_q<=bank;col_q<=col;row_q<=row;state<=WR;phase<=0;timer<=0;done<=0;ok<=0;cause<=0;end
    WR:begin es<={1'b1,1'b1,bank_q,col_q,row_q,pattern,1'b1};state<=WAIT_WR;end
    WAIT_WR:if(er[259])state<=RD;
    RD:begin es<={1'b0,1'b0,bank_q,col_q,row_q,256'b0,1'b1};state<=WAIT_RD;end
    WAIT_RD:if(er[0])begin
     if(er[258]||(mismatch&&MUT==0))begin done<=1;ok<=0;cause<=3;state<=FIN;end
     else if(phase)begin done<=1;ok<=1;state<=FIN;end
     else begin phase<=1;state<=WR;end
    end
    default:state<=IDLE;
   endcase
  end
 end
endmodule
`endif
