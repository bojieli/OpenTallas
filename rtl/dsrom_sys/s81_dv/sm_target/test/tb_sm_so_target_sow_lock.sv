`timescale 1ns/1ps
// SVC-ARCH lock-step: dsdv_sm_so_target with OT_SVC_SOW_STG against the unpatched text, every output every cycle
module tb_sm_so_target_sow_lock;
    parameter integer SEED = 1, NJ = 400;
    reg clk = 0, rst_n = 0; always #1 clk = ~clk;
    reg [3:0] head; reg cfg_v = 0; reg [19:0] cfg_owner; reg [7:0] cfg_se, cfg_so; reg [13:0] cfg_obase;
    reg [15:0] cfg_first, cfg_last, cfg_read, cfg_retire; reg op_st = 0; reg [3:0] op_kind = 0; reg [7:0] op_jid = 0;
    reg w_v = 0; reg [13:0] w_a = 0; reg [15:0] w_m = 0; reg [511:0] w_d = 0; reg [11:0] w_st = 0;
    wire [1090:0] o_r, o_d;
    `define PORTS(o) (.clk(clk), .rst_n(rst_n), .head(head), .cfg_v(cfg_v), .cfg_owner(cfg_owner), .cfg_se_jid(cfg_se), \
        .cfg_so_jid(cfg_so), .cfg_obase(cfg_obase), .cfg_first(cfg_first), .cfg_last(cfg_last), .cfg_read(cfg_read), \
        .cfg_retire(cfg_retire), .op_st(op_st), .op_kind(op_kind), .op_jid(op_jid), .w_v(w_v), .w_a(w_a), .w_m(w_m), \
        .w_d(w_d), .w_st(w_st), .g_v(o[0]), .g_idx(o[7:1]), .g_d(o[1031:8]), .g_owner(o[1051:1032]), .g_group(o[1052]), \
        .retired(o[1053]), .retire_error(o[1054]), .retire_owner(o[1074:1055]), .fault(o[1075]), .fault_code(o[1087:1076]))
    assign o_r[1090:1088] = 0; assign o_d[1090:1088] = 0;
    dsdv_sm_so_target_ref #(.HEAD(-1)) u_ref `PORTS(o_r);
    dsdv_sm_so_target #(.HEAD(-1)) u_dut `PORTS(o_d);
    integer errs = 0, gv = 0, ret = 0, flt = 0, cyc = 0, tight = 0;
    always @(posedge clk) begin
        cyc <= cyc + 1;
        // g_d is an unreset capture of the bank outputs: compared when it is meaningful (a gather beat) 
        if (rst_n && ({o_r[1087:1032], o_r[7:0]} !== {o_d[1087:1032], o_d[7:0]} || (o_r[0] && o_r[1031:8] !== o_d[1031:8]))) begin
            errs = errs + 1; if (errs < 10) $display("MISMATCH t=%0t gv %b/%b fault %h/%h", $time, o_r[0], o_d[0], o_r[1087:1076], o_d[1087:1076]);
        end
        if (rst_n && o_r[0]) gv = gv + 1;
        if (rst_n && o_r[1053]) begin ret = ret + 1; if (o_r[1054]) flt = flt + 1; end
    end
    integer j, k, mode, gap, first, last, rd, rt, nrow, seed;
    task tick; begin @(posedge clk); #0.1; end endtask
    task idle; begin cfg_v = 0; op_st = 0; w_v = 0; end endtask
    initial begin
        seed = SEED; head = $random(seed);
        repeat (4) tick; rst_n = 1; repeat (4) tick;
        for (j = 0; j < NJ; j = j + 1) begin
            mode = $urandom(seed) % 10;            // 0..5 legal (0,1 tight), 6 illegal config, 7 bad row, 8 short, 9 reset inside
            nrow = (mode == 8) ? 20 : 32;
            // schedule in target cycles after the config edge: SE op at 2, SO op at 6, rows from `first`
            gap = (mode < 2) ? 0 : $urandom(seed) % 3;
            first = 10 + $urandom(seed) % 4;
            last = first + nrow * (gap + 1) - 1 - gap + ((mode < 2) ? 0 : $urandom(seed) % 5);
            rd = last + 2 + ((mode < 2) ? 0 : $urandom(seed) % 6);
            if (mode == 6) rd = last + 1 - $urandom(seed) % 2;
            rt = rd + 35 + $urandom(seed) % 4;
            if (mode < 2) tight = tight + 1;
            cfg_owner = $random(seed); cfg_se = $random(seed); cfg_so = $random(seed); cfg_obase = $random(seed);
            cfg_first = first; cfg_last = last; cfg_read = rd; cfg_retire = rt;
            cfg_v = 1; tick; idle;
            // cp_v next cycle; active the cycle after with cyc = 0.  An input driven now is seen (wp_v / op_v) one cycle later.
            // here: this cycle cp_v = 1; next cycle cyc = 0.  Drive so that the landed strobe is at the wanted cyc.
            for (k = 0; k <= rt + 4; k = k + 1) begin
                // inputs driven in this iteration land at target cyc == k
                idle;
                if (k == 2) begin op_st = 1; op_kind = 4; op_jid = cfg_se; end
                if (k == 4) begin w_v = 1; w_m = 16'hffff; w_st = {cfg_se, 4'b1000}; w_d = {16{$random(seed)}}; w_a = $random(seed); end
                if (k == 6) begin op_st = 1; op_kind = 5; op_jid = cfg_so; end
                if (k >= first && k <= last + ((mode == 7) ? 2 : 0) && (k - first) % (gap + 1) == 0 && (k - first) / (gap + 1) < nrow) begin
                    w_v = 1; w_a = cfg_obase + 8 * ((k - first) / (gap + 1)) + head[3:1]; w_m = head[0] ? 16'hff00 : 16'h00ff;
                    w_st = {cfg_so, 4'b0100}; w_d = {16{$random(seed)}} ^ {8{$random(seed), $random(seed)}};
                    if (mode == 7 && ($urandom(seed) % 16) == 0) w_a = w_a + 1;
                end
                if (mode == 9 && k == first + 9) rst_n = 0;
                if (mode == 9 && k == first + 11) rst_n = 1;
                tick;
            end
            idle; repeat (3) tick;
            if (mode >= 6) begin rst_n = 0; repeat (3) tick; rst_n = 1; repeat (4) tick; head = $random(seed); repeat (2) tick; end
        end
        $display("SOWLOCK seed=%0d jobs=%0d tight=%0d gathers=%0d retires=%0d retire_errors=%0d cycles=%0d mismatches=%0d verdict=%s",
                 SEED, NJ, tight, gv, ret, flt, cyc, errs, (errs == 0 && gv > 1000) ? "PASS" : "FAIL");
        $finish;
    end
endmodule
