`timescale 1ns/1ps
// SVC-LO-PVQ: the timing contract of the generated SRAM macro (the model the die library cells are generated with), checked
// directly against an independent reference: rd_out is registered (read latency 1 edge, the library's one clk -> rd_out
// rising_edge arc), a read in the write cycle of the same address returns the OLD word (read-before-write, no write-through arc
// in the library), the word written is visible from the next edge on, r_ce_in = 0 holds rd_out.  Random ops over all rows.
module tb_pvq_macro_contract;
    parameter integer NOP = 400000;
    reg clk = 0; always #0.5 clk = ~clk;
    reg r_ce = 0, w_ce = 0; reg [4:0] ra = 0, wa = 0; reg [127:0] wd = 0;
    wire [127:0] rd;
    ot_sram_1r1w_32x128_m1_r0c0 u (.clk(clk), .r_ce_in(r_ce), .r_addr_in(ra), .rd_out(rd), .w_ce_in(w_ce), .w_addr_in(wa), .wd_in(wd), .w_mask_in({128{1'b1}}));
    reg [127:0] ref_mem [0:31]; reg [127:0] ref_rd = 0; integer errs = 0, n = 0, same_addr = 0, hold = 0, k;
    reg [31:0] rng = 32'h1234567;
    function automatic [31:0] rnd(); rng = rng ^ (rng << 13); rng = rng ^ (rng >> 17); rng = rng ^ (rng << 5); rnd = rng; endfunction
    initial for (k = 0; k < 32; k++) ref_mem[k] = 0;
    always @(posedge clk) begin   // reference: sample the inputs the DUT sees at this edge
        if (r_ce) ref_rd <= ref_mem[ra]; else hold <= hold + (w_ce ? 0 : 0);
        if (w_ce) ref_mem[wa] <= wd;
        if (r_ce && w_ce && ra == wa) same_addr <= same_addr + 1;
    end
    always @(negedge clk) begin   // compare what the previous edge produced, then drive the next inputs
        if (n > 2 && rd !== ref_rd) begin errs = errs + 1; if (errs < 5) $display("CONTRACT_MISMATCH n=%0d got=%h want=%h", n, rd, ref_rd); end
        n = n + 1;
        r_ce = rnd() % 8 != 0; w_ce = rnd() % 2; ra = 5'(rnd()); wa = (rnd() % 3 == 0) ? ra : 5'(rnd());
        for (k = 0; k < 4; k++) wd[32*k +: 32] = rnd();
        if (n == NOP) begin
            $display("MACRO_CONTRACT ops=%0d same_addr_read_write=%0d mismatches=%0d", n, same_addr, errs);
            if (errs == 0 && same_addr > 1000) $display("MACRO_CONTRACT PASS"); else $display("MACRO_CONTRACT FAIL");
            $finish;
        end
    end
endmodule
