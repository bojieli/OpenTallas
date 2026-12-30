// Lock-step: ot_s81_kp4_enc PIS = 1 against the PIS = 0 copy, same beats; p_v / p_d must match exactly ONE cycle later.
`timescale 1ns/1ps
module tb_s81_kp4_enc_pis;
    reg clk = 0; always #0.4165 clk = ~clk;
    reg rst_n = 0, tx_v = 0;
    reg [511:0] tx_d = 0;
    wire a_v, b_v, a_f, b_f; wire [543:0] a_d, b_d;
    ot_s81_kp4_enc #(.PIS(0)) u_ref (.clk(clk), .rst_n(rst_n), .tx_v(tx_v), .tx_d(tx_d), .p_v(a_v), .p_d(a_d), .fault(a_f));
    ot_s81_kp4_enc #(.PIS(1)) u_dut (.clk(clk), .rst_n(rst_n), .tx_v(tx_v), .tx_d(tx_d), .p_v(b_v), .p_d(b_d), .fault(b_f));
    reg a_v1 = 0; reg [543:0] a_d1 = 0;
    always @(posedge clk) begin a_v1 <= a_v; a_d1 <= a_d; end
    integer n = 0, bad = 0, i, k;
    always @(negedge clk) if (rst_n) begin
        if (b_v !== a_v1) bad = bad + 1;
        if (b_v && a_v1) begin n = n + 1; if (b_d !== a_d1) bad = bad + 1; end
    end
    initial begin
        repeat (8) @(posedge clk); @(negedge clk) rst_n = 1;
        repeat (8) @(posedge clk);
        for (i = 0; i < 20000; i = i + 1) begin
            @(negedge clk); tx_v = 1;
            for (k = 0; k < 16; k = k + 1) tx_d[32*k +: 32] = $urandom;
            if (i % 997 < 10) tx_d = {512{i[0]}};
        end
        @(negedge clk) tx_v = 0; repeat (20) @(posedge clk);
        $display("TB_S81_KP4_ENC_PIS words=%0d bad=%0d %s", n, bad, (n >= 19000 && bad == 0) ? "PASS" : "FAIL");
        $finish;
    end
endmodule
