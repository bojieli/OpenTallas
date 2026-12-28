`timescale 1ns/1ps
// ot_dp_dly_ram_cnt -- PAD-RING 12-25 (KV-PV): ot_dp_dly_ram with its delay on a parent-tied STATIC strap instead of a parameter.
//
// Contract: q at a clock edge is d sampled (4 + strap_cnt) edges earlier: the same as ot_dp_dly #(.W(W), .D(4 + strap_cnt)).
// strap_cnt = 0 .. 126 -> D = 4 .. 130.  127 is not a delay of this ring: bind.py refuses it and the die-top tie audit allows only
// the declared count.  One hardened block thereby serves every landing pad of 4..130 cycles; the pad table may move without a rebuild.
//
// Pipeline, slots and power-up are those of ot_dp_dly_ram (see its header): rp <= wp - RP_LAG with RP_LAG = D - 4 = strap_cnt.  No
// register is reset and none depends on its power-up value: after the strap is stable, q is right from the D-th edge on.
// test_dly_ram_cnt.py runs every strap value from every write-pointer start value; a lag off by one fails there.
//
// strap_cnt is quasi-static (a TIEHI / TIELO at the parent, in place before the clock starts): it is no runtime selector.
// W <= 256: one instance = one SRAM macro = one placement site (instance g_b[0].u_m, as in ot_dp_dly_ram).
// No keep-hierarchy attribute: kit_dly_ram places the SRAM by its flat name <ring>.g_b[0].u_m (kept, it is <ring>/g_b[0].u_m: MPL-0020).
module ot_dp_dly_ram_cnt #(
    parameter integer W = 1
) (
    input  wire         clk,
    input  wire [6:0]   strap_cnt,
    input  wire [W-1:0] d,
    output wire [W-1:0] q
);
    localparam integer WM = 256;
    localparam integer AW = 7;

    generate if (W < 1 || W > WM) begin : g_bad
        ot_dp_dly_ram_cnt_W_out_of_range_1_to_256 u_bad ();   // elaboration error on purpose
    end endgenerate

    reg [W-1:0] d_r;
    reg [AW-1:0] wp;
    reg [AW-1:0] rp;
    reg [W-1:0] q_r;
`ifndef SYNTHESIS
`ifdef OT_DLY_RAM_PTR_INIT
    initial wp = {AW{1'b0}};
`endif
`endif
    always @(posedge clk) begin
        d_r <= d;
        wp <= wp + 1'b1;
        rp <= wp - strap_cnt;
    end

    wire [WM-1:0] wd = {{(WM-W){1'b0}}, d_r};
    /* verilator lint_off UNUSEDSIGNAL */
    wire [WM-1:0] rd;
    /* verilator lint_on UNUSEDSIGNAL */
    genvar b;
    generate for (b = 0; b < 1; b = b + 1) begin : g_b
        ot_sram_1r1w_128x256_m1_r2c2 u_m (
            .clk(clk),
            .r_ce_in(1'b1), .r_addr_in(rp), .rd_out(rd),
            .w_ce_in(1'b1), .w_addr_in(wp), .wd_in(wd), .w_mask_in({WM{1'b1}}),
            .rr_en(2'b00), .rr_addr(14'd0), .cr_en(2'b00), .cr_sel(16'd0));
    end endgenerate

    always @(posedge clk) q_r <= rd[W-1:0];
    assign q = q_r;
endmodule
