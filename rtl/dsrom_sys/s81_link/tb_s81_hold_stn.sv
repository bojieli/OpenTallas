`timescale 1ns/1ps
// tb_s81_hold_stn (S81-ROWS-R2/SERDES 12-01): ot_pdie_pma_reset_hold with OT_S81_SERDES_INCORE_STN (one local release stage in
// front of rst_sync) vs the same source with the define off (module ..._ref).  Asserts: (1) core_rst_n / hold_ready fall at the same
// instant as the reference on rst_n low OR pma_lock low (asynchronous assert unchanged); (2) release: scenario A (rst_n last) the
// DUT rises exactly ONE pma_rck edge after the reference; scenario B (pma_lock last by > 5 edges) both rise on the same edge.
module tb_s81_hold_stn;
    parameter integer EXPECT_A = 1;
    reg rck = 0, rst_n = 0, lock = 0;
    always #0.5 rck = ~rck;
    wire cr, hr, crr, hrr;
    ot_pdie_pma_reset_hold #(.HOLD_EDGES(16)) dut (.rst_n(rst_n), .pma_lock(lock), .pma_rck(rck), .core_rst_n(cr), .hold_ready(hr));
    ot_pdie_pma_reset_hold_ref #(.HOLD_EDGES(16)) u_rf (.rst_n(rst_n), .pma_lock(lock), .pma_rck(rck), .core_rst_n(crr), .hold_ready(hrr));
    integer bad = 0, ea, eb, n;
    integer t_d, t_r;
    task automatic scen(input integer rst_last, output integer delta);
        begin
            rst_n = 0; lock = 0; repeat (6) @(posedge rck);
            #0.1; if (cr !== 1'b0 || crr !== 1'b0) bad = bad + 1;
            if (rst_last) begin lock = 1; repeat (8) @(posedge rck); #0.2 rst_n = 1; end
            else begin rst_n = 1; repeat (8) @(posedge rck); #0.2 lock = 1; end
            t_d = -1; t_r = -1; n = 0;
            while (n < 200 && (t_d < 0 || t_r < 0)) begin
                @(posedge rck); #0.1; n = n + 1;
                if (cr === 1'b1 && t_d < 0) t_d = n;
                if (crr === 1'b1 && t_r < 0) t_r = n;
            end
            delta = t_d - t_r;
            // asynchronous re-assert
            #0.2 rst_n = 0; #0.05; if (cr !== 1'b0 || crr !== 1'b0) bad = bad + 1;
            rst_n = 1; repeat (3) @(posedge rck);
            #0.2 lock = 0; #0.05; if (cr !== 1'b0 || crr !== 1'b0) bad = bad + 1;
        end
    endtask
    integer dA, dB;
    initial begin
        scen(1, dA); scen(0, dB);
        $display("TB_S81_HOLD_STN delta_rst_last=%0d delta_lock_last=%0d bad=%0d", dA, dB, bad);
        if (dA == EXPECT_A && dB == 0 && bad == 0) $display("TB_S81_HOLD_STN PASS"); else $display("TB_S81_HOLD_STN FAIL");
        $finish;
    end
endmodule
