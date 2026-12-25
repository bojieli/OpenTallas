#!/usr/bin/env python3
"""LEP-RX-ADVCOPY (hd_lep0N): opt-in local copies of the flags that start the RX memory read-address path.

Each RX lane reads its FIFO from five 128-bit SRAM banks.  Every bank (16 slices of 8 bits) already has its own read pointer
copy, but all five are advanced by one shared flag pair (addr_nz, addr_pz) and all five write-hit compares take one shared
write enable (vq && n != DR).  flag -> pointer increment -> hit compare -> cur_q is the worst path of arm 9C after placement
(-48 ps TT, 454 um).  Here every bank gets one kept leaf with its own copy of the own and the partner's non-empty flag, of
vq and of a registered not-full flag, next to its pointer.  Same D, same clock edge, same resets: no added cycle, and every
output keeps its value in every cycle.  Instance names of the SRAM macros, pointers and slices are unchanged.

The memory wrapper is taken from NR_SRC, renamed ot_sram_showahead_1r1w_head_nr_ac and appended to the core file, so one
source file changes.  Off = the core file is copied unchanged.  Fails closed on a missing / repeated anchor.
Usage: head_lep_rx_advcopy.py CORE_SRC NR_SRC OUT [--rx-advcopy 0|1]"""
import argparse
import re

TAG = "LEP-RX-ADVCOPY"
OLD_MOD = "ot_sram_showahead_1r1w_head_nr"
NEW_MOD = OLD_MOD + "_ac"

INST_HEAD = ("                ot_sram_showahead_1r1w_head_nr #(.W(H+1),.AW(AR),.LOCAL_HIT(1),.SB(8),.LOCAL_RA(NATIVE32+SAFE_STD),"
             ".LOCAL_WA(NATIVE32+SAFE_STD),.LOCAL_WD(SAFE_STD),.DEPTH(DR)) u_rx_mem(\n")
INST_A = ".ra(read_next),.q(head),.advance_a(((t%2)==0)?rne_addr[t]:adv_pair),\n"
INST_B = """`ifdef OT_S81SL_LEP_MUT_NOPAIR
                    .advance_b((t==0)?1'b1:(((t%2)==1)?rne_addr[t]:adv_pair)));
`else
                    .advance_b(((t%2)==1)?rne_addr[t]:adv_pair));
`endif
"""
COPIES = """                // LEP-RX-ADVCOPY: one kept leaf per 128-bit bank; same D, edge and reset as addr_nz / addr_pz / vq, and
                // nf_q == (n != DR) because next_notfull == (n_nx != DR) and both load on the same edge
                localparam integer NAC=(H+1+127)/128;
                wire [NAC-1:0] ac_s,ac_p,ac_w;
                initial if(!SAFE_CONTROL || (NATIVE32==0 && SAFE_STD==0)) $fatal(1,"RX_ADVCOPY needs the regional flags and local read pointers");
                for(genvar ac=0;ac<NAC;ac=ac+1) begin:g_adv
                  (* keep=1 *) ot_s81hd_lep_rx_adv u_adv(.clk(clk),.rn_s(rr[NATIVE32_RXRSTBASE+t]),.rn_p(rr[NATIVE32_RXRSTBASE+(t^1)]),
                    .rn_w(rx_state_reset),.d_s(next_nz),.d_p(peer_next_nz),.d_v(li_v[t]),.d_nf(next_notfull),
                    .q_s(ac_s[ac]),.q_p(ac_p[ac]),.q_w(ac_w[ac]));
`ifdef OT_LEP_RX_ADVCOPY_FORMAL
                  always @(posedge clk) begin
                    assert(ac_s[ac]==rne_addr[t]); assert(ac_p[ac]==adv_pair); assert(ac_w[ac]==wr);
                  end
`endif
                end
"""
LEAF = """
// LEP-RX-ADVCOPY: per-bank copy of the read-advance flags and the write enable of one RX lane.  keep_hierarchy: yosys opt_merge
// would fold flops with equal D, clock and reset.
(* keep_hierarchy=1 *) module ot_s81hd_lep_rx_adv(
 input wire clk,rn_s,rn_p,rn_w,d_s,d_p,d_v,d_nf, output wire q_s,q_p,q_w);
 (* keep=1 *) reg s,p,v,nf;
 always @(posedge clk or negedge rn_s) if(!rn_s) s<=1'b0; else s<=d_s;
 always @(posedge clk or negedge rn_p) if(!rn_p) p<=1'b0; else p<=d_p;
 always @(posedge clk or negedge rn_w) if(!rn_w) begin v<=1'b0; nf<=1'b1; end else begin v<=d_v; nf<=d_nf; end
 assign q_s=s; assign q_p=p;
`ifdef OT_S81HD_LEP_MUT_ADVNF
 assign q_w=v;            // MUTANT: write enable ignores full
`else
 assign q_w=v&&nf;
`endif
endmodule
"""


