`timescale 1ns/1ps
module tb;
    reg clk=0, r_ce_in=0, w_ce_in=0;
    reg [6:0] r_addr_in=0, w_addr_in=0;
    reg [255:0] wd_in=0, w_mask_in=0;
    reg [1:0] rr_en=0, cr_en=0;
    reg [13:0] rr_addr=0;
    reg [15:0] cr_sel=0;
    wire [255:0] ref_out, actual;
    reference reference_model(.rd_out(ref_out), .*);
    ot_sram_1r1w_128x256_m1_r2c2 candidate(.rd_out(actual), .*);
    always #5 clk = ~clk;
    integer cycle=0, seed=8319045, j, z, masked=0, collisions=0, duplicate_rows=0, duplicate_columns=0;
    task sample;
        @(posedge clk); #1;
        if (ref_out !== actual) $fatal(1,"read result at cycle %0d",cycle);
        for (z=0; z<130; z=z+1)
            if (reference_model.arr[z] !== candidate.rows[z])
                $fatal(1,"row state %0d at cycle %0d",z,cycle);
        cycle=cycle+1;
    endtask
    initial begin
        for (integer step=0; step<1800; step=step+1) begin
            @(negedge clk);
            r_addr_in=$random(seed); w_addr_in=$random(seed);
            rr_en=$random(seed); cr_en=$random(seed); rr_addr=$random(seed); cr_sel=$random(seed);
            w_ce_in=$random(seed); r_ce_in=$random(seed);
            for (j=0;j<8;j=j+1) begin wd_in[32*j+:32]=$random(seed); w_mask_in[32*j+:32]=$random(seed); end
            if (step<128) begin rr_en=0;cr_en=0;w_ce_in=1;r_ce_in=1;w_addr_in=step;r_addr_in=step;w_mask_in='1; end
            else begin
                if (step%3==0) begin w_addr_in=rr_addr[6:0]; rr_en[0]=1; end
                if (step%5==0) begin rr_addr[13:7]=rr_addr[6:0];rr_en=3;w_addr_in=rr_addr[6:0];duplicate_rows++;end
                if (step%7==0) begin cr_sel[15:8]=cr_sel[7:0];cr_en=3;duplicate_columns++;end
                if (step%2==0) begin r_addr_in=w_addr_in; r_ce_in=1; w_ce_in=1; collisions++;end
                if (w_ce_in && w_mask_in!='1 && w_mask_in!='0) masked++;
            end
            sample();
        end
        $display("PASS edges=%0d full_physical_rows_per_edge=130 masked_writes=%0d same_address_rw=%0d duplicate_row_repairs=%0d duplicate_column_repairs=%0d",cycle,masked,collisions,duplicate_rows,duplicate_columns);
        $finish;
    end
endmodule
