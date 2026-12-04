`timescale 1ns/1ps
// CONG-ARCH/CI-LEAF 12-03: lock-step equivalence bench for ot_s81sl_vp HIDD (OT_S81SL_VP_HIDD).  u_a = HIDD 0, u_b = HIDD 1
// (same module, same inputs every cycle).  Compared every cycle: the pins of all 16 hc_post lanes (v, r0..r3, y, c0..c3, p =
// 257 b a lane) and every vp output port.  Default: exact compare every cycle (non-reset state starts 0 in both:
// +verilator+rand+reset+0).  RSTPULSE: random reset pulses in mid-stream; the lane data pins are then compared only while the
// lane's v is 1 (a coefficient write in flight at reset is lost until the next POST rewrites all five rows).
`ifndef CSHID
`define CSHID 3
`endif
`ifndef CSHIGS
`define CSHIGS 0
`endif
`ifndef CSHOD
`define CSHOD 2
`endif
`ifndef CSHOGS
`define CSHOGS 0
`endif
`ifndef CSHG
`define CSHG 4
`endif
`ifndef HQXV
`define HQXV 0
`endif
`ifndef CFXV
`define CFXV 1
`endif
`ifndef SRV
`define SRV 1
`endif
`ifndef DENSE
`define DENSE 0
`endif
`ifndef GAPMIN
`define GAPMIN 24
`endif
`ifndef NCYC
`define NCYC 60000
`endif
module tb;
    reg clk = 0, rst_n = 0;
    always #1 clk = ~clk;
    reg c_v, sw_v, x_rv, x_wv, hq_v; reg [159:0] c_d; reg [9:0] sw_a, x_ra, x_wa; reg [7:0] sw_m, x_wm;
    reg [255:0] sw_d, x_wd, hq_d; reg [1:0] cw_v; reg [23:0] cw_a; reg [63:0] cw_d;
`define VP_PORTS(sfx) \
    wire lo_v``sfx, s_v``sfx, x_qv``sfx, hw_v``sfx, hw_hf``sfx, hr_v``sfx, hr_hf``sfx, n_go``sfx, m_v``sfx, m_q``sfx, m_b``sfx, wl_v``sfx, fault``sfx; \
    wire [255:0] lo_d``sfx, x_qd``sfx, hw_d``sfx, wl_d``sfx; wire [159:0] s_d``sfx; wire [2:0] hw_j``sfx, hr_j``sfx, wl_i``sfx; \
    wire [127:0] n_pre``sfx; wire [7:0] m_i``sfx;
    `VP_PORTS(_a)
    `VP_PORTS(_b)
`define VP_CONN(sfx) .clk(clk), .rst_n(rst_n), .c_v(c_v), .c_d(c_d), .sw_v(sw_v), .sw_a(sw_a), .sw_m(sw_m), .sw_d(sw_d), \
    .cw_v(cw_v), .cw_a(cw_a), .cw_d(cw_d), .lo_v(lo_v``sfx), .lo_d(lo_d``sfx), .s_v(s_v``sfx), .s_d(s_d``sfx), .x_rv(x_rv), .x_ra(x_ra), \
    .x_qv(x_qv``sfx), .x_qd(x_qd``sfx), .x_wv(x_wv), .x_wa(x_wa), .x_wm(x_wm), .x_wd(x_wd), .hw_v(hw_v``sfx), .hw_j(hw_j``sfx), \
    .hw_hf(hw_hf``sfx), .hw_d(hw_d``sfx), .hr_v(hr_v``sfx), .hr_j(hr_j``sfx), .hr_hf(hr_hf``sfx), .hq_v(hq_v), .hq_d(hq_d), \
    .n_go(n_go``sfx), .n_pre(n_pre``sfx), .m_v(m_v``sfx), .m_q(m_q``sfx), .m_b(m_b``sfx), .m_i(m_i``sfx), .wl_v(wl_v``sfx), \
    .wl_i(wl_i``sfx), .wl_d(wl_d``sfx), .fault(fault``sfx)
