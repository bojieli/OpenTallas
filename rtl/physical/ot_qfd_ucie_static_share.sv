`timescale 1ns/1ps
// One actual TP8 1043-bit physical FDI frame per link edge. Entire P597 or
// R565 CRC frame occupies low bits; unused bits are zero, with no truncation.
// Compiler reserves both streams against one capacity. RX chooses its type
// exclusively from the receiver's compiled calendar. No arbiter/ready/retry.
// This combinational boundary adds no storage stage; codec pins are registered.
// RXW (QC-P4 10-23, COORD R7): received FDI width.  1043 = the raw PHY frame (default).  597 = behind the SIX_FIVE
// gearbox, whose RX frame is 597 b: the 446 upper bits do not exist, so they are no port (as built they were a literal 0).
module qfd_ucie_static_share #(parameter integer RXW = 1043, parameter integer RELAY_TX = 2, parameter integer RELAY_RX = 1)(   // RELAY_*: stages, OT_UCIE_RELAY only
 input wire clk,rst_n,input wire[1:0]tx_slot,tx_valid,
`ifdef OT_UCIE_TIMING
 input wire[18:0]tx_sel_r,   // kept copies of tx_slot[1], same edge (plan key leaf_input_copies): copy k selects bits 32k +: 32
`endif
 input wire[596:0]p_frame,input wire[564:0]r_frame,
 input wire[1:0]rx_slot,input wire phy_rx_valid,input wire[RXW-1:0]phy_rx,
 output wire phy_tx_valid,output wire[1042:0]phy_tx,
 output wire[1:0]rx_valid,output wire[1161:0]rx_frames,output reg fault);
 // OT_UCIE_RELAY (12-26, off by default): register ranks on the frame-side inputs, so the long pin-to-gearbox crossings of the
 // placed block (bin register -> gearbox txp/txp5 874 um, gearbox rx_frame -> bout register 728 um) get relays on the way:
 // RELAY_TX stages on every sender input (frames, slot, valid, select copies together, so they stay aligned) and RELAY_RX
 // stages on phy_rx / phy_rx_valid.  A frame reaches the far codec RELAY_TX + RELAY_RX clk edges later: the face calendar's
 // PHY (PU) grows by that (ot_qfd_collective_static_io passes the same numbers and checks PU).  rx_slot is NOT registered: it
 // is the face's rx_expect_v, one signal for this check and for the codec, and both see the frame after the RELAY_RX edges.
 wire[1:0]tx_slot_i,tx_valid_i,rx_slot_i;wire phy_rx_valid_i;wire[596:0]p_frame_i;wire[564:0]r_frame_i;wire[RXW-1:0]phy_rx_i;
`ifdef OT_UCIE_TIMING
 wire[18:0]tx_sel_r_i;
`endif
`ifdef OT_UCIE_RELAY
 initial if(RELAY_TX<1 || RELAY_RX<1)$error("qfd_ucie_static_share RELAY_TX and RELAY_RX must be 1 or more");
 wire[596:0]p_t[0:RELAY_TX];wire[564:0]r_t[0:RELAY_TX];wire[1:0]slot_t[0:RELAY_TX],valid_t[0:RELAY_TX];
 assign p_t[0]=p_frame,r_t[0]=r_frame,slot_t[0]=tx_slot,valid_t[0]=tx_valid;
 for(genvar i=0;i<RELAY_TX;i=i+1)begin:g_tx
  (* keep *)reg[596:0]p_frame_q;(* keep *)reg[564:0]r_frame_q;reg[1:0]tx_slot_q,tx_valid_q;
  always @(posedge clk)begin p_frame_q<=p_t[i];r_frame_q<=r_t[i];end   // data: no reset
  always @(posedge clk or negedge rst_n)
   if(!rst_n)begin tx_slot_q<=0;tx_valid_q<=0;end else begin tx_slot_q<=slot_t[i];tx_valid_q<=valid_t[i];end
  assign p_t[i+1]=p_frame_q,r_t[i+1]=r_frame_q,slot_t[i+1]=tx_slot_q,valid_t[i+1]=tx_valid_q;
 end
 wire[RXW-1:0]rx_t[0:RELAY_RX];wire rxv_t[0:RELAY_RX];
 assign rx_t[0]=phy_rx,rxv_t[0]=phy_rx_valid;
 for(genvar i=0;i<RELAY_RX;i=i+1)begin:g_rx
  (* keep *)reg[RXW-1:0]phy_rx_q;reg phy_rx_valid_q;
  always @(posedge clk)phy_rx_q<=rx_t[i];
  always @(posedge clk or negedge rst_n)if(!rst_n)phy_rx_valid_q<=0;else phy_rx_valid_q<=rxv_t[i];
  assign rx_t[i+1]=phy_rx_q,rxv_t[i+1]=phy_rx_valid_q;
 end
 assign p_frame_i=p_t[RELAY_TX],tx_slot_i=slot_t[RELAY_TX],tx_valid_i=valid_t[RELAY_TX];
`ifdef OT_UCIE_SHARE_MUT_RELAY_SKIP
 assign r_frame_i=r_t[RELAY_TX-1];  // mutant: the R frame skips one stage
`else
 assign r_frame_i=r_t[RELAY_TX];