def _swap(s, a, b, what):
    if s.count(a) != 1:
        raise SystemExit(f"{TAG} anchor count {s.count(a)} != 1: {what}")
    return s.replace(a, b)


def memory(nr):
    m = re.findall(r"^module " + OLD_MOD + r" #\(.*?^endmodule\n", nr, re.S | re.M)
    if len(m) != 1:
        raise SystemExit(f"{TAG}: {len(m)} definitions of {OLD_MOD} in the NR source")
    s = _swap(m[0], "module " + OLD_MOD + " #(", "module " + NEW_MOD + " #(", "module name")
    s = _swap(s, " input wire advance_a=1'b0, input wire advance_b=1'b0);\n",
              " input wire [(W+127)/128-1:0] advance_a, advance_b, we_hit);   // LEP-RX-ADVCOPY: one bit per 128-bit bank\n", "advance ports")
    s = _swap(s, ".advance_a(advance_a),.advance_b(advance_b),", ".advance_a(advance_a[ar]),.advance_b(advance_b[ar]),", "pointer")
    s = _swap(s, "u_current(.enable(we),", "u_current(.enable(we_hit[(h*16*SB)/128]),", "current hit")
    return s


def apply(core, nr, value):
    if value not in (0, 1):
        raise SystemExit(f"{TAG}: RX_ADVCOPY is 0 or 1, got {value!r}")
    if value == 0:
        return core
    if TAG in core:
        raise SystemExit(f"{TAG} already applied")
    i = core.find(INST_HEAD)
    if i < 0 or core.count(INST_HEAD) != 1:
        raise SystemExit(f"{TAG} anchor count {core.count(INST_HEAD)} != 1: RX memory instance")
    j = core.find(INST_B, i)
    if j < 0 or j - i > 900:
        raise SystemExit(f"{TAG}: end of the RX memory instance not found")
    blk = core[i:j] + INST_B
    new = _swap(blk, OLD_MOD + " #(", NEW_MOD + " #(", "instance type")
    new = _swap(new, INST_A, ".ra(read_next),.q(head),.we_hit(ac_w),.advance_a(((t%2)==0)?ac_s:ac_p),\n", "advance_a")
    new = _swap(new, INST_B, "                    .advance_b(((t%2)==1)?ac_s:ac_p));\n", "advance_b")
    core = core[:i] + COPIES + new + core[i + len(blk):]
    return core.rstrip("\n") + "\n" + LEAF + "\n" + memory(nr)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("core"); ap.add_argument("nr"); ap.add_argument("dst")
    ap.add_argument("--rx-advcopy", type=int, default=1)
    a = ap.parse_args()
    with open(a.core) as f, open(a.nr) as g:
        text = apply(f.read(), g.read(), a.rx_advcopy)
    with open(a.dst, "w") as f:
        f.write(text)
    print(TAG, a.rx_advcopy, a.dst)
