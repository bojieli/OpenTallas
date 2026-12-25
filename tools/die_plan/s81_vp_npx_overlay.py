#!/usr/bin/env python3
"""S81-VP-NPX (LEAF-REG 12-06, COORD / owner rule "data paths add register stages, extra cycles are free"): ONE MORE register stage
on the vp NORM seam outputs n_go / n_pre / m_v / m_q / m_b / m_i, +1 cycle.

Measured (LEAF-VP2, leaf t53__clb66fa5cb, GRT with real clocks after TT + hold repair): TT setup est -234.71 ps, 132 of 148 failing
ends launch from vp_driver dop_q into the 128-bit n_pre register; data 909 ps in an 833 ps cycle (decode + about 350 ps of repeated
wire).  S81-VP-NRREP registers and replicates the select (0 cycles) but leaves the DATA legs (q1r from the SRAM face, cd_r) as
one-cycle wires into n_pre.  NPX (opt-in by the bare-name define OT_S81SL_VP_NPX; needs S81-VP-NRREP applied) keeps today's
registers as an inner stage (n_go_i / n_pre_i / m_*_i, written exactly as before, placed by their sources) and adds the port flops
n_go / n_pre / m_* loaded from them (same names as today at the pins, so pin-side seats / stations keep their flop names).
Contract: with the define, n_go, n_pre, m_v, m_q, m_b, m_i are exactly ONE clk later; every other output is unchanged in its cycle.
The leaf pays one cycle on NORM / NORMR starts (vn); latency rows are advisory (owner 12-06), the compile reads the as-built form.
Define absent: every edited site expands to the source token (`ifdef .. `else <source> `endif), no flop is added or renamed.
No source line is added or removed.

  python3 -I s81_vp_npx_overlay.py ROOT|FILE     counted replacements; refuses on a miss, a second run, or no NRREP."""
import os
import re
import sys
from pathlib import Path

REL = "rtl/dsrom_sys/s81_dv/slice/ot_s81sl_vp.sv"
TAG = "S81-VP-NPX"
DEF = "OT_S81SL_VP_NPX"
NEED = "S81-VP-NRREP"
NAMES = ("n_go", "n_pre", "m_v", "m_q", "m_b", "m_i")
ANCHOR = "    wire nr_done = dv && dop == OP_NORMR;"
STAGE = (" `ifdef " + DEF + " reg n_go_i, m_v_i, m_q_i, m_b_i; reg [7:0] m_i_i; reg [127:0] n_pre_i;"
         " always @(posedge clk or negedge rs_o) if (!rs_o) begin n_go <= 1'b0; m_v <= 1'b0; end else begin n_go <= n_go_i; m_v <= m_v_i; end"
         " always @(posedge clk) begin n_pre <= n_pre_i; m_q <= m_q_i; m_b <= m_b_i; m_i <= m_i_i; end `endif  /* " + TAG + " */")
SITES = 15          # name uses in code between the anchor and the fault block (counted on the die tree and on the fixture)
_NAME = re.compile(r"\b(%s)\b" % "|".join(NAMES))


def alt(m):
    return "`ifdef %s %s_i `else %s `endif" % (DEF, m.group(1), m.group(1))


def patch(s):
    if TAG in s:
        raise SystemExit("NPX_OVERLAY_TWICE ot_s81sl_vp.sv already carries NPX")
    if NEED not in s:
        raise SystemExit("NPX_OVERLAY_NEEDS_NRREP apply s81_vp_selrep_overlay.py and s81_vp_nrrep_overlay.py first")
    if s.count(ANCHOR) != 1:
        raise SystemExit("NPX_OVERLAY_MISS expected 1 x %r, found %d" % (ANCHOR.strip(), s.count(ANCHOR)))
    a = s.index(ANCHOR)
    end = "    // ---------------------------------------------------------------- faults"
    if s.count(end) != 1 or s.index(end) < a:
        raise SystemExit("NPX_OVERLAY_MISS faults block marker not found once after nr_done")
    b = s.index(end)
    head, body, tail = s[:a], s[a:b], s[b:]
    n = 0
    out = []
    for i, ln in enumerate(body.split("\n")):
        code, sep, com = ln.partition("//")
        if i == 0:
            code = code.rstrip() + STAGE + "  "
        else:
            code, k = _NAME.subn(alt, code)
            n += k
        out.append(code + sep + com)
    if n != SITES:
        raise SystemExit("NPX_OVERLAY_MISS expected %d uses of the NORM seam registers after nr_done, found %d" % (SITES, n))
    if _NAME.search("\n".join(x.partition("//")[0] for x in tail.split("\nendmodule")[0].split("\n"))):
        raise SystemExit("NPX_OVERLAY_MISS a NORM seam register is used after the faults marker")
    new = head + "\n".join(out) + tail
    if new.count("\n") != s.count("\n"):
        raise SystemExit("NPX_OVERLAY_LINES the edit moved a source line")
    return new


def resolve(s, on):
    """the source with this overlay's `ifdef sites resolved (bench forms): on -> NPX text, off -> source text"""
    s = re.sub(r"`ifdef %s (\w+) `else (\w+) `endif" % DEF, lambda m: m.group(1 if on else 2), s)
    return re.sub(r" `ifdef %s (reg n_go_i.*?) `endif" % DEF, lambda m: (" " + m.group(1)) if on else "", s)


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    p = Path(argv[0])
    if p.is_dir():
        p = p / REL
    new = patch(p.read_text())
    tmp = p.with_name(p.name + ".npx.tmp")
    tmp.write_text(new)
    os.replace(tmp, p)
    print(f"{TAG}: {p} patched (define {DEF}: +1 register stage on n_go / n_pre / m_*, +1 cycle)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
