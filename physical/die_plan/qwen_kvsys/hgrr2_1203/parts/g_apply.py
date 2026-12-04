#!/usr/bin/env python3
"""HGRR2-G (integrator): the two assumptions of parts A1 / A3 that no reset contract or interlock proves are checked in the leaf.
usage: g_apply.py FILE   (count-guarded, on the merged A1 + A2 + A3 ep leaf)"""
import sys
from pathlib import Path
p = Path(sys.argv[1]); s = p.read_text()
def sub(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old))
    s = s.replace(old, new)
sub("    // HGRR2-A3 (3) end\n", """    // HGRR2-A3 (3) end
    // HGRR2-G begin: two assumptions that no reset contract or interlock proves are CHECKED here; both flags are sticky until reset
    // and only set the sticky fault f (nothing else reads them): 0 functional cycles, no effect while the assumption holds.
    // (3a) die-ID strap: A1 needs sq final from 2 edges before the cycle `start` is high.  The ID chain crosses landing rings that
    //      start with the UPSTREAM partition's reset release (hg_EN_0 releases after hg_EN_1..7), so the strap is not final at this
    //      leaf's own reset release, and nothing in RTL orders the first command after it.  sqg_mv = the strap word changed at the
    //      last edge; a change seen in a start cycle (sq not final 2 edges back) or while a schedule is active is the violation.
    // (3b) score memory: A3 stages the write one edge; in the static schedule nothing in RTL holds the exp pass behind the K pass
    //      writes (the compiler calendar does).  The one case where this leaf and the unstaged leaf read different data is a read
    //      on the SAME edge as the staged write of the same word of the same memory: detected exactly.
    (* keep *) reg [4:0] sqg_s;     always @(posedge ck) sqg_s <= sq;
    (* keep *) reg       sqg_mv;    always @(posedge ck) sqg_mv <= sq != sqg_s;
    wire         rawg_now = ((a_v_sc && !a_g_sc && scw_v0) || (a_v_sc && a_g_sc && scw_v1)) && scw_a == {a_k_sc, a_gam_sc};
    (* keep *) reg rn_gd;           always @(posedge ck) rn_gd <= rst_n;   // own reset copy for this site
    (* keep *) reg sqg_hit, rawg_hit;
    always @(posedge ck or negedge rn_gd)
        if (!rn_gd) begin sqg_hit <= 1'b0; rawg_hit <= 1'b0; end
        else begin sqg_hit <= sqg_hit | (sqg_mv && (start_a || schedule_active)); rawg_hit <= rawg_hit | rawg_now; end
    wire         guard_f = sqg_hit | rawg_hit;
    // HGRR2-G end
""")
sub("            if (j_bad || se_f || (trig && a_busy) || cal_bad ||\n", "            if (j_bad || se_f || (trig && a_busy) || cal_bad || guard_f ||   // HGRR2-G\n")
p.write_text(s)
