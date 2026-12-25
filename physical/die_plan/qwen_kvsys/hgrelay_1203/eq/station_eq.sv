// KV-HGRELAY fault station: gate = the emitted gate-all bind lines (u_ist_..._fault_0 -> u_bout_..._fault),
// gold = the K3 line (owner.fault -> u_bout) behind one reference register.  ot_dp_st as in bind_cells.sv.
// Claim: both output bits of the stationed bus equal the unstationed bus one clock later (+1 lane cycle, nothing else).
// MUT=1 bypasses the station (the lane latency is then 1 short) and must be refuted.
module ot_dp_st #(parameter integer W = 1) (
    input  wire clk, input wire rst_n, input wire [W-1:0] d, input wire ea, output reg [W-1:0] q, output reg eq
);
    always @(posedge clk) q <= d;
    always @(posedge clk or negedge rst_n) if (!rst_n) eq <= 1'b0; else eq <= ea;
endmodule
module station_eq #(parameter integer MUT = 0) (input wire clk, input wire fault);
    reg [3:0] age = 4'd0;
    always @(posedge clk) if (age != 4'd15) age <= age + 4'd1;
    wire rst_n = age >= 4'd2;
    wire g_q, g_eq;
    ot_dp_st #(.W(1)) u_gold (.clk(clk), .rst_n(rst_n), .d(fault), .ea(rst_n), .q(g_q), .eq(g_eq));
    reg ref_q, ref_eq;
    always @(posedge clk) ref_q <= g_q;
    always @(posedge clk or negedge rst_n) if (!rst_n) ref_eq <= 1'b0; else ref_eq <= g_eq;
    wire is_q, is_eq, o_q, o_eq;
    ot_dp_st #(.W(1)) u_ist (.clk(clk), .rst_n(rst_n), .d(fault), .ea(rst_n), .q(is_q), .eq(is_eq));
    ot_dp_st #(.W(1)) u_bout (.clk(clk), .rst_n(rst_n), .d(MUT ? fault : is_q), .ea(MUT ? rst_n : is_eq), .q(o_q), .eq(o_eq));
    always @* if (age >= 4'd6) begin assert (o_q == ref_q); assert (o_eq == ref_eq); end
endmodule
