module gold(input clk, input [767:0] bln, input [6143:0] raw, output [1023:0] result);
wire [255:0] mrd [0:2][0:7];
genvar b,m;
generate for (b=0;b<3;b=b+1) for (m=0;m<8;m=m+1) assign mrd[b][m]=raw[(8*b+m)*256+:256]; endgenerate
reg [1023:0] bt_d; integer i3,j3,k3,a3,b3; reg acc0; always @(posedge clk) begin
        for (k3 = 0; k3 < 4; k3 = k3 + 1) for (j3 = 0; j3 < 8; j3 = j3 + 1) for (i3 = 0; i3 < 32; i3 = i3 + 1) begin
            acc0 = 1'b0;
            for (a3 = 0; a3 < 3; a3 = a3 + 1) for (b3 = 0; b3 < 8; b3 = b3 + 1)
                acc0 = acc0 | (bln[192 * k3 + 24 * j3 + 8 * a3 + b3] & mrd[a3][b3][32 * j3 + i3]);
            bt_d[256 * k3 + 32 * j3 + i3] <= acc0;
        end
    end


assign result=bt_d; endmodule
module gate(input clk, input [767:0] bln, input [6143:0] raw, output [1023:0] result);
wire [255:0] mrd [0:2][0:7];
genvar b,m;
generate for (b=0;b<3;b=b+1) for (m=0;m<8;m=m+1) assign mrd[b][m]=raw[(8*b+m)*256+:256]; endgenerate
    // Capture four SRAM terms locally. The remaining OR feeds the existing
    // lane-word register on the next edge, preserving the frame cycle.
    wire [1023:0] bt_d;
    genvar bt_word, bt_lane, bt_group, bt_term;
    generate
        for (bt_word = 0; bt_word < 4; bt_word = bt_word + 1) begin : g_bt_word
            for (bt_lane = 0; bt_lane < 8; bt_lane = bt_lane + 1) begin : g_bt_lane
                wire [31:0] partial [0:5];
                for (bt_group = 0; bt_group < 6; bt_group = bt_group + 1) begin : g_bt_group
                    wire [31:0] term [0:3];
                    for (bt_term = 0; bt_term < 4; bt_term = bt_term + 1) begin : g_bt_term
                        localparam integer BANK = bt_group / 2;
                        localparam integer MAC = 4 * (bt_group % 2) + bt_term;
                        wire select_word = bln[192 * bt_word + 24 * bt_lane + 8 * BANK + MAC];
                        assign term[bt_term] = {32{select_word}} & mrd[BANK][MAC][32 * bt_lane +: 32];
                    end
                    reg [31:0] data_q;
                    always @(posedge clk) data_q <= term[0] | term[1] | term[2] | term[3];
                    assign partial[bt_group] = data_q;
                end
                assign bt_d[256 * bt_word + 32 * bt_lane +: 32] =
                    partial[0] | partial[1] | partial[2] | partial[3] | partial[4] | partial[5];
            end
        end
    endgenerate

assign result=bt_d; endmodule
module miter(input clk,input [767:0] bln,input [6143:0] raw,output mismatch);
wire [1023:0] a,b;
gold u_gold(clk,bln,raw,a); gate u_gate(clk,bln,raw,b);
assign mismatch = |(a ^ b);
endmodule
