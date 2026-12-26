`timescale 1ns/1ps
// Production per-face transport. Only PHY frame pins leave the digital RTL.
// Each root is explicit: calendar core/link; TX CDC write/read; RX CDC
// write/read; codec controller plus four SRAM banks. Related roots must retain
// the measured mesochronous phase used by the compiler. This wrapper adds no
// stage beyond the source-bound calendar/CDC/codec composition.
// TOK_REG (Q-DIE11-COLL 10-18, opt-in, default 0 = byte-identical behaviour): one core-side pin register per face
// input (tx_slot/tx_valid/tx_data/peer_slot on cal_ck) and a cal_ck register on the cdc_fault output, so every face
// pin has exactly one capture/launch root and the CDC roots tx_wck/tx_rck/rx_wck/rx_rck and codec_ck[1..4] clock only
// their hard children (static CDC channels, codec banks): hardened face cluster qfd_coll_face_*.  The
// calendar's crossing delays are shortened by the same one edge (KC-1, L-1), so every compiled slot, the CDC
// read/write slots, the PHY frame and rx_valid keep their exact cycles (tb_coll_static_face: latency L).
// QC-TIMING-COLL 12-01: OT_QFD_FACE_TCOPY (0-cycle fanout copies: CDC pointers PTRREP, bank hit flags HITREP,
// written-map ABREP) and OT_QFD_FACE_RXPIPE (receive CRC compare one stage later: data cycles unchanged, CRC fault
// report +1 cycle) are the physical-recipe defaults of TCOPY / RXPIPE; unset = identical logic.
`ifdef OT_QFD_FACE_TCOPY
 `define OT_QFD_FACE_TCOPY_D 1
`else
 `define OT_QFD_FACE_TCOPY_D 0
`endif
`ifdef OT_QFD_FACE_RXPIPE
 `define OT_QFD_FACE_RXPIPE_D 1
`else
 `define OT_QFD_FACE_RXPIPE_D 0
`endif
module qfd_coll_static_face #(
 parameter integer FW=546, PHY=339, L=376, R=0, PEER_R=R, KC=4, KW=2,
 parameter integer PW=FW+51, TOK_REG=0, SAFE=0,
 // PLAND (QW-COLLIO2 10-21, default 0 = byte-identical): codec PHY pins in their own clock region (codec_phy_ck, a
 // second entry of the codec0 die clock) landed to the codec core region by mesochronous rings (ot_coll_phy_land.sv,
 // depth PLD, offset PLK). TX +1+PLK edges, RX +PLK edges: the calendar below consumes them exactly; the caller's L
 // must be the original L + 1 + 2*PLK (S1: 378 -> 381 at PLD2/PLK1). Needs SAFE=1.
 PLAND=0, PLD=2, PLK=1, UP_SYNC=0, REPLAY_FAST_B2_BIT=-1,
 parameter integer TCOPY=`OT_QFD_FACE_TCOPY_D, RXPIPE=`OT_QFD_FACE_RXPIPE_D
)(
 input wire cal_ck,cal_lck,tx_wck,tx_rck,rx_wck,rx_rck,
 input wire [4:0] codec_ck,input wire codec_phy_ck,input wire rst_n,
 input wire tx_slot,peer_slot,input wire tx_valid,input wire[FW-1:0]tx_data,
 output wire rx_valid,output wire[FW-1:0]rx_data,
 input wire phy_up,phy_rx_valid,input wire[PW-1:0]phy_rx,
 output wire phy_tx_valid,output wire[PW-1:0]phy_tx,
 output wire phy_tx_slot,phy_rx_slot,
 output wire[3:0]cdc_fault,output wire epoch_abort,output wire[7:0]fault_cause
);
 wire tx_slot_i,peer_slot_i,tx_valid_i;wire[FW-1:0]tx_data_i;wire[3:0]cdc_fault_i;
 if(TOK_REG)begin:g_tok_reg
  reg ts_q,tv_q,ps_q;reg[FW-1:0]td_q;reg[3:0]cf_q;
  always @(posedge cal_ck)begin ts_q<=tx_slot;tv_q<=tx_valid;td_q<=tx_data;ps_q<=peer_slot;end
  always @(posedge cal_ck)cf_q<=cdc_fault_i;
  assign {tx_slot_i,tx_valid_i,tx_data_i,peer_slot_i}={ts_q,tv_q,td_q,ps_q};assign cdc_fault=cf_q;
 end else begin:g_tok_direct
  assign {tx_slot_i,tx_valid_i,tx_data_i,peer_slot_i}={tx_slot,tx_valid,tx_data,peer_slot};assign cdc_fault=cdc_fault_i;
 end
 initial if(TOK_REG && KC<2)$error("qfd_coll_static_face TOK_REG needs KC>=2");
 wire rs_c,rs_l;
 wire[2:0]rs_core;wire[5:0]rs_link;
 if(SAFE)begin:g_safe_reset
  // Kept local copies release at the original two-edge depth, not one
  // common 400-load reset output followed by extra startup cycles.
  // QW-COLLIO 10-20: rs_core[2] now feeds the RX core counters, +2 link copies so no copy drives >32 reset pins (native census 33/40).
  ot_qwen_slot_reset_copies #(.COPIES(3))u_core(.clk(cal_ck),.rst_n(rst_n),.released(rs_core));
  ot_qwen_slot_reset_copies #(.COPIES(6))u_link(.clk(cal_lck),.rst_n(rst_n),.released(rs_link));
 end else begin:g_original_reset
`ifdef OT_COLL_FACE_RST3
  wire rs_c_2; ot_reset_sync u_rc(.clk(cal_ck),.async_rst_n(rst_n),.sync_rst_n(rs_c_2));
  ot_coll_rst_third u_rc3(.clk(cal_ck),.d(rs_c_2),.q(rs_c));
