`timescale 1ns/1ps
// HGRR2-A3 P1: cycle-exact miter, base leaf (u_ref) against the A3 leaf (u_dut), real SRAM models, real FP adders.
// Every output must be equal every cycle EXCEPT xo[0], which must equal  A(n-1) | se_f(n-2)  where the base leaf gives A(n-1) | se_f(n-1)
// (A = xq[0] | so_q[424] | e_f | f, all read inside u_ref).  The stimulus keeps the leaf's contract: a score word is not read on the edge
// after it is written (counted; must be 0), and it must be non-vacuous (counters below).
module tb_a3_miter #(parameter integer SQV = 5, parameter integer CYC = 60000, parameter integer SEED = 1);
    reg clk = 0; always #5 clk = ~clk;
    reg rstv = 0;
    reg [15:0] i_cal_exp; reg [4:0] i_sq; reg [411:0] i_so; reg i_sf; reg [571:0] i_qi; reg [266:0] i_xi; reg [650:0] i_zi;
    reg [521:0] i_ri; reg [135:0] i_xe;
    wire [632:0] r_si, d_si; wire [266:0] r_xo, d_xo; wire [650:0] r_zo, d_zo; wire [263:0] r_xa, d_xa;
    qkd_astk_ep_s_e_ref u_ref (.cal_exp(i_cal_exp), .ck(clk), .rst_n(rstv), .sq(i_sq), .so(i_so), .sf(i_sf), .si(r_si), .qi(i_qi), .xi(i_xi), .xo(r_xo), .zi(i_zi), .zo(r_zo), .ri(i_ri), .xa(r_xa), .xe(i_xe));
    qkd_astk_ep_s_e     u_dut (.cal_exp(i_cal_exp), .ck(clk), .rst_n(rstv), .sq(i_sq), .so(i_so), .sf(i_sf), .si(d_si), .qi(i_qi), .xi(i_xi), .xo(d_xo), .zi(i_zi), .zo(d_zo), .ri(i_ri), .xa(d_xa), .xe(i_xe));
    integer cyc, errs, w, since_rst;
    integer n_scw, n_scr, n_hit, n_d2, n_viol, n_erow, n_se, n_xo0d, n_xo0p;
    reg [13:0] T; reg [511:0] written; integer mleft = 0;
    reg        A1, S1, S2;                           // history of u_ref's fault terms
    reg        p_w0, p_w1, pp_w0, pp_w1; reg [7:0] p_a, pp_a;
    function automatic [31:0] fpx();                 // mostly finite operands, sometimes NaN / Inf (adder error)
        reg [31:0] x; begin x = $urandom; if ($urandom % 40 == 0) x[30:23] = 8'hff; else if (x[30:23] == 8'hff) x[30] = 1'b0; fpx = x; end
    endfunction
    task automatic drive;
        reg near, bn;
        begin
            for (w = 0; w < 412; w = w + 32) i_so = {i_so, 32'($urandom)};
            for (w = 0; w < 572; w = w + 32) i_qi = {i_qi, 32'($urandom)};
            for (w = 0; w < 267; w = w + 32) i_xi = {i_xi, 32'($urandom)};
            for (w = 0; w < 651; w = w + 32) i_zi = {i_zi, 32'($urandom)};
            for (w = 0; w < 522; w = w + 32) i_ri = {i_ri, 32'($urandom)};
            for (w = 0; w < 136; w = w + 32) i_xe = {i_xe, 32'($urandom)};
            for (w = 0; w < 4; w = w + 1) i_zi[11 + 32*w +: 32] = fpx();
            for (w = 0; w < 4; w = w + 1) i_xe[34*w + 2 +: 32] = fpx();
            i_sq = 5'(SQV);
            i_sf = ($urandom % 200) == 0; i_xi[0] = ($urandom % 200) == 0;
            i_xe[1] = ($urandom % 3000) == 0; i_xe[35] = 1'b0; i_xe[69] = 1'b0; i_xe[103] = 1'b0;
            i_qi[0] = ($urandom % 500) == 0 || cyc == 20;
            if (i_qi[0]) T = 14'(600 + $urandom % 1400);
            i_qi[14:1] = T; i_qi[535:534] = 2'b11;
            // keep the command protocol mostly clean so that the sticky fault f stays clear and the adder-error report is visible:
            // 4 M words after a start, predecessor token 6 edges before the static trigger, e valid / join tags matching u_sb
            if (i_qi[0]) mleft = 6; i_qi[536] = !i_qi[0] && mleft > 0 && mleft <= 4; i_qi[537] = 1'b0; if (mleft > 0 && !i_qi[0]) mleft--;
            i_zi[1] = u_ref.schedule_active && u_ref.schedule_age == u_ref.exp_age - 16'd8;
            bn = u_ref.u_sb.emit === 1'b1 && !i_qi[0];
            i_xe[0] = bn; i_xe[34] = bn; i_xe[68] = bn; i_xe[102] = bn;
            i_zi[0] = bn; i_zi[10:2] = {u_ref.u_sb.gm[3:0], u_ref.u_sb.kk, u_ref.u_sb.sg};
            if ($urandom % 3000 == 0) i_xe[0] = !bn;                          // an occasional join fault
            if (cyc == 0 || i_qi[0]) i_cal_exp = 16'(150 + $urandom % 60);
            i_ri[8:6] = ($urandom % 2) ? 3'(SQV) : 3'($urandom);
            // score writes: so[13] valid, so[25:14] = position, {g, word} = position[11:3]
            near = u_ref.schedule_active && (u_ref.exp_age - u_ref.schedule_age) < 16'd8;
            i_so[13] = ($urandom % 2) == 0;
            if (u_ref.u_sa.busy || u_ref.a_v || near) i_so[25] = 1'b1;        // while the exp pass reads g = 0: write pass g = 1 only
            if ($urandom % 3 == 0) i_so[24:17] = {4'd0, 4'($urandom)};         // k = 0 rows, read early in every pass
            if (u_ref.u_sa.busy && u_ref.u_sa.kk < 4'd14 && $urandom % 3 == 0) begin   // written two edges before it is read (distance 2)
                i_so[13] = 1'b1; i_so[25:17] = {1'b0, u_ref.u_sa.kk + 4'd2, u_ref.u_sa.gm[3:0]};
            end
        end
    endtask
    initial begin
        void'($urandom(SEED));
        errs = 0; since_rst = 0; T = 14'd900; written = 0;
        {n_scw, n_scr, n_hit, n_d2, n_viol, n_erow, n_se, n_xo0d, n_xo0p} = '0;
        {A1, S1, S2, p_w0, p_w1, pp_w0, pp_w1} = '0;
        for (cyc = 0; cyc < CYC; cyc = cyc + 1) begin
            @(negedge clk);
            if (cyc > 0) begin
                if (r_si !== d_si) begin errs++; if (errs <= 4) $display("MISMATCH cyc %0d si", cyc); end
                if (r_xa !== d_xa) begin errs++; if (errs <= 4) $display("MISMATCH cyc %0d xa %h %h", cyc, r_xa, d_xa); end
                if (r_zo !== d_zo) begin errs++; if (errs <= 4) $display("MISMATCH cyc %0d zo", cyc); end
                if (r_xo[266:1] !== d_xo[266:1]) begin errs++; if (errs <= 4) $display("MISMATCH cyc %0d xo[266:1]", cyc); end
                if (since_rst > 3) begin
                    if (r_xo[0] !== (A1 | S1)) begin errs++; if (errs <= 4) $display("MISMATCH cyc %0d base xo0 model", cyc); end
                    if (d_xo[0] !== (A1 | S2)) begin errs++; if (errs <= 4) $display("MISMATCH cyc %0d xo0 dut %b want %b", cyc, d_xo[0], A1 | S2); end
                    if (d_xo[0] !== r_xo[0]) n_xo0d++;
                    if (d_xo[0] && !A1) n_xo0p++;
                end
            end
            // sample the base leaf for the edge to come
            S2 = S1; S1 = u_ref.se_f === 1'b1; A1 = u_ref.xq[0] | u_ref.so_q[424] | u_ref.e_f | u_ref.f;
            if (u_ref.se_f === 1'b1) n_se++;
            if (rstv) begin
                if (u_ref.u_sc0.r_ce_in) begin n_scr++; if (written[{1'b0, u_ref.u_sc0.r_addr_in}]) n_hit++;
                    if (p_w0 && p_a == u_ref.u_sc0.r_addr_in) n_viol++;
                    if (pp_w0 && pp_a == u_ref.u_sc0.r_addr_in) n_d2++; end
                if (u_ref.u_sc1.r_ce_in) begin n_scr++; if (p_w1 && p_a == u_ref.u_sc1.r_addr_in) n_viol++; end
                if (u_ref.u_e0.w_ce_in === 1'b1) n_erow++;
            end
            pp_w0 = p_w0; pp_w1 = p_w1; pp_a = p_a;
            p_w0 = u_ref.u_sc0.w_ce_in === 1'b1; p_w1 = u_ref.u_sc1.w_ce_in === 1'b1; p_a = u_ref.u_sc0.w_addr_in;
            if (p_w0) begin n_scw++; written[{1'b0, p_a}] = 1'b1; end
            if (p_w1) begin n_scw++; written[{1'b1, p_a}] = 1'b1; end
            rstv = !(cyc < 12 || (cyc >= 20000 && cyc < 20006) || (cyc >= 41000 && cyc < 41002));
            since_rst = rstv ? since_rst + 1 : 0;           // the xo[0] model restarts with every reset
            drive;
            if (!rstv) begin i_so[13] = 1'b0; i_qi[0] = 1'b0; end
        end
        $display("COUNT sc_writes %0d sc_reads %0d reads_of_written %0d raw_distance2 %0d raw_distance1 %0d e_row_writes %0d adder_errors %0d xo0_differs %0d", n_scw, n_scr, n_hit, n_d2, n_viol, n_erow, n_se, n_xo0d);
        if (errs == 0 && n_viol == 0 && n_d2 > 0 && n_hit > 100 && n_erow > 100 && n_se > 0) $display("PASS tb_a3_miter SQV %0d %0d cycles", SQV, cyc);
        else $display("FAIL tb_a3_miter SQV %0d errs %0d viol %0d", SQV, errs, n_viol);
        $finish;
    end
endmodule
