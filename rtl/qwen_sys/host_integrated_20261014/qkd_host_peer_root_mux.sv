`timescale 1ns/1ps
// HOST0 owns the singleton. Local rank0 events stay on chip. Physical HOST0
// class9 RX carries only upstream native ranks1..7; downstream packets for
// those ranks leave the same real HOST0 FDI. No C++ peer aggregation.
module qkd_host_peer_root_mux(
 input wire ck,por_n,
`ifdef OT_KV_PEER_DIEID
 // die_bypass (registered, static): this die is rank 1..7, so its own codec is the only user of the link.
 // die_hold: the rank is not sampled yet, nothing moves.
 input wire die_bypass,die_hold,
`endif
 input wire physical_rx_valid,input wire[511:0]physical_rx_data,output wire physical_rx_ready,
 output reg physical_tx_valid,output reg[511:0]physical_tx_data,input wire physical_tx_ready,
 input wire local_tx_valid,input wire[511:0]local_tx_data,output wire local_tx_ready,
 output wire local_rx_valid,output wire[511:0]local_rx_data,input wire local_rx_ready,
 output reg[7:0]coordinator_rx_valid,output reg[4095:0]coordinator_rx_data,input wire[7:0]coordinator_rx_ready,
 input wire[7:0]coordinator_tx_valid,input wire[4095:0]coordinator_tx_data,output reg[7:0]coordinator_tx_ready,
 output reg fault);
 wire[2:0]source=physical_rx_data[10:8];
 wire shape=!physical_rx_data[7]&&physical_rx_data[13:11]==0&&source!=0;
`ifdef OT_KV_PEER_DIEID
 // bypass receive register: link queue -> flop -> codec (no longer path through the coordinator)
 reg brx_v;reg[511:0]brx_data;
 assign physical_rx_ready=!fault&&!die_hold&&(die_bypass?(!brx_v||local_rx_ready):(shape?coordinator_rx_ready[source]:1'b1));
 assign local_tx_ready=!fault&&!die_hold&&(die_bypass?!physical_tx_valid:coordinator_rx_ready[0]);
 assign local_rx_valid=!fault&&!die_hold&&(die_bypass?brx_v:coordinator_tx_valid[0]);
 assign local_rx_data=die_bypass?brx_data:coordinator_tx_data[0+:512];
`else
 assign physical_rx_ready=!fault&&(shape?coordinator_rx_ready[source]:1'b1);
 assign local_tx_ready=coordinator_rx_ready[0]&&!fault;
 assign local_rx_valid=coordinator_tx_valid[0]&&!fault;
 assign local_rx_data=coordinator_tx_data[0+:512];
`endif
 reg[2:0]rr;integer chosen;
 always @*begin
  coordinator_rx_valid=0;coordinator_rx_data=0;coordinator_tx_ready=0;chosen=-1;
  coordinator_rx_valid[0]=local_tx_valid&&!fault;coordinator_rx_data[0+:512]=local_tx_data;
  for(integer r=1;r<8;r=r+1)begin
   coordinator_rx_valid[r]=physical_rx_valid&&shape&&source==3'(r)&&!fault;
   coordinator_rx_data[r*512+:512]=physical_rx_data;
  end
  coordinator_tx_ready[0]=local_rx_ready&&!fault;
  for(integer n=6;n>=0;n=n-1)begin
   if(coordinator_tx_valid[1+(int'(rr)+n)%7])chosen=1+(int'(rr)+n)%7;
  end
  if(!physical_tx_valid&&chosen>=0&&!fault)coordinator_tx_ready[chosen]=1;
`ifdef OT_KV_PEER_DIEID
  if(die_bypass||die_hold)begin coordinator_rx_valid=0;coordinator_tx_ready=0;chosen=-1;end
`endif
 end
 always @(posedge ck or negedge por_n)begin
  if(!por_n)begin rr<=0;physical_tx_valid<=0;physical_tx_data<=0;fault<=0;
`ifdef OT_KV_PEER_DIEID
   brx_v<=0;brx_data<=0;
`endif
  end
  else begin
`ifdef OT_KV_PEER_DIEID
   // ranks 1..7: frames come from HOST0 (not the upstream shape); the codec checks source, destination and sequence
   if(physical_rx_valid&&physical_rx_ready&&!shape&&!die_bypass)fault<=1;
   if(brx_v&&local_rx_ready)brx_v<=0;
   if(die_bypass&&physical_rx_valid&&physical_rx_ready)begin brx_v<=1;brx_data<=physical_rx_data;end
   if(die_bypass&&local_tx_valid&&local_tx_ready)begin physical_tx_valid<=1;physical_tx_data<=local_tx_data;end
`else
   if(physical_rx_valid&&physical_rx_ready&&!shape)fault<=1;
`endif
   if(physical_tx_valid&&physical_tx_ready)physical_tx_valid<=0;
   if(!physical_tx_valid&&chosen>=0&&!fault)begin
    if(coordinator_tx_data[chosen*512+8+:3]!=0||coordinator_tx_data[chosen*512+11+:3]!=3'(chosen)||!coordinator_tx_data[chosen*512+7])fault<=1;
    else begin physical_tx_valid<=1;physical_tx_data<=coordinator_tx_data[chosen*512+:512];rr<=3'(chosen%7);end
   end
  end
 end
endmodule
`ifdef OT_KV_PEER_DIEID
// The die number of the KV package, for the peer chain. die_id is a static strap: it is sampled into die_q after
// reset and then held (the mechanism of qkd_host_hc_station role). Everything a rank 1..7 die takes from its codec
// instead of its (idle) coordinator is selected here, so the hub logic around the chain is the same on all dies.
// The selection follows qkd_host_rank_integrated (RANK!=0). Die 0 sees the coordinator unchanged.
module qkd_host_peer_die_sel(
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
