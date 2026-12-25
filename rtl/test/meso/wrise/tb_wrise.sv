// KV-PC-HUB item 3 (LATCH-FLOP K2): landing-ring writer FALL -> RISE (clock.latch_flop.ring_write_rise).
// C = reference ring, falling-edge writer (WFALL=1, the u_wen q$_DFF_N_ form), strap K.
// A = same ring, rising-edge writer (WFALL=0, full-cycle capture of cland_fstart_in / d), strap K + KDELTA.
// Sender launches just after the rising fclk edge (the half-cycle path for C, a full cycle for A).  Once both are ready,
// +define+RP=', .WREG(1) ...' repeats it on the pc form (write-enable flops u_wen).  q(A) at clk edge n must equal q(C) at clk edge n - OFF, with no fault.  The +1 cycle is the pass relation OFF=1.
`timescale 1ps/1ps
`ifndef RP
`define RP
`endif
`ifndef KDELTA
`define KDELTA 1
`endif
`ifndef OFF
`define OFF 1
`endif
module tb;
    localparam int W = 64, D = 4, KW = $clog2(D) + 4;
    int seed, ncase, phase, fs_at, rs_at, k, errs = 0, nready = 0, nmatch = 0, nfault = 0;
    logic fclk = 0, clk = 0, fstart = 0, rst_n = 0;
    logic [W-1:0] d;
    wire [W-1:0] qa, qc; wire ra, rc, fa, fc;
    logic [KW-1:0] ka, kc;
    ot_dp_clk_landing_cas #(.W(W), .DEPTH(D), .WFALL(0) `RP) u_a (.fclk(fclk), .t_rst_n(fstart), .clk(clk), .rst_n(rst_n), .strap_k(ka), .d(d), .q(qa), .ready(ra), .fault(fa));
    ot_dp_clk_landing_cas #(.W(W), .DEPTH(D), .WFALL(1) `RP) u_c (.fclk(fclk), .t_rst_n(fstart), .clk(clk), .rst_n(rst_n), .strap_k(kc), .d(d), .q(qc), .ready(rc), .fault(fc));
    logic [W-1:0] qh [0:3]; logic rh [0:3];
    function automatic logic [W-1:0] qref(int o); return o == 0 ? qc : qh[o-1]; endfunction
    function automatic logic rref(int o); return o == 0 ? rc : rh[o-1]; endfunction
    initial begin
        if (!$value$plusargs("seed=%d", seed)) seed = 1;
        if (!$value$plusargs("n=%d", ncase)) ncase = 100;
        for (int t = 0; t < ncase; t++) begin
            phase = 50 + $urandom(seed + t) % 700;
            fs_at = 2 + $urandom % 20; rs_at = $urandom % 2; k = 1 + $urandom % 3;
            kc = KW'(k); ka = KW'(k + `KDELTA);
            fstart = 0; rst_n = 0; for (int i = 0; i < 4; i++) begin qh[i] = '0; rh[i] = 0; end
            fork
                begin
                    for (int c = 0; c < 140; c++) begin
                        #416 fclk = 1; #1;
                        d = {$urandom, $urandom};
                        if (c == fs_at) fstart = 1;
                        #416 fclk = 0;
                    end
                end
                begin
                    #(phase);
                    for (int c = 0; c < 140; c++) begin
                        #416 clk = 1; #1;
                        if (fa || fc) nfault++;
                        if (ra && rref(`OFF)) begin
                            nready++;
                            if (qa === qref(`OFF) && !fa) nmatch++; else errs++;
                        end
                        for (int i = 3; i > 0; i--) begin qh[i] = qh[i-1]; rh[i] = rh[i-1]; end
                        qh[0] = qc; rh[0] = rc;
                        #416 clk = 0;
                        if (c == fs_at + rs_at) rst_n = 1;
                    end
                end
            join
            fstart = 0; rst_n = 0;
            repeat (12) begin #416 fclk = 1; #1 clk = 1; #416 fclk = 0; clk = 0; end
        end
        $display("WRISE_EQUIV cases=%0d ready_cycles=%0d match=%0d faults=%0d errors=%0d %s", ncase, nready, nmatch, nfault, errs, (errs == 0 && nready > 0) ? "PASS" : "FAIL");
        $finish;
    end
endmodule
