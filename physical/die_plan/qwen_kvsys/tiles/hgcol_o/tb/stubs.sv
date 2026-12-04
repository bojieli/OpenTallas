module kv3_head_eighth_e1 (
    input wire g_t_2_u_l8__clk,
    input wire g_t_2_u_stin__rst_n,
    input wire g_t_2_u_stk__rst_n,
    input wire g_t_3_u_stin__rst_n,
    input wire g_t_3_u_stk__rst_n,
    input wire [1:0] strap_bsel,
    input wire [15:0] g_t_2_u_stin__cr_i,
    input wire [216:0] g_t_2_u_stin__dr_i,
    output reg [31:0] g_t_2_u_stk__kp_o,
    output reg g_t_2_u_stk__kpv_o,
    output reg g_t_2_u_stk__gf_o,
    input wire [15:0] g_t_3_u_stin__cr_i,
    input wire [216:0] g_t_3_u_stin__dr_i,
    output reg [31:0] g_t_3_u_stk__kp_o,
    output reg g_t_3_u_stk__kpv_o,
    output reg g_t_3_u_stk__gf_o
);
    wire [233:0] x2 = {1'b0, g_t_2_u_stin__cr_i, g_t_2_u_stin__dr_i};
    wire [33:0] h2 = x2[33:0] ^ {x2[66:34], x2[67]} ^ x2[101:68] ^ {x2[134:102], x2[135]} ^ x2[169:136] ^ {x2[202:170], x2[203]} ^ {4'b0, x2[233:204]} ^ {32'b0, strap_bsel};
    always @(posedge g_t_2_u_l8__clk) {g_t_2_u_stk__gf_o, g_t_2_u_stk__kpv_o, g_t_2_u_stk__kp_o} <= g_t_2_u_stk__rst_n ? h2 : 34'b0;
    wire [233:0] x3 = {1'b0, g_t_3_u_stin__cr_i, g_t_3_u_stin__dr_i};
    wire [33:0] h3 = x3[33:0] ^ {x3[66:34], x3[67]} ^ x3[101:68] ^ {x3[134:102], x3[135]} ^ x3[169:136] ^ {x3[202:170], x3[203]} ^ {4'b0, x3[233:204]} ^ {32'b0, strap_bsel};
    always @(posedge g_t_2_u_l8__clk) {g_t_3_u_stk__gf_o, g_t_3_u_stk__kpv_o, g_t_3_u_stk__kp_o} <= g_t_3_u_stk__rst_n ? h3 : 34'b0;
endmodule

module kv3_head_eighth_e5 (
    input wire g_t_10_u_l8__clk,
    input wire g_t_10_u_stin__rst_n,
    input wire g_t_10_u_stk__rst_n,
    input wire g_t_11_u_stin__rst_n,
    input wire g_t_11_u_stk__rst_n,
    input wire [1:0] strap_bsel,
    input wire [15:0] g_t_10_u_stin__cr_i,
    input wire [216:0] g_t_10_u_stin__dr_i,
    output reg [31:0] g_t_10_u_stk__kp_o,
    output reg g_t_10_u_stk__kpv_o,
    output reg g_t_10_u_stk__gf_o,
    input wire [15:0] g_t_11_u_stin__cr_i,
    input wire [216:0] g_t_11_u_stin__dr_i,
    output reg [31:0] g_t_11_u_stk__kp_o,
    output reg g_t_11_u_stk__kpv_o,
    output reg g_t_11_u_stk__gf_o
);
    wire [233:0] x10 = {1'b0, g_t_10_u_stin__cr_i, g_t_10_u_stin__dr_i};
    wire [33:0] h10 = x10[33:0] ^ {x10[66:34], x10[67]} ^ x10[101:68] ^ {x10[134:102], x10[135]} ^ x10[169:136] ^ {x10[202:170], x10[203]} ^ {4'b0, x10[233:204]} ^ {32'b0, strap_bsel};
    always @(posedge g_t_10_u_l8__clk) {g_t_10_u_stk__gf_o, g_t_10_u_stk__kpv_o, g_t_10_u_stk__kp_o} <= g_t_10_u_stk__rst_n ? h10 : 34'b0;
    wire [233:0] x11 = {1'b0, g_t_11_u_stin__cr_i, g_t_11_u_stin__dr_i};
    wire [33:0] h11 = x11[33:0] ^ {x11[66:34], x11[67]} ^ x11[101:68] ^ {x11[134:102], x11[135]} ^ x11[169:136] ^ {x11[202:170], x11[203]} ^ {4'b0, x11[233:204]} ^ {32'b0, strap_bsel};
    always @(posedge g_t_10_u_l8__clk) {g_t_11_u_stk__gf_o, g_t_11_u_stk__kpv_o, g_t_11_u_stk__kp_o} <= g_t_11_u_stk__rst_n ? h11 : 34'b0;
endmodule
