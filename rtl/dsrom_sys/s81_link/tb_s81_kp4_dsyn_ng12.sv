`timescale 1ns/1ps
// tb_s81_kp4_dsyn_ng12 (S81-SERDESRC 11-30): ot_s81_kp4_dsyn with NGB0 = 12 (the OT_S81_KP4_SYN_NG12 default: 4 PEs per
// ldr / gm / dz / kc copy) equals NGB0 = 4 cycle for cycle on every output (x_q, k_v, k_lo, k_L, k_any, lock, n_relock),
// on an encoded KP4 stream with random symbol errors, AM-loss bursts and relocks.  0 added cycles.
// NG_B (default 12) is the copy count of the compared instance; leaving it unset under the define checks the default.
// MUT_B = 1 (the compared instance never restarts the syndrome loop, dsyn MUT 3) must FAIL.
// PASS line: TB_S81_KP4_DSYN_NG12 PASS.
module tb_s81_kp4_dsyn_ng12;
    parameter integer NB = 12000, MUT_B = 0;
    reg clk = 0, rst_n = 0;
    always #0.41667 clk = ~clk;
    reg tx_v = 0; reg [511:0] tx_d = 0;
    wire e_v; wire [543:0] e_d; wire efault;
    ot_s81_kp4_enc u_e (.clk(clk), .rst_n(rst_n), .tx_v(tx_v), .tx_d(tx_d), .p_v(e_v), .p_d(e_d), .fault(efault));
    reg [543:0] c_d; reg c_v; reg [543:0] err;
    always @(posedge clk) begin c_v <= e_v; c_d <= e_d ^ err; end
`ifdef OT_S81_KP4_AM_FACE3
    reg [543:0] f_d; reg f_v; wire [8:0] am3;
    always @(posedge clk) begin f_d <= c_d; f_v <= c_v; end
    ot_s81_kp4_am_face3 u_f (.clk(clk), .p_d(c_d), .parts(am3));
    `define AMF , .am_face3(am3)
`else
    wire [543:0] f_d = c_d; wire f_v = c_v;
    `define AMF
`endif
    wire [543:0] xa, xb; wire [3:0] kva, kvb; wire [309:0] kla, klb; wire [4:0] kLa, kLb; wire kya, kyb, la, lb; wire [31:0] na, nb;
    ot_s81_kp4_dsyn #(.NGB0(4)) u_a (.clk(clk), .rst_n(rst_n), .p_v(f_v), .p_d(f_d), .x_q(xa), .k_v(kva), .k_lo(kla), .k_L(kLa),
        .k_any(kya), .lock(la), .n_relock(na) `AMF);
`ifdef OT_S81_KP4_SYN_NG12
    ot_s81_kp4_dsyn #(.MUT(MUT_B ? 3 : 0)) u_b (.clk(clk), .rst_n(rst_n), .p_v(f_v), .p_d(f_d), .x_q(xb), .k_v(kvb), .k_lo(klb),
        .k_L(kLb), .k_any(kyb), .lock(lb), .n_relock(nb) `AMF);
    initial if (u_b.NGB0 != 12) begin $display("TB_S81_KP4_DSYN_NG12 FAIL (define did not set NGB0)"); $finish; end
`else
    ot_s81_kp4_dsyn #(.MUT(MUT_B ? 3 : 0), .NGB0(12)) u_b (.clk(clk), .rst_n(rst_n), .p_v(f_v), .p_d(f_d), .x_q(xb), .k_v(kvb),
        .k_lo(klb), .k_L(kLb), .k_any(kyb), .lock(lb), .n_relock(nb) `AMF);
`endif
    integer cyc = 0, bad = 0, locks = 0, lost = 0, kv = 0, nz = 0, dirty = 0; reg la_q = 0;
    always @(posedge clk) begin
        if (rst_n) begin
            cyc = cyc + 1;
            if (la && !la_q) locks = locks + 1;
            if (!la && la_q) lost = lost + 1;
            la_q = la;
            if (|kva) begin kv = kv + 1; if (kya) nz = nz + 1; if (kya && kLa > 1) dirty = dirty + 1; end
            // compare what a parent reads: every output every cycle; k_lo / k_L / k_any are read with k_v
            if (cyc > 60 && ({xa, kva, la, na} !== {xb, kvb, lb, nb} || (|kva && {kla, kLa, kya} !== {klb, kLb, kyb}))) begin
                bad = bad + 1; if (bad < 4) $display("ERR mismatch cycle %0d", cyc);
            end
        end
    end
    integer b, e, ne;
    initial begin
        err = 0;
        repeat (6) @(posedge clk); rst_n = 1;
        repeat (3) @(posedge clk);
        for (b = 0; b < NB; b = b + 1) begin
            @(negedge clk);
            tx_v = 1;
            tx_d = {$urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom,
                    $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom, $urandom};
            err = 0;
            ne = (($urandom % 9) == 0) ? 1 + ($urandom % 3) : 0;         // random bit errors anywhere in the word
            for (e = 0; e < ne; e = e + 1) err[$urandom % 544] = 1'b1;
            if (b >= 3000 && b < 3500) err[543:532] = 12'hFFF;           // AM lost: drop + relock
        end
        @(negedge clk); tx_v = 0; err = 0;
        repeat (80) @(posedge clk);
        $display("TB_S81_KP4_DSYN_NG12 cycles %0d mismatches %0d locks %0d losses %0d k_valid %0d nonzero %0d multi %0d",
                 cyc, bad, locks, lost, kv, nz, dirty);
        if (bad == 0 && locks >= 2 && lost >= 1 && kv > 100 && dirty > 50) $display("TB_S81_KP4_DSYN_NG12 PASS");
        else $display("TB_S81_KP4_DSYN_NG12 FAIL");
        $finish;
    end
endmodule
