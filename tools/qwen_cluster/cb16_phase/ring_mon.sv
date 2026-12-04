`timescale 1ps/1ps
// Bench-only observer bound into every landing ring: ready / fault history for the validity gate.
module cb16_ring_mon (input wire clk, input wire rst_n, input wire ready, input wire fault);
    reg r = 0, f = 0;
    always @(negedge clk) begin
        if (ready === 1'b1 && !r) begin $display("RING_UP %m %0d", $time); r = 1; end
        else if (ready !== 1'b1 && r) begin $display("RING_DOWN %m %0d", $time); r = 0; end
        if (fault === 1'b1 && !f) begin $display("RING_FAULT %m %0d", $time); f = 1; end
    end
    final $display("RING_END %m ready=%b fault=%b rst_n=%b", ready, fault, rst_n);
endmodule
bind ot_dp_clk_landing_cas cb16_ring_mon u_cb16_mon (.clk(clk), .rst_n(rst_n), .ready(ready), .fault(fault));
bind ot_dp_clk_landing cb16_ring_mon u_cb16_mon (.clk(clk), .rst_n(rst_n), .ready(ready), .fault(fault));
