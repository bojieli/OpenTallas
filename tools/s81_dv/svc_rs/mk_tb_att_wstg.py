#!/usr/bin/env python3
# derive rtl/dsrom_sys/s81_dv/svc_rs/test/tb_dsdv_svc_att_wstg.sv from tb_svc_att_land_prog.sv (same programme, same PC model, one DUT)
src = 'rtl/dsrom_sys/s81_dv/svc_rs/tb_svc_att_land_prog.sv'
out = 'rtl/dsrom_sys/s81_dv/svc_rs/test/tb_dsdv_svc_att_wstg.sv'
s = open(src).read()
a = s.index("module tb_svc_att_land_prog;")
b = s.index("    // ---------------------------------------------------------------- DUT copies (all same timing)")
body = s[a:b]
def rep(old, new, n=1):
    global body
    assert body.count(old) == n, (body.count(old), old)
    body = body.replace(old, new)
rep("module tb_svc_att_land_prog;", "module tb_dsdv_svc_att_wstg;")
rep("    parameter integer ROWX = 0;\n", "    parameter integer ROWX = 1;\n")
rep("integer cyc = 0, SEED = 1,", "integer PVLATE = -1;                                // +pvlate=S: the P frame starts S cycles AFTER the GO word (on-die P)\n    integer cyc = 0, SEED = 1,")
rep('        if ($value$plusargs("xwait=%d", XWAIT)) ;\n', '        if ($value$plusargs("xwait=%d", XWAIT)) ;\n        if ($value$plusargs("pvlate=%d", PVLATE)) ;\n')
old_pv = """                // PV: the pass's p words
                word(hdr(4'd5, 12'(NPW), 512'd0, 1'b1)); n_frames = n_frames + 1;
                for (i = 0; i < NPW; i = i + 1) word(rwp());
                idle(GOGAP);
"""
rep(old_pv, """                // PV: the pass's p words (before the GO, or +pvlate=S after it)
                if (PVLATE < 0) begin
                    word(hdr(4'd5, 12'(NPW), 512'd0, 1'b1)); n_frames = n_frames + 1;
                    for (i = 0; i < NPW; i = i + 1) word(rwp());
                end
                idle(GOGAP);
""")
rep("""                word(hdr(4'd13, 12'd0, w, 1'b1)); n_frames = n_frames + 1; n_go = n_go + 1;
                idle(GD + PVO + PVS + 40 + 80);
""", """                word(hdr(4'd13, 12'd0, w, 1'b1)); n_frames = n_frames + 1; n_go = n_go + 1;
                if (PVLATE >= 0) begin
                    idle(PVLATE);
                    word(hdr(4'd5, 12'(NPW), 512'd0, 1'b1)); n_frames = n_frames + 1;
                    for (i = 0; i < NPW; i = i + 1) word(rwp());
                    idle(GD + PVO + PVS + 40 + 80 - PVLATE - NPW - 1);
                end else idle(GD + PVO + PVS + 40 + 80);
""")
body = body.replace("f_qrq[", "u_qrq[").replace("    wire [681:0] f_qrq;\n", "    wire [681:0] u_qrq;\n")
tail = r"""    // ---------------------------------------------------------------- one DUT, traced
    wire u_l_v; wire [H*132+19:0] u_l_d; wire u_pv_ov; wire [512:0] u_pv_od; wire [42:0] u_o;
    wire [511:0] u_sm_rd; wire [31:0] u_fc; wire [51:0] u_x;
    dsdv_svc_att #(.H(H), .SRAM_MACRO(1), .PV_IDENTITY(1), .ROWX(ROWX)) u (
        .clk(clk), .rst_n(rst_n), .sid(SID), .tile(TILE), .gd(GD), .pvs(PVS), .root(1'b0),
        .q_v(q_v), .q_d(q_d), .hw_v(hw_v), .hw_d(hw_d), .qrq(u_qrq), .qrk(qrk), .qwd(qwd), .qrv(qrv),
        .qr_data(qr_data), .qr_tag(qr_tag), .qr_beat(qr_beat),
        .l_v(u_l_v), .l_d(u_l_d), .pv_ov(u_pv_ov), .pv_od(u_pv_od),
        .sm_st(u_o[0]), .sm_kind(u_o[4:1]), .sm_jid(u_o[12:5]), .sm_rv(u_o[13]), .sm_rp(u_o[14]), .sm_rj(u_o[17:15]),
        .sm_rd(u_sm_rd), .go_o(u_o[18]), .tjob_o(u_o[28:19]), .done(u_o[29]), .tagj(u_o[37:30]), .hcr(u_o[39:38]),
        .hack(u_o[41:40]), .fault(u_o[42]), .fault_code(u_fc), .pio_o(u_x[15:0]), .pvo_o(u_x[31:16]), .jc_o(u_x[47:32]),
        .st_o(u_x[49:48]), .allq_o(u_x[50]), .hb_o(u_x[51]));
    // trace: S score beats, P P.V words, M SM rows, O job / host outputs (cycle-stamped: static programme dates), and
    // R / F / W the PC requests per PC without a cycle (window + scale reads / row fetches / writes: elastic boundary)
    string trf; integer tr = 0;
    initial if ($value$plusargs("trace=%s", trf)) tr = $fopen(trf, "w");
    integer n_l = 0, n_pv = 0, n_flt = 0, first_flt = -1, n_fetch = 0, n_rd = 0, n_wr = 0, n_rbeat = 0;
    reg [31:0] fc_or = 0; reg [42:0] o_q = 0;
    always @(posedge clk) begin
        cyc <= cyc + 1;
        if (cyc > 12 && rst_n) begin
            if (u_l_v) begin n_l = n_l + 1; $fwrite(tr, "S %0d %h\n", cyc, u_l_d); end
            if (u_pv_ov) begin n_pv = n_pv + 1; $fwrite(tr, "P %0d %h\n", cyc, u_pv_od); end
            if (u_o[13] || u_o[0]) $fwrite(tr, "M %0d %h %h\n", cyc, u_o[17:0], u_o[13] ? u_sm_rd : 512'd0);
            if (u_o[18] || u_o[29] != o_q[29] || u_o[39:38] != 0 || u_o[41:40] != 0)
                $fwrite(tr, "O %0d go=%b tjob=%0d done=%b tag=%h hcr=%0d hack=%0d\n", cyc, u_o[18], u_o[28:19], u_o[29], u_o[37:30], u_o[39:38], u_o[41:40]);
            o_q <= u_o;
            for (int k = 0; k < 2; k++) if (u_qrq[341*k]) begin
                reg [340:0] q; q = u_qrq[341*k +: 341];
                if (q[1]) $fwrite(tr, "W %0d %h\n", k, q);
                else if (q[52:51] == 2'd2) begin n_fetch = n_fetch + 1; $fwrite(tr, "F %0d %h\n", k, q[52:0]); end
                else $fwrite(tr, "R %0d %h\n", k, q[52:0]);
            end
            if (u_o[42]) begin n_flt = n_flt + 1; if (first_flt < 0) first_flt = cyc; end
            fc_or = fc_or | u_fc;
        end
        if (prog_done != 0 || cyc == MAXCYC) begin
            $display("WSTG_PROG seed=%0d rowx=%0d done=%0d cyc=%0d score_beats=%0d pv_words=%0d go_frames=%0d fetch_reqs=%0d fault_cycles=%0d first_fault=%0d fault_code_or=%08h verdict=%s",
                     SEED, ROWX, prog_done, cyc, n_l, n_pv, n_go, n_fetch, n_flt, first_flt, fc_or, (prog_done != 0 && fc_or == 0 && n_l > 0 && n_pv > 0) ? "PASS" : "FAIL");
            if (tr != 0) $fclose(tr);
            $finish;
        end
    end
endmodule
"""
head = """`timescale 1ns/1ps
// FUND-SVCATT (12-03): exact bench of -DOT_SVC_ATT_WSTG (a face register on every att-controller memory write).  The
// programme, rng and page-cache model are tb_svc_att_land_prog's (CFG / OWN_ROW / WIN_LOAD / SEL_IDS / ROWS / ROWX /
// ATTN_Q / SMJ / PV / GO, H8 two passes, host writes, warm resets).  One DUT; the knob-off and knob-on builds each run
// against their own page-cache model and write a trace; run_svc_att_wstg.sh compares them.  PC response lanes never
// depend on the DUT's timing except through its own requests.  +pvlate=S sends the P frame after GO (stale-schedule test).
// Generated from tb_svc_att_land_prog.sv by tools/s81_dv/svc_rs/mk_tb_att_wstg.py.
"""
open(out, 'w').write(head + body + tail)
print('wrote', out)
