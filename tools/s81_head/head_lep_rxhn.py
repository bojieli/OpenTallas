#!/usr/bin/env python3
"""HEAD-LEP0N 12-22: RXH > 1 = pre-ranks on the hd_lep0N RX head word (extends the opt-in RXH rank of HEAD-PLAN-R4 NF15f).

Why (measured, hub posts HEAD-REBUILD 12-22 04:19 and HEAD-LEP0N 12-22): the one RXH rank u_st sits at the ring
delivery, 470-820 um from the lane's RX SRAM banks; SRAM clock-to-output 276 ps + that wire does not fit 833 ps
(TT setup -146 ps on 113 ends of the routed block).  RXH = N puts N-1 pre-ranks g_rxh.g_l[t].g_p[r].u_sp ahead of the
unchanged last rank g_rxh.g_l[t].u_st (the plan seats pre-rank 0 beside the banks), and the same N-1 pre-ranks
g_rxh.g_cp[r].u_cp ahead of g_rxh.u_ctl on the 44 control bits, so the delivery inputs still move together: ri, mu_rt
and ml_wv / ml_wd are +RXH edges, same beats, same order, same tags.  RXH 0 and RXH 1 elaborate to the same cells and
names as before (no pre-rank exists).

The RXH block lives in three places with the same text: the generator constant RXH_DECL
(tools/s81_head/head_lep_nr_sources.py), its committed output rtl/dsrom_sys/s81_head/generated/ot_s81hd_lep_nr.sv, and
the tree-only deployed split form rtl/dsrom_sys/s81_head/ot_s81hd_lep0N_split_tx_io_stages.sv (no generator on main).
apply() rewrites that block; every anchor must occur exactly once, so a changed source fails instead of half-applying.

    python3 -I tools/s81_head/head_lep_rxhn.py FILE.sv [--out OUT.sv]     rewrite a file that still has the RXH 1 block
    python3 -I tools/s81_head/head_lep_rxhn.py --check FILE.sv ...        exit 1 unless each file has the RXH N block
"""
import argparse
import sys
from pathlib import Path

RXH_MAX = 3

