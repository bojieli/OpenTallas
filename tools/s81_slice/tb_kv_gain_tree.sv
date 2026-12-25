`timescale 1ns/1ps
module tb_gain_tree;
    parameter [63:0] KST = 0;
    parameter [47:0] XD = 0;
    reg clk = 0, rst_n = 0;
    reg [4:0] ctrl;
    reg [31:0] valid;
    reg [127:0] payload;
    ot_s81sl_kv_bank #(.KST(KST), .XD(XD)) dut (.sk(clk), .rst_n(rst_n));
    assign dut.kt_gk = ctrl[4];
    assign dut.kt_gr = ctrl[3:2];
    assign dut.kt_gw = ctrl[1:0];
    for (genvar j=0;j<4;j++) begin
        assign dut.kt_v[j] = valid;
        // Tag each quarter and lane independently to check payload alignment.
        for (genvar k=0;k<32;k++) begin
            assign dut.kt_d[j][128*k+:128] = payload ^ (32*j + k);
        end
    end
    for (genvar i=0;i<64;i++) begin
        localparam integer KD = KST[4*(i/4)+:4];
        localparam integer D = (KD ? KD : 3 + XD[3:0]) + XD[47:44];
        localparam integer POS = i/2 + 64*(i%2);
        wire [127:0] low = payload ^ POS;
        wire [127:0] high = payload ^ (POS + 32);
        wire [260:0] ref_data;
        wire ref_v;
        ot_hdc_delay #(.W(261), .D(D)) gold (.clk(clk), .rst_n(rst_n),
            .d({high,low,ctrl}),.q(ref_data));
        ot_hdc_delay #(.W(1), .D(D), .RESET(1)) gold_v (.clk(clk), .rst_n(rst_n),
            .d(valid[i/2]),.q(ref_v));
        always @(negedge clk) begin
            if ({dut.g_kve[i].iv, dut.g_kve[i].ix, dut.g_kve[i].igk, dut.g_kve[i].igr, dut.g_kve[i].igw} !== {ref_v,ref_data})
                $fatal(1,"lane %0d depth %0d mismatch at %t",i,D,$time);
        end
    end
`ifdef OT_S81_KV_GAIN_TREE
    if (KST == 0 && XD == 0) begin
        // Guard against a no-op switch silently falling back to the old path.
        always @(negedge clk)
            if (dut.gain_q !== {64{dut.g_kve[0].igk, dut.g_kve[0].igr, dut.g_kve[0].igw}})
                $fatal(1,"gain tree output differs across lanes");
    end
`endif
    integer cycle;
    initial begin
        for (cycle=0;cycle<80;cycle=cycle+1) begin
            rst_n = cycle > 2 && cycle != 45;
            ctrl = cycle[4:0];
            valid = $random;
            payload = {$random,$random,$random,$random};
            #1; clk=1; #1; clk=0; #1;
        end
        $display("PASS");
    end
endmodule
