`timescale 1ns/1ps
// Bench-only memory core with the timing an access of IN_CYC / OUT_CYC clocks (T = 1 ns) really has: the address and write
// data must have been stable IN_CYC clocks at the sampling edge (else the access returns / stores X), and the word read at
// a sampling edge is X until (OUT_CYC - 0.3) clocks after it.  So a capture one edge early, a sample one edge early or a
// re-issue inside the window is a functional failure here.  IN_CYC / OUT_CYC come from the emitted SDC (run_benches.py).
module tb_dc_slowmem #(parameter integer AW = 4, parameter integer DW = 16, parameter integer IN_CYC = 1,
                       parameter integer OUT_CYC = 1) (
    input wire clk, input wire r_ce_in, input wire [AW-1:0] r_addr_in, output reg [DW-1:0] rd_out,
    input wire w_ce_in, input wire [AW-1:0] w_addr_in, input wire [DW-1:0] wd_in
);
    reg [DW-1:0] mem [0:(1<<AW)-1];
    integer i, viol = 0;
    realtime t_ra = 0, t_wa = 0, t_wd = 0;
    initial begin rd_out = '0; for (i = 0; i < (1<<AW); i = i + 1) mem[i] = DW'(i * 16'h0a47 + 16'h0013); end
    always @(r_addr_in) t_ra = $realtime;
    always @(w_addr_in) t_wa = $realtime;
    always @(wd_in)     t_wd = $realtime;
    reg [31:0] seq = 0;
    reg [DW+31:0] dq;
    always @(dq) if (dq[DW +: 32] === seq) rd_out <= dq[0 +: DW];
    function automatic ok(input realtime t); ok = ($realtime - t) > (IN_CYC - 0.1); endfunction
    always @(posedge clk) begin
        if (r_ce_in === 1'b1) begin
            rd_out <= {DW{1'bx}};                 // a new access restarts the output: an older word never reappears
            seq = seq + 1;
            if (ok(t_ra)) dq <= #(OUT_CYC - 0.3) {seq, mem[r_addr_in]};
            else viol = viol + 1;
        end
        if (w_ce_in === 1'b1) begin
            if (ok(t_wa) && ok(t_wd)) mem[w_addr_in] <= wd_in;
            else begin mem[w_addr_in] <= {DW{1'bx}}; viol = viol + 1; end
        end
    end
endmodule

// The "macro" named in the bench specs: its access cycles are the numbers the emitted SDC grants.
`ifndef DC_IN
`define DC_IN 1
`endif
`ifndef DC_OUT
`define DC_OUT 1
`endif
module dc_tb_mac (
    input wire clk, input wire r_ce_in, input wire [3:0] r_addr_in, output wire [15:0] rd_out,
    input wire w_ce_in, input wire [3:0] w_addr_in, input wire [15:0] wd_in
);
    tb_dc_slowmem #(.IN_CYC(`DC_IN), .OUT_CYC(`DC_OUT)) u (.clk(clk), .r_ce_in(r_ce_in), .r_addr_in(r_addr_in),
        .rd_out(rd_out), .w_ce_in(w_ce_in), .w_addr_in(w_addr_in), .wd_in(wd_in));
endmodule
