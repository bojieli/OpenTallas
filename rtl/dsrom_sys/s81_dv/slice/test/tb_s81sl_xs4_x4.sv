`timescale 1ns/1ps
// S81-DSDV-OUTLINE 12-17: FOUR-STATE check (iverilog, not Verilator) of the xs4 XOUT fault / valid stages: inputs 0 from time 0, rst_n low for 40
// edges: from edge 3 of the reset on fault must be exactly 0 (not X: the reset reaches every fault chain stage at once), from edge 30 on xw_v too; after the
// release, 60 idle edges later they must still be 0.  +define+OT_S81SL_XS4_MUT_FRST (no reset on the fault chain) must FAIL when XOUT > 0.
module tb_s81sl_xs4_x4;
    reg clk = 1'b0; always #0.5 clk = ~clk;
    reg rst_n = 1'b0;
    reg [2:0] g_v = 0; reg [2:0] g_fam = 0; reg [20:0] g_idx = 0; reg [3071:0] g_d = 0; reg is_v = 0; reg [159:0] is_d = 0;
    wire xw_v, fault; wire [1100:0] xw_d;
    ot_s81sl_xs4 u (.clk(clk), .rst_n(rst_n), .g_v(g_v), .g_fam(g_fam), .g_idx(g_idx), .g_d(g_d), .is_v(is_v), .is_d(is_d),
                    .xw_v(xw_v), .xw_d(xw_d), .fault(fault));
    integer cyc = 0, bad = 0;
    always @(posedge clk) begin
        cyc <= cyc + 1;
        #0.1;
        if ((cyc >= 3 && fault !== 1'b0) || (cyc >= 30 && xw_v !== 1'b0)) begin bad = bad + 1; if (bad < 5) $display("X4 cyc %0d fault=%b xw_v=%b", cyc, fault, xw_v); end
    end
    initial begin
        repeat (40) @(negedge clk);
        rst_n = 1'b1;
        repeat (60) @(negedge clk);
        if (bad == 0) $display("PASS xs4 x4"); else $display("FAIL xs4 x4 %0d bad", bad);
        $finish;
    end
endmodule
