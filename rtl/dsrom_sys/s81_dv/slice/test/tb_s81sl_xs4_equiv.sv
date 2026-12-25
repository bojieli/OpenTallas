`timescale 1ns/1ps
// S81-XG4XS (10-20): cycle equivalence of ot_s81sl_xs4 (native-bounded x streamer leaf) against CURRENT MAIN
// ot_s81sl_xs (renamed copy ot_s81sl_xs_refm) fed through a one-edge testbench relay on EVERY input (rst_n included):
// the successor is main's x streamer with one capture edge in front, so its outputs xw_v / xw_d / fault must equal
// the reference's on every edge.
//   +stim=<file>   events "it kind a b c d hex" (kind 0: issuer word is_d = hex; kind 1: gather beat a = source,
//                  b = family, c = beat, d = x vector id); data of a beat = hash(d, b, c, word) (identical for both)
//   +cycles=<n> +seed=<n>
//   +legal=1       production program: the reference must not fault; every output compared every edge
//   +expfault=1    the program must fault (late-beat offset): outputs compared up to the fault edge + 4, fault always
//   +inj=<k> +injt=<it>  inject one event class at program iteration it (1 duplicate beat, 2 q beat 100, 3 BF beat 85,
//                  4 reserved is_d bit, 5 offset load in flight, 6 random is_d word, 7 random gather burst 16 edges)
//   +frst=1        with +inj and +rstat: the fault is set before the reset; while the reset window is open, once the sticky flop u_b.fault_p is
//                  clear the registered output fault must be clear in the same sample (a mid-run reset clears fault within the pipeline depth);
//                  at least one such sample must exist
//   +dense=1       (with tb_s81sl_xs_ctl_rand.sv) no program: random gather beats, parity words and stream heads on most edges, legal or
//                  not; the data path never looks at a fault, so xw is compared on every edge, also after the reference has faulted
//   +rstat=<cyc>   in-flight reset: rst_n low 8 edges at <cyc>, the program restarts at <cyc> + 24 (iteration 0);
//                  compare suspended for 30 edges; the restarted program must match (and not fault if +legal)
// Prints XS4_EQUIV PASS|FAIL.
module tb_s81sl_xs4_equiv (input wire clk);
    integer cyc = 0, ncyc = 3000, seed = 1, legal = 0, expfault = 0, inj = 0, injt = 0, rstat = 0, frst = 0, f_seen = 0, f_n = 0, f_bad = 0;
    integer dense = 0, nev = 0, ep = 0, pbase = 0;
    integer mism_pre = 0, mism_post = 0, mism_f = 0, first_bad = -1, a_fault_at = -1, nvalid = 0, nbf = 0, nq = 0;
    integer last_src = 0, last_fam = 0, last_bt = 0, last_gid = 0, burst = 0;
    reg [1023:0] stim_name;
    integer ev_it [0:8191]; integer ev_k [0:8191]; integer ev_a [0:8191]; integer ev_b [0:8191];
    integer ev_c [0:8191]; integer ev_d [0:8191]; reg [159:0] ev_h [0:8191];
    reg rst_n = 1'b0;
    reg [2:0] g_v = 0, g_fam = 0; reg [20:0] g_idx = 0; reg [3071:0] g_d = 0; reg is_v = 0; reg [159:0] is_d = 0;
    reg r_rst_n = 1'b0;
    reg [2:0] r_gv = 0, r_gf = 0; reg [20:0] r_gi = 0; reg [3071:0] r_gd = 0; reg r_isv = 0; reg [159:0] r_isd = 0;
`ifdef OT_S81SL_XS4_RDQ
`define XS4_TB_RELAY
`endif
`ifdef OT_S81SL_XS4_XOUT_TB
`define XS4_TB_RELAY
`endif
`ifdef OT_S81SL_XS4_NARROW
`define XS4_TB_RELAY
`endif
`ifdef XS4_TB_RLY_FORCE
`define XS4_TB_RELAY
`endif
// XS_TB_XBPIPE (= A + 2, tools/s81_slice/xs_xbpipe.sh): the DUT is ot_s81sl_xs itself in its XBPIPE form, whose outputs are the
// reference's XS_TB_XBPIPE edges later; the coverage counters below prove that the corner cases of the form were exercised
`ifdef XS_TB_XBPIPE
`define XS4_TB_RELAY
`define XS_TB_DUT ot_s81sl_xs
`define XS_TB_FAULT_P fault
`else
`define XS_TB_DUT ot_s81sl_xs4
`define XS_TB_FAULT_P fault_p
`endif
`ifdef XS4_TB_RELAY
    // S81-XG-NARROW 12-08: the NARROW form declares +10 latency: 11-edge reference relay
    // DSDV 12-05: the RDQ form declares +2 latency (macro read landing pair); with WREG +3: RLY-edge reference relay
    // S81-STAGES 12-08: RHOP / PHOP add their edges on top
