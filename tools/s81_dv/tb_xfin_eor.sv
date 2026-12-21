// Feed identical finish-core outputs to the original and retimed XFIN.
// The arithmetic, ring and delivery path are outside this comparison.
module tb_xfin_eor;
    reg clk = 0, rst_n = 1, go = 0;
    reg [3:0] valid = 0;
    reg [383:0] data = 0;
    wire [98:0] base, moved;
    ot_s81dv_xfin #(.EOR(0)) a(
        .clk(clk), .rst_n(rst_n), .go(go), .e_v(base[98]), .e_c(base[97:96]),
        .e_hh(base[95:64]), .e_kk(base[63:32]), .e_dd(base[31:0]));
    ot_s81dv_xfin #(.EOR(1)) b(
        .clk(clk), .rst_n(rst_n), .go(go), .e_v(moved[98]), .e_c(moved[97:96]),
        .e_hh(moved[95:64]), .e_kk(moved[63:32]), .e_dd(moved[31:0]));
    genvar c;
    generate
        for (c = 0; c < 4; c = c + 1) begin : drives
            assign a.g_cp[c].er_v = valid[c];
            assign b.g_cp[c].er_v = valid[c];
            assign {a.g_cp[c].er_hh, a.g_cp[c].er_kk, a.g_cp[c].er_dd} = data[96*c+:96];
            assign {b.g_cp[c].er_hh, b.g_cp[c].er_kk, b.g_cp[c].er_dd} = data[96*c+:96];
        end
    endgenerate

    integer n, j, k, count = 0;
    task check_outputs;
        begin
            if (base !== moved || (base[98] && ^base === 1'bx))
                $fatal(1, "XFIN mismatch at cycle %0d, baseline %h moved %h", n, base, moved);
        end
    endtask

    initial begin
        #1; rst_n = 0;
        repeat (4) begin #2; clk = 1; #1; clk = 0; end
        #1; rst_n = 1;
        for (n = 0; n < 80000; n = n + 1) begin
            // All 8^4 arrival patterns, including concurrent results.
            go = n % 16 == 0;
            for (k = 0; k < 4; k = k + 1)
                valid[k] = n % 16 == 4 + ((n >> (4 + k*3)) & 7);
            if (n >= 65536) begin
                // Stress go and asynchronous resets with results in flight.
                valid = $random;
                go = ($random % 7) == 0;
                rst_n = ($random % 19) != 0;
            end
            for (j = 0; j < 12; j = j + 1) data[j*32+:32] = $random;
            #1; check_outputs();
            #1; clk = 1;
            #1; check_outputs();
            if (base[98]) count = count + 1;
            if (n == 65535 && count != 16384) $fatal(1, "Expected 16384 results, got %0d", count);
            #2; clk = 0;
        end
        $display("PASS cycles %0d results %0d", n, count);
        $finish;
    end
endmodule
