`timescale 1ns/1ps
// Bench only (S81-RTL-MAIN 12-25): dsdv_eng_rr_split with the relay rows of a plan between core E and the hash cores.
// N plain register rows (N = 0: a wire), used by the bench wrapper below only
module dsdv_eng_rr_rows #(parameter integer W = 1, parameter integer N = 0) (
    input wire ck, input wire [W-1:0] d, output wire [W-1:0] q
);
    generate if (N == 0) begin : g_0
        assign q = d;
    end else begin : g_n
        reg [W-1:0] r [0:N-1];
        integer i;
        always @(posedge ck) begin r[0] <= d; for (i = 1; i < N; i = i + 1) r[i] <= r[i-1]; end
        assign q = r[N-1];
    end endgenerate
endmodule

// Thin wrapper: the dsdv_eng_rr ports, the three cores abutted.  SPLIT_MUT (bench negative controls only):
//   1 = crossing bit hx_res[864] inverted (residue of column 36 = the (layer 1, rank 2) candidate the bench selects);
//   2 = the two layer halves swapped at E (H0 <-> H1 wiring error).
// Note (bench 10-23): ONE extra register stage on the H -> E hop is NOT observable -- the hash result of a window is
// stable for >= 2 edges around its res_c capture (hdone), so the hop has a free extra cycle of slack (not used here).
module dsdv_eng_rr_split_rows #(
    parameter integer RETURN_AGE = 1536,
    parameter [29:0] PCBASE = 30'd0,
    parameter integer XQ_MUT = 0,
    parameter integer SPLIT_MUT = 0,
    // bench only (0 = the abutted cores): relay rows of a plan in the H0 / H1 request path and in the result path
    parameter integer ROW_IN0 = 0,
    parameter integer ROW_IN1 = 0,
    parameter integer ROW_RES = 0
) (
    input wire ck, input wire rst_n, input wire cfg_en, input wire cfg_layer, input wire [1:0] cfg_rank,
    input wire [52:0] f_ks, output wire [42:0] rco, input wire [267:0] pci,
    input wire [275:0] vi_s, output wire [275:0] vo_s, input wire [275:0] vi_n, output wire [275:0] vo_n,
    output wire [3:0] st
);
    wire [67:0] hx_w, hx_w0, hx_w1; wire [1151:0] res, res_x, res_m; wire [38:0] rco_e;
    dsdv_eng_rr_rows #(.W(68), .N(ROW_IN0)) u_row_in0 (.ck(ck), .d(hx_w), .q(hx_w0));
    dsdv_eng_rr_rows #(.W(68), .N(ROW_IN1)) u_row_in1 (.ck(ck), .d(hx_w), .q(hx_w1));
    dsdv_eng_rr_rows #(.W(1152), .N(ROW_RES)) u_row_res (.ck(ck), .d(res_x), .q(res_m));
    // the dropped core pins (OWNER DECISION 8): rco sector bits [29:26] (old rco[35:32]) are PCBASE[29:26] (the atom
    // sector offset is 26 b, so with PCBASE[25:0] == 0 nothing carries into them); pci own [4:1] is not read by the core
    assign rco = {rco_e[38:32], PCBASE[29:26], rco_e[31:0]};
`ifndef SYNTHESIS
    initial if (PCBASE[25:0] != 26'd0) $fatal(1, "dsdv_eng_rr_split: PCBASE[25:0] must be 0 (rco[35:32] = PCBASE[29:26])");
`endif
    dsdv_eng_rr_e #(.RETURN_AGE(RETURN_AGE), .PCBASE(PCBASE), .XQ_MUT(XQ_MUT)) u_e (.ck(ck), .rst_n(rst_n),
        .cfg_en(cfg_en), .cfg_layer(cfg_layer), .cfg_rank(cfg_rank), .f_ks(f_ks), .rco(rco_e), .pci({pci[267:5], pci[0]}), .vi_s(vi_s),
        .vo_s(vo_s), .vi_n(vi_n), .vo_n(vo_n), .st(st), .hx_w(hx_w), .hx_res(res_m));
    dsdv_eng_rr_h0 u_h0 (.ck(ck), .in_w(hx_w0), .out_res(res[575:0]));
    dsdv_eng_rr_h1 u_h1 (.ck(ck), .in_w(hx_w1), .out_res(res[1151:576]));
    generate if (SPLIT_MUT == 2) begin : g_m2
        assign res_x = {res[575:0], res[1151:576]};
    end else if (SPLIT_MUT == 1) begin : g_m1
        assign res_x = res ^ (1152'd1 << 864);
    end else begin : g_m0
        assign res_x = res;
    end endgenerate
endmodule