`ifdef OT_S81SL_XS4_NARROW
`define XS4_TB_RLY_BASE 11
`elsif OT_S81SL_XS4_WREG
`define XS4_TB_RLY_BASE 4
`elsif OT_S81SL_XS4_RDQ
`define XS4_TB_RLY_BASE 3
`else
`define XS4_TB_RLY_BASE 1
`endif
`ifdef XS_TB_XBPIPE
    localparam integer RLY = `XS_TB_XBPIPE;
`elsif XS4_TB_RLY_FORCE
    localparam integer RLY = `XS4_TB_RLY_FORCE;                       // the script's own count (xs4_equiv.sh pipe)
`elsif OT_S81SL_XS4_NARROW
    localparam integer RLY = 11 + `OT_S81SL_XS4_RHOP + `OT_S81SL_XS4_PHOP + `OT_S81SL_XS4_XOUT;
`elsif OT_S81SL_XS4_WREG
    localparam integer RLY = 4 + `OT_S81SL_XS4_RHOP + `OT_S81SL_XS4_PHOP + `OT_S81SL_XS4_XOUT;
`else
    localparam integer RLY = `XS4_TB_RLY_BASE + `OT_S81SL_XS4_RHOP + `OT_S81SL_XS4_PHOP + `OT_S81SL_XS4_XOUT;
`endif
    reg s_rst_n [0:RLY-2];
    reg [2:0] s_gv [0:RLY-2], s_gf [0:RLY-2]; reg [20:0] s_gi [0:RLY-2]; reg [3071:0] s_gd [0:RLY-2];
    reg s_isv [0:RLY-2]; reg [159:0] s_isd [0:RLY-2];
    integer rk;
    initial for (rk = 0; rk < RLY - 1; rk = rk + 1) begin
        s_rst_n[rk] = 1'b0; s_gv[rk] = 0; s_gf[rk] = 0; s_gi[rk] = 0; s_gd[rk] = 0; s_isv[rk] = 0; s_isd[rk] = 0;
    end
    always @(posedge clk) begin
        s_rst_n[0] <= rst_n; s_gv[0] <= g_v; s_gf[0] <= g_fam; s_gi[0] <= g_idx; s_gd[0] <= g_d; s_isv[0] <= is_v; s_isd[0] <= is_d;
        for (rk = 1; rk < RLY - 1; rk = rk + 1) begin
            s_rst_n[rk] <= s_rst_n[rk-1]; s_gv[rk] <= s_gv[rk-1]; s_gf[rk] <= s_gf[rk-1]; s_gi[rk] <= s_gi[rk-1];
            s_gd[rk] <= s_gd[rk-1]; s_isv[rk] <= s_isv[rk-1]; s_isd[rk] <= s_isd[rk-1];
        end
        r_rst_n <= s_rst_n[RLY-2]; r_gv <= s_gv[RLY-2]; r_gf <= s_gf[RLY-2]; r_gi <= s_gi[RLY-2]; r_gd <= s_gd[RLY-2];
        r_isv <= s_isv[RLY-2]; r_isd <= s_isd[RLY-2];
    end
`elsif OT_S81SL_XS4_WREG
    // FAM-S81-SLICE-R2: the WREG form declares +1 latency (xs4 with every input one edge later): two-edge reference relay
    reg q_rst_n = 1'b0;
    reg [2:0] q_gv = 0, q_gf = 0; reg [20:0] q_gi = 0; reg [3071:0] q_gd = 0; reg q_isv = 0; reg [159:0] q_isd = 0;
    always @(posedge clk) begin
        q_rst_n <= rst_n; q_gv <= g_v; q_gf <= g_fam; q_gi <= g_idx; q_gd <= g_d; q_isv <= is_v; q_isd <= is_d;
        r_rst_n <= q_rst_n; r_gv <= q_gv; r_gf <= q_gf; r_gi <= q_gi; r_gd <= q_gd; r_isv <= q_isv; r_isd <= q_isd;
    end
