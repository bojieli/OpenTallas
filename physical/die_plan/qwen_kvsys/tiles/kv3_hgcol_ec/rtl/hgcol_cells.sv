`timescale 1ns/1ps
// verbatim from the R5f bind_cells.sv (ot_dp_lk: keep added)
module ot_dp_dly #(parameter integer W = 1, parameter integer D = 1) (
    input  wire         clk,
    input  wire [W-1:0] d,
    output wire [W-1:0] q
);
    reg [W-1:0] r [0:D-1];
    integer i;
`ifdef OT_DLY_CPL
    // QC-FW-CAP 11-23 store-complement relays (per-type plan verilog_defines OT_DLY_CPL; inert without it): stage k holds
    // the transported bit inverted when k is odd, so on a QN-only flop library (ASAP7 DFFHQN/DFFLQN) each stage-to-stage
    // hop is QN -> D with no inverter (the plain chain needs one INV per stage: 54-80k INV per QC fw type).  q is d delayed
    // D cycles exactly as before (same ports, stages and register names r[k]).  Stage 0 stays plain because its d is usually
    // a kept-hierarchy ot_dp_st output: a complemented r[0] would add an INV after the station's own (measured 6.5k on
    // slw_fw_v1).  One parity inverter is left at q when D is odd.
    always @(posedge clk) begin
        r[0] <= d;
        for (i = 1; i < D; i = i + 1) r[i] <= ~r[i-1];
    end
    assign q = (D % 2 == 0) ? ~r[D-1] : r[D-1];
`else
    always @(posedge clk) begin
        r[0] <= d;
        for (i = 1; i < D; i = i + 1) r[i] <= r[i-1];
    end
    assign q = r[D-1];
`endif
endmodule
module ot_dp_lk #(parameter integer W = 1) (
    input  wire         clk,
    input  wire [W-1:0] d,
    (* keep *) output reg  [W-1:0] q   // one per core
);
    always @(*) if (!clk) q = d;  // Verilog-2001 latch (read_verilog without -sv; yosys infers $dlatch)
endmodule
module ot_dp_rtail #(parameter integer D = 1) (
    input  wire clk,
    input  wire a,
    input  wire d,
    output wire q
);
    (* keep *) reg [D-1:0] r;
    integer i;
    always @(posedge clk or negedge a)
        if (!a) r <= {D{1'b0}};
        else begin
            r[0] <= d;
            for (i = 1; i < D; i = i + 1) r[i] <= r[i-1];
        end
    assign q = r[D-1];
endmodule
module ot_dp_st #(parameter integer W = 1) (
    input  wire         clk,
    input  wire         rst_n,
    input  wire [W-1:0] d,
    input  wire         ea,
    output reg  [W-1:0] q,
    output reg          eq
);
    always @(posedge clk) q <= d;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) eq <= 1'b0; else eq <= ea;
endmodule
