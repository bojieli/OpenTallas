`timescale 1ns/1ps
`default_nettype none
// RD-SVC-LO-RS: the dn stream landing of the sliced form (OT_SVC_DN_SL=4: {hw valid, hw[72:0], q valid, q[127:0]} = 203 b).
// Same fixed-age ring as dsdv_svc_busland_805 (dsdv_svc_busland.sv); unhardened parent, die abstract is a stand-in.
module dsdv_svc_busland_203 (input wire ck_f, input wire [202:0] i,
 input wire ck, input wire rs, input wire [2:0] k,
 output wire [202:0] o, output wire fault);
 ot_s81_land #(.W(203),.D(4)) u_ring (.ck_f(ck_f),.i(i),.ck(ck),.rs(rs),.k(k),.o(o),.fault(fault));
endmodule
`default_nettype wire