`else
    always @(posedge clk) begin
        r_rst_n <= rst_n; r_gv <= g_v; r_gf <= g_fam; r_gi <= g_idx; r_gd <= g_d; r_isv <= is_v; r_isd <= is_d;
    end
`endif
    // compare window closed after an in-flight reset: 30 edges; a relay longer than 14 edges lets reset-free payload of pre-reset beats
    // (xw_v = 0) arrive later than that, so it is RLY + 16 there (the program restarts at + 24, its first valid word comes after + 200)
`ifdef XS4_TB_RELAY
    localparam integer RSTW = RLY > 14 ? RLY + 16 : 30;
`else
    localparam integer RSTW = 30;
`endif
    integer rst_v = 0;                                                  // valid words of either side inside the closed window's tail
    wire a_xwv, a_f, b_xwv, b_f; wire [1100:0] a_xw, b_xw;
    ot_s81sl_xs_refm u_a (.clk(clk), .rst_n(r_rst_n), .g_v(r_gv), .g_fam(r_gf), .g_idx(r_gi), .g_d(r_gd),
        .is_v(r_isv), .is_d(r_isd), .xw_v(a_xwv), .xw_d(a_xw), .fault(a_f));
    `XS_TB_DUT u_b (.clk(clk), .rst_n(rst_n), .g_v(g_v), .g_fam(g_fam), .g_idx(g_idx), .g_d(g_d),
        .is_v(is_v), .is_d(is_d), .xw_v(b_xwv), .xw_d(b_xw), .fault(b_f));

