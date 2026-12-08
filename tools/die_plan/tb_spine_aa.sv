`timescale 1ns/1ps
// KV-AREA-RST: staged host-reset leg.  DUT_PLAIN=1 swaps in the old no-reset flop (negative control: it must FAIL).
module tb;
    parameter integer N = 80, S = 6, DUT_PLAIN = 0;
    reg clk = 0, run_clk = 0, src;
    always #0.4165 if (run_clk) clk = ~clk;
    wire [N:0] n; assign n[0] = src;
    genvar g;
    generate for (g = 0; g < N; g = g + 1) begin : st
        if (DUT_PLAIN) begin : p ot_dp_rrelay c (.clk(clk), .d(n[g]), .q(n[g+1])); end
        else begin : a ot_dp_rrelay_aa c (.clk(clk), .d(n[g]), .q(n[g+1])); end
    end endgenerate
    wire dst; ot_dp_rsync #(.W(1), .S(S)) sink (.clk(clk), .a(n[N]), .q(dst));
    integer errs = 0, k, edges;
    task chk(input c, input [511:0] what); if (c !== 1'b1) begin errs = errs + 1; $display("FAIL %0s t=%0t dst=%b", what, $time, dst); end endtask
    initial begin
        // 1. power-up: unknown stages, source asserted, NO clock
        #1 src = 0; #1;
        chk(n[N] === 1'b0 && dst === 1'b0, "power-up without a clock: sink asserted");
        // 2. release is synchronous: stage count + sink synchroniser
        run_clk = 1; repeat (3) @(posedge clk); @(negedge clk) src = 1;
        edges = 0; while (dst !== 1'b1 && edges < 1000) begin @(posedge clk); #0.01; edges = edges + 1; chk(edges >= N + S || dst === 1'b0, "no early release"); end
        $display("RELEASE_EDGES %0d (stages %0d + sync %0d)", edges, N, S);
        chk(edges == N + S, "release after exactly N+S edges");
        // 3. assertion needs no clock
        @(negedge clk); run_clk = 0; #5 src = 0; #1;
        chk(dst === 1'b0, "assert with the clock stopped");
        // 4. a one-cycle assertion pulse clears the whole chain
        src = 1; run_clk = 1; repeat (N + S + 2) @(posedge clk); #0.01; chk(dst === 1'b1, "re-released");
        @(negedge clk) src = 0; @(negedge clk) src = 1; #0.01; chk(dst === 1'b0, "short pulse reaches the sink");
        edges = 0; while (dst !== 1'b1 && edges < 1000) begin @(posedge clk); #0.01; edges = edges + 1; end
        chk(edges == N + S, "full release count after a pulse");
        $display("%s errs=%0d", errs ? "TB_FAIL" : "TB_PASS", errs);
        $finish;
    end
    initial begin #100000; $display("TB_FAIL timeout"); $finish; end
endmodule
