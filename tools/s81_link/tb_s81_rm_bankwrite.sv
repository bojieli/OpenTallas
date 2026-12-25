module tb;
    reg wclk=0, rclk=0, reset_n=0, valid=0;
    reg [511:0] payload=0;
    wire [511:0] actual, expected;
    wire actual_fault, expected_fault;
    wire [7:0] bank_select;
    integer wphase=3, rphase=5, keys=0, mismatches=0, writes=0, pushes=0;
    integer occupancy_sheds=0, full_drops=0;
    integer seed=5;
    reg [3:0] write_ptr, read_ptr_gray;
    reg [7:0] expected_select;
    always #(wphase) wclk = ~wclk;
    always #(rphase) rclk = ~rclk;
    ot_s81_rate_match_rt dut(wclk, reset_n, valid, payload, rclk, reset_n, {8{reset_n}}, actual, actual_fault);
    ot_s81_rate_match_rt_ref ref_dut(wclk, reset_n, valid, payload, rclk, reset_n, {8{reset_n}}, expected, expected_fault);
    genvar bank;
    for (bank=0; bank<8; bank=bank+1)
        assign bank_select[bank] = dut.g_write_bank[bank].bank_push;
    initial begin
        if ($value$plusargs("rphase=%d", rphase)) begin end
        if ($value$plusargs("seed=%d", seed)) begin end
        seed = $urandom(seed);
        // Freeze the pointer state and test every modular occupancy, including unused encodings.
        for (integer wi=0; wi<16; wi=wi+1)
            for (integer ri=0; ri<16; ri=ri+1)
                for (integer vi=0; vi<2; vi=vi+1)
                    for (integer ii=0; ii<2; ii=ii+1) begin
                        write_ptr=wi; read_ptr_gray=ri; valid=vi; payload[1:0]=ii ? 2 : 3;
                        force dut.wp=write_ptr;
                        force dut.rp_g2=read_ptr_gray;
                        force ref_dut.wp=write_ptr;
                        force ref_dut.rp_g2=read_ptr_gray;
                        #1;
                        expected_select = ref_dut.push ? (8'b1 << (wi & 7)) : 0;
                        if (bank_select !== expected_select) begin
                            mismatches++;
                            if (mismatches<3) $display("TRUTH-MISMATCH wp=%d gray=%d v=%d idle=%d",wi,ri,vi,ii);
                        end
                        keys++;
                    end
        release dut.wp;
        release dut.rp_g2;
        release ref_dut.wp;
        release ref_dut.rp_g2;
        for (integer edge_index=0; edge_index<6000; edge_index=edge_index+1) begin
            @(negedge wclk);
            reset_n = (edge_index % 571) > 7;
            payload = {$urandom(),$urandom(),$urandom(),$urandom(),$urandom(),$urandom(),$urandom(),$urandom(),
                       $urandom(),$urandom(),$urandom(),$urandom(),$urandom(),$urandom(),$urandom(),$urandom()};
            payload[1:0] = ($urandom % 4) ? 2 : 3;
            valid = ($urandom % 10) != 0;
            #1;
            if (reset_n) begin
                writes += int'(valid);
                pushes += int'(ref_dut.push);
                occupancy_sheds += int'(valid && ref_dut.idle && !ref_dut.full && ref_dut.fill_w>=6);
                full_drops += int'(valid && ref_dut.full);
            end
            if ({actual, actual_fault, dut.wp, dut.wp_g, dut.rp, dut.rp_g} !==
                {expected, expected_fault, ref_dut.wp, ref_dut.wp_g, ref_dut.rp, ref_dut.rp_g}) mismatches++;
            for (integer i=0; i<8; i=i+1)
                if (dut.mem[i] !== ref_dut.mem[i]) mismatches++;
        end
        $display("BANKWRITE keys=%d writes=%d pushes=%d idle_sheds=%d full=%d mismatches=%d",keys,writes,pushes,occupancy_sheds,full_drops,mismatches);
        $finish;
    end
endmodule