`ifdef XS_TB_XBPIPE
    // corner coverage in the DUT: a parity change with a beat of the same family on the edge before / the same edge (the beat is in the
    // write pipe while the parity moves); a read whose beat was captured on the edge before (first legal edge); q -> BF and BF -> q heads
    // on consecutive edges; a buffer read and write on one edge
    integer cv_par = 0, cv_first = 0, cv_qb = 0, cv_bq = 0, cv_rw = 0, cs;
    reg [2:0] c_v = 0, c_f = 0; reg [20:0] c_i = 0; reg c_pq = 0, c_q = 0, c_b = 0;
    always @(posedge clk) begin
        c_v <= u_b.gv_q; c_f <= u_b.gf_q; c_i <= u_b.gi_q; c_pq <= u_b.wpar_q; c_q <= |u_b.r1_qg; c_b <= |u_b.r1_bg;
        if (u_b.o_gw && u_b.o_gw_par != (u_b.o_gw_fam ? u_b.wpar_b : u_b.wpar_q))
            for (cs = 0; cs < 3; cs = cs + 1) if (u_b.gv_q[cs] && u_b.gf_q[cs] == u_b.o_gw_fam) cv_par = cv_par + 1;
        for (cs = 0; cs < 3; cs = cs + 1)
            if (u_b.r1_qg[0] && c_v[cs] && !c_f[cs] && c_i[7*cs +: 7] == u_b.r1_qbeat0 && c_pq == u_b.r1_qpar) cv_first = cv_first + 1;
        if (c_q && |u_b.r1_bg) cv_qb = cv_qb + 1;
        if (c_b && |u_b.r1_qg) cv_bq = cv_bq + 1;
        if ((|u_b.gv_q) && ((|u_b.r1_qg) || (|u_b.r1_bg))) cv_rw = cv_rw + 1;
    end
`endif

    function automatic [31:0] hmix(input integer a, input integer b, input integer c, input integer d);
        reg [31:0] x;
        begin
            x = a * 32'h9E3779B1 ^ b * 32'h85EBCA77 ^ c * 32'hC2B2AE3D ^ d * 32'h27D4EB2F ^ seed;
            x = x ^ (x >> 15); x = x * 32'h2C1B3C6D; x = x ^ (x >> 12); x = x * 32'h297A2D39; x = x ^ (x >> 15);
            hmix = x;
        end
    endfunction
    integer fd, rc, t_it, t_k, t_a, t_b, t_c, t_d; reg [159:0] t_h;
    initial begin
        void'($value$plusargs("cycles=%d", ncyc)); void'($value$plusargs("seed=%d", seed));
        void'($value$plusargs("legal=%d", legal)); void'($value$plusargs("expfault=%d", expfault));
        void'($value$plusargs("inj=%d", inj)); void'($value$plusargs("injt=%d", injt));
        void'($value$plusargs("rstat=%d", rstat)); void'($value$plusargs("frst=%d", frst));
        void'($value$plusargs("dense=%d", dense));
        if (!$value$plusargs("stim=%s", stim_name)) begin $display("XS4_EQUIV FAIL no +stim"); $finish; end
        void'($urandom(seed));
        fd = $fopen(stim_name, "r");
        if (fd == 0) begin $display("XS4_EQUIV FAIL cannot open stim"); $finish; end
        while (!$feof(fd)) begin
            rc = $fscanf(fd, "%d %d %d %d %d %d %h\n", t_it, t_k, t_a, t_b, t_c, t_d, t_h);
            if (rc == 7) begin
                ev_it[nev] = t_it; ev_k[nev] = t_k; ev_a[nev] = t_a; ev_b[nev] = t_b; ev_c[nev] = t_c; ev_d[nev] = t_d;
                ev_h[nev] = t_h; nev = nev + 1;
            end
        end
        $fclose(fd);
    end
    integer pc, w, s;
    reg [2:0] n_gv, n_gf; reg [20:0] n_gi; reg [3071:0] n_gd; reg n_isv; reg [159:0] n_isd;
    always @(posedge clk) begin
        cyc <= cyc + 1;
        // reset: initial 15 edges low; in-flight reset 8 edges, program restart
        if (cyc == 14) rst_n <= 1'b1;
        if (rstat > 0 && cyc == rstat) begin rst_n <= 1'b0; ep = nev; end
        if (rstat > 0 && cyc == rstat + 8) begin rst_n <= 1'b1; pbase = rstat + 24; ep = 0; end
        // inputs applied now are sampled on the next edge = program iteration pc
        pc = cyc + 1 - pbase;
        n_gv = 0; n_gf = 0; n_gi = 0; n_gd = 0; n_isv = 0; n_isd = 0;
        while (ep < nev && ev_it[ep] < pc) ep = ep + 1;
        while (ep < nev && ev_it[ep] == pc) begin
            if (ev_k[ep] == 0) begin n_isv = 1'b1; n_isd = ev_h[ep]; end
            else begin
                s = ev_a[ep];
                n_gv[s] = 1'b1; n_gf[s] = ev_b[ep][0]; n_gi[7*s +: 7] = ev_c[ep][6:0];
                for (w = 0; w < 32; w = w + 1) n_gd[1024*s + 32*w +: 32] = hmix(ev_d[ep], ev_b[ep], ev_c[ep], w);
                last_src = s; last_fam = ev_b[ep]; last_bt = ev_c[ep]; last_gid = ev_d[ep];
            end
            ep = ep + 1;
        end
        if (inj > 0 && pc == injt && (rstat == 0 || pbase == 0)) begin
            case (inj)
                1: begin s = (last_src + 1) % 3; n_gv[s] = 1'b1; n_gf[s] = last_fam[0]; n_gi[7*s +: 7] = last_bt[6:0];
                       for (w = 0; w < 32; w = w + 1) n_gd[1024*s + 32*w +: 32] = hmix(last_gid, last_fam, last_bt, w + 1); end
                2: begin n_gv[0] = 1'b1; n_gf[0] = 1'b0; n_gi[6:0] = 7'd100; end
                3: begin n_gv[1] = 1'b1; n_gf[1] = 1'b1; n_gi[13:7] = 7'd85; end
                4: begin n_isv = 1'b1; n_isd[140] = 1'b1; end
                5: begin n_isv = 1'b1; n_isd[123] = 1'b1; n_isd[131:124] = 8'd20; end
                6: begin n_isv = 1'b1; for (w = 0; w < 5; w = w + 1) n_isd[32*w +: 32] = $urandom; n_isd[159:132] = 0; end
                7: burst = 16;
                default: ;
            endcase
        end
        if (burst > 0) begin
            burst = burst - 1;
            for (s = 0; s < 3; s = s + 1) if ($urandom % 2) begin
                n_gv[s] = 1'b1; n_gf[s] = $urandom % 2; n_gi[7*s +: 7] = 7'($urandom % 96);
                for (w = 0; w < 32; w = w + 1) n_gd[1024*s + 32*w +: 32] = $urandom;
            end
        end
        if (dense != 0) begin
            n_isv = 1'b0; n_isd = 0;
            if (pc == 20) begin n_isv = 1'b1; n_isd[123] = 1'b1; n_isd[131:124] = 8'd3; end
            else if (pc > 30 && $urandom % 3 == 0) begin n_isv = 1'b1; n_isd[120] = 1'b1; n_isd[122:121] = 2'($urandom); end
            for (s = 0; s < 3; s = s + 1) begin
                n_gv[s] = pc > 20 && ($urandom % 4 != 0); n_gf[s] = $urandom % 2;
                n_gi[7*s +: 7] = 7'($urandom % (n_gf[s] ? 24 : 12));
                for (w = 0; w < 32; w = w + 1) n_gd[1024*s + 32*w +: 32] = $urandom;
            end
        end
        g_v <= n_gv; g_fam <= n_gf; g_idx <= n_gi; g_d <= n_gd; is_v <= n_isv; is_d <= n_isd;
        // compare every edge (outputs of this edge are the values before the update)
