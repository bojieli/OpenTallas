// qkd_pv_fin_s2x8_pin_i1_rst2_rz9 (KV-HG 2026-12-26): qkd_pv_fin_s2x8_pin_i1_rst2 (qkd_pv_fin_s8_pin_physical_model.sv) with nine registers on the reciprocal
// (rz_valid, rz_epoch, rz) in front of EACH half.  The halves lie 1,130 um apart in hub_C and up to 3,200 um from the hub: one chain for both leaves a leg of
// 2,350 um (w7).  Same count for all three signals and both halves (both compare rz_valid with one R slot in every cycle).  The number in the name is read by
// physical/die_plan/qwen_kvsys/r8/kv_pv_col_regen_d24.py: calendar block FR_LEAD = 9, boot value PUB_GAP includes it.  Places: plan relay_sites of kv3_hub_C.
module qkd_pv_fin_s2x8_pin_i1_rst2_rz9 #(
 parameter integer ADD_LAT=7,
 parameter integer MUL_LAT=6,
 parameter integer SKEW=1,
 parameter integer MUT=0
)(
 input wire ck,rst_n,
 input wire start,input wire [15:0] epoch,input wire [47:0] cal,
 input wire p0_valid,input wire [4:0] p0_beat,input wire [15:0] p0_epoch,input wire [511:0] p0_data,
 input wire p1_valid,input wire [4:0] p1_beat,input wire [15:0] p1_epoch,input wire [511:0] p1_data,
 input wire rz_valid,input wire [15:0] rz_epoch,input wire [127:0] rz,
 output wire out_valid,output wire [4:0] out_beat,output wire [15:0] out_epoch,output wire [511:0] out_data,
 output wire fault
);
 generate if(ADD_LAT!=7 || MUL_LAT!=6 || SKEW!=1 || MUT!=0)begin:g_bad_fixed_profile
 initial $fatal(1,"PVFIN physical view requires ADD7 MUL6 SKEW1 MUT0; NL8 IN_STAGE1 are fixed");
 end endgenerate
 localparam integer N = 9;
 wire [1:0] ov,fl;wire [4:0] ob[0:1];wire [15:0] oe[0:1];wire [255:0] od[0:1];
 genvar s;
 generate for(s=0;s<2;s=s+1)begin:g_sl
`ifdef OT_PVFIN_S2X8_MUTANT_LANESWAP
  localparam integer LO=256*(1-s);                                // MUTANT: the slices take each other's lanes
`else
  localparam integer LO=256*s;
`endif
  wire h_v;wire [15:0] h_e;wire [127:0] h_d;
  qkd_pv_fin_rz_dly #(.W(1),.D(N)) u_rzv(.clk(ck),.d(rz_valid),.q(h_v));
  qkd_pv_fin_rz_dly #(.W(16),.D(N)) u_rze(.clk(ck),.d(rz_epoch),.q(h_e));
  qkd_pv_fin_rz_dly #(.W(128),.D(N)) u_rzd(.clk(ck),.d(rz),.q(h_d));
  qkd_pv_fin_s8_pin u_sl(.ck(ck),.rst_n(rst_n),
   .start(start),.epoch(epoch),.cal(cal),
   .p0_valid(p0_valid),.p0_beat(p0_beat),.p0_epoch(p0_epoch),.p0_data(p0_data[LO+:256]),
   .p1_valid(p1_valid),.p1_beat(p1_beat),.p1_epoch(p1_epoch),.p1_data(p1_data[LO+:256]),
   .rz_valid(h_v),.rz_epoch(h_e),.rz(h_d),
   .out_valid(ov[s]),.out_beat(ob[s]),.out_epoch(oe[s]),.out_data(od[s]),.fault(fl[s]));
 end endgenerate
 assign out_valid=&ov,fault=|fl,out_beat=ob[0],out_epoch=oe[0],out_data={od[1],od[0]};
endmodule

module qkd_pv_fin_rz_dly #(parameter integer W=1, parameter integer D=1)(input wire clk, input wire [W-1:0] d, output wire [W-1:0] q);
 (* keep *) reg [W-1:0] r [0:D-1];      // keep: the two halves hold equal registers, they must not be merged
 integer i;
 always @(posedge clk) begin r[0]<=d; for(i=1;i<D;i=i+1) r[i]<=r[i-1]; end
 assign q=r[D-1];
endmodule
