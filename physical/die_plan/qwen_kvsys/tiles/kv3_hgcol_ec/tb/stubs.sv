module kv3_head_eighth_e0 (
    input wire [3:0] g_front_0_u_front__c_in,
    input wire [0:0] g_front_0_u_front__clk,
    input wire [15:0] g_front_0_u_front__e_in,
    input wire [11:0] g_front_0_u_front__lt_in,
    input wire [5:0] g_front_0_u_front__q_beat_in,
    input wire [511:0] g_front_0_u_front__q_data_in,
    input wire [0:0] g_front_0_u_front__q_valid_in,
    input wire [255:0] g_front_0_u_front__row_in,
    input wire [0:0] g_front_0_u_front__rst_n,
    input wire [0:0] g_t_0_u_stin__rst_n,
    input wire [0:0] g_t_0_u_stk__rst_n,
    input wire [0:0] g_t_1_u_stin__rst_n,
    input wire [0:0] g_t_1_u_stk__rst_n,
    input wire [1:0] strap_bsel,
    input wire [1:0] strap_hid,
    input wire [13:0] u_kt__gf_in,
    input wire [447:0] u_kt__kp_in,
    input wire [13:0] u_kt__kpv_in,
    input wire [0:0] u_kt__rst_n,
    output reg [232:0] g_front_0_u_front__f_t2,
    output reg [232:0] g_front_0_u_front__f_t3,
    output reg [0:0] g_front_0_u_front__pack_fault,
    output reg [0:0] u_kt__g_f,
    output reg [31:0] u_kt__sc_d,
    output reg [0:0] u_kt__sc_f
);
    reg [31:0] h; integer i;
    reg [15:0] ph;
    always @(posedge g_front_0_u_front__clk) ph <= g_front_0_u_front__rst_n ? ph + 16'd1 : 16'd0;
    always @* begin
        h = 32'h1234567;
        for (i = 0; i < 4; i = i + 1) h = {h[30:0], h[31] ^ g_front_0_u_front__c_in[i] ^ h[3]};
        for (i = 0; i < 16; i = i + 1) h = {h[30:0], h[31] ^ g_front_0_u_front__e_in[i] ^ h[4]};
        for (i = 0; i < 12; i = i + 1) h = {h[30:0], h[31] ^ g_front_0_u_front__lt_in[i] ^ h[5]};
        for (i = 0; i < 6; i = i + 1) h = {h[30:0], h[31] ^ g_front_0_u_front__q_beat_in[i] ^ h[6]};
        for (i = 0; i < 512; i = i + 1) h = {h[30:0], h[31] ^ g_front_0_u_front__q_data_in[i] ^ h[7]};
        for (i = 0; i < 1; i = i + 1) h = {h[30:0], h[31] ^ g_front_0_u_front__q_valid_in[i] ^ h[8]};
        for (i = 0; i < 256; i = i + 1) h = {h[30:0], h[31] ^ g_front_0_u_front__row_in[i] ^ h[9]};
        for (i = 0; i < 2; i = i + 1) h = {h[30:0], h[31] ^ strap_bsel[i] ^ h[10]};
        for (i = 0; i < 2; i = i + 1) h = {h[30:0], h[31] ^ strap_hid[i] ^ h[11]};
        for (i = 0; i < 14; i = i + 1) h = {h[30:0], h[31] ^ u_kt__gf_in[i] ^ h[12]};
        for (i = 0; i < 448; i = i + 1) h = {h[30:0], h[31] ^ u_kt__kp_in[i] ^ h[13]};
        for (i = 0; i < 14; i = i + 1) h = {h[30:0], h[31] ^ u_kt__kpv_in[i] ^ h[14]};
        h = {h[30:0], h[31] ^ g_front_0_u_front__rst_n};
        h = {h[30:0], h[31] ^ g_t_0_u_stin__rst_n};
        h = {h[30:0], h[31] ^ g_t_0_u_stk__rst_n};
        h = {h[30:0], h[31] ^ g_t_1_u_stin__rst_n};
        h = {h[30:0], h[31] ^ g_t_1_u_stk__rst_n};
        h = {h[30:0], h[31] ^ u_kt__rst_n};
    end
    always @(posedge g_front_0_u_front__clk) g_front_0_u_front__f_t2 <= {8{h ^ {16'd0, ph}}};
    always @(posedge g_front_0_u_front__clk) g_front_0_u_front__f_t3 <= {8{h ^ {16'd1, ph}}};
    always @(posedge g_front_0_u_front__clk) g_front_0_u_front__pack_fault <= {1{h ^ {16'd2, ph}}};
    always @(posedge g_front_0_u_front__clk) u_kt__g_f <= {1{h ^ {16'd3, ph}}};
    always @(posedge g_front_0_u_front__clk) u_kt__sc_d <= {1{h ^ {16'd4, ph}}};
    always @(posedge g_front_0_u_front__clk) u_kt__sc_f <= {1{h ^ {16'd5, ph}}};
endmodule

module kv3_head_eighth_e2 (
    input wire [3:0] g_front_1_u_front__c_in,
    input wire [0:0] g_front_1_u_front__clk,
    input wire [15:0] g_front_1_u_front__e_in,
    input wire [11:0] g_front_1_u_front__lt_in,
    input wire [5:0] g_front_1_u_front__q_beat_in,
    input wire [511:0] g_front_1_u_front__q_data_in,
    input wire [0:0] g_front_1_u_front__q_valid_in,
    input wire [255:0] g_front_1_u_front__row_in,
    input wire [0:0] g_front_1_u_front__rst_n,
    input wire [0:0] g_t_4_u_stin__rst_n,
    input wire [0:0] g_t_4_u_stk__rst_n,
    input wire [0:0] g_t_5_u_stin__rst_n,
    input wire [0:0] g_t_5_u_stk__rst_n,
    input wire [1:0] strap_bsel,
    input wire [1:0] strap_hid,
    output reg [232:0] g_front_1_u_front__f_t2,
    output reg [232:0] g_front_1_u_front__f_t3,
    output reg [0:0] g_front_1_u_front__pack_fault,
    output reg [0:0] g_t_4_u_stk__gf_o,
    output reg [31:0] g_t_4_u_stk__kp_o,
    output reg [0:0] g_t_4_u_stk__kpv_o,
    output reg [0:0] g_t_5_u_stk__gf_o,
    output reg [31:0] g_t_5_u_stk__kp_o,
    output reg [0:0] g_t_5_u_stk__kpv_o
);
    reg [31:0] h; integer i;
    reg [15:0] ph;
    always @(posedge g_front_1_u_front__clk) ph <= g_front_1_u_front__rst_n ? ph + 16'd1 : 16'd0;
    always @* begin
        h = 32'h1234567;
        for (i = 0; i < 4; i = i + 1) h = {h[30:0], h[31] ^ g_front_1_u_front__c_in[i] ^ h[3]};
        for (i = 0; i < 16; i = i + 1) h = {h[30:0], h[31] ^ g_front_1_u_front__e_in[i] ^ h[4]};
        for (i = 0; i < 12; i = i + 1) h = {h[30:0], h[31] ^ g_front_1_u_front__lt_in[i] ^ h[5]};
        for (i = 0; i < 6; i = i + 1) h = {h[30:0], h[31] ^ g_front_1_u_front__q_beat_in[i] ^ h[6]};
        for (i = 0; i < 512; i = i + 1) h = {h[30:0], h[31] ^ g_front_1_u_front__q_data_in[i] ^ h[7]};
        for (i = 0; i < 1; i = i + 1) h = {h[30:0], h[31] ^ g_front_1_u_front__q_valid_in[i] ^ h[8]};
        for (i = 0; i < 256; i = i + 1) h = {h[30:0], h[31] ^ g_front_1_u_front__row_in[i] ^ h[9]};
        for (i = 0; i < 2; i = i + 1) h = {h[30:0], h[31] ^ strap_bsel[i] ^ h[10]};
        for (i = 0; i < 2; i = i + 1) h = {h[30:0], h[31] ^ strap_hid[i] ^ h[11]};
        h = {h[30:0], h[31] ^ g_front_1_u_front__rst_n};
        h = {h[30:0], h[31] ^ g_t_4_u_stin__rst_n};
        h = {h[30:0], h[31] ^ g_t_4_u_stk__rst_n};
        h = {h[30:0], h[31] ^ g_t_5_u_stin__rst_n};
        h = {h[30:0], h[31] ^ g_t_5_u_stk__rst_n};
    end
    always @(posedge g_front_1_u_front__clk) g_front_1_u_front__f_t2 <= {8{h ^ {16'd0, ph}}};
    always @(posedge g_front_1_u_front__clk) g_front_1_u_front__f_t3 <= {8{h ^ {16'd1, ph}}};
    always @(posedge g_front_1_u_front__clk) g_front_1_u_front__pack_fault <= {1{h ^ {16'd2, ph}}};
    always @(posedge g_front_1_u_front__clk) g_t_4_u_stk__gf_o <= {1{h ^ {16'd3, ph}}};
    always @(posedge g_front_1_u_front__clk) g_t_4_u_stk__kp_o <= {1{h ^ {16'd4, ph}}};
    always @(posedge g_front_1_u_front__clk) g_t_4_u_stk__kpv_o <= {1{h ^ {16'd5, ph}}};
    always @(posedge g_front_1_u_front__clk) g_t_5_u_stk__gf_o <= {1{h ^ {16'd6, ph}}};
    always @(posedge g_front_1_u_front__clk) g_t_5_u_stk__kp_o <= {1{h ^ {16'd7, ph}}};
    always @(posedge g_front_1_u_front__clk) g_t_5_u_stk__kpv_o <= {1{h ^ {16'd8, ph}}};
endmodule

module kv3_head_eighth_e6 (
    input wire [3:0] g_front_3_u_front__c_in,
    input wire [0:0] g_front_3_u_front__clk,
    input wire [15:0] g_front_3_u_front__e_in,
    input wire [11:0] g_front_3_u_front__lt_in,
    input wire [5:0] g_front_3_u_front__q_beat_in,
    input wire [511:0] g_front_3_u_front__q_data_in,
    input wire [0:0] g_front_3_u_front__q_valid_in,
    input wire [255:0] g_front_3_u_front__row_in,
    input wire [0:0] g_front_3_u_front__rst_n,
    input wire [0:0] g_t_12_u_stin__rst_n,
    input wire [0:0] g_t_12_u_stk__rst_n,
    input wire [0:0] g_t_13_u_stin__rst_n,
    input wire [0:0] g_t_13_u_stk__rst_n,
    input wire [1:0] strap_bsel,
    input wire [1:0] strap_hid,
    output reg [232:0] g_front_3_u_front__f_t2,
    output reg [232:0] g_front_3_u_front__f_t3,
    output reg [0:0] g_front_3_u_front__pack_fault,
    output reg [0:0] g_t_12_u_stk__gf_o,
    output reg [31:0] g_t_12_u_stk__kp_o,
    output reg [0:0] g_t_12_u_stk__kpv_o,
    output reg [0:0] g_t_13_u_stk__gf_o,
    output reg [31:0] g_t_13_u_stk__kp_o,
    output reg [0:0] g_t_13_u_stk__kpv_o
);
    reg [31:0] h; integer i;
    reg [15:0] ph;
    always @(posedge g_front_3_u_front__clk) ph <= g_front_3_u_front__rst_n ? ph + 16'd1 : 16'd0;
    always @* begin
        h = 32'h1234567;
        for (i = 0; i < 4; i = i + 1) h = {h[30:0], h[31] ^ g_front_3_u_front__c_in[i] ^ h[3]};
        for (i = 0; i < 16; i = i + 1) h = {h[30:0], h[31] ^ g_front_3_u_front__e_in[i] ^ h[4]};
        for (i = 0; i < 12; i = i + 1) h = {h[30:0], h[31] ^ g_front_3_u_front__lt_in[i] ^ h[5]};
        for (i = 0; i < 6; i = i + 1) h = {h[30:0], h[31] ^ g_front_3_u_front__q_beat_in[i] ^ h[6]};
        for (i = 0; i < 512; i = i + 1) h = {h[30:0], h[31] ^ g_front_3_u_front__q_data_in[i] ^ h[7]};
        for (i = 0; i < 1; i = i + 1) h = {h[30:0], h[31] ^ g_front_3_u_front__q_valid_in[i] ^ h[8]};
        for (i = 0; i < 256; i = i + 1) h = {h[30:0], h[31] ^ g_front_3_u_front__row_in[i] ^ h[9]};
        for (i = 0; i < 2; i = i + 1) h = {h[30:0], h[31] ^ strap_bsel[i] ^ h[10]};
        for (i = 0; i < 2; i = i + 1) h = {h[30:0], h[31] ^ strap_hid[i] ^ h[11]};
        h = {h[30:0], h[31] ^ g_front_3_u_front__rst_n};
        h = {h[30:0], h[31] ^ g_t_12_u_stin__rst_n};
        h = {h[30:0], h[31] ^ g_t_12_u_stk__rst_n};
        h = {h[30:0], h[31] ^ g_t_13_u_stin__rst_n};
        h = {h[30:0], h[31] ^ g_t_13_u_stk__rst_n};
    end
    always @(posedge g_front_3_u_front__clk) g_front_3_u_front__f_t2 <= {8{h ^ {16'd0, ph}}};
    always @(posedge g_front_3_u_front__clk) g_front_3_u_front__f_t3 <= {8{h ^ {16'd1, ph}}};
    always @(posedge g_front_3_u_front__clk) g_front_3_u_front__pack_fault <= {1{h ^ {16'd2, ph}}};
    always @(posedge g_front_3_u_front__clk) g_t_12_u_stk__gf_o <= {1{h ^ {16'd3, ph}}};
    always @(posedge g_front_3_u_front__clk) g_t_12_u_stk__kp_o <= {1{h ^ {16'd4, ph}}};
    always @(posedge g_front_3_u_front__clk) g_t_12_u_stk__kpv_o <= {1{h ^ {16'd5, ph}}};
    always @(posedge g_front_3_u_front__clk) g_t_13_u_stk__gf_o <= {1{h ^ {16'd6, ph}}};
    always @(posedge g_front_3_u_front__clk) g_t_13_u_stk__kp_o <= {1{h ^ {16'd7, ph}}};
    always @(posedge g_front_3_u_front__clk) g_t_13_u_stk__kpv_o <= {1{h ^ {16'd8, ph}}};
endmodule