`ifdef XS_TB_XBPIPE
        // XBPIPE: same power-up note as RDQ below (unreset controller bits, xw_v = 0, reset released at 14)
        if (cyc > RLY + 9 && !(rstat > 0 && cyc >= rstat && cyc < rstat + RSTW)) begin
`elsif OT_S81SL_XS4_NARROW
        // NARROW: same power-up note as RDQ below, with the 11-edge relay (compare from cyc RLY + 9; reset released at 14)
        if (cyc > RLY + 8 && !(rstat > 0 && cyc >= rstat && cyc < rstat + RSTW)) begin
`elsif OT_S81SL_XS4_RDQ
        // RDQ: the reference is the default form with its INPUTS RLY edges late, the DUT has its read OUTPUTS 2 edges late.  The two differ
        // only where an output does not come from an input: the power-up level of l_sv (controller bits, no reset) reaches xw_d[282:281]
        // at cyc 10 in the reference and at cyc 12 in the DUT, with xw_v = 0 and rst_n still low (first release cyc 14).  Compare from 12.
        if (cyc > 11 + `OT_S81SL_XS4_RHOP + `OT_S81SL_XS4_PHOP && !(rstat > 0 && cyc >= rstat && cyc < rstat + RSTW)) begin
`elsif OT_S81SL_XS4_XOUT_TB
        // XOUT (S81-DSDV-OUTLINE 12-17): same power-up note as RDQ: the unreset controller bits reach xw_d[282:281] (xw_v = 0, rst_n low,
        // first release cyc 14) at cyc 10 in the reference and at cyc 10 + XOUT - 1 in the DUT.  Compare from 10 + XOUT.
        if (cyc > 9 + `OT_S81SL_XS4_XOUT && !(rstat > 0 && cyc >= rstat && cyc < rstat + RSTW)) begin
`else
        if (cyc > 2 && !(rstat > 0 && cyc >= rstat && cyc < rstat + RSTW)) begin
`endif
            if (a_f !== b_f) begin mism_f = mism_f + 1; if (mism_f <= 3) $display("MISMATCH fault cyc=%0d ref=%0d dut=%0d", cyc, a_f, b_f); end
            if (a_xw !== b_xw || a_xwv !== b_xwv) begin
                if (dense != 0 || a_fault_at < 0 || cyc <= a_fault_at + 4) begin
                    mism_pre = mism_pre + 1;
                    if (first_bad < 0) first_bad = cyc;
                    if (mism_pre <= 4) begin
                        $write("MISMATCH xw cyc=%0d bits:", cyc);
                        s = 0;
                        for (w = 0; w < 1101 && s < 10; w = w + 1)
                            if (a_xw[w] !== b_xw[w]) begin $write(" b%0d=%0d/%0d", w, a_xw[w], b_xw[w]); s = s + 1; end
                        $display("");
                    end
                end else mism_post = mism_post + 1;
            end
            if (a_f && a_fault_at < 0) a_fault_at = cyc;
            if (a_xwv) begin
                nvalid = nvalid + 1;
                if (a_xw[1100:565] != 0) nbf = nbf + 1;
                else if (a_xw[256:1] != 0) nq = nq + 1;
            end
        end
        if (frst != 0 && rstat > 0) begin
            if (cyc < rstat && b_f === 1'b1) f_seen = 1;
            if (cyc >= rstat && cyc <= rstat + 8 && f_seen && u_b.`XS_TB_FAULT_P === 1'b0) begin
                f_n = f_n + 1;
                if (b_f !== 1'b0) begin f_bad = f_bad + 1; if (f_bad <= 3) $display("MISMATCH frst cyc=%0d fault_p=0 but fault=%0d", cyc, b_f); end
            end
        end
        if (rstat > 0 && cyc >= rstat + 30 && cyc < rstat + RSTW && (a_xwv || b_xwv || a_f !== b_f)) rst_v = rst_v + 1;
        if (rstat > 0 && cyc == rstat + 8) a_fault_at = -1;   // the restarted run is judged on its own
        if (cyc == ncyc) begin
            $display("XS4_EQUIV cycles=%0d events=%0d legal=%0d expfault=%0d inj=%0d injt=%0d rstat=%0d valid=%0d bf=%0d qnz=%0d ref_fault_at=%0d mismatches=%0d fault_mismatches=%0d post_fault_mismatches=%0d first_bad=%0d",
                     ncyc, nev, legal, expfault, inj, injt, rstat, nvalid, nbf, nq, a_fault_at, mism_pre, mism_f, mism_post, first_bad);
`ifdef XS_TB_XBPIPE
            $display("XS_COVER parity_change_in_flight=%0d first_edge_read=%0d q_then_bf=%0d bf_then_q=%0d read_and_write=%0d",
                     cv_par, cv_first, cv_qb, cv_bq, cv_rw);
`endif
            if (frst != 0) $display("XS4_FRST fault_seen=%0d samples=%0d bad=%0d", f_seen, f_n, f_bad);
            if (mism_pre == 0 && mism_f == 0 && rst_v == 0 && (dense == 0 || nvalid > ncyc / 4) && (frst == 0 || (f_seen && f_n > 0 && f_bad == 0)) && (!legal || (a_fault_at < 0 && nvalid > 0 && nbf > 0 && nq > 0)) &&
                (!expfault || a_fault_at >= 0))
                $display("XS4_EQUIV PASS");
            else $display("XS4_EQUIV FAIL");
            $finish;
        end
    end
endmodule
