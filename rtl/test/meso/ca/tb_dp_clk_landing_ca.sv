// MESO-COUNT-1 bench wrapper: a count-aligned landing with a sender count stamp as data.  The C++ driver places the
// sender origin (t_rst_n release, forwarded with fclk) and the receiver origin (rst_n release) so the lag
// L = t(receiver origin edge) + K*T - t(sender word 0 write) takes the value under test, at 1 ps resolution.
// HEAD-RINGHOLD-1 WFALL=1: the driver presents word n at fclk rise n (= its real launch edge) and the writer samples it
// on the fclk FALL T/2 later, so the driver's L is from the launch edge and the clean window is [1, DEPTH] T.  With the
// rising writer the driver's L is from the write edge = launch + T (window [0.5, DEPTH-0.5] T, i.e. [1.5, DEPTH+0.5] T
// from the launch): the fall write is T/2 earlier, every lag +T/2 (count_align_bind.verify(fall_ports)).
// QC-PIPE-RTL 12-22: RCAP (per-slot capture readout) and NW (data words of 32 bits, NW > 1 = a multi-chunk ring) are
// opt-in bench parameters; the defaults (RCAP 0, NW 1) are the unchanged bench.  For NW > 1 every 32-bit lane of the
// ring carries a different function of the sender stamp; q is the low lane when ALL lanes are right and its complement
// when any lane (any chunk, any slot) differs, so the C++ driver's single 32-bit check covers the whole bus.
module tb_dp_clk_landing_ca #(parameter integer DEPTH = 4, parameter integer K = 2, parameter integer GUARD_HI = DEPTH,
                              parameter bit WFALL = 0, parameter bit RCAP = 0, parameter integer NW = 1,
                              parameter integer DSREP = 1, parameter bit STATUS_REG = 0, parameter bit SELLK = 0) (
    input wire fclk, clk, t_rst_n, rst_n,
    input wire [31:0] d,
    output wire [31:0] q,
    output wire ready, fault
);
    localparam integer W = 32 * NW;
    function automatic [W-1:0] wide(input [31:0] s);
        for (int i = 0; i < NW; i++) wide[32*i +: 32] = (s * 32'(i + 1)) ^ (32'h9E3779B9 * 32'(i));
    endfunction
    wire [W-1:0] qw;
    ot_dp_clk_landing_ca #(.W(W), .DEPTH(DEPTH), .K(K), .GUARD_LO(0), .GUARD_HI(GUARD_HI), .WFALL(WFALL), .RCAP(RCAP),
                             .DSREP(DSREP), .STATUS_REG(STATUS_REG), .SELLK(SELLK)) u_landing (
        .fclk(fclk), .t_rst_n(t_rst_n), .clk(clk), .rst_n(rst_n), .d(wide(d)), .q(qw), .ready(ready), .fault(fault));
    assign q = (qw == wide(qw[31:0])) ? qw[31:0] : ~qw[31:0];
endmodule
