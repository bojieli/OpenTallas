`timescale 1ns/1ps
module tb;
    reg wclk = 0, rclk = 0, w_ce_in = 0, r_ce_in = 0;
    reg [4:0] r_addr_in = 0, w_addr_in = 0;
    reg [63:0] wd_in = 0, w_mask_in = 0;
    wire [63:0] gold, actual;
    ot_sram_1r1w2c_32x64_m1 original (.rd_out(gold), .*);
    edge32_candidate impl (.rd_out(actual), .*);
    integer checks = 0, concurrent = 0, holds = 0, seed = 12631;
    integer i, tick, w_period, r_period, phase;
    reg wr, rd;
    task automatic check_read;
        begin
            if ($isunknown(gold) || gold !== actual)
                $fatal(1,"mismatch check=%0d time=%0t read=%d expected=%h actual=%h",
                       checks,$time,r_addr_in,gold,actual);
            checks = checks + 1;
        end
    endtask
    task automatic write(input [4:0] address, input [63:0] data, mask);
        begin
            w_addr_in=address; wd_in=data; w_mask_in=mask; w_ce_in=1;
            #2 wclk=1; #2 wclk=0; #2;
        end
    endtask
    task automatic read(input [4:0] address);
        begin
            r_addr_in=address; r_ce_in=1;
            #2 rclk=1; #2 check_read(); rclk=0; #2;
        end
    endtask
    initial begin
        // Initialize every bit before comparison, including in the reference.
        for (i=0;i<32;i=i+1) write(i, {32'hcafebabe,i}, '1);
        for (i=0;i<32;i=i+1) read(i);
        for (i=0;i<64;i=i+1) begin
            read(i);
            write(i, ~gold, 64'b1 << i);
            read(i);
            write(i, ~gold, '0);
            read(i);
        end
        // Periods in ticks. Change all write inputs while the write clock
        // is high too, to verify that writes sample only on rising edges.
        for (phase=0;phase<4;phase=phase+1) begin
            w_period = phase == 1 ? 7 : 4;
            r_period = phase == 0 ? 4 : phase == 1 ? 3 : 7;
            for (tick=0;tick<1400;tick=tick+1) begin
                wr = tick % w_period == 0;
                rd = (tick+phase) % r_period == 0;
                w_addr_in=$random(seed); r_addr_in=$random(seed);
                wd_in={$random(seed),$random(seed)};
                w_mask_in={$random(seed),$random(seed)};
                w_ce_in=$random(seed); r_ce_in=$random(seed);
                if (wr && rd && w_ce_in && r_ce_in) begin
                    if (w_addr_in == r_addr_in) r_addr_in=r_addr_in+1;
                    concurrent=concurrent+1;
                end
                if (!rd || !r_ce_in) holds=holds+1;
                #2;
                if (wr) wclk=1;
                else if (tick % w_period == 2) wclk=0;
                if (rd) rclk=1;
                else if ((tick+phase)%r_period == 1) rclk=0;
                #2 check_read();
            end
            wclk=0; rclk=0; #2;
            for (i=0;i<32;i=i+1) read(i);
        end
        if (concurrent<50 || holds<4000) $fatal(1,"coverage");
        $display("PASS checks=%0d simultaneous_distinct_rows=%0d holds=%0d",checks,concurrent,holds);
        $finish;
    end
endmodule
