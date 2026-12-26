`timescale 1ns/1ps
`default_nettype none
// HEAD boot check of hd_host_w for ID_RECORD=1 (DIE-HEAD-QC 2026-12-25): one layout and one mask for every stage and rank.
//
// Replaces dsdv_hostb_stage_hbc / dsdv_hbc1_loader in HEAD only.  S81 keeps that loader unchanged: there the
// commit date defines the receiver epoch of the dated ring slots.  HEAD runs HOST_FRAMES=1, where nothing reads the
// epoch, the affine book or the active fields; only context_valid and the fault vector are used.
//
// Two differences to the S81 loader:
//  1. The die has no identity of its own.  Stage, rank and clock/reset identity come from the LOAD header and are held
//     until reset; the body has to carry the same stage and rank, the COMMIT the same stage, rank and identity.
//     A complete record set made for another die is therefore accepted: the host has to send each die its own.
//  2. No boot-clock dates.  The three HBC1 records (LOAD header, 512-bit body, COMMIT) are accepted by order inside a
//     window.  The host link is a 3-frames-in-4-clocks gearbox, so an exact arrival clock is not guaranteed.
//     The date fields [289:242] of header and COMMIT are carried by the host tools and not compared here.
//
// Until the context is valid EVERY host-forward frame is claimed and has to be the next record; anything else is a
// sticky fault, which keeps context_valid low until the next reset and reaches the host in the STATUS frame.  After that a record
// with another stage or rank passes unchanged; no other die of the system may carry this die's stage and rank.  The body has no marker:
// the frame after the header is only a candidate, and counts as body when its CRC32C and programme match the header.
// A frame less than 3 clocks after the previous record is a fault too
// (the S81 calendar sends the body 4 and the COMMIT 6 clocks after the record before it, +-1 from the link gearbox).
//
// fault: 0 header malformed                                      1 frame that is no HBC1 LOAD where one is due
//        2 no body inside BODY_WIN      3 body CRC / shape / programme / stage / rank wrong (lost, foreign or corrupted frame)
//        4 COMMIT malformed, not matching the header, or another record in its place
//        5 no COMMIT inside COMMIT_WIN  6 frame too early, own boot record after COMMIT, or job active during boot
//        7 header with an invalid identity (stage above 240 or identity 0)
//
// PRE=1 (HEAD-REBUILD 12-25, hd_host_w after the clock step TT -95.1: l0s_d -> dup -> frame select -> txs_d, 453 ends): the frame decode
// and the comparison `dup` are taken one register earlier from nx_v / nx_p, the inputs of the register that drives ring_i, and kept in
// flops beside it; fw_q is the finished frame select (record && !dup) in 9 copies, one per 64-bit bank of the host frame mux.
// 0 added clocks.  Stage and rank are loaded only while st==IDLE; valid is 0 then and for several clocks after, and dup is used only
// with valid=1, so the comparison one clock earlier never sees an old stage or rank where its result counts.
module ot_s81hd_boot_ctx #(parameter integer BODY_WIN=4000, COMMIT_WIN=4000, PRE=0)(
 input wire ck,rst_n,job_active,
 input wire nx_v,input wire[511:0]nx_p,output wire hf_q,output wire[8:0]fw_q,   // PRE=1 only (else tie 0 / leave open)
 input wire[1103:0]ring_i,output wire[1103:0]local_ring,
 output wire context_valid,output wire[7:0]fault);
 localparam[2:0]IDLE=0,BODY=1,CHECK=2,COMMIT=3,DONE=4;
 wire rn;(* keep_hierarchy="yes" *)ot_reset_sync #(.ASYNC_STAGES(2)) u_reset(.clk(ck),.async_rst_n(rst_n),.sync_rst_n(rn));
 reg[2:0]st;reg[7:0]f;reg valid;reg[11:0]win;reg chk;
 (* keep="true" *)reg[7:0]stage;(* keep="true" *)reg[1:0]rank;(* keep="true" *)reg[63:0]ident;   // from the header, no reset
 wire hv;
 wire[511:0]p=ring_i[532:21];
 // a later boot record of THIS die (magic, version 1, LOAD or COMMIT, own stage and rank).  Records of other dies are
 // ordinary host-forward frames once the context is valid: the host loads the S81 dies through HEAD.
 wire own=p[47:40]==stage&&p[49:48]==rank;
 wire dup;
 generate if(PRE!=0)begin:g_pre
  wire nx_own=nx_p[47:40]==stage&&nx_p[49:48]==rank;
  wire nx_dup=nx_p[31:0]==32'h31434248&&nx_p[35:32]==4'd1&&nx_p[39:37]==3'd0&&nx_own;
  (* keep="true" *)reg hv_r,hf_r;(* keep="true" *)reg dup_r;(* keep="true" *)reg[8:0]fw_r;
  // same reset as the register that drives ring_i
  always@(posedge ck or negedge rst_n)if(!rst_n)begin hv_r<=0;hf_r<=0;fw_r<=0;end
   else begin hv_r<=nx_v;hf_r<=nx_v;fw_r<={9{nx_v&&!nx_dup}};end
  always@(posedge ck)dup_r<=nx_dup;
  assign hv=hv_r;assign dup=dup_r;assign hf_q=hf_r;assign fw_q=fw_r;
  assign local_ring={ring_i[1103:1],fw_r[0]&&valid};
 end else begin:g_direct
  assign hv=ring_i[0]&&ring_i[3:1]==3'd6;
  assign dup=p[31:0]==32'h31434248&&p[35:32]==4'd1&&p[39:37]==3'd0&&own;
  assign hf_q=1'b0;assign fw_q=9'd0;
  assign local_ring={ring_i[1103:1],ring_i[0]&&!(hv&&(!valid||dup))};
 end endgenerate
 // candidate banks; loading them decides nothing
 (* keep="true" *)reg[95:0]expected;(* keep="true" *)reg[511:0]body;
 always@(posedge ck)begin
  if(hv&&st==IDLE)begin expected<={p[241:178],p[113:82]};stage<=p[47:40];rank<=p[49:48];ident<=p[177:114];end
  if(hv&&st==BODY)body<=p;
 end
 // registered compares of the arriving frame (decision one clock later)
 reg fv,magic,ver,op0,op1,is_load,is_commit,rsv,crc_eq,stage_eq,rank_eq,stage_ok,dup_q;reg[7:0]id_eq,id_nz,prog_eq;
 always@(posedge ck)begin :compare
  integer i;
  magic<=p[31:0]==32'h31434248;stage_eq<=p[47:40]==stage;rank_eq<=p[49:48]==rank;stage_ok<=p[47:40]<=8'd240;dup_q<=dup;ver<=p[35:32]==4'd1;
  op0<=p[39:36]==4'd0;op1<=p[39:36]==4'd1;
  is_load<=p[65:50]==16'd0&&p[81:66]==16'd512;is_commit<=p[65:50]==16'd1&&p[81:66]==16'd0;
  rsv<=|p[511:290];crc_eq<=p[113:82]==expected[31:0];
  for(i=0;i<8;i=i+1)begin id_eq[i]<=p[114+8*i+:8]==ident[8*i+:8];id_nz[i]<=|p[114+8*i+:8];prog_eq[i]<=p[178+8*i+:8]==expected[32+8*i+:8];end
 end
 wire common=magic&&ver&&!rsv,c_id_ok=&id_eq;
 wire load_ok=common&&op0&&is_load,commit_ok=common&&op1&&is_commit&&crc_eq&&(&prog_eq)&&stage_eq&&rank_eq&&c_id_ok;
 wire id_ok=stage_ok&&(|id_nz);
 // body: CRC32C over the 512 bits as in the S81 loader, one clock for the XOR trees and one for each compare
 wire[31:0]crc_w;dsdv_hostb_crc512 u_crc(.d(body),.q(crc_w));
 reg[31:0]crc_q;reg crc_ok,shape_ok,b_stage_ok,b_rank_ok;reg[7:0]bprog;
 wire[47:0]ks_capture=body[345:298],prev_input=body[393:346],status_sample=body[441:394],return_send=body[489:442];
 always@(posedge ck)begin :body_compare
  integer i;
  crc_q<=crc_w;crc_ok<=crc_q==expected[31:0];
  for(i=0;i<8;i=i+1)bprog[i]<=body[100+8*i+:8]==expected[32+8*i+:8];
  shape_ok<=body[511:500]==0&&body[281:272]==10'd417&&body[271:260]==12'd16&&body[289:282]==8'd4&&body[297:290]==8'd4&&
   prev_input>ks_capture&&status_sample<return_send&&return_send<prev_input;
  b_stage_ok<=body[497:490]==stage;b_rank_ok<=body[499:498]==rank;
 end
 wire body_ok=crc_ok&&shape_ok&&(&bprog)&&b_stage_ok&&b_rank_ok;
 reg[7:0]f_n;reg valid_n;reg[2:0]st_n;
 always@*begin
  f_n=f;valid_n=valid;st_n=st;
  if(!valid&&hv&&(fv||(st==CHECK&&!chk)))f_n[6]=1'b1;
  if(st!=IDLE&&!valid&&job_active)f_n[6]=1'b1;
  case(st)
   IDLE:if(fv)begin
     if(!(magic&&op0))f_n[1]=1'b1;else if(!load_ok)f_n[0]=1'b1;else if(!id_ok)f_n[7]=1'b1;
     if(job_active)f_n[6]=1'b1;
     st_n=BODY;
    end
   BODY:if(fv)st_n=CHECK;else if(win==12'(BODY_WIN))f_n[2]=1'b1;
   CHECK:if(chk)begin st_n=COMMIT;if(!body_ok)f_n[3]=1'b1;end
   COMMIT:if(fv)begin
     st_n=DONE;if(!commit_ok)f_n[4]=1'b1;else if(f_n==0)valid_n=1'b1;
    end else if(win==12'(COMMIT_WIN))f_n[5]=1'b1;
   default:if(valid&&fv&&dup_q)f_n[6]=1'b1;
  endcase
  // a sticky fault stops the sequence: no later record can complete it
  if(f!=0)begin st_n=st;valid_n=valid;end
 end
 always@(posedge ck or negedge rn)
  if(!rn)begin st<=IDLE;f<=0;valid<=0;fv<=0;win<=0;chk<=0;end
  else begin
   st<=st_n;f<=f_n;valid<=valid_n;fv<=hv;
   chk<=st==CHECK&&!chk;
   if(st!=st_n)win<=0;else if(!(&win))win<=win+1'b1;
  end
 // context_valid is its own flop, equal to valid && fault==0 on the same edge (as in the S81 loader)
 (* keep_hierarchy="yes" *)dsdv_hbc_ctx_copy #(.ID(0)) u_ctx(.ck(ck),.rst_n(rst_n),.d(valid_n&&f_n==0),.q(context_valid));
 assign fault=f;
endmodule
`default_nettype wire
