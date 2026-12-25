`timescale 1ns/1ps
// ep + er owner sharing the die strap word, as bound in kv3_hg* (sq = strap[4:0], owner_id = strap[2:0]).
module hgstrap (
    input wire ck, rst_n,
    input wire [4:0] strap,
    input wire [15:0] cal_exp,
    input wire [398:0] so_hi,
    input wire sf,
    output wire [632:0] si,
    input wire [571:0] qi, input wire [266:0] xi, output wire [266:0] xo,
    input wire [650:0] zi, output wire [650:0] zo,
    input wire [521:0] ri, output wire [263:0] xa, input wire [135:0] xe,
    input wire [3:0] read_v, input wire [43:0] read_addr, input wire [3:0] prev_v, input wire [43:0] prev_addr,
    input wire [255:0] prev_data, input wire prev_fault, input wire eso_v,
    output wire [3:0] next_v, output wire [43:0] next_addr, output wire [3:0] response_v,
    output wire [43:0] response_addr, output wire [255:0] response_data, output wire fault
);
    wire [12:0] aso;
    qkd_astk_er_owner_st #(.N(4)) u_owner (
        .ck(ck), .rst_n(rst_n), .owner_id(strap[2:0]), .read_v(read_v), .read_addr(read_addr), .next_v(next_v),
        .next_addr(next_addr), .prev_v(prev_v), .prev_addr(prev_addr), .prev_data(prev_data), .prev_fault(prev_fault),
        .response_v(response_v), .response_addr(response_addr), .response_data(response_data), .fault(fault),
        .eso_v(eso_v), .com(si[552:537]), .esi(si[632:569]), .aso(aso));
    qkd_astk_ep_s_e #(.EO_E(23), .EO_RL(0)) u_ep (
        .cal_exp(cal_exp), .ck(ck), .rst_n(rst_n), .sq(strap), .so({so_hi, aso}), .sf(sf), .si(si), .qi(qi), .xi(xi),
        .xo(xo), .zi(zi), .zo(zo), .ri(ri), .xa(xa), .xe(xe));
endmodule
