`timescale 1ns/1ps
`default_nettype none
// RD-SVC-HI: the score-lane landing of the row-pair sliced exchange (OT_SVC_SX_SL: {phit 538, valid} = 539 b; gather and
// scatter hops).  Same fixed-age ring as dsdv_svc_busland_1077 (dsdv_svc_busland.sv); unhardened parent, die abstract is
// a stand-in.  The two phits of a beat are two ordinary words of the ring.
module dsdv_svc_busland_539 (input wire ck_f, input wire [538:0] i,
 input wire ck, input wire rs, input wire [2:0] k,
 output wire [538:0] o, output wire fault);
 ot_s81_land #(.W(539),.D(4)) u_ring (.ck_f(ck_f),.i(i),.ck(ck),.rs(rs),.k(k),.o(o),.fault(fault));
endmodule
`default_nettype wire
