`timescale 1ns/1ps
// KV-AREA-RST B: with NO request of any kind, when does the real KV PC scheduler (ot_qkd_static_ctrl_pc_emb, the u_ctl of
// qkd_ctrl_pc_host_static_core) first drive row_v / col_v after its reset (hgo) releases?  All 32 PC indices.
module tb;
    reg clk = 0; always #0.4165 clk = ~clk;
    reg rst_n = 0;
    integer cyc = 0; always @(posedge clk) if (rst_n) cyc <= cyc + 1;
    wire [31:0] rv, cv; reg [31:0] seen = 0; integer first [0:31];
    genvar g;
    generate for (g = 0; g < 32; g = g + 1) begin : pc
        ot_qkd_static_ctrl_pc_emb #(.CORE_CLOCK(`CC), .STATIC_REFRESH(`SR), .CONTEXT_DESC(0), .ENABLE(1), .PC(g), .PHASE(0), .PROFILE(0)) u (
            .clk(clk), .rst_n(rst_n), .cmd_v(1'b0), .cmd(32'd0), .cmd_first(10'd0), .reserved_rd(1'b0), .reserved_static_col(1'b0),
            .reserved_write_col(1'b0), .boot_window(1'b0), .col_boot(), .cmd_credit(), .row_v(rv[g]), .row_op(), .row_bank(), .row_row(),
            .col_v(cv[g]), .col_bank(), .col_col(), .col_we(), .busy(), .fault(), .phase_idle(), .s_context(347'd0), .col_context(),
            .s_v(1'b0), .s_we(1'b0), .s_bank(5'd0), .s_col(5'd0), .s_row(19'd0), .s_cr(), .col_sr());
    end endgenerate
    integer i, mn = 1000000, mx = 0, early_col = 0;
    always @(negedge clk) if (rst_n) for (i = 0; i < 32; i = i + 1) begin
        if (cv[i] === 1'b1 && !seen[i]) early_col = early_col + 1;
        if ((rv[i] === 1'b1 || cv[i] === 1'b1) && !seen[i]) begin seen[i] = 1; first[i] = cyc; end
    end
    initial begin
        repeat (5) @(posedge clk); @(negedge clk) rst_n = 1;
        repeat (1000) @(posedge clk);
        for (i = 0; i < 32; i = i + 1) if (seen[i]) begin if (first[i] < mn) mn = first[i]; if (first[i] > mx) mx = first[i]; end
        $display("PC_FIRST_CMD pcs_seen=%0d first_min=%0d first_max=%0d col_first=%0d", $countones(seen), mn, mx, early_col);
        $finish;
    end
endmodule