`endif
 assign phy_rx_i=rx_t[RELAY_RX],phy_rx_valid_i=rxv_t[RELAY_RX];
`ifdef OT_UCIE_SHARE_MUT_RELAY_SLOTREG
 (* keep *)reg[1:0]rx_slot_q;       // mutant: the receive slot registered too (PR 1862's first form): share and codec then need
 always @(posedge clk or negedge rst_n)if(!rst_n)rx_slot_q<=0;else rx_slot_q<=rx_slot;   // different rx_expect dates
 assign rx_slot_i=rx_slot_q;
`else
 assign rx_slot_i=rx_slot;
`endif
`ifdef OT_UCIE_TIMING
 wire[18:0]sel_t[0:RELAY_TX];assign sel_t[0]=tx_sel_r;
 for(genvar i=0;i<RELAY_TX;i=i+1)begin:g_txs_sel
  (* keep *)reg[18:0]tx_sel_q;always @(posedge clk)tx_sel_q<=sel_t[i];assign sel_t[i+1]=tx_sel_q;
 end
`ifdef OT_UCIE_SHARE_MUT_RELAY_SEL
 assign tx_sel_r_i=tx_sel_r;        // mutant: the select copies are not delayed with the frames
`else
 assign tx_sel_r_i=sel_t[RELAY_TX];
`endif
`endif
`else
 assign tx_slot_i=tx_slot,tx_valid_i=tx_valid,rx_slot_i=rx_slot,phy_rx_valid_i=phy_rx_valid;
 assign p_frame_i=p_frame,r_frame_i=r_frame,phy_rx_i=phy_rx;
`ifdef OT_UCIE_TIMING
 assign tx_sel_r_i=tx_sel_r;
`endif
`endif
 assign phy_tx_valid=|tx_slot_i;
`ifdef OT_UCIE_SHARE_MUT_VALID_SELECT
 wire select_r=tx_valid_i[1];
`else
 wire select_r=tx_slot_i[1];
`endif
`ifdef OT_UCIE_TIMING
 // OT_UCIE_TIMING (12-26, off by default): one register drove 597 multiplexer bits over 750 um (-272 ps in the placed block)
 wire[607:0]tx_r={43'b0,r_frame_i},tx_p={11'b0,p_frame_i};wire[607:0]tx_m;
 for(genvar k=0;k<19;k=k+1)begin:g_sel assign tx_m[32*k+:32]=tx_sel_r_i[k]?tx_r[32*k+:32]:tx_p[32*k+:32];end
 assign phy_tx={446'b0,tx_m[596:0]};
`else
 assign phy_tx=select_r?{478'b0,r_frame_i}:{446'b0,p_frame_i};
`endif
`ifdef OT_UCIE_SHARE_MUT_RX_TYPE
 assign rx_frames={phy_rx_i[596:32],phy_rx_i[596:0]};
`else
 assign rx_frames={phy_rx_i[564:0],phy_rx_i[596:0]};
`endif
 assign rx_valid=rx_slot_i & {2{phy_rx_valid_i}};
 // bits above the R565 / P597 frame must be zero (frame-type check); a 597-b receiver has no bits above P597
 wire rx_hi_r,rx_hi_p;
 if(RXW>597)begin:g_rx_hi assign rx_hi_r=|phy_rx_i[RXW-1:565];assign rx_hi_p=|phy_rx_i[RXW-1:597];end
 else begin:g_rx_597 assign rx_hi_r=|phy_rx_i[596:565];assign rx_hi_p=1'b0;end
 initial if(RXW!=1043 && RXW!=597)$error("qfd_ucie_static_share RXW must be 1043 or 597");
`ifdef OT_UCIE_TIMING
 // the same checks one edge later from registers beside the logic (sticky), and every select copy against the slot bit
 reg f_slot,f_rx,ck_v;reg[18:0]sel_q;reg slot_q;
 always @(posedge clk)begin sel_q<=tx_sel_r_i;slot_q<=tx_slot_i[1];end
 always @(posedge clk or negedge rst_n)
 if(!rst_n)begin f_slot<=0;f_rx<=0;ck_v<=0;fault<=0;end
 else begin
  ck_v<=1;
  f_slot<=(tx_slot_i==2'b11)||(rx_slot_i==2'b11)||(tx_valid_i!==tx_slot_i);
  f_rx<=(phy_rx_valid_i!==(|rx_slot_i))||(phy_rx_valid_i && ((rx_slot_i[1] && rx_hi_r)||(!rx_slot_i[1] && rx_hi_p)));
  if(f_slot||f_rx||(ck_v && sel_q!={19{slot_q}}))fault<=1;
 end
`else
 always @(posedge clk or negedge rst_n)
 if(!rst_n)fault<=0;else if((tx_slot_i==2'b11)||(rx_slot_i==2'b11)||
 (tx_valid_i!==tx_slot_i)||(phy_rx_valid_i!==( |rx_slot_i))||
 (phy_rx_valid_i && ((rx_slot_i[1] && rx_hi_r)||(!rx_slot_i[1] && rx_hi_p))))fault<=1;
`endif
endmodule
