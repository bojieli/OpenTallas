`timescale 1ns/1ps
// Lockstep of the two calendar-valid terms of ot_s81sl_xs4 on ot_s81sl_xs4_cal:
//   old = primed || active || (|action)      new = primed || active || last_q
// They must agree on every cycle, except: a calendar whose last row has no END and an all-zero action (faulted) gives
// new = 1, old = 0 for exactly one cycle.  Red controls: +MODE=1 (no third term), +MODE=2 (action[72] only).
//   verilator --binary -j 8 --top-module tb_s81sl_xs4_calv ot_s81sl_xs4.sv <its filelist> tb_s81sl_xs4_calv.sv
module tb_s81sl_xs4_calv;
    reg clk = 0; always #5 clk = ~clk;
    reg rst_n = 0, prime = 0, start = 0; reg [11:0] base = 0; reg [12:0] len = 0;
    wire [11:0] addr; wire [74:0] action; wire active, primed, fault, last_q;
    reg [71:0] rom_a [0:4095], rom_t [0:4095]; reg [71:0] ra, rt;
    always @(posedge clk) begin ra <= rom_a[addr]; rt <= rom_t[addr]; end
    ot_s81sl_xs4_cal dut (.ck(clk), .rg({17{rst_n}}), .prime(prime), .stage_start(start), .base(base), .length(len),
        .rom_addr(addr), .rom_action(ra), .rom_time(rt), .action(action), .active(active), .primed(primed),
        .fault(fault), .last_q(last_q));
    integer mode = 0, t, i, n, kind, ts, c, w;
    integer cycles = 0, mism = 0, expect_diff = 0, got_diff = 0, finished = 0, faulted = 0;
    integer kinds [0:4];
    wire old_v = primed || active || (|action);
    wire new_v = primed || active || (mode == 1 ? 1'b0 : mode == 2 ? action[72] : last_q);
    reg allzero_noend = 0;
    always @(negedge clk) if (rst_n) begin
        cycles = cycles + 1;
        if (old_v !== new_v) begin
            if (allzero_noend && !old_v && new_v && last_q && action === 75'd0) got_diff = got_diff + 1;
            else mism = mism + 1;
        end
    end
    initial begin
        void'($value$plusargs("MODE=%d", mode));
        for (i = 0; i < 5; i = i + 1) kinds[i] = 0;
        for (t = 0; t < 3000; t = t + 1) begin
            // 0 good, 1 last row without END, 2 as 1 with an all-zero action, 3 END before the last row, 4 bad timestamp
            kind = t % 5; n = 1 + $urandom % 24; base = $urandom % 4000; len = n[12:0]; ts = 1 + $urandom % 4;
            for (i = 0; i < n; i = i + 1) begin
                rom_a[base + i] = {$urandom, $urandom, 8'($urandom)};
                if ($urandom % 4 == 0) rom_a[base + i] = 72'd0;            // all-zero rows inside a calendar
                rom_t[base + i] = 72'd0; rom_t[base + i][26:3] = ts[23:0];
                ts = ts + 1 + $urandom % 6;
            end
            rom_t[base + n - 1][0] = 1'b1;
            if (kind == 1 || kind == 2) rom_t[base + n - 1][0] = 1'b0;
            if (kind == 1) rom_a[base + n - 1][0] = 1'b1;
            if (kind == 2) rom_a[base + n - 1] = 72'd0;
            if (kind == 3 && n > 1) rom_t[base + ($urandom % (n - 1))][0] = 1'b1;
            if (kind == 4 && n > 1) rom_t[base + 1 + ($urandom % (n - 1))][26:3] = 24'd0;
            rst_n = 0; prime = 0; start = 0; repeat (3) @(negedge clk);
            allzero_noend = (kind == 2); rst_n = 1; repeat (2) @(negedge clk);
            prime = 1; @(negedge clk); prime = 0;
            for (w = 0; w < 30 && !primed; w = w + 1) @(negedge clk);
            repeat ($urandom % 3) @(negedge clk);
            start = 1; @(negedge clk); start = 0;
            repeat (3) @(negedge clk);
            for (w = 0; w < 400 && active; w = w + 1) @(negedge clk);
            if (!active) begin finished = finished + 1; kinds[kind] = kinds[kind] + 1; if (kind == 2) expect_diff = expect_diff + 1; end
            if (fault) faulted = faulted + 1;
            repeat (4) @(negedge clk);
        end
        $display("CALV mode=%0d cycles=%0d mismatch=%0d allzero_diff=%0d expected=%0d finished=%0d faulted=%0d kinds=%0d/%0d/%0d/%0d/%0d",
                 mode, cycles, mism, got_diff, expect_diff, finished, faulted, kinds[0], kinds[1], kinds[2], kinds[3], kinds[4]);
        $display((mism == 0 && got_diff == expect_diff && expect_diff > 0 && kinds[0] > 0 && kinds[1] > 0) ? "CALV PASS" : "CALV FAIL");
        $finish;
    end
endmodule
