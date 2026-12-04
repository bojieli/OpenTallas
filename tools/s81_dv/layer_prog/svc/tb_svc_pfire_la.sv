`timescale 1ns/1ps
// FUND-SVC: lock-step of dsdv_svc_pfire_la against the combinational strobe it replaces, with the att's jc / go / header
// timing (tjob_o one edge after the header, go at least two edges after it, jc = go ? 1 : saturate(jc + 1), pk advances on
// the taken fire).  The taken fire is the DUT's own; the reference is evaluated from the same state every edge.
// +jobs=N +seed=S.  PASS only with 0 mismatches and every job's beat count = ceil(T / 4).
module tb_svc_pfire_la;
    reg ck = 0; always #5 ck = !ck;
    reg rn = 0, go = 0;
    reg [15:0] pio = 0, jc = 0; reg [9:0] tjob = 0; reg [7:0] pk = 0;
    wire fire;
    dsdv_svc_pfire_la dut (.ck(ck), .rn(rn), .go(go), .taken(fire), .pio(pio), .jcs(jc), .tjob(tjob), .pk(pk), .fire(fire));
    wire [9:0] nbt = (tjob + 10'd3) >> 2;
    wire ref_fire = pio != 0 && 10'(pk) < nbt && jc == pio + {7'd0, pk, 1'b0};
    integer mism = 0, beats = 0, bad_jobs = 0, jobs, seed, j, cyc = 0, total = 0, sat_jobs = 0;
    always @(posedge ck) begin
        cyc <= cyc + 1;
        if (rn) begin
            if (fire !== ref_fire) begin
                mism <= mism + 1;
                if (mism < 5) $display("MISMATCH cyc=%0d job=%0d fire=%b ref=%b jc=%0d pio=%0d pk=%0d T=%0d", cyc, j, fire, ref_fire, jc, pio, pk, tjob);
            end
            if (fire) beats <= beats + 1;
            jc <= go ? 16'd1 : (jc == 16'hffff ? jc : jc + 1'b1);
            if (go) pk <= 0; else if (fire) pk <= pk + 1'b1;
        end
    end
    task automatic step(input integer n); repeat (n) @(negedge ck); endtask
    initial begin
        integer t, p, len, gd, w;
        if (!$value$plusargs("jobs=%d", jobs)) jobs = 200;
        if (!$value$plusargs("seed=%d", seed)) seed = 1;
        void'($urandom(seed));
        step(3); rn = 1; step(3);
        for (j = 0; j < jobs; j++) begin
            t = 1 + $urandom % 640;
            case ($urandom % 8)
                0: p = 0;                                   // P path off
                1: p = 1;
                2: p = 2;
                default: p = 3 + $urandom % 700;
            endcase
            if (j == 7) p = 65535 - 40;                     // the beats run into jc saturation
            len = (p == 0) ? 20 : p + 2 * ((t + 3) / 4) + 4 + $urandom % 40;
            if (j == 11) len = 66000;                       // a share longer than jc: saturated idle
            // the GO header: pio at this edge, tjob_o one edge later, go gd edges after
            // schedule rule of a share: it ends after PIO of the NEXT job's beat position (the previous job has drained)
            if (p != 0) begin w = 0; while (jc != 16'hffff && jc <= p + 2 * pk && w < 70000) begin step(1); w++; end end
            pio = p; step(1); tjob = t; gd = 1 + $urandom % 12; step(gd);
            go = 1; step(1); go = 0; beats = 0;
            step(len);
            total += beats;
            if (j == 7) sat_jobs++;
            if (p != 0 && p < 60000 && beats != (t + 3) / 4) begin bad_jobs++; if (bad_jobs < 5) $display("BEATS job=%0d got=%0d want=%0d p=%0d", j, beats, (t + 3) / 4, p); end
            if (p == 0 && beats != 0) bad_jobs++;
        end
        $display("PFIRELA jobs=%0d beats=%0d mismatches=%0d bad_jobs=%0d verdict=%s", jobs, total, mism, bad_jobs,
            (mism == 0 && bad_jobs == 0 && total > 0) ? "PASS" : "FAIL");
        $finish;
    end
endmodule
