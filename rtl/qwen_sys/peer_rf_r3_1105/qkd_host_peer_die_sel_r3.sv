`timescale 1ns/1ps
`ifdef OT_KV_PEER_DIEID
// The die number of the KV package, for the peer chain. die_id is a static strap: it is sampled into die_q after
// reset and then held (the mechanism of qkd_host_hc_station role). Everything a rank 1..7 die takes from its codec
// instead of its (idle) coordinator is selected here, so the hub logic around the chain is the same on all dies.
// The selection follows qkd_host_rank_integrated (RANK!=0). Die 0 sees the coordinator unchanged.
module qkd_host_peer_die_sel_r3(
 input wire ck,por_n,
 input wire[2:0]die_id,
 output wire[2:0]die_rank,output reg die_bypass,output wire die_hold,
 // hub -> coordinator (closed on ranks 1..7)
 input wire token_request_valid,token_grant_ready,engine_result_v,
 output wire co_token_request_valid,co_token_grant_ready,co_engine_result_v,
 // coordinator -> hub
 input wire co_token_request_ready,co_token_grant_valid,input wire[15:0]co_token_grant_epoch,
 input wire[17:0]co_token_grant_token,co_token_grant_position,input wire[1:0]co_token_grant_gen,
 input wire[58:0]co_token_grant_tag,input wire co_allocated_valid,co_allocated_delivered,co_identity_fault,co_recovery_complete,
 // codec
 input wire allocated_valid_c,allocated_delivered_c,input wire[15:0]allocated_epoch_c,
 input wire[17:0]allocated_token_c,allocated_position_c,input wire[1:0]allocated_gen_c,
 input wire codec_fault,codec_recovery_clear,
 // to the hub
 output wire token_request_ready,token_grant_valid,output wire[15:0]token_grant_epoch,
 output wire[17:0]token_grant_token,token_grant_position,output wire[1:0]token_grant_gen,
 output wire[58:0]token_grant_tag,output wire allocated_valid,allocated_delivered,identity_fault,recovery_complete);
 reg[2:0]die_q;reg sampled,ready_q;
 always @(posedge ck or negedge por_n)begin
  if(!por_n)begin die_q<=0;sampled<=0;ready_q<=0;die_bypass<=0;end
  else begin
   if(!sampled)begin die_q<=die_id;sampled<=1;end
   else if(!ready_q)begin die_bypass<=die_q!=0;ready_q<=1;end
  end
 end
 assign die_rank=die_q;assign die_hold=!ready_q;
 wire b=die_bypass;
 assign co_token_request_valid=token_request_valid&&!b;
 assign co_token_grant_ready=token_grant_ready&&!b;
 assign co_engine_result_v=engine_result_v&&!b;
 assign token_request_ready=b?allocated_valid_c:co_token_request_ready;
 assign token_grant_valid=b?(allocated_valid_c&&!allocated_delivered_c):co_token_grant_valid;
 assign token_grant_epoch=b?allocated_epoch_c:co_token_grant_epoch;
 assign token_grant_token=b?allocated_token_c:co_token_grant_token;
 assign token_grant_position=b?allocated_position_c:co_token_grant_position;
 assign token_grant_gen=b?allocated_gen_c:co_token_grant_gen;
 assign token_grant_tag=b?{allocated_epoch_c,6'd0,allocated_token_c,allocated_position_c[12:0],6'd0}:co_token_grant_tag;
 assign allocated_valid=b?allocated_valid_c:co_allocated_valid;
 assign allocated_delivered=b?allocated_delivered_c:co_allocated_delivered;
 assign identity_fault=b?codec_fault:co_identity_fault;
 assign recovery_complete=b?codec_recovery_clear:co_recovery_complete;
endmodule
`endif