`define VP_PAR .HQX(`HQXV), .CS_HI_D(`CSHID), .CS_HI_GS(`CSHIGS), .CS_HO_D(`CSHOD), .CS_HO_GS(`CSHOGS), .CS_H_G(`CSHG), .CFX(`CFXV), .SR(`SRV)
    ot_s81sl_vp #(`VP_PAR, .HIDD(0)) u_a (`VP_CONN(_a));
    ot_s81sl_vp #(`VP_PAR, .HIDD(1)) u_b (`VP_CONN(_b));
`define OUTS(sfx) {lo_v``sfx, lo_d``sfx, s_v``sfx, s_d``sfx, x_qv``sfx, x_qd``sfx, hw_v``sfx, hw_j``sfx, hw_hf``sfx, hw_d``sfx, \
    hr_v``sfx, hr_j``sfx, hr_hf``sfx, n_go``sfx, n_pre``sfx, m_v``sfx, m_q``sfx, m_b``sfx, m_i``sfx, wl_v``sfx, wl_i``sfx, wl_d``sfx, fault``sfx}
    // lane pins: {v, r0, r1, r2, r3, y, c0, c1, c2, c3, p}
    wire [256:0] pa [0:15], pb [0:15];
`define PINS(i) {i.v, i.r0, i.r1, i.r2, i.r3, i.y, i.c0, i.c1, i.c2, i.c3, i.p}
    genvar l;
    generate for (l = 0; l < 16; l = l + 1) begin : g_p
        assign pa[l] = `PINS(u_a.g_ln[l].u_l);
        assign pb[l] = `PINS(u_b.g_ln[l].u_l);
    end endgenerate

    integer cyc = 0, perr = 0, oerr = 0, checks = 0, nlv = 0, ncnz = 0, ncchg = 0, nhw = 0, npost = 0, nrst = 0, rstcnt = 0;
    reg [159:0] cprev;
    function automatic [159:0] rcmd(input integer r);
        reg [3:0] o; reg [159:0] c; begin
            case (r % 12) 0: o = 4'd1; 1, 2, 3, 4: o = 4'd2; 5: o = 4'd3; 6: o = 4'd4; 7: o = 4'd5; 8: o = 4'd6; 9: o = 4'd7;
                default: o = 4'd8 + ($urandom % 8); endcase
            c = {{4{$urandom}}, $urandom};
            c[3:0] = o; c[13:4] = $urandom % 48; c[23:14] = $urandom % 48; c[31:24] = 8'd1 + ($urandom % 6);
            rcmd = c;
        end
    endfunction
    integer gap = 0;
    reg [159:0] nc;
    always @(posedge clk) begin
        cyc <= cyc + 1;
        if (cyc == 8) rst_n <= 1'b1;
`ifdef RSTPULSE
        if (cyc > 100 && rstcnt == 0 && ($urandom % 211) == 0) begin rst_n <= 1'b0; rstcnt <= 3 + ($urandom % 4); nrst <= nrst + 1; end
        else if (rstcnt > 0) begin rstcnt <= rstcnt - 1; if (rstcnt == 1) rst_n <= 1'b1; end
`endif
        c_v <= 1'b0; c_d <= {5{$urandom}};
        if (cyc > 20) begin
            if (gap > 0) gap <= gap - 1;
            else if (($urandom % 4) == 0) begin nc = rcmd($urandom); c_v <= 1'b1; c_d <= nc; if (nc[3:0] == 4'd2) npost <= npost + 1;
                gap <= (`DENSE) ? 0 : `GAPMIN + ($urandom % 8); end
        end
        sw_v <= ($urandom % 3) == 0; sw_a <= $urandom % 64; sw_m <= $urandom; sw_d <= {$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom};
        cw_v <= (($urandom % 9) == 0) ? $urandom : 2'b00; cw_a <= {4'd0, 8'($urandom), 4'd0, 8'($urandom)}; cw_d <= {$urandom, $urandom};
        x_rv <= ($urandom % 9) == 0; x_ra <= $urandom % 64; x_wv <= ($urandom % 11) == 0; x_wa <= $urandom % 64; x_wm <= $urandom;
        x_wd <= {$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom};
        hq_v <= ($urandom % 3) != 0; hq_d <= {$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom,$urandom};
        // compare
        if (cyc > 40) begin
            checks <= checks + 1;
            begin : b_cmp
                integer n, k; n = 0;
                for (k = 0; k < 16; k = k + 1) begin
`ifdef RSTPULSE
                    if (pa[k][256] !== pb[k][256] || (pa[k][256] === 1'b1 && pa[k] !== pb[k])) n = n + 1;
`else
                    if (pa[k] !== pb[k]) n = n + 1;
`endif
                end
                if (n != 0) begin perr <= perr + 1; if (perr < 6) $display("MISMATCH cyc %0d lane pins: %0d lanes (lane0 diff bits %0d)", cyc, n, $countones(pa[0] ^ pb[0])); end
            end
            if (`OUTS(_a) !== `OUTS(_b)) begin oerr <= oerr + 1; if (oerr < 6) $display("MISMATCH cyc %0d vp outputs", cyc); end
            // coverage
            if (pa[0][256]) begin nlv <= nlv + 1; if (pa[0][159:0] != 0) ncnz <= ncnz + 1; end
            cprev <= pa[5][159:0]; if (cprev !== pa[5][159:0]) ncchg <= ncchg + 1;
            if (hw_v_a) nhw <= nhw + 1;
        end
        if (cyc == `NCYC) begin
            $display("VP_HIDD_RESULT %s checks %0d lane_pin_errors %0d output_errors %0d | posts %0d lane0_valid %0d with_nonzero_coef %0d lane5_coef_changes %0d hw %0d resets %0d",
                (perr == 0 && oerr == 0 && nlv > 100 && ncnz > 100 && ncchg > 100) ? "PASS" : "FAIL", checks, perr, oerr, npost, nlv, ncnz, ncchg, nhw, nrst);
            $finish;
        end
    end
endmodule
