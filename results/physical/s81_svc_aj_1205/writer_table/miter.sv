// A single arbitrary legal row represents each address in the induction.
// The hypothesis refers to logical data, including any uncommitted write.
module compare(input wire clk, input wire [7:0] rd, input wire [23:0] wa,
               input wire [5:0] en, output wire equal, same_address, in_range);
    reg [7:0] previous;
    always @(posedge clk) previous <= rd;
    wire [1:0] old_data, new_data;
    ref_table original(rd, old_data, wa, {3{clk}}, en);
`ifdef WRONG
    wrong_table retimed(rd, new_data, wa, {3{clk}}, en);
`else
    aj_writer_table retimed(rd, new_data, wa, {3{clk}}, en);
`endif
    assign equal = old_data == new_data;
    assign same_address = previous == rd;
    assign in_range = rd < 160;
endmodule
