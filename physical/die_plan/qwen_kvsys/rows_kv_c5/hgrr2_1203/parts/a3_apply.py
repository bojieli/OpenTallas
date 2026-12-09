#!/usr/bin/env python3
"""patch.py FILE: apply the HGRR2-A3 edits to qkd_astk_ep_s_e.sv in place (each anchor must match exactly once)."""
import sys
from pathlib import Path
p = Path(sys.argv[1]); s = p.read_text()
def sub(old, new):
    global s
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)
sub("""    wire [127:0] sc_q0, sc_q1;
""", """    wire [127:0] sc_q0, sc_q1;
    // HGRR2-A3 (1) begin: score-memory write stage.  so_q -> u_sc0/u_sc1 write pins was one cycle over ~1.7 mm of wire.  we, address and
    // data take one more flop TOGETHER, so a write lands one edge later.  Not on the token path: a pass's scores are all written before the
    // controller sees their count (xo[4:1]/xo[8:5], left at their original edge) and raises kdone, and this leaf reads them only after
    // that, so the first read of a written word stays >= 6 edges behind the write; the stage needs >= 2.  No reset: so_q[13] is reset and
    // the enables follow it one edge later; the memory is rewritten before it is read after any reset.
    (* keep *) reg         scw_v0, scw_v1;           // write enables of u_sc0 / u_sc1
    (* keep *) reg [7:0]   scw_a;
    (* keep *) reg [127:0] scw_d;
    always @(posedge ck) begin scw_v0 <= sc_v && !sc_wa[8]; scw_v1 <= sc_v && sc_wa[8]; scw_a <= sc_wa[7:0]; scw_d <= sc_d; end
    // HGRR2-A3 (1) end
""")
sub(""".w_ce_in(sc_v && !sc_wa[8]), .w_addr_in(sc_wa[7:0]), .wd_in(sc_d), .w_mask_in({128{1'b1}}),""",
    """.w_ce_in(scw_v0), .w_addr_in(scw_a), .wd_in(scw_d), .w_mask_in({128{1'b1}}),   // HGRR2-A3 (1)""")
sub(""".w_ce_in(sc_v && sc_wa[8]), .w_addr_in(sc_wa[7:0]), .wd_in(sc_d), .w_mask_in({128{1'b1}}),""",
    """.w_ce_in(scw_v1), .w_addr_in(scw_a), .wd_in(scw_d), .w_mask_in({128{1'b1}}),   // HGRR2-A3 (1)""")
import re
m = list(re.finditer(r"^    wire         r_me = (.*?);.*\n", s, re.M))
assert len(m) == 1
mw = m[0].group(1).replace("rq[", "rqw_q[")     # same expression (also after part A2 renames Q7 / quiet), own rq copy
s = s[:m[0].end()] + """    // HGRR2-A3 (2) begin: the e-row write controls from their own copy of rq[9:0] (same D, same edge: 0 cycles).  rq[9:1] also feed the
    // xd compare far west of the e macros, and that one flop's tree detoured on its way to the macro address / enable pins; the data
    // bits rq[521:10] meet.  xd keeps reading rq.
    (* keep *) reg rn_q16;   always @(posedge ck) rn_q16 <= rst_n;     // own reset copy for this site
    /* verilator lint_off MULTIDRIVEN */  // bit 0 has the reset, bits 9:1 do not: two blocks, disjoint bits
    (* keep *) reg [9:0] rqw_q;
    /* verilator lint_on MULTIDRIVEN */
    always @(posedge ck or negedge rn_q16) if (!rn_q16) rqw_q[0] <= 1'b0; else rqw_q[0] <= ri[0];
    always @(posedge ck) rqw_q[9:1] <= ri[9:1];
    wire         r_mw = """ + mw + """;
    // HGRR2-A3 (2) end
""" + s[m[0].end():]
sub("""    wire [5:0]   e_wa = {rq[1], rq[5:2], rq[9]} + ((`KVD_STMUT == 1) ? 6'd1 : 6'd0);""",
    """    wire [5:0]   e_wa = {rqw_q[1], rqw_q[5:2], rqw_q[9]} + ((`KVD_STMUT == 1) ? 6'd1 : 6'd0);   // HGRR2-A3 (2)""")
assert s.count(".w_ce_in(r_me), .w_addr_in(e_wa)") == 4
s = s.replace(".w_ce_in(r_me), .w_addr_in(e_wa)", ".w_ce_in(r_mw), .w_addr_in(e_wa)")
sub("""    wire         j_bad = quiet && (""", """    // HGRR2-A3 (3) begin: the adder error reaches the fault pin of the return chain through one flop en route (chain valid_out -> OR across
    // the split faces -> xo[0] was one cycle over ~1.3 mm).  xo[0] alone: the sticky f still takes se_f at its original edge; scores,
    // counts, maxima, zo and the token path are untouched.  Only the first report of an adder error moves, by one edge.
    (* keep *) reg rn_q17;   always @(posedge ck) rn_q17 <= rst_n;     // own reset copy for this site
    (* keep *) reg se_fq;
    always @(posedge ck or negedge rn_q17) if (!rn_q17) se_fq <= 1'b0; else se_fq <= se_f;
    // HGRR2-A3 (3) end
    wire         j_bad = quiet && (""")
sub("""            xo[0] <= xq[0] | so_q[424] | e_f | f | se_f;""", """            xo[0] <= xq[0] | so_q[424] | e_f | f | se_fq;   // HGRR2-A3 (3)""")
p.write_text(s)