EDITS = [
    # 1: the note
    ("    // parity checks still read the undelayed head.  Supported at MU_EN 1 + RX_SRAM 1 + NATIVE32 1 + AB_EN 1 (hd_lep0N) only.\n",
     "    // parity checks still read the undelayed head.  Supported at MU_EN 1 + RX_SRAM 1 + NATIVE32 1 + AB_EN 1 (hd_lep0N) only.\n"
     "    // HEAD-LEP0N 12-22 (RXH 2..3): RXH - 1 pre-ranks g_l[t].g_p[r].u_sp ahead of the last rank u_st (pre-rank 0 is seated\n"
     "    // beside the lane's RX SRAM banks: macro clock-to-output + the trunk did not fit one cycle), and the same RXH - 1\n"
     "    // pre-ranks g_cp[r].u_cp ahead of u_ctl, so data and control still arrive together, +RXH edges.  RXH 1 = no pre-rank.\n"),
    # 2: the parameter guard
    ('        initial if (RXH != 1 || MU_EN == 0 || RX_SRAM == 0 || NATIVE32 == 0 || NL != 4) $fatal(1, "RXH 1 needs MU_EN, RX_SRAM, NATIVE32, AB_EN 1");\n',
     '        initial if (RXH < 1 || RXH > %d || MU_EN == 0 || RX_SRAM == 0 || NATIVE32 == 0 || NL != 4) $fatal(1, "RXH 1..%d needs MU_EN, RX_SRAM, NATIVE32, AB_EN 1");\n' % (RXH_MAX, RXH_MAX)),
    # 3: the data ranks of one lane
    ("            ot_s81hd_lep_rxh_st #(.W(H)) u_st(.clk(clk), .d_i(rhd[t*(H+1)+:H]), .d_o(hq));\n",
     "            wire [RXH*H-1:0] hp;                       // hp[r*H+:H] = input of rank r; rank RXH-1 is u_st\n"
     "            assign hp[0+:H] = rhd[t*(H+1)+:H];\n"
     "            for (genvar r = 0; r < RXH - 1; r = r + 1) begin : g_p\n"
     "                wire [H-1:0] pq;\n"
     "                ot_s81hd_lep_rxh_st #(.W(H)) u_sp(.clk(clk), .d_i(hp[r*H+:H]), .d_o(pq));\n"
     "`ifdef OT_S81HD_LEPK_MUT_RXHPRE\n"
     "                if (t == 2 && r == 0) begin : g_mut assign hp[(r+1)*H+:H] = {pq[H-1:78], hp[r*H+77], pq[76:0]}; end   // MUTANT: lane 2 bit 77 skips pre-rank 0\n"
     "                else begin : g_ok assign hp[(r+1)*H+:H] = pq; end\n"
     "`else\n"
     "                assign hp[(r+1)*H+:H] = pq;\n"
     "`endif\n"
     "            end\n"
     "            ot_s81hd_lep_rxh_st #(.W(H)) u_st(.clk(clk), .d_i(hp[(RXH-1)*H+:H]), .d_o(hq));\n"),
    # 4: the control ranks
    ("        wire [43:0] cq;\n"
     "        ot_s81hd_lep_rxh_ctl #(.W(44)) u_ctl(.clk(clk), .rn(rnx), .d_i(cd), .d_o(cq));\n",
     "        wire [RXH*44-1:0] cp;                          // cp[r*44+:44] = input of control rank r; rank RXH-1 is u_ctl\n"
     "        assign cp[0+:44] = cd;\n"
     "        for (genvar r = 0; r < RXH - 1; r = r + 1) begin : g_cp\n"
     "            wire [43:0] pq;\n"
     "            ot_s81hd_lep_rxh_ctl #(.W(44)) u_cp(.clk(clk), .rn(rnx), .d_i(cp[r*44+:44]), .d_o(pq));\n"
     "`ifdef OT_S81HD_LEPK_MUT_RXHPRECTL\n"
     "            assign cp[(r+1)*44+:44] = cp[r*44+:44];    // MUTANT: the control pre-rank is skipped, the data keeps it\n"
     "`else\n"
     "            assign cp[(r+1)*44+:44] = pq;\n"
     "`endif\n"
     "        end\n"
     "        wire [43:0] cq;\n"
     "        ot_s81hd_lep_rxh_ctl #(.W(44)) u_ctl(.clk(clk), .rn(rnx), .d_i(cp[(RXH-1)*44+:44]), .d_o(cq));\n"),
]
MARK = "g_l[t].g_p[r].u_sp"          # present exactly once in a rewritten block (the note)


class Changed(ValueError):
    pass


def apply(text):
    """Rewrite the RXH 1 block of text.  Raises Changed when an anchor is missing, repeated, or already rewritten."""
    if MARK in text:
        raise Changed("RXH N block already present")
    for k, (old, new) in enumerate(EDITS, 1):
        if text.count(old) != 1:
            raise Changed("RXH anchor %d occurs %d times (expected 1)" % (k, text.count(old)))
        text = text.replace(old, new)
    return text


def has_block(text):
    """True when text holds the complete rewritten block exactly once and no RXH 1 remnant."""
    if any(text.count(new) != 1 for _, new in EDITS):
        return False
    return not any(old in text for old, new in EDITS[1:] if old not in new)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        bad = [str(f) for f in a.files if not has_block(f.read_text())]
        print("HEAD_LEP_RXHN", "FAIL " + " ".join(bad) if bad else "PASS %d file(s)" % len(a.files))
        return 1 if bad else 0
    if a.out and len(a.files) != 1:
        raise SystemExit("--out takes one input file")
    for f in a.files:
        (a.out or f).write_text(apply(f.read_text()))
        print("HEAD_LEP_RXHN rewrote", a.out or f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
