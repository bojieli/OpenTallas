// Cycle-level edge semantics for data launched once per period.
// The physical macro models, launch/clock latency and interconnect are checked by STA.
`timescale 1ps/1fs
module compare_capture;
    reg clk = 0;
    always #416.5 clk = !clk;
    reg [15:0] source = 16'h89ac;
    reg [15:0] low, falling, reference, from_low, from_falling;
    always @(posedge clk) source <= #90 {source[14:0], source[15]^source[13]};
    always @* if (!clk) low = source;
    always @(negedge clk) falling <= source;
    always @(posedge clk) begin
        reference <= source;
        from_low <= low;
        from_falling <= falling;
    end
    initial begin
        repeat (2) @(negedge clk);
        repeat (1024) begin
            @(negedge clk);
            if ((^reference === 1'bx) || reference !== from_low || reference !== from_falling)
                $fatal(1, "capture mismatch");
        end
        $display("PASS 1024 consecutive rising-edge samples");
        $finish;
    end
endmodule
