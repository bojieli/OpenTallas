`timescale 1ns/1ps
module tb;
    reg wclk=0, rclk=0, w_ce_in=0, r_ce_in=0;
    reg [6:0] w_addr_in=0, r_addr_in=0;
    reg [63:0] wd_in=0, w_mask_in=0;
    wire [63:0] ref_out,actual;
    reference ref_model(.rd_out(ref_out), .*);
    ot_sram_1r1w2c_128x64_m1 dut(.rd_out(actual), .*);
    integer seed=519065, idx, row, edges, read_count=0, write_count=0, concurrent_count=0;
    initial begin
        for (idx=0; idx<2400; idx=idx+1) begin
            edges=1+($unsigned($random(seed))%3);
            w_addr_in=$random(seed); r_addr_in=$random(seed);
            w_ce_in=$random(seed); r_ce_in=$random(seed);
            wd_in={$random(seed),$random(seed)};
            w_mask_in={$random(seed),$random(seed)};
            if (idx<128) begin edges=1;w_ce_in=1;w_addr_in=idx;w_mask_in='1;end
            if (idx>=128 && idx<256) begin edges=2;r_ce_in=1;r_addr_in=idx-128;end
            // The FIFO interface excludes a simultaneous read and write of one slot.
            if(edges==3 && w_ce_in && r_ce_in && r_addr_in==w_addr_in)
                r_addr_in=r_addr_in+1'b1;
            #2; {rclk,wclk}=edges[1:0]; #1;
            if (edges[0] && w_ce_in) write_count++;
            if (edges[1] && r_ce_in) read_count++;
            if (edges==3 && w_ce_in && r_ce_in) concurrent_count++;
            if (actual!==ref_out) $fatal(1,"read at step %0d",idx);
            for(row=0;row<128;row=row+1)
                if(dut.rows[row]!==ref_model.arr[row]) $fatal(1,"state at step %0d row %0d",idx,row);
            {rclk,wclk}=0; #1;
        end
        $display("PASS steps=%0d reads=%0d writes=%0d concurrent_distinct_slot=%0d",idx,read_count,write_count,concurrent_count);
        $finish;
    end
endmodule
