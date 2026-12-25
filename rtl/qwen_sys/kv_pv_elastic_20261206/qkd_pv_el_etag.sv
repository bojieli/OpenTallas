`timescale 1ns/1ps
// PV-ELASTIC 2026-12-06: E LANE VALID SOURCE for the elastic P.V bank front (qkd_pv_el_front).
// Sits at the response of the LAST ASTK e-read owner (qkd_astk_er_owner_st response_v / response_addr / response_data;
// lane k = V port lane k of the stack, 64 b = 4 heads x 16 b).  One register stage for the word AND its valid, so they
// leave on the same edge and stay together at any relay depth:
//   e_data[64 k + 16 h +: 16]  the E word of lane k for head h (unchanged value, one edge later)
//   e_tag [ 8 k +  2 h +:  2]  its valid pair, one kept copy per head piece: bit 0 = row for the LOW bank (t[6] = 0),
//                              bit 1 = row for the HIGH bank (t[6] = 1); the bank front uses bit HI on both halves.
// t[6] is response_addr bit TB of the lane (the plan maps the row tag bits [6:0] onto read_addr[6:0]).
// The 2 tag bits ride in the bus group of their 16-b piece (lane 16 -> 18 b).  Valid bits reset, data unreset.
// MUT (bench negative control): 1 = tag one edge after its word; 2 = bank bit inverted.
module qkd_pv_el_etag #(parameter integer N=4, parameter integer TB=6, parameter integer MUT=0)(
    input  wire            ck, rst_n,
    input  wire [N-1:0]    response_v,
    input  wire [11*N-1:0] response_addr,
    input  wire [64*N-1:0] response_data,
    output reg  [64*N-1:0] e_data,
    output reg  [8*N-1:0]  e_tag
);
    generate if (N < 1 || N > 8 || TB < 0 || TB > 10) begin : g_bad
        initial $fatal(1, "qkd_pv_el_etag: N %0d TB %0d", N, TB);
    end endgenerate
    (* keep *) reg rst_q;
    always @(posedge ck) rst_q <= rst_n;
    always @(posedge ck) e_data <= response_data;
    reg [2*N-1:0] tag_d, tag_m;
    integer k;
    always @* for (k = 0; k < N; k = k + 1) begin
        tag_d[2*k]   = response_v[k] && (response_addr[11*k+TB] == ((MUT == 2) ? 1'b1 : 1'b0));
        tag_d[2*k+1] = response_v[k] && (response_addr[11*k+TB] == ((MUT == 2) ? 1'b0 : 1'b1));
    end
    always @(posedge ck or negedge rst_q)
        if (!rst_q) begin e_tag <= 0; tag_m <= 0; end
        else begin
            tag_m <= tag_d;
            for (k = 0; k < N; k = k + 1) e_tag[8*k +: 8] <= {4{(MUT == 1) ? tag_m[2*k +: 2] : tag_d[2*k +: 2]}};
        end
endmodule
