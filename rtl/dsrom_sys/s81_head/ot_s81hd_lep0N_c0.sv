`timescale 1ns/1ps
`default_nettype none
// LEP0N-EAST-SPLIT-1 option A, C0 HOIST (opt-in; selected only by a plan that names these modules; no existing module,
// file or parameter default changes).
// The East type is cut into piece R (rings rg0 / rg3) and piece H (hub u_core + u_io).  In the unsplit form the coll0
// stages g_c0i / g_c0o sit inside u_core (ot_s81hd_lep0N_hub), so a cut would add seam ranks to coll0 in both directions.
// Hoisted form, two content rows instead of the one u_core:
//   u_c0   ot_s81hd_lep0N_c0         the same two ot_s81hd_lep_pipe instances (same names g_c0i / g_c0o, same widths,
//                                    same COL0 stages: 0 added or removed cycles), placeable in piece R beside rg0
//   u_core ot_s81hd_lep0N_noidx_hubx ot_s81hd_lep0N_noidx_hubc without the four coll0 ports (the binder allows no
//                                    unbound or tied port), hub COL0 = 0 (no stage, no coll0 reset-fan leaf)
// Reset: the two control bits of g_c0i take a LOCAL ot_rst_fan of the hub fan's depth RFAN from the piece rst_n (the
// ot_s81hd_lep0N_rgnl form): same release edge as every hub leaf, no reset leaf crosses the R | H seam.  g_c0o is data
// only (WC 0: no reset flop).
// u_core's RFPL map must be re-indexed for the removed leaves: tools/s81_head/head_lep_rfan_remap.py.
// Needs ot_s81hd_lep_pipe with the RV / rst_nv ports (RST-FAN-1) and ot_s81hd_lep0N_hub (ot_s81hd_lep0N_parts.sv), i.e.
// the HEAD W14a source set; see tools/s81_head/head_lep_c0hoist_bench.sh for the pinned list.
// Bench mutants only: OT_S81HD_LEPK_MUT_C0BIT (payload bit coll_o[300] skips its stages) and
// OT_S81HD_LEPK_MUT_C0HOIST=<n> (n extra stages on both hoisted legs).
module ot_s81hd_lep0N_c0 #(parameter integer COL0=2, parameter integer RFAN=5)(
 input wire ck,rst_n,
 input wire[513:0]coll_i,output wire[513:0]coll_ix,    // die coll0 input -> COL0 stages -> pair 0 (u_rg0.coll_i)
 input wire[511:0]coll_ox,output wire[511:0]coll_o     // pair 0 (u_rg0.coll_o) -> COL0 stages -> die coll0 output
);
`ifdef OT_S81HD_LEPK_MUT_C0HOIST
 localparam integer N=COL0+`OT_S81HD_LEPK_MUT_C0HOIST;  // MUTANT: extra stages in the hoisted coll0 path
`else
 localparam integer N=COL0;
`endif
`ifdef OT_S81HD_LEPK_MUT_C0BIT
 localparam integer C0MB=300;                          // MUTANT: payload bit coll_o[300] skips its stages
`else
 localparam integer C0MB=-1;
