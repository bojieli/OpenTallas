`timescale 1ns/1ps
// qfd_sf_rx_pre (S81-RTL-MAIN 2026-12-25): the terms of the system face's record checks that depend on the received word alone.
// Combinational.  The face registers them on the same edge as the word (rx_payload__ot_q), from the register before it, so
// pre == f(word) in every cycle and no cycle is added.  Used by the face wrapper (OT_QC_GS_REC / OT_QC_GS_EMB) and, as the binding of
// rx_pre, by tools/qwen_split/record32/prove_rewrite.py --derived.
//   pre[0] kind-13 BEGIN  record, all fields good (qfd_program_auth_rx)
//   pre[1] kind-13 AUTH   record, all fields good
//   pre[2] kind-12 CONTEXT record, all record-only fields good (qfd_host_native_context_rx; the installed image is compared later)
//   pre[3] embedding: reserved bits [523:513] set      pre[4] embedding: not a row header
module qfd_sf_rx_pre(input wire[547:0]rx,output wire[4:0]pre);
 wire com=rx[547:543]==5'd0 && rx[542:539]==4'd13 && rx[538:533]==6'd63 && rx[516:512]==5'd0;
 assign pre[0]=com && rx[1:0]==2'd1 && rx[12:2]==11'd1024 && rx[16:13]==4'd8 && ~|rx[511:17];
 assign pre[1]=com && rx[1:0]==2'd2 && ~|rx[511:66];
 assign pre[2]=rx[547:543]==5'd0 && rx[542:539]==4'd12 && rx[538:533]==6'd63 && rx[516:512]==5'd0 && ~|rx[511:142] &&
               rx[42:37]==6'd0 && rx[5:0]==6'd0 && rx[36:19]<18'd151936 && rx[532:517]==rx[58:43];
 assign pre[3]=|rx[523:513];
 assign pre[4]=!(~|rx[511:48] && ~|rx[31:16] && rx[529:524]==6'd0);
endmodule
// rx_img of the record port (OT_RECORD_PRE): the received context record names the installed image.
module qfd_sf_rx_img(input wire[547:0]rx,input wire[15:0]epoch,input wire[63:0]digest,output wire img);
 assign img=rx[141:62]=={digest,epoch};
endmodule
