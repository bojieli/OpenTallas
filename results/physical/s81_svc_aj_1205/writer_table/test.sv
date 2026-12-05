module test;
    reg clk = 0;
    reg [7:0] rd;
    reg [23:0] wa;
    reg [5:0] en;
    wire [1:0] ref_data, got_data, bad_data;
    ref_table base(rd, ref_data, wa, {3{clk}}, en);
    aj_writer_table candidate(rd, got_data, wa, {3{clk}}, en);
    wrong_table mutant(rd, bad_data, wa, {3{clk}}, en);
    integer faults = 0, checks = 0, collisions = 0, caught = 0;
    task sample;
        begin
            #1;
            checks = checks + 1;
            if (ref_data !== got_data) faults = faults + 1;
            if (ref_data !== bad_data) caught = caught + 1;
        end
    endtask
    initial begin
        for (integer t=0; t<8192; t=t+1) begin
            rd = $urandom;
            wa = $urandom;
            en = $urandom;
            if (t < 160) begin wa = {3{t[7:0]}}; en = 3; end
            else if (t % 4 == 0) begin
                wa[15:8] = wa[7:0];
                wa[23:16] = wa[7:0];
                if (wa[7:0] < 160 && en[1:0] != 0 && en[5:4] != 0) collisions = collisions + 1;
            end
            sample;
            clk = 1;
            rd = wa[7:0]; sample;
            rd = wa[15:8]; sample;
            rd = wa[23:16]; sample;
            rd = $urandom; sample;
            clk = 0;
        end
        if (faults || caught < 100 || collisions < 100) $fatal(1,"faults %0d caught %0d collisions %0d",faults,caught,collisions);
        $display("WRITER_TABLE PASS checks %0d faults %0d simultaneous collisions %0d missing-forward mismatches %0d",checks,faults,collisions,caught);
    end
endmodule