`else
  ot_reset_sync u_rc(.clk(cal_ck),.async_rst_n(rst_n),.sync_rst_n(rs_c));
`endif
`ifdef OT_COLL_FACE_RST3
  wire rs_l_2; ot_reset_sync u_rl(.clk(cal_lck),.async_rst_n(rst_n),.sync_rst_n(rs_l_2));
  ot_coll_rst_third u_rl3(.clk(cal_lck),.d(rs_l_2),.q(rs_l));
`else
  ot_reset_sync u_rl(.clk(cal_lck),.async_rst_n(rst_n),.sync_rst_n(rs_l));
`endif
  assign rs_core={3{rs_c}};assign rs_link={6{rs_l}};
 end
 reg[1:0] ec;reg epoch_begin;
 always @(posedge cal_lck or negedge rs_link[2])
 if(!rs_link[2])begin ec<=0;epoch_begin<=0;end else begin
 if(ec!=3)ec<=ec+1'b1;epoch_begin<=(ec==1);end
 localparam integer PTX = PLAND ? 1+PLK : 0;   // extra TX edges controller -> PHY pin
 localparam integer PRX = PLAND ? PLK : 0;     // extra RX edges PHY pin -> controller
 initial if(PLAND && !SAFE)$error("qfd_coll_static_face PLAND needs SAFE=1");
 wire tws,twsver,trs,trsver,wr_v,rd_v,rxe,rws,rwv,rrs,rrv;
 wire[5:0]twa,tra,wr_slot,rd_slot,rx_slot,rwa,rra;
 ot_coll_lcal_tx #(.KC(KC-TOK_REG),.KW(KW),.SAFE_RING(SAFE),.LAND_CORE(SAFE)) u_txcal(
 .clk(cal_ck),.lck(cal_lck),.rs_c(rs_core[0]),.rs_l(rs_link[0]),.rs_l2(rs_link[4]),.slot(tx_slot_i),
 .w_slot(tws),.w_addr(twa),.w_version(twsver),.r_slot(trs),.r_addr(tra),.r_version(trsver),
 .wr_v(wr_v),.wr_slot(wr_slot),.rd_v(rd_v),.rd_slot(rd_slot));
 ot_coll_lcal_rx #(.KC(KC-TOK_REG),.KW(KW),.PHY(PHY+PTX),.L(L-TOK_REG),.R(R),.PEER_R(PEER_R),.SAFE_RING(SAFE),.LAND_CORE(SAFE),.WX(PRX))u_rxcal(
 .clk(cal_ck),.lck(cal_lck),.rs_c(rs_core[1]),.rs_l(rs_link[1]),.rs_c2(rs_core[2]),.rs_l2(rs_link[5]),.exp(peer_slot_i),
 .rx_expect_v(rxe),.rx_expect_slot(rx_slot),.w_slot(rws),.w_addr(rwa),.w_version(rwv),
 .r_slot(rrs),.r_addr(rra),.r_version(rrv));
 // Expected PHY ownership comes only from compiled calendar reads, never
 // from observed producer/codec validity. Matches actual codec TX3 boundary.
 if(SAFE)begin:g_safe_phy_slots
  ot_coll_dly1 #(.N(4+PTX),.SAFE_RING(1))u_slots(.clk(cal_lck),.rs_n(rs_link[3]),.d(rd_v),.q(phy_tx_slot));
 end else begin:g_original_phy_slots
  reg[3:0]phy_slots;
  always @(posedge cal_lck or negedge rs_link[3])
  if(!rs_link[3])phy_slots<=0;else if(epoch_begin)phy_slots<=0;else phy_slots<={phy_slots[2:0],rd_v};
  assign phy_tx_slot=phy_slots[3];
 end
 assign phy_rx_slot=rxe;
 wire tx_observed,codec_valid;wire[FW-1:0]tx_word,codec_data;
 wire[545:0]tx_full,rx_full;
 assign tx_word=tx_full[FW-1:0];assign rx_data=rx_full[FW-1:0];
 // Source-identical storage to qfd_io_xfifo_static: R514 pads its high32
 // storage bits, retaining the same546-bit physical CDC master and latency.
 initial if(PLAND && (TCOPY||RXPIPE))$error("qfd_coll_static_face: TCOPY / RXPIPE are PLAND=0 forms");
 qfd_static_ch546 #(.PTRREP(TCOPY)) u_tx(.wck(tx_wck),.rck(tx_rck),.rst_n(rst_n),
 .w_slot(tws),.w_addr(twa),.w_version(twsver),.i_valid(tx_valid_i),.i_data({{(546-FW){1'b0}},tx_data_i}),
 .r_slot(trs),.r_addr(tra),.r_version(trsver),.o_valid(tx_observed),.o_data(tx_full),.w_fault(cdc_fault_i[0]),.r_fault(cdc_fault_i[1]));
 qfd_static_ch546 #(.PTRREP(TCOPY)) u_rx(.wck(rx_wck),.rck(rx_rck),.rst_n(rst_n),
 .w_slot(rws),.w_addr(rwa),.w_version(rwv),.i_valid(codec_valid),.i_data({{(546-FW){1'b0}},codec_data}),
 .r_slot(rrs),.r_addr(rra),.r_version(rrv),.o_valid(rx_valid),.o_data(rx_full),.w_fault(cdc_fault_i[2]),.r_fault(cdc_fault_i[3]));
 initial if(FW!=546 && FW!=514)$error("collectiveface546/514only");
 if(PLAND)begin:g_codec_pl
 ot_qwen_static_slot_link_pl #(.FW(FW),.CW(32),.SAFE(SAFE),.LD(PLD),.LK(PLK),.UP_SYNC(UP_SYNC))u_codec(.ck(codec_ck),.phy_ck(codec_phy_ck),.rst_n(rst_n),
 .epoch_begin(epoch_begin),.epoch(8'h01),.wr_v(wr_v),.wr_observed_v(tx_observed),.wr_slot(wr_slot),.wr_flit(tx_word),
 .rd_v(rd_v),.rd_slot(rd_slot),.rx_expect_v(rxe),.rx_expect_slot(rx_slot),
 .p_tx_up(phy_up),.p_tx_v(phy_tx_valid),.p_tx_flit(phy_tx),.p_rx_v(phy_rx_valid),.p_rx_flit(phy_rx),
 .rx_v(codec_valid),.rx_flit(codec_data),.epoch_abort(epoch_abort),.fault_cause(fault_cause));
 end else begin:g_codec
 ot_qwen_static_slot_link #(.FW(FW),.CW(32),.SAFE(SAFE),.UP_SYNC(UP_SYNC),
 .REPLAY_FAST_B2_BIT(REPLAY_FAST_B2_BIT),.RXPIPE(RXPIPE),.ABREP(TCOPY&&!SAFE),.HITREP(TCOPY?35:0))u_codec(.ck(codec_ck),.rst_n(rst_n),
 .epoch_begin(epoch_begin),.epoch(8'h01),.wr_v(wr_v),.wr_observed_v(tx_observed),.wr_slot(wr_slot),.wr_flit(tx_word),
 .rd_v(rd_v),.rd_slot(rd_slot),.rx_expect_v(rxe),.rx_expect_slot(rx_slot),
 .p_tx_up(phy_up),.p_tx_v(phy_tx_valid),.p_tx_flit(phy_tx),.p_rx_v(phy_rx_valid),.p_rx_flit(phy_rx),
 .rx_v(codec_valid),.rx_flit(codec_data),.epoch_abort(epoch_abort),.fault_cause(fault_cause));
 end
endmodule
