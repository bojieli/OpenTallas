`timescale 1ns/1ps
// Physical production boundary: one1043-bit UCIe plus three597-bit SerDes
// frames, actual1GHzFDI and1.2GHzcore roots plus two 200MHz gearbox block
// roots (r10: no direct core<->FDI path; every crossing integer 6:1 or 5:1).
// No duplicate external P/R pins.
// The shared parent internally retains its diagnosticP/R rawports; their RX
// inputs are compile-time dead in SIX_FIVE mode, not functionalchannels.
// All acceptancefaults aggregate without changing the fixed schedule.
module qfd_collective_static_io_production #(
 // OT_UCIE_RELAY: the share's 2 sender + 1 receiver stages add 3 cycles to the UCIe link, so the built calendar is PU 23 / LU 56
 // (the parent's $error check and the coll_core calendar follow these).  Same values as before with the define off.
 parameter integer PU=
`ifdef OT_UCIE_RELAY
  23,
`else
  20,
`endif
 parameter integer PS=339,LU=
`ifdef OT_UCIE_RELAY
  56,
`else
  53,
`endif
 parameter integer LS=376,RU=5,RS0=0,RS1=0,RS2=5,
 parameter integer SAFE=0,PLAND=0,PLD=2,PLK=1,UP_SYNC=0,
 parameter integer TOK_REG=0,LX0=0,LX1=0,LX2=0   // TOKEN-XDIE-QTP8 opt-in pass-through (see qfd_collective_static_io)
)(
 input wire  clk,
 input wire  clk_pfold0,
 input wire  clk_pfold1,
 input wire  clk_pfold2,
 input wire  clk_pfold3,
 input wire  clk_xfold0,
 input wire  clk_xfold1,
 input wire  clk_xfold2,
 input wire  clk_xfold3,
 input wire  clk_pring0,
 input wire  clk_pring1,
 input wire  clk_sring0,
 input wire  clk_sring1,
 input wire  clk_sring2,
 input wire  clk_sring3,
 input wire  clk_sring4,
 input wire  clk_rring0,
 input wire  clk_rring1,
 input wire  rst_n,
 input wire [1:0] pkg_s,
 input wire  die_ps,
 input wire  cmd_v,
 input wire  cmd_mode,
 input wire [15:0] cmd_words,
 input wire [31:0] cmd_tag,
 input wire  in_valid,
 input wire [511:0] in_data,
 input wire  in_last,
 input wire  in_mode,
 input wire [31:0] in_tag,
 output wire  out_valid,
 output wire [511:0] out_data,
 output wire  out_last,
 output wire [2:0] out_rank,
 output wire  out_err,
 output wire  fault,
 output wire [4:0] fault_code,
 output wire  cmd_free,
 // Eleven physical roots per face: cal core/link, TXw/TXr,RXw/RXr,
 // codec control and four SRAM banks. Index0=P,1=R,2..4=SerDes0..2.
 input wire[54:0]face_ck,
 input wire[((2*(2*RU+RS0+RS1+RS2)>0)?2*(2*RU+RS0+RS1+RS2):1)-1:0]relay_ck,
 input wire ucie_up,input wire[2:0]serdes_up,serdes_rx_valid,
 input wire[3*597-1:0]serdes_rx,
 output wire[2:0]serdes_tx_valid,output wire[3*597-1:0]serdes_tx,
 output wire[19:0]transport_cdc_fault,output wire[4:0]transport_abort,
 input wire gearbox_core_ck,fdi_ck,fdi_rx_ck,input wire[1:0]blk_ck,input wire shared_rx_valid,input wire[1042:0]shared_rx,
 output wire shared_tx_valid,output wire[1042:0]shared_tx,output wire shared_fault,
 output wire[39:0]transport_fault_cause
);
 wire collective_fault;wire[4:0]raw_txv;wire[5*597-1:0]raw_tx;
 assign serdes_tx_valid=raw_txv[4:2];assign serdes_tx=raw_tx[2*597+:3*597];
 assign fault=collective_fault|shared_fault|(|transport_cdc_fault)|(|transport_abort);
 qfd_collective_static_io #(.PU(PU),.PS(PS),.LU(LU),.LS(LS),.RU(RU),.RS0(RS0),.RS1(RS1),.RS2(RS2),.SHARED_UCIE(1),.SIX_FIVE(1),.TOK_REG(TOK_REG),.LX0(LX0),.LX1(LX1),.LX2(LX2),.SAFE(SAFE),.PLAND(PLAND),.PLD(PLD),.PLK(PLK),.UP_SYNC(UP_SYNC))u_io(
 .clk(clk),
 .clk_pfold0(clk_pfold0),
 .clk_pfold1(clk_pfold1),
 .clk_pfold2(clk_pfold2),
 .clk_pfold3(clk_pfold3),
 .clk_xfold0(clk_xfold0),
 .clk_xfold1(clk_xfold1),
 .clk_xfold2(clk_xfold2),
 .clk_xfold3(clk_xfold3),
 .clk_pring0(clk_pring0),
 .clk_pring1(clk_pring1),
 .clk_sring0(clk_sring0),
 .clk_sring1(clk_sring1),
 .clk_sring2(clk_sring2),
 .clk_sring3(clk_sring3),
 .clk_sring4(clk_sring4),
 .clk_rring0(clk_rring0),
 .clk_rring1(clk_rring1),
 .rst_n(rst_n),
 .pkg_s(pkg_s),
 .die_ps(die_ps),
 .cmd_v(cmd_v),
 .cmd_mode(cmd_mode),
 .cmd_words(cmd_words),
 .cmd_tag(cmd_tag),
 .in_valid(in_valid),
 .in_data(in_data),
 .in_last(in_last),
 .in_mode(in_mode),
 .in_tag(in_tag),
 .out_valid(out_valid),
 .out_data(out_data),
 .out_last(out_last),
 .out_rank(out_rank),
 .out_err(out_err),
 .fault_code(fault_code),
 .cmd_free(cmd_free),
 .face_ck(face_ck),
 .relay_ck(relay_ck),
 .transport_cdc_fault(transport_cdc_fault),
 .transport_abort(transport_abort),
 .gearbox_core_ck(gearbox_core_ck),.fdi_rx_ck(fdi_rx_ck),.blk_ck(blk_ck),.fdi_ck(fdi_ck),
 .shared_rx_valid(shared_rx_valid),
 .shared_rx(shared_rx),
 .shared_tx_valid(shared_tx_valid),
 .shared_tx(shared_tx),
 .shared_fault(shared_fault),
 .transport_fault_cause(transport_fault_cause),
 .fault(collective_fault),
 .phy_up({serdes_up,{2{ucie_up}}}),
 .phy_rx_valid({serdes_rx_valid,2'b00}),
 .phy_rx({serdes_rx,1194'b0}),
 .phy_tx_valid(raw_txv),
 .phy_tx(raw_tx));
endmodule
