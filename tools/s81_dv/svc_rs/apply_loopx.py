#!/usr/bin/env python3
"""S10-SVC UATT-LOOP (12-02): define-gated loop relief in dsdv_svc_att.sv (-DOT_SVC_ATT_LOOPX, or one sub-define per loop).

Every edit is either an insertion wrapped in `ifdef OT_SVC_LX_*  or a replacement written as `ifdef LX new `else old `endif, so with
no OT_SVC_ATT_LOOPX / OT_SVC_LX_* define the preprocessed text is the original file (proved with verilator -E -P by the lane).
  OT_SVC_LX_L5  p_i / dr_on drain counter: LX_NC local copies started by a registered, one-cycle-early drain-start flag
  OT_SVC_LX_L6  window-scale slot (wfirst + row) as a registered slot per release row; the 128:1 wsc mux select is a flop
  OT_SVC_LX_MUTSEL  bench only: runtime mutant select +LXMUT=n (n = loop number); OT_SVC_LX_CHK: bench only: exactness checks ($display)
usage: apply_loopx.py FILE.sv   (in place; idempotent: an edit whose marker is present is skipped; an anchor that does not match once
       is an error)
"""
import sys
from pathlib import Path

E = []
def ins_after(name, anchor, body, cond):
    E.append((name, anchor, anchor + '`ifdef %s\n%s`endif\n' % (cond, body), 'ins'))
def repl(name, old, new, cond):
    E.append((name, old, '`ifdef %s\n%s`else\n%s`endif\n' % (cond, new, old), 'repl'))

# ---- umbrella defines (before the module)
E.append(('top', 'module dsdv_svc_att #(\n', '''`ifdef OT_SVC_ATT_LOOPX
`define OT_SVC_LX_L5
`define OT_SVC_LX_L6
`endif
`ifdef OT_SVC_LX_L5
`define OT_SVC_LX_ANY
`endif
`ifdef OT_SVC_LX_L6
`define OT_SVC_LX_ANY
`endif
module dsdv_svc_att #(
''', 'top'))

# ---- mutant select (bench only) + wires
ins_after('mut', '    reg [31:0] fc;\n', '''    // S10 UATT-LOOP bench controls: +LXMUT=n selects the mutant of loop n (OT_SVC_LX_MUTSEL builds only); constant 0 otherwise
`ifdef OT_SVC_LX_MUTSEL
    integer lx_mut;
    initial if (!$value$plusargs("LXMUT=%d", lx_mut)) lx_mut = 0;
`else
    localparam integer lx_mut = 0;
`endif
''', 'OT_SVC_LX_ANY')

