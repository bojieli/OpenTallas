`timescale 1ns/1ps
// QC-TIMING-COLL 12-01 lockstep bench of the opt-in face timing forms against the default forms (same stimulus):
//   ch546  PTRREP 1 vs 0 : every output every cycle
//   leaf   HITREP 35 vs 0: dout every cycle
//   ctl    ABREP 1 vs 0  : every output every cycle
//   ctl    RXPIPE 1 vs 0 : rx_v (after rx_kill) and rx_flit every cycle; epoch_abort / fault_cause the same, or - for a
//                          CRC fault only - one cycle later; equal again from then to the next epoch_begin
// Frames are the controller's own transmit frames looped back after LB cycles with random corruption / loss.
module tb_qfd_face_timing_copies;
    parameter integer SEED = 1, EPOCHS = 400, FW = 546, CW = 32;
    localparam integer PW = FW + 19 + CW, LB = 5;
    reg clk = 0; always #5 clk = !clk;
    integer errs = 0, n_rx = 0, n_crc = 0, n_slot = 0, n_loss = 0, n_late = 0, n_ch = 0, n_leaf_hit = 0;
    task automatic bad(input string m); errs = errs + 1; if (errs < 20) $display("ERR t=%0t %s", $time, m); endtask

    // ---------------- controllers ----------------
    reg rst_n = 0, epoch_begin = 0, wr_v = 0, wr_obs = 1, rd_v = 0, ex_v = 0, up = 1, rx_pv = 0;
    reg [5:0] wr_slot = 0, rd_slot = 0, ex_slot = 0;
    reg [7:0] epoch = 8'h01;
    reg [FW-1:0] q_data = 0;
    reg [PW-1:0] rx_pf = 0;
    wire        tv0, tv1, tv2, rv0, rv1, rv2, ab0, ab1, ab2, k0, k1, k2;
    wire [PW-1:0] tf0, tf1, tf2;
    wire [FW-1:0] rf0, rf1, rf2;
    wire [7:0]  fc0, fc1, fc2;
`define CTL(I, RP, AR) \
    ot_qwen_static_slot_ctl #(.FW(FW), .CW(CW), .PW(PW), .RXPIPE(RP), .ABREP(AR)) u``I ( \
        .clk(clk), .rst_n(rst_n), .epoch_begin(epoch_begin), .epoch(epoch), .wr_v(wr_v), .wr_observed_v(wr_obs), \
        .wr_slot(wr_slot), .q_data(q_data), .rd_v(rd_v), .rd_slot(rd_slot), .rx_expect_v(ex_v), .rx_expect_slot(ex_slot), \
        .p_tx_up(up), .p_tx_v(tv``I), .p_tx_flit(tf``I), .p_rx_v(rx_pv), .p_rx_flit(rx_pf), .rx_v(rv``I), .rx_flit(rf``I), \
        .epoch_abort(ab``I), .fault_cause(fc``I), .rx_kill(k``I));
    `CTL(0, 0, 0)
    `CTL(1, 0, 1)
    `CTL(2, 1, 1)
    wire v0 = rv0 && !k0, v1 = rv1 && !k1, v2 = rv2 && !k2;

    // loopback of the reference transmitter, with faults injected per epoch
    reg [PW-1:0] pipe [0:LB-1];
    reg [LB-1:0] pv = 0;
    reg [LB+3:0] evp = 0;                 // expected-frame schedule: read command delayed to the pin
    reg [5:0] esp [0:LB+3];
    integer i, fault_kind, fault_at, nf, cyc;
    reg abort_diff_prev;
    always @(posedge clk) if (rst_n) begin
        // compare the values of the cycle that just ended
        if (v0 !== v1 || v0 !== v2) bad($sformatf("rx_v %b %b %b", v0, v1, v2));
        if (v0 && (rf0 !== rf1 || rf0 !== rf2)) bad("rx_flit");
        if (v0) n_rx = n_rx + 1;
        if (tv0 !== tv1 || ab0 !== ab1 || fc0 !== fc1 || (tv0 && tf0 !== tf1)) bad("ABREP differs");
        if (ab2 && !ab0) bad("RXPIPE abort earlier than the reference");
        if (ab0 && !ab2) begin
            if (abort_diff_prev) bad("RXPIPE abort more than one cycle late");
            if (!fc0[0]) bad("late abort without a CRC cause");
            n_late = n_late + 1;
        end
        abort_diff_prev <= ab0 && !ab2;
        if (ab0 && ab2 && !past_diff_r && fc0 !== fc2) bad($sformatf("fault_cause %h %h", fc0, fc2));
        if (!ab0 && (fc0 !== fc2 || tv0 !== tv2)) bad("RXPIPE differs with no abort");
    end
    reg past_diff_r = 0;
    always @(posedge clk) past_diff_r <= ab0 && !ab2;

    // ---------------- transport channel ----------------
    reg w_slot = 0, r_slot = 0, w_ver = 0, r_ver = 0, i_valid = 1, c_rst = 0;
    reg [5:0] w_addr = 0, r_addr = 0;
    reg [545:0] i_data = 0;
    wire ov0, ov1, wf0, wf1, xf0, xf1;
    wire [545:0] od0, od1;
    qfd_static_ch546 #(.PTRREP(0)) c0 (.wck(clk), .rck(clk), .rst_n(c_rst), .w_slot(w_slot), .w_addr(w_addr), .w_version(w_ver),
        .i_valid(i_valid), .i_data(i_data), .r_slot(r_slot), .r_addr(r_addr), .r_version(r_ver), .o_valid(ov0), .o_data(od0),
        .w_fault(wf0), .r_fault(xf0));
    qfd_static_ch546 #(.PTRREP(1)) c1 (.wck(clk), .rck(clk), .rst_n(c_rst), .w_slot(w_slot), .w_addr(w_addr), .w_version(w_ver),
        .i_valid(i_valid), .i_data(i_data), .r_slot(r_slot), .r_addr(r_addr), .r_version(r_ver), .o_valid(ov1), .o_data(od1),
        .w_fault(wf1), .r_fault(xf1));
    always @(posedge clk) if (c_rst) begin
        if (ov0 !== ov1 || wf0 !== wf1 || xf0 !== xf1 || od0 !== od1) bad("ch546 PTRREP differs");
        if (ov0) n_ch = n_ch + 1;
    end

    // ---------------- replay leaf ----------------
    reg lwe = 0; reg [5:0] lwa = 0, lra = 0; reg [136:0] ldin = 0;
    wire [136:0] ld0, ld1;
    ot_qkvd_llr_replay_sram_leaf #(.W(137), .HITREP(0)) l0 (.ck(clk), .we(lwe), .wa(lwa), .ra(lra), .din(ldin), .dout(ld0));
    ot_qkvd_llr_replay_sram_leaf #(.W(137), .HITREP(35)) l1 (.ck(clk), .we(lwe), .wa(lwa), .ra(lra), .din(ldin), .dout(ld1));
    always @(posedge clk) begin
        if (ld0 !== ld1) bad("leaf HITREP differs");
        if (l0.hit_age0 || l0.hit_age1) n_leaf_hit = n_leaf_hit + 1;
    end

    function automatic [545:0] r546(input integer x);
        integer k;
        for (k = 0; k < 17; k = k + 1) r546[k * 32 +: 32] = $urandom;
        r546[545:544] = 2'($urandom);
    endfunction

    integer e, t, len;
    initial begin
        i = SEED; i = $urandom(i);
        for (i = 0; i < LB; i = i + 1) pipe[i] = 0;
        for (i = 0; i < LB + 4; i = i + 1) esp[i] = 0;
        repeat (4) @(negedge clk); rst_n = 1; c_rst = 1; repeat (4) @(negedge clk);
        for (e = 0; e < EPOCHS; e = e + 1) begin
            epoch = e[7:0]; epoch_begin = 1; rd_v = 0; wr_v = 0; ex_v = 0; rx_pv = 0; evp = 0; pv = 0; abort_diff_prev = 0;
            @(negedge clk); epoch_begin = 0; @(negedge clk);
            fault_kind = $urandom_range(0, 5);        // 0 none, 1 crc, 2 slot, 3 loss, 4 crc twice (adjacent), 5 crc + tx fault
            fault_at = $urandom_range(12, 40);
            len = 60;
            for (t = 0; t < len; t = t + 1) begin
                // calendar: write slot s at t, read it at t + 3
                wr_v = (t < len - 16); wr_slot = t[5:0]; wr_obs = !(fault_kind == 5 && t == fault_at + 1);
                q_data = r546(0);
                rd_v = (t >= 3 && t < len - 13); rd_slot = 6'(t - 3);
                // pin: the reference frame LB cycles after it appeared
                for (i = LB - 1; i > 0; i = i - 1) begin pipe[i] = pipe[i - 1]; pv[i] = pv[i - 1]; end
                pipe[0] = tf0; pv[0] = tv0;
                rx_pv = pv[LB - 1]; rx_pf = pipe[LB - 1];
                ex_v = rx_pv; ex_slot = rx_pf[FW +: 6];
                if (rx_pv && t == fault_at) case (fault_kind)
                    1, 4, 5: begin rx_pf[$urandom_range(0, FW - 1)] ^= 1'b1; n_crc = n_crc + 1; end
                    2: begin ex_slot = ex_slot ^ 6'd1; n_slot = n_slot + 1; end
                    3: begin rx_pv = 0; n_loss = n_loss + 1; end
                    default: ;
                endcase
                if (rx_pv && fault_kind == 4 && t == fault_at + 1) rx_pf[$urandom_range(0, FW - 1)] ^= 1'b1;
                // transport and leaf: random traffic
                w_slot = $urandom_range(0, 3) != 0; w_addr = $urandom; w_ver = $urandom; i_valid = $urandom_range(0, 30) != 0;
                i_data = r546(0); r_slot = $urandom_range(0, 3) != 0; r_addr = $urandom_range(0, 3) == 0 ? w_addr : 6'($urandom);
                r_ver = $urandom;
                lwe = $urandom_range(0, 2) != 0; lwa = $urandom_range(0, 7); lra = $urandom_range(0, 7); ldin = {r546(0)};
                @(negedge clk);
            end
        end
        $display("rx=%0d crc_inj=%0d slot_inj=%0d loss_inj=%0d late_abort_cycles=%0d ch_out=%0d leaf_hits=%0d errors=%0d",
                 n_rx, n_crc, n_slot, n_loss, n_late, n_ch, n_leaf_hit, errs);
        if (errs == 0 && n_rx > 1000 && n_crc > 20 && n_late > 20 && n_leaf_hit > 100) $display("FACE_TIMING_COPIES PASS");
        else $display("FACE_TIMING_COPIES FAIL");
        $finish;
    end
endmodule
