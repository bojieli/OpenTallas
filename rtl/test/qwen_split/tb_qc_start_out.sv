`timescale 1ns/1ps
// START source bench: the real system face (all functional inputs idle) boots from a ROM table, ot_qc_start_out drives START.
// MODE 0 good table: START low in reset, up only after END, falls without a clock edge at the second reset, up again after the
//        second boot, unmoved by a link-only event.   MODE 1 faulty row: never START, face fault visible.  MODE 2 no END: never START.
// MUT 1: START register without reset.  2: START held across the reset.  3: fault ignored (needs MODE 1).  4: START from the reset
//        release instead of the boot.  Every mutant has to FAIL.
module ot_rom_4096x72_m8 #(parameter VIAMAP = "", INSTANCE = "") (input wire clk, ce_in, input wire [11:0] addr_in, output reg [71:0] rd_out);
    integer mode; initial if (!$value$plusargs("MODE=%d", mode)) mode = 0;
    // row = {target, address, reserved, data}: first-token offset, one T / L / E row, END
    function automatic [71:0] row(input [11:0] a);
        case (a)
            12'd2048: row = {4'd6, 8'd0, 28'd0, 32'd4000};
            12'd2049: row = {4'd3, 8'd1, 28'd0, 32'd5};
            12'd2050: row = {4'd4, 8'd1, (mode == 1) ? 28'd1 : 28'd0, 32'd7};
            12'd2051: row = {4'd5, 8'd1, 28'd0, 32'd9};
            12'd2060: row = (mode == 2) ? {4'd5, 8'd1, 60'd1} : {4'd15, 68'd0};
            default:  row = {4'd5, 8'd1, 28'd0, 32'd9};
        endcase
    endfunction
    always @(posedge clk) if (ce_in) rd_out <= row(addr_in);
endmodule
module tb_qc_start_out;
    integer mode, mut, errs = 0, i, t_end, t_up; reg ck = 0, rst_n = 0, abort = 0; always #0.4165 ck = ~ck;
    wire boot_ok, face_fault, s_good; reg s_mut1 = 0, s_mut4 = 0; reg held = 0;
    `include "face_inst.svh"
    ot_qc_start_out u_start (.clk(ck), .rst_n(rst_n), .boot_ok_i(boot_ok), .start_o(s_good));
    always @(posedge ck) s_mut1 <= boot_ok;
    always @(posedge ck) if (s_good) held <= 1;
    always @(posedge ck or negedge rst_n) if (!rst_n) s_mut4 <= 0; else s_mut4 <= 1;
    reg s_mut3 = 0; always @(posedge ck or negedge rst_n) if (!rst_n) s_mut3 <= 0; else s_mut3 <= `CORE.boot_done;
    wire start = mut == 1 ? s_mut1 : mut == 2 ? (s_good | held) : mut == 3 ? s_mut3 : mut == 4 ? s_mut4 : s_good;
    task err(input [8*48-1:0] s); begin errs = errs + 1; if (errs < 6) $display("ERR %0t %0s", $time, s); end endtask
    // START never without a completed, clean boot
    always @(negedge ck) if (rst_n && start && !(`CORE.boot_done && !`CORE.boot_fault)) err("START without a clean completed boot");
    always @(negedge ck) if (!rst_n && start) err("START during reset");
    task boot_wait(input integer lim, output integer n); begin n = 0; while (!start && n < lim) begin @(negedge ck); n = n + 1; end end endtask
    initial begin
        if (!$value$plusargs("MODE=%d", mode)) mode = 0; if (!$value$plusargs("MUT=%d", mut)) mut = 0;
        repeat (600) @(negedge ck);
        rst_n = 1; boot_wait(6000, t_up);
        if (mode == 0) begin
            if (!start) err("no START after a good boot"); else $display("INFO START %0d clocks after reset release", t_up);
            repeat (50) @(negedge ck); if (!start) err("START dropped without a reset");
            // link-only reset: the face sees at most the link's epoch_abort; no second boot, START stays
            abort = 1; repeat (3) @(negedge ck); abort = 0;
            repeat (200) begin @(negedge ck); if (!start || !`CORE.boot_done) err("START or boot_done moved on a link abort"); end
            #0.1 rst_n = 0; #0.05 if (start) err("START not down at the reset edge");     // between clock edges
            repeat (600) @(negedge ck); rst_n = 1;
            @(negedge ck); if (start) err("START up right after the second release");
            boot_wait(6000, t_end); if (!start) err("no START after the second boot"); else $display("INFO second START %0d clocks", t_end);
            if (t_end + 1 != t_up) err("second boot takes another time");
        end else begin
            if (start) err("START after a faulty or endless boot");
            repeat (100) @(negedge ck); if (!face_fault) err("fault not visible at the face output");
        end
        $display("QC_START_%s MODE=%0d MUT=%0d errors=%0d", errs ? "FAIL" : "PASS", mode, mut, errs); $finish;
    end
endmodule