# ---- L6
ins_after('l6decl', '    integer row; reg need, ok;\n', '''    // L6 (S10 UATT-LOOP-DESIGN): the window-scale slot of release row j, sl = (wfirst + 4 (rc - 1) + j) mod 128, as a flop.  The D side
    // is the next-state value of wfirst (load gate start && !job_open) and rc (go: 1, run: +1), so the flop equals the old adder at
    // every edge (cycle-exact, no dates); the 128:1 wsc mux and the spres select start at the flop, not at wfirst / rc + adder.
    reg [6:0] lx_slot [0:NL-1];
    wire [9:0] lx_rc_n = go ? 10'd1 : run ? rc + 10'd1 : rc;
    wire [6:0] lx_wf_n = (start && !job_open) ? q_d[105:99] : wfirst[6:0];
    integer lj;
    always @(posedge clk or negedge rn_a)
        if (!rn_a) for (lj = 0; lj < NL; lj = lj + 1) lx_slot[lj] <= 7'(lj) - 7'd4;
        else for (lj = 0; lj < NL; lj = lj + 1)
            lx_slot[lj] <= lx_wf_n + {lx_rc_n[4:0], 2'b00} + 7'(lj) - 7'd4 + ((lx_mut == 6) ? 7'd1 : 7'd0);
    function automatic [264:0] rowword_x(input integer row, input [255:0] l, input [7:0] scb, input [7:0] wc, input need);
        if (row < wc) rowword_x = {1'b0, scb, l};
        else rowword_x = need ? {1'b1, 120'd0, l[143:0]} : {1'b1, 264'd0};
    endfunction
`ifdef OT_SVC_LX_CHK
`ifndef SYNTHESIS
    integer lc;
    always @(posedge clk) if (rn_a) for (lc = 0; lc < NL; lc = lc + 1)
        if (lx_slot[lc] !== 7'(wfirst[6:0] + 7'(4 * (32'(rc) - 1) + lc)))
            $display("LXCHK_L6 %m t=%0t j=%0d slot=%0d expect=%0d", $time, lc, lx_slot[lc], 7'(wfirst[6:0] + 7'(4 * (32'(rc) - 1) + lc)));
`endif
`endif
''', 'OT_SVC_LX_L6')
repl('l6use', '''                ok = pres[row] && (row >= 32'(wcount) || spres[7'(wfirst[6:0] + 7'(row)) >> 5]);
                kc_w[265*j +: 265] = rowword(row, lrd[j], wsc, wcount, wfirst, need);
''', '''                ok = pres[row] && (row >= 32'(wcount) || spres[lx_slot[j][6:5]]);
                kc_w[265*j +: 265] = rowword_x(row, lrd[j], wsc[8*lx_slot[j] +: 8], wcount, need);
''', 'OT_SVC_LX_L6')

