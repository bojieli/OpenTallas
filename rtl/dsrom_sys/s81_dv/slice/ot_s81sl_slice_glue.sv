`timescale 1ns/1ps
// ---------------------------------------------------------------------------------------------------------------------
// PL-SLICE (PARENTS-LANDED sub-lane, 10-18): the slice glue flops of ot_s81sl_slice moved into three tiny children so the
// flat parent ot_s81sl_slice_c{1,3}x is wires-only for tools/landed_parent/lp.py.  Same logic, same edges:
//   ot_s81sl_ckf   forwarded clock branches (the original assign ck_* = {N{clk}}): one clock output per lane
//   ot_s81sl_mk    x-chain epoch marker (the original mkq: a registered relay of the released reset)
//   ot_s81sl_xfo   last stage of the x chains, one copy per xc group (XTRUNK: behind the shared trunk u_xt)
//   ot_s81sl_sflt  slice fault = registered OR of the sub-leaf sticky faults (the original flt)
// ---------------------------------------------------------------------------------------------------------------------
module ot_s81sl_ckf (
    input  wire        clk,
    output wire [15:0] ck_line,
    output wire [1:0]  ck_v,
    output wire [15:0] ck_xc,
    output wire [7:0]  ck_rt
);
    assign ck_line = {16{clk}}; assign ck_v = {2{clk}}; assign ck_xc = {16{clk}}; assign ck_rt = {8{clk}};
endmodule

module ot_s81sl_mk (
    input  wire       clk,
    input  wire       rst_n,
    output reg  [1:0] mk
);
    always @(posedge clk or negedge rst_n) if (!rst_n) mk <= 2'b00; else mk <= {mk[0], 1'b1};
endmodule

// (* keep *): the 4 instances share d, and opt_merge would fold them into one flop bank
module ot_s81sl_xfo #(parameter integer W = 1, parameter integer D = 1) (   // D = 0 or 1
    input  wire         clk,
    input  wire [W-1:0] d,
    output wire [W-1:0] q
);
    generate if (D == 0) begin : g0 assign q = d; end
    else begin : gd
        (* keep *) reg [W-1:0] r;
        always @(posedge clk) r <= d;
        assign q = r;
    end endgenerate
endmodule

module ot_s81sl_sflt #(parameter integer N = 10) (
    input  wire         clk,
    input  wire [N-1:0] f,
    output wire         q
);
    reg r;
    always @(posedge clk) r <= |f;
    assign q = r;
endmodule

`ifdef OT_S81SL_RBWAIT
// ---------------------------------------------------------------------------------------------------------------------
// Per-leaf rstd wait (OT_S81SL_RBWAIT, default off): holds the norm result rb of xrt back for each beat leaf separately, so
// that the five leaves' vq trains do not meet in the slice router.  Sits behind xrt (xrt1 / xrt3 unchanged), before the
// leaf relays; the module is the whole change, every slice hub instantiates it as u_rbw.
//   waits     c_d[96 + W k +: W] of the XFIN_GO body, unsigned 0..2^W - 1 cycles, W = 7 to 10 (one default for
//             all slices, here).  xrt loads c_d with every command body on the edge that sets x_go, so the field is on c_d while
//             x_go = 1.  Taken with mode NORM only; reset value 0.
//   timing    leaf k's o_v = i_v delayed by exactly w_k cycles; w_k = 0 is the unregistered path (0 added cycles).
//   data      o_d = i_d, or the held word while a wait runs; valid with every o_v.
//   counters  loaded at i_v: a later XFIN_GO does not change a running wait.
//   fault     sticky until reset: a second i_v before the last leaf of the previous one has been served.
// Not checked here: a NORM XFIN_GO before the previous go's i_v overwrites its waits (the compiler excludes it).
// ---------------------------------------------------------------------------------------------------------------------
(* keep_hierarchy *)
module ot_s81sl_rbw_sel #(parameter integer W = 16) (   // one kept select flop and the data bits it drives
    input  wire         clk, rst_n, n,
    input  wire [W-1:0] i, h,
    output wire [W-1:0] o
);
    reg s;
    always @(posedge clk or negedge rst_n) if (!rst_n) s <= 1'b0; else s <= n;
    assign o = s ? h : i;
endmodule

(* keep_hierarchy *)
module ot_s81sl_rbw #(parameter integer W = 10) (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        go,          // xrt x_go
    input  wire        mode,        // xrt x_mode: 0 NORM, 1 ENG
    input  wire [49:0] w,           // xrt c_d[145:96], w[5 W - 1 : 0] used
    input  wire        i_v,         // xrt rb_v / rb_d
    input  wire [31:0] i_d,
    output wire [4:0]  o_v,         // per leaf
    output wire [31:0] o_d,         // shared
    output wire        fault
);
    reg [W-1:0] wq [0:4];            // waits of the last NORM go
    reg [W-1:0] c [0:4];            // cycles left before v
    reg [4:0] v;
    reg [31:0] h;
    localparam [W-1:0] ZER = {W{1'b0}}, ONE = {{(W-1){1'b0}}, 1'b1};
    reg bad;
    // i_v leaves xrt on the falling edge (OLAT): both cases are worked out from registers, i_v only selects
    reg [4:0] vn; reg [W-1:0] cn [0:4]; reg [W-1:0] cw, cc; reg anyw, anyc;
    wire busy = anyc | (|v), busyn = i_v ? anyw : anyc;
    always @(*) begin
        anyw = 1'b0; anyc = 1'b0;
        for (integer k = 0; k < 5; k = k + 1) begin
            anyw = anyw | (|wq[k]); anyc = anyc | (|c[k]);
            cw = (wq[k] == ZER) ? ZER : wq[k] - ONE;
            cc = (c[k] == ZER) ? ZER : c[k] - ONE;
            vn[k] = i_v ? (wq[k] == ONE) : (c[k] == ONE);
            cn[k] = i_v ? cw : cc;
        end
    end
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin
            for (integer k = 0; k < 5; k = k + 1) begin wq[k] <= ZER; c[k] <= ZER; end
            v <= 5'd0; bad <= 1'b0;
        end else begin
            for (integer k = 0; k < 5; k = k + 1) begin
                if (go && !mode) wq[k] <= w[W * k +: W];
                c[k] <= cn[k];
            end
            v <= vn;
`ifndef OT_S81SL_RBWAIT_MUT_NOFAULT   // bench mutant: a second result during a wait is not reported
            if (i_v && busy) bad <= 1'b1;
`endif
        end
    always @(posedge clk) if (i_v) h <= i_d;
    genvar g;
    generate for (g = 0; g < 5; g = g + 1) begin : g_o
        assign o_v[g] = v[g] | (i_v & (wq[g] == ZER));
    end endgenerate
    // the held word is selected while any wait runs (register, = busy)
    (* keep *) ot_s81sl_rbw_sel #(.W(16)) u_sel0 (.clk(clk), .rst_n(rst_n), .n(busyn), .i(i_d[15:0]),  .h(h[15:0]),  .o(o_d[15:0]));
    (* keep *) ot_s81sl_rbw_sel #(.W(16)) u_sel1 (.clk(clk), .rst_n(rst_n), .n(busyn), .i(i_d[31:16]), .h(h[31:16]), .o(o_d[31:16]));
    assign fault = bad;
endmodule
`endif
