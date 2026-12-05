// The landed S81 bank has three writers and two separately enabled bits.
// Read data includes the latest sampled write while the array commits it
// a cycle later. Ascending port order preserves the original collision priority.
module aj_writer_table (
    input  wire [7:0] RD_ADDR,
    output reg  [1:0] RD_DATA,
    input  wire [23:0] WR_ADDR,
    input  wire [2:0] WR_CLK,
    input  wire [5:0] WR_EN
);
    reg [23:0] addr_q;
    reg [5:0] enable_q;
    reg [1:0] writer [0:159];

    always @(posedge WR_CLK[0]) begin
        addr_q <= WR_ADDR;
        enable_q <= WR_EN;
        for (integer p = 0; p < 3; p = p + 1) begin
            if (enable_q[2*p]) writer[addr_q[8*p +: 8]][0] <= (p == 1);
            if (enable_q[2*p+1]) writer[addr_q[8*p +: 8]][1] <= (p == 2);
        end
    end
    wire [15:0] word_select;
    wire [9:0] bank_select;
    wire [9:0] bank_bit0, bank_bit1;
    for (genvar w = 0; w < 16; w = w + 1) begin : g_select
        assign word_select[w] = RD_ADDR[3:0] == 4'(w);
    end
    for (genvar b = 0; b < 10; b = b + 1) begin : g_bank
        wire [15:0] bit0, bit1;
        for (genvar w = 0; w < 16; w = w + 1) begin : g_word
            assign bit0[w] = writer[b*16+w][0];
            assign bit1[w] = writer[b*16+w][1];
        end
        assign bank_select[b] = RD_ADDR[7:4] == 4'(b);
        assign bank_bit0[b] = |(word_select & bit0);
        assign bank_bit1[b] = |(word_select & bit1);
    end
    always @* begin
        RD_DATA = RD_ADDR < 8'd160 ? {|(bank_select & bank_bit1), |(bank_select & bank_bit0)} : 2'bxx;
        for (integer p = 0; p < 3; p = p + 1) begin
            if (addr_q[8*p +: 8] == RD_ADDR && RD_ADDR < 8'd160) begin
                if (enable_q[2*p]) RD_DATA[0] = (p == 1);
                if (enable_q[2*p+1]) RD_DATA[1] = (p == 2);
            end
        end
    end
endmodule