# ---- L5
repl('l5start', '''                if (dr_arm && !go && jc == pvo + 16'(pvs)) begin dr_arm <= 1'b0; dr_on <= 1'b1; p_i <= 0; dbeat <= 0; end
''', '''                if (lx_hit_q) begin dr_arm <= 1'b0; dr_on <= 1'b1; p_i <= 0; dbeat <= 0; end
''', 'OT_SVC_LX_L5')
repl('l5mux', '''    always @(posedge clk) if (dr_on)
        pv_od <= (p_i == 0) ? {1'b1, pv_provenance, pb[PVB-1 -: 8], pv_header_flags} : {1'b0, 512'(pb[NT*H + 32'(p_i - 1)*H*32 +: H*32])};
        else if (RX && x_em)
        pv_od <= {x5 == 3'd0, xhalf(x_v1, tile, x_q1, lrd[1][143:0]), xhalf(x_v0, tile, x_q0, lrd[0][143:0])};
''', '''    // L5 (S10 UATT-LOOP-DESIGN): the drain-start compare (jc == pvo + pvs, 16 b) is taken one cycle early into a flop lx_hit_q (exactly
    // the old condition at every edge: the D side forms it from the next-state values of go, dr_arm, jc, pvo, st_r, allq_r), and
    // LX_NC local copies of {dr_on, p_i} start from that flop.  Each copy drives its own slice of the 513 b pv_od mux (5:1 x 512).
    // The original dr_on / p_i stay for the low-fan-out users (faults 19, 28, the beat counter, pv_ov).  Cycle-exact: no dates.
    localparam integer LX_NC = 3;
    localparam integer LX_SW = 171;                  // 513 / LX_NC
    wire lx_hdr13 = hdr_mine && h_type == 4'd13;
    wire lx_go_n = !lx_hdr13 && go_arm && go_cnt == 0;
    wire [15:0] lx_jc_n = go ? 16'd1 : (jc == 16'hffff ? jc : jc + 1'b1);
    wire [15:0] lx_pvo_n = lx_hdr13 ? q_d[31:16] : pvo;
    reg lx_hit_q;
    wire lx_dr_arm_n = go ? pvown : (lx_hit_q ? 1'b0 : dr_arm);
`ifdef OT_SVC_ALLQ
    wire lx_pvown_n = (tile[3:2] == ((hdr_mine && h_type == 4'd12 && q_d[32]) ? q_d[31:30] : st_r)) || ((hdr_mine && h_type == 4'd12) ? q_d[54] : allq_r);
`else
    wire lx_pvown_n = tile[3:2] == ((hdr_mine && h_type == 4'd12 && q_d[32]) ? q_d[31:30] : st_r);
`endif
    wire lx_hit_n = lx_pvown_n && lx_dr_arm_n && !lx_go_n && lx_jc_n == lx_pvo_n + 16'(pvs);
    always @(posedge clk or negedge rn_a)
        if (!rn_a) lx_hit_q <= 1'b0; else lx_hit_q <= lx_hit_n;
    (* keep *) reg [LX_NC-1:0] lx_dr_on;
    (* keep *) reg [2:0] lx_pi [0:LX_NC-1];
    integer lk;
    always @(posedge clk or negedge rn_a)
        if (!rn_a) for (lk = 0; lk < LX_NC; lk = lk + 1) begin lx_dr_on[lk] <= 1'b0; lx_pi[lk] <= 3'd0; end
        else if (pvown) for (lk = 0; lk < LX_NC; lk = lk + 1) begin
            if (lx_hit_q && !(lx_mut == 5 && lk == 1)) begin lx_dr_on[lk] <= 1'b1; lx_pi[lk] <= 3'd0; end
            if (lx_dr_on[lk]) begin
                lx_pi[lk] <= (lx_pi[lk] == 3'd4) ? 3'd0 : lx_pi[lk] + 1'b1;
                if (lx_pi[lk] == 3'd4 && dbeat == 3'd7) lx_dr_on[lk] <= 1'b0;
            end
        end
    wire [512:0] lx_xw = {x5 == 3'd0, xhalf(x_v1, tile, x_q1, lrd[1][143:0]), xhalf(x_v0, tile, x_q0, lrd[0][143:0])};
    wire [512:0] lx_dw [0:LX_NC-1];
    for (genvar gk = 0; gk < LX_NC; gk = gk + 1) begin : g_lxpv
        assign lx_dw[gk] = (lx_pi[gk] == 0) ? {1'b1, pv_provenance, pb[PVB-1 -: 8], pv_header_flags} : {1'b0, 512'(pb[NT*H + 32'(lx_pi[gk] - 1)*H*32 +: H*32])};
        always @(posedge clk) begin
            if (lx_dr_on[gk]) pv_od[LX_SW*gk +: LX_SW] <= lx_dw[gk][LX_SW*gk +: LX_SW];
            else if (RX && x_em) pv_od[LX_SW*gk +: LX_SW] <= lx_xw[LX_SW*gk +: LX_SW];
        end
    end
`ifdef OT_SVC_LX_CHK
`ifndef SYNTHESIS
    integer lcc;
    always @(posedge clk) if (rn_a) begin
        if (lx_hit_q !== (pvown && dr_arm && !go && jc == pvo + 16'(pvs))) $display("LXCHK_L5 %m t=%0t hit_q=%b", $time, lx_hit_q);
        for (lcc = 0; lcc < LX_NC; lcc = lcc + 1)
            if (lx_dr_on[lcc] !== dr_on || lx_pi[lcc] !== p_i) $display("LXCHK_L5 %m t=%0t copy=%0d dr_on=%b/%b p_i=%0d/%0d", $time, lcc, lx_dr_on[lcc], dr_on, lx_pi[lcc], p_i);
    end
`endif
`endif
''', 'OT_SVC_LX_L5')


def main(path):
    p = Path(path); s = p.read_text()
    for name, old, new, kind in E:
        if new in s:
            print('skip (present):', name); continue
        if s.count(old) != 1:
            sys.exit('anchor for %s matches %d times' % (name, s.count(old)))
        s = s.replace(old, new); print('applied:', name)
    p.write_text(s)

if __name__ == '__main__':
    main(sys.argv[1])
