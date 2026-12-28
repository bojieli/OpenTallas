`timescale 1ns/1ps
// RD-KV-PV 2026-12-27: ot_qwen_tp8_pv_wide_pair with the V / e words of every V port sent as beats over the shared link
// (rtl/common/ot_rd_link.sv, static calendar) and LINK_R relay stages, deserialised at the column pins, and the control
// tile ot_qwen_tp8_pv_wide_ctl_tbf_ii at II = BEATS.  Without OT_RD_SLICE the links are wires and II = 1.
// cfg_fia = request-to-arrival age at the column pins: the caller adds BEATS + 2 + LINK_R when sliced.
// MUTL (bench only): 1 = one link data bit of port 2 inverted, 2 = one beat of port 1 lost, 3 = MUT 6 of the ctl.
module ot_qwen_tp8_pv_wide_pair_rd #(
 parameter integer PAIR=0, parameter integer BEATS=2, parameter integer LINK_R=3, parameter integer MUTL=0
)(
 input wire clk,rst_n,start,input wire[7:0] cfg_fia,input wire[32:0] col_clk,input wire[13:0] context_len,input wire[15:0] epoch,
 input wire[7:0] in_valid,input wire[8191:0] in_v,input wire[511:0] in_e,input wire[111:0] in_t,input wire[127:0] in_epoch,
 output wire[7:0] req_valid,output wire[111:0] req_t,
 output wire out_valid,output wire[16383:0] out_leaf,output wire[15:0] out_epoch,
 output wire fault,output wire busy,output wire[15:0] out_age
);
 localparam integer II=`OT_RD_NE(BEATS), LW=`OT_RD_LW(1088,BEATS);
 localparam integer LAT=(II==1)?0:II+2+LINK_R;
 wire[8191:0] lv; wire[511:0] le; wire[7:0] lvalid, ftx, frx;
 genvar q;
 generate for(q=0;q<8;q=q+1)begin:g_link
  wire txv,txs,rxv,rxs,rdy,ov,cr0,cr1; wire[LW-1:0] txd,rxd,txm; wire[1087:0] od;
  ot_rd_ser #(.W(1088),.N(BEATS),.CRD(0)) u_ser(.clk(clk),.rst(!rst_n),.in_valid(in_valid[q]),.in_ready(rdy),
   .in_data({in_e[64*q+:64],in_v[1024*q+:1024]}),.tx_valid(txv),.tx_sof(txs),.tx_data(txd),.crd_ret(1'b1),.fault(ftx[q]));
  assign txm=(MUTL==1&&q==2)?(txd^LW'(128)):txd;
  reg lost=0; wire drop=(MUTL==2&&q==1&&txv&&!txs&&!lost); always @(posedge clk)if(drop)lost<=1;
  if(II==1||LINK_R==0)begin:g_nr assign rxv=txv&&!drop; assign rxs=txs; assign rxd=txm; end
  else begin:g_r
   ot_rd_relay #(.LW(LW),.R(LINK_R)) u_rl(.clk(clk),.rst(!rst_n),.i_valid(txv&&!drop),.i_sof(txs),.i_data(txm),
    .o_valid(rxv),.o_sof(rxs),.o_data(rxd),.i_crd(1'b0),.o_crd(cr0));
  end
  ot_rd_des #(.W(1088),.N(BEATS),.CRD(0)) u_des(.clk(clk),.rst(!rst_n),.rx_valid(rxv),.rx_sof(rxs),.rx_data(rxd),
   .crd_ret(cr1),.out_valid(ov),.out_ready(1'b1),.out_data(od),.fault(frx[q]));
  assign lv[1024*q+:1024]=od[1023:0]; assign le[64*q+:64]=od[1087:1024]; assign lvalid[q]=ov;
 end endgenerate
 // arrival identity side bits travel as plain wires: same delay as the link
 wire[111:0] lt; wire[127:0] lep;
 generate if(LAT==0)begin:g_d0 assign lt=in_t; assign lep=in_epoch; end
 else begin:g_d
  reg[239:0] dl[0:LAT-1]; integer i;
  always @(posedge clk)begin dl[0]<={in_epoch,in_t}; for(i=1;i<LAT;i=i+1)dl[i]<=dl[i-1]; end
  assign {lep,lt}=dl[LAT-1];
 end endgenerate
 wire[59:0] cmd;wire[31:0] cf,cv;wire ctl_fault;
 ot_qwen_tp8_pv_wide_ctl_tbf_ii #(.II(II),.MUT(MUTL==3?6:0)) u_ctl(.clk(col_clk[32]),.rst_n(rst_n),.cfg_fia(cfg_fia),
  .pair_id(1'(PAIR)),.start(start),.context_len(context_len),.epoch(epoch),.in_valid(lvalid),.in_t(lt),.in_epoch(lep),
  .req_valid(req_valid),.req_t(req_t),.cmd(cmd),.col_valid(cv),.col_fault(cf),
  .out_epoch(out_epoch),.fault(ctl_fault),.busy(busy),.out_age(out_age));
 assign out_valid=cv[0];
 genvar s;
 generate for(s=0;s<32;s=s+1)begin:g_col
  localparam integer H=s/8,GS=s%8;
  wire[1023:0] v;wire[127:0] e;
  genvar k;
  for(k=0;k<8;k=k+1)begin:g_port
   assign v[128*k+:128]=lv[1024*k+128*GS+:128];
   assign e[16*k+:16]=le[64*k+16*H+:16];
  end
  ot_qwen_tp8_pv_col  u_col(.clk(col_clk[s]),.rst_n(rst_n),.pv(v),.pe(e),.cmd(cmd),
   .y(out_leaf[512*s+:512]),.y_valid(cv[s]),.fault(cf[s]));
 end endgenerate
 assign fault=ctl_fault|(|ftx)|(|frx);
endmodule