`endif
 localparam integer NL=(N>0)?N:1, RV=(RFAN>0)?1:0;
 wire[NL-1:0]rl;
 generate if(RFAN>0 && N>0)begin:g_rfan
  ot_rst_fan #(.LEAVES(NL),.LEVELS(RFAN),.N1(1),.N2(1),.N3(1))u_lfan(.clk(ck),.rst_n_in(rst_n),.rst_n(rl));
 end else begin:g_rfan0
  assign rl={NL{rst_n}};
 end endgenerate
 // {live, fault} are control (reset), data reset-free
 ot_s81hd_lep_pipe #(.W(514),.WC(2),.N(N),.RV(RV))g_c0i(.ck(ck),.rst_n(rst_n),.rst_nv(rl),
  .d({coll_i[511:0],coll_i[513:512]}),.q({coll_ix[511:0],coll_ix[513:512]}));
 ot_s81hd_lep_pipe #(.W(512),.WC(0),.N(N),.MUTBIT(C0MB))g_c0o(.ck(ck),.rst_n(rst_n),.rst_nv({NL{rst_n}}),
  .d(coll_ox),.q(coll_o));
endmodule

// content u_core of the hoisted form: whole-net ports only, as ot_s81hd_lep0N_noidx_hubc minus coll_i0 / coll_o0 /
// c0i_x / c0o_x.  The inner instance stays u (ot_s81hd_lep0N_hub), so every hub hierarchical path is unchanged.
module ot_s81hd_lep0N_noidx_hubx #(parameter[15:0]RXA=16'h0000,parameter[3:0]CH_B=4'b1111,parameter integer PAIR=0,
 parameter[15:0]KTX=16'h0000,parameter[15:0]KRX=16'h0000,parameter[15:0]TXI=16'h0000,parameter[15:0]KTR=KTX,
 parameter integer PIN=0,parameter integer POUT=0,parameter integer PLW=0,parameter integer RXH=0,parameter integer KCRED=12,
 parameter integer RFAN=0,parameter integer RFN1=1,parameter integer RFN2=1,parameter integer RFMX=0,
 parameter[1023:0]RFPL=1024'd0,parameter[511:0]RFPM=512'd0,parameter integer RFN3=1,parameter[511:0]RFPQ=512'd0,
 parameter integer RTG=0,parameter integer RTR=1,parameter[1023:0]RTGS=1024'd0,parameter[255:0]RTRM=256'd0)(
 input wire ck,rst_n,
 output wire[10:0]lw_o,
 output wire[PIN+POUT-1:0]io_rs,                               // {pout_rst, pin_rst} io stage reset leaves
 input wire[1149:0]pin_x,output wire[1136:0]pout_x,            // {lepk, unit, lepf} from / {lepk, ctrl, fault} to u_io
 // lane i: h2r = {tx_wd, tx_pg, tx_psh, rkir, rkrx}, rs = {k_rst, tx_rst, tx_rt} reset leaves, r2h = {rkid, rkf, rkiv, tx_ovf}
 output wire[573:0]h2r0,output wire[122:0]rs0,input wire[557:0]r2h0,
 output wire[573:0]h2r1,input wire[557:0]r2h1,
 output wire[573:0]h2r2,input wire[557:0]r2h2,
 output wire[573:0]h2r3,output wire[122:0]rs3,input wire[557:0]r2h3
);
 wire[PIN-1:0]pin_rst;wire[POUT-1:0]pout_rst;wire[1103:0]lepk_ix,lepk_ox;wire[44:0]unit_ix;wire lepf_ix,fault_ox;
 wire[31:0]ctrl_ox;wire[3:0]tx_rt,tx_psh,tx_ovf,rkiv,rkir,rkrx;wire[4*106-1:0]tx_rst;wire[4*18-1:0]tx_pg;
 wire[4*553-1:0]tx_wd,rkid;wire[4*16-1:0]k_rst;wire[4*3-1:0]rkf;
 assign io_rs={pout_rst,pin_rst};assign {lepk_ix,unit_ix,lepf_ix}=pin_x;assign pout_x={lepk_ox,ctrl_ox,fault_ox};
 assign h2r0={tx_wd[553*0+:553],tx_pg[18*0+:18],tx_psh[0],rkir[0],rkrx[0]};
 assign rs0={k_rst[16*0+:16],tx_rst[106*0+:106],tx_rt[0]};
 assign {rkid[553*0+:553],rkf[3*0+:3],rkiv[0],tx_ovf[0]}=r2h0;
 assign h2r1={tx_wd[553*1+:553],tx_pg[18*1+:18],tx_psh[1],rkir[1],rkrx[1]};
 assign {rkid[553*1+:553],rkf[3*1+:3],rkiv[1],tx_ovf[1]}=r2h1;
 assign h2r2={tx_wd[553*2+:553],tx_pg[18*2+:18],tx_psh[2],rkir[2],rkrx[2]};
 assign {rkid[553*2+:553],rkf[3*2+:3],rkiv[2],tx_ovf[2]}=r2h2;
 assign h2r3={tx_wd[553*3+:553],tx_pg[18*3+:18],tx_psh[3],rkir[3],rkrx[3]};
 assign rs3={k_rst[16*3+:16],tx_rst[106*3+:106],tx_rt[3]};
 assign {rkid[553*3+:553],rkf[3*3+:3],rkiv[3],tx_ovf[3]}=r2h3;
 ot_s81hd_lep0N_hub #(.RXA(RXA),.CH_B(CH_B),.IDX_EN(0),.PAIR(PAIR),.KTX(KTX),.KRX(KRX),.TXI(TXI),.KTR(KTR),.PIN(PIN),.POUT(POUT),.PLW(PLW),.COL0(0),.RXH(RXH),.KCRED(KCRED),
 .RFAN(RFAN),.RFN1(RFN1),.RFN2(RFN2),.RFMX(RFMX),.RFPL(RFPL),.RFPM(RFPM),.RFN3(RFN3),.RFPQ(RFPQ),.RTG(RTG),.RTR(RTR),.RTGS(RTGS),.RTRM(RTRM))u(
 .ck(ck),.rst_n(rst_n),.coll_i0(514'd0),.coll_o0(),.coll_i0x(),.coll_o0x(512'd0),
 .pin_rst(pin_rst),.pout_rst(pout_rst),.lepk_ix(lepk_ix),.unit_ix(unit_ix),.lepf_ix(lepf_ix),
 .lepk_ox(lepk_ox),.ctrl_ox(ctrl_ox),.fault_ox(fault_ox),.lw_o(lw_o),
 .tx_rt(tx_rt),.tx_psh(tx_psh),.tx_ovf(tx_ovf),.tx_rst(tx_rst),.tx_pg(tx_pg),.tx_wd(tx_wd),.k_rst(k_rst),
 .rkiv(rkiv),.rkid(rkid),.rkf(rkf),.rkir(rkir),.rkrx(rkrx),.tl_i(276'd0),.ca_o(),.cb_o());
`ifndef SYNTHESIS
 initial if(PIN<1 || POUT<1)$fatal(1,"noidx_hubx: PIN / POUT >= 1");
`endif
endmodule
`default_nettype wire
