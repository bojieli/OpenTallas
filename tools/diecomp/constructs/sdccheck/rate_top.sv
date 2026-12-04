// synthesis/STA check vehicle for the rate SDC: region u_loop (one kept hierarchy level) holds the loop registers and the memory
(* keep_hierarchy = "yes" *)
module dc_region (input wire ck, input wire gck, input wire rst_n, input wire en, input wire [127:0] x, output reg [127:0] acc);
    reg [4:0] aq, wq; reg [127:0] q, wdq; wire [127:0] rd;
    always @(posedge gck or negedge rst_n) if (!rst_n) q <= '0; else q <= rd + acc;
    always @(posedge ck or negedge rst_n)
        if (!rst_n) begin aq <= '0; acc <= '0; wq <= '0; wdq <= '0; end
        else if (en) begin acc <= q + x; aq <= acc[4:0]; wq <= acc[9:5]; wdq <= acc ^ q; end
    ot_sram_1r1w_32x128_m1 u_mem (.clk(ck), .r_ce_in(en), .r_addr_in(aq), .rd_out(rd), .w_ce_in(en), .w_addr_in(wq),
        .wd_in(wdq), .w_mask_in({128{1'b1}}));
endmodule
module rate_top (input wire ck, input wire rst_n, input wire [127:0] x, output wire [127:0] y);
    wire en, gck;
    dcw_sr2 u_ph (.ck(ck), .rst_n(rst_n), .en(en), .gck(gck));
    dc_region u_loop (.ck(ck), .gck(gck), .rst_n(rst_n), .en(en), .x(x), .acc(y));
endmodule
