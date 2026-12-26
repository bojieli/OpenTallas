`timescale 1ns/1ps
// SVC-SCANX (SVC-RTL 12-26, -DOT_SVC_SCANX): the scanner of the selected rows of dsdv_svc_att as a pipeline.  One loop only (step / load, from
// registers); every distance has its own registers.  Order of the rows as built.
//   edge k      a row is taken (sh_v and sx_room)
//   k+NG        its select at the eight macros (one-hot copy each)  k+NG+1   the id at its macro, 0 at the seven others
//   k+2NG+1     the eight words on their way back                    k+2NG+2  OR of four each   k+2NG+3  OR of the two = the id
// The macros of a word can lie 1,000 um and more apart, so nothing in the centre selects between them: a select line would have to reach
// gates that sit wherever the eight ways end.
//   k+2NG+4     owner / stack compare
//   + NF + 1    fetch FIFO write controls (push, f_*)      + NH + 1   sel_held / x_own write controls (h_*)
// Entry hand-over: the pointer and the load go out through the same number of registers (NG + 1), so the word taken at the group is always the
// old one, and a new entry can be loaded two edges after the last load.  16 cycles per entry of 16 rows, as built: this scanner is later by a
// fixed number of edges, never by more the longer the list.
// FIFO room: fly counts the rows taken and not yet visible in occ, another die's row only up to its compare; two more may be taken before a step shows in room.  Any of them may
// belong to either PC, so occ + fly + 2 <= 16 for both.
// MUT (bench negative controls): 1 = the rank one stage short of its row, 2 = no margin for the rows under way.
module dsdv_svc_scanx #(
    parameter integer NG = 1,
    parameter integer NF = 1,
    parameter integer NH = 2,
    parameter integer MUT = 0
)(
    input  wire         clk, rst_n,
    input  wire [5:0]   sw_w,
    output reg  [5:0]   sw_r,
    output reg  [4:0]   sw_i,
    input  wire [4:0]   n_rd,                        // count / base of entry sw_r (read from the flop arrays)
    input  wire [9:0]   b_rd,
    output wire         ld,                          // the entry is taken: to the memory (which delays it like the pointer)
    input  wire [8*84-1:0] h,                        // the entry registers at the macros: per macro {bank, group} the 21 used bits of 4 ids
    input  wire [1:0]   die, st,
    input  wire [4:0]   occ0, occ1,                  // fetch FIFO occupancy, from the pointer flops
    output reg  [1:0]   push,                        // fetch FIFO write per PC
    output reg          f_v, f_ow,                   // held list: a row / it is this die's
    output wire [9:0]   f_rk, output wire [15:0] f_ps,
    output wire [15:0]  h_hi, output wire [31:0] h_lo, output wire [7:0] h_st, output reg h_ow,
    output wire         step, output wire busy
);
    if (NG < 0 || NF < 0 || NH < 0) begin : g_bad $error("dsdv_svc_scanx: NG / NF / NH out of range"); end
    reg cow; reg rv, sh_v, sh_nz, sh_bk, room, f_vd; reg [4:0] fly; reg [4:0] nq; reg [9:0] bq, sh_b; reg [3:0] sh_l;
    wire last = sw_i[3:0] == sh_l;
    assign step = sh_v && room;
    assign ld = rv && (!sh_v || (step && last));     // the next entry is taken with the last row of this one: no empty cycle
    localparam integer A = NG + 1, B = 2*NG + 4;     // index of the stage after which a value is held: v[0] = after edge k
    reg [B:0] v;
    reg [9:0] rk [0:B];
    always @(posedge clk) begin
        nq <= n_rd; bq <= b_rd;
        if (ld) begin sh_l <= (nq == 5'd0) ? 4'd0 : 4'(nq - 5'd1); sh_nz <= nq != 5'd0; sh_b <= bq; sh_bk <= sw_r[0]; end
        rk[0] <= sh_b + 10'(sw_i[3:0]); for (int d = 1; d <= B; d = d + 1) rk[d] <= rk[d-1];
    end
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin rv <= 1'b0; sh_v <= 1'b0; room <= 1'b0; f_vd <= 1'b0; fly <= 5'd0; v <= '0; sw_r <= 6'd0; sw_i <= 5'd0; end
        else begin
            rv <= sw_w != sw_r && !ld;
            if (ld) sh_v <= 1'b1; else if (step && last) sh_v <= 1'b0;
            if (ld) sw_r <= sw_r + 1'b1;
            if (step) sw_i <= last ? 5'd0 : sw_i + 1'b1;
            f_vd <= |push; fly <= fly + 5'(step && sh_nz) - 5'(f_vd) - 5'(v[B] && !cow);   // f_vd: the row's push is in occ; another die's row never is
            room <= (MUT == 2) ? (occ0 < 5'd16 && occ1 < 5'd16) : (6'(occ0) + 6'(fly) <= 6'd14 && 6'(occ1) + 6'(fly) <= 6'd14);
            v <= {v[B-1:0], step && sh_nz};
        end
    // the eight macros: own index copy, 4:1, way back
    wire [8*21-1:0] ga;
    genvar g;
    generate for (g = 0; g < 8; g = g + 1) begin : g_w
        wire [2:0] w0 = {{sh_bk, sw_i[3:2]} == 3'(g), sw_i[1:0]}; wire [2:0] wl;    // this macro holds the row, its place in the macro
        (* keep *) reg [3:0] oh;                     // one-hot select at the macro, all 0 = another macro's row
        (* keep *) reg [20:0] q [0:NG];
        dsdv_svc_scanx_dl #(.W(3), .N(NG), .KEEP(1)) u_way (.clk(clk), .d(w0), .q(wl));
        always @(posedge clk) begin
            for (int j = 0; j < 4; j = j + 1) oh[j] <= wl == {1'b1, 2'(j)};
            q[0] <= (h[84*g +: 21] & {21{oh[0]}}) | (h[84*g + 21 +: 21] & {21{oh[1]}}) | (h[84*g + 42 +: 21] & {21{oh[2]}}) | (h[84*g + 63 +: 21] & {21{oh[3]}});
            for (int d = 1; d <= NG; d = d + 1) q[d] <= q[d-1];
        end
        assign ga[21*g +: 21] = q[NG];
    end endgenerate
    reg [20:0] id; reg cst; reg [15:0] cps; reg cpc;
    (* keep *) reg [20:0] id0, id1;                  // where the four ways of a bank meet
    always @(posedge clk) begin
        id0 <= ga[0 +: 21] | ga[21 +: 21] | ga[42 +: 21] | ga[63 +: 21]; id1 <= ga[84 +: 21] | ga[105 +: 21] | ga[126 +: 21] | ga[147 +: 21];
        id <= id0 | id1;
        cow <= id[5:4] == die && id[7:6] == st; cst <= id[7:6] == st; cps <= {id[3:0], id[20:9]}; cpc <= id[8];
    end
    wire [9:0] crk = (MUT == 1) ? rk[B-1] : rk[B];
    // to the fetch FIFO
    reg [9:0] frk [0:NF]; reg [15:0] fps [0:NF];
    wire [2:0] fin = {v[B], cow, cpc}; wire [2:0] fw;
    dsdv_svc_scanx_dl #(.W(3), .N(NF)) u_f (.clk(clk), .d(fin), .q(fw));
    reg [NF:0] fvr; wire fvl;
    generate if (NF == 0) begin : g_f0 assign fvl = v[B]; end
    else begin : g_fn
        always @(posedge clk or negedge rst_n) if (!rst_n) fvr <= '0; else fvr <= {fvr[NF-1:0], v[B]};
        assign fvl = fvr[NF-1];
    end endgenerate
    always @(posedge clk) begin
        frk[0] <= crk; fps[0] <= cps; for (int d = 1; d <= NF; d = d + 1) begin frk[d] <= frk[d-1]; fps[d] <= fps[d-1]; end
        f_ow <= fw[1];
    end
    assign f_rk = frk[NF]; assign f_ps = fps[NF];
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin push <= 2'd0; f_v <= 1'b0; end
        else begin push <= {fvl && fw[1] && fw[0], fvl && fw[1] && !fw[0]}; f_v <= fvl; end
    // to sel_held / x_own
    wire [11:0] hd; wire hvl; reg [NH:0] hvr;
    dsdv_svc_scanx_dl #(.W(12), .N(NH)) u_h (.clk(clk), .d({cow, cst, crk}), .q(hd));
    generate if (NH == 0) begin : g_h0 assign hvl = v[B]; end
    else begin : g_hn
        always @(posedge clk or negedge rst_n) if (!rst_n) hvr <= '0; else hvr <= {hvr[NH-1:0], v[B]};
        assign hvl = hvr[NH-1];
    end endgenerate
    (* keep *) reg [15:0] rhi; (* keep *) reg [31:0] rlo; (* keep *) reg [7:0] rst8; reg hv;
    always @(posedge clk) begin
        for (int d = 0; d < 32; d = d + 1) rlo[d] <= hd[4:0] == 5'(d);
        rst8 <= {8{hd[10]}}; h_ow <= hd[11];
    end
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin rhi <= 16'd0; hv <= 1'b0; end
        else begin hv <= hvl; for (int d = 0; d < 16; d = d + 1) rhi[d] <= hvl && hd[9:5] == 5'(d); end
    assign h_hi = rhi; assign h_lo = rlo; assign h_st = rst8;
    reg b0, b1;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin b0 <= 1'b0; b1 <= 1'b0; end
        else begin b0 <= sw_w != sw_r || rv || sh_v || (|v); b1 <= hv || f_v || (NF > 0 && (|fvr)) || (NH > 0 && (|hvr)); end
    assign busy = b0 || b1;
endmodule
// plain data delay, N = 0 is a wire
module dsdv_svc_scanx_dl #(parameter integer W = 1, parameter integer N = 1, parameter integer KEEP = 0)(input wire clk, input wire [W-1:0] d, output wire [W-1:0] q);
    generate if (N == 0) begin : g0 assign q = d; end
    else begin : gn
        if (KEEP != 0) begin : gk                    // one copy per user: never merged with an equal chain
            (* keep *) reg [W-1:0] r [0:N-1];
            always @(posedge clk) begin r[0] <= d; for (int i = 1; i < N; i = i + 1) r[i] <= r[i-1]; end
            assign q = r[N-1];
        end else begin : gp
            reg [W-1:0] r [0:N-1];
            always @(posedge clk) begin r[0] <= d; for (int i = 1; i < N; i = i + 1) r[i] <= r[i-1]; end
            assign q = r[N-1];
        end
    end endgenerate
endmodule
