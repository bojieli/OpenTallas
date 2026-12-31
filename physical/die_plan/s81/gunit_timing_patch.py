#!/usr/bin/env python3
"""S81 gunit__t1: three timing edits on a kit's bound netlist (GUNIT-REGEN 12-29).  Opt-in: nothing calls this by default.

  gunit_timing_patch.py KIT/rtl/s81p_gunit__t1_bound.sv [--check] [--plain-all-relays]

1. STATUS_REG=1, GUARD_REG=1 on the two count-aligned input landings (flt, xtier).
2. Five reset relays on failing hops: ot_dp_rrelay_nl (posedge state + falling-edge q) -> ot_dp_rrelay (one posedge flop).
   Same number of rising-edge cycles; one flop fewer, so compare chains by rising-edge flops, not by flop count.
3. dsdv_gunit_gsneg (from rtl/dsrom_sys/s81_dv/unit/dsdv_gunit.sv) between u_l1c's gather reply and u_l1:
   +1 cycle on s_v / s_d, so the compiler's RW_GAP is +1 (OT_GUNIT_PARENT_DEFINES=OT_S81_GUNIT_GSNEG in lower_gu.py).

--plain-all-relays (off by default) replaces edit 2's list: EVERY internal reset relay u_rrl_<k> that is still
ot_dp_rrelay_nl becomes ot_dp_rrelay, so no reset hop is a half-cycle path (CTS of 12-30: u_rrl_81 -> u_rrl_82 -109 ps,
70 falling-edge relays failing).  It names no relay IDs, so it holds after a rebind renumbers the tree.  The hops become
same-edge posedge -> posedge: the flow's hold repair must close them, and the next CTS / route must show it.

Fixes from the routed kit4 (GUNIT-REGEN 12-31), each off by default:
--greq   dsdv_gunit_f2r (W 67) on the collector's gather request g_go / g_hit / g_a before the first crossing relays
         (half-cycle path, TT -91 ps; a falling-edge flop alone would leave a half cycle to relays 140..380 um away).
         Gather reply +2 cycles.  lower_gu: OT_S81_GUNIT_GREQ.
--l1in   dsdv_gunit_f2r on i_v / i_ids / fault / s_v / s_d into u_l1, in place of edit 3 (collector -> u_l1 and
         u_gsneg -> u_l1 are half-cycle paths, TT -27 ps).  ids row and gather reply +2.  lower_gu: OT_S81_GUNIT_L1IN.
--l1f-sv-pad N  (second file: KIT/rtl/dsdv_gunit_l1f.sv) N HB4 per bit, instance u_hdly_*, on u_f/sv_lo -> u_alo/sv
         and u_f/ctl_lo -> u_alo/ctl (routed FF hold -16.7 ps; about 37 ps FF per cell).
--bwd-nopad  (third file: KIT/abut_nets.tcl) the nets into the front bands' bw_d pins are dont_touch for the hold
         steps: routed FF hold there was +375 ps while pre-GRT pads cost about 225 ps of TT setup (-82 ps).

Run it in the kit generation gap before the environment record.  Every edit asserts its exact count; a netlist that
does not match, or is already patched, is refused and left untouched."""
import argparse
import re
from pathlib import Path

LANDINGS = ('u_cland_flt_i0', 'u_cland_xtier_i0')
RELAYS = (69, 80, 234, 409, 836)
UNIT_SV = Path(__file__).resolve().parents[3] / 'rtl/dsrom_sys/s81_dv/unit/dsdv_gunit.sv'


class Refused(ValueError):
    pass


def need(cond, what):
    if not cond:
        raise Refused(what)


def status_guard(text):
    done = []

    def fix(m):
        head, params, inst = m.group(1), m.group(2), m.group(3)
        if inst not in LANDINGS:
            return m.group(0)
        need('STATUS_REG' not in params and 'GUARD_REG' not in params, f'{inst} already sets STATUS_REG / GUARD_REG')
        done.append(inst)
        return f'{head}{params}, .STATUS_REG(1), .GUARD_REG(1)) {inst} ('

    text = re.sub(r'(ot_dp_clk_landing_cas #\()((?:\.\w+\([^()]*\)(?:, )?)+)\) (\w+) \(', fix, text)
    need(sorted(done) == sorted(LANDINGS), f'landings matched {done}')
    return text


def plain_relays(text):
    for n in RELAYS:
        text, k = re.subn(r'\bot_dp_rrelay_nl(\s+u_rrl_%d\s*\()' % n, r'ot_dp_rrelay\1', text)
        need(k == 1, f'u_rrl_{n}: {k} ot_dp_rrelay_nl instances')
    return text


def plain_all_relays(text):
    text, k = re.subn(r'\bot_dp_rrelay_nl(\s+u_rrl_\d+\s*\()', r'ot_dp_rrelay\1', text)
    need(k >= 1, 'no ot_dp_rrelay_nl u_rrl_<k> instance')
    return text


def gsneg_module(unit_sv=UNIT_SV):
    m = re.findall(r'^module dsdv_gunit_gsneg\b.*?^endmodule$', Path(unit_sv).read_text(), re.M | re.S)
    need(len(m) == 1, f'{unit_sv}: {len(m)} dsdv_gunit_gsneg modules')
    return m[0]


def gsneg(text, unit_sv=UNIT_SV):
    need('dsdv_gunit_gsneg' not in text, 'dsdv_gunit_gsneg already present')
    for port, old, new in (('gs_d', 'w_u_gunit_u_l1c_s_d[191:0]', 'w_gsneg_d'),
                           ('gs_v', 'w_u_gunit_u_l1c_s_v[0]', 'w_gsneg_v')):
        o = f'.{port}({old}),'
        need(text.count(o) == 1, f'{port}: {text.count(o)} connections of {old}')
        text = text.replace(o, f'.{port}({new}),')
    m = re.findall(r'^[ \t]*dsdv_gunit_l1 #\(.*\) u_u_gunit_u_l1 \($', text, re.M)
    need(len(m) == 1, f'u_u_gunit_u_l1: {len(m)} instance headers')
    glue = ('    wire w_gsneg_v; wire [191:0] w_gsneg_d;\n'
            '    dsdv_gunit_gsneg #(.W(192)) u_u_gunit_u_gsneg (.clk(clk), .v_i(w_u_gunit_u_l1c_s_v[0]), '
            '.d_i(w_u_gunit_u_l1c_s_d[191:0]), .v_o(w_gsneg_v), .d_o(w_gsneg_d));\n')
    text = text.replace(m[0], glue + m[0])
    return text + '\n(* keep_hierarchy, keep *)\n' + gsneg_module(unit_sv) + '\n'


def unit_module(name, unit_sv=UNIT_SV):
    m = re.findall(r'^module %s\b.*?^endmodule$' % name, Path(unit_sv).read_text(), re.M | re.S)
    need(len(m) == 1, f'{unit_sv}: {len(m)} {name} modules')
    return m[0]


def before_l1(text, glue):
    m = re.findall(r'^[ \t]*dsdv_gunit_l1 #\(.*\) u_u_gunit_u_l1 \($', text, re.M)
    need(len(m) == 1, f'u_u_gunit_u_l1: {len(m)} instance headers')
    return text.replace(m[0], glue + m[0])


def with_module(text, name, unit_sv=UNIT_SV):
    if re.search(r'^module %s\b' % name, text, re.M):
        return text
    return text + '\n(* keep_hierarchy, keep *)\n' + unit_module(name, unit_sv) + '\n'


def l1in(text, unit_sv=UNIT_SV):
    need('u_u_gunit_u_l1in' not in text and 'u_u_gunit_u_gsneg' not in text, 'a u_l1 input stage is already present')
    pre = 'w_u_gunit_u_l1c_'
    buses = (('fc', 'fault[0]', 1), ('i_v', 'i_v[0]', 1), ('i_ids', 'i_ids[53:0]', 54),
             ('gs_v', 's_v[0]', 1), ('gs_d', 's_d[191:0]', 192))
    glue, outs, ins, hi = '', [], [], sum(w for _, _, w in buses)
    need(hi == 249, f'u_l1 stage width {hi}')
    for port, bus, w in buses:
        o = f'.{port}({pre}{bus}),'
        need(text.count(o) == 1, f'{port}: {text.count(o)} connections of {pre}{bus}')
        text = text.replace(o, f'.{port}(w_l1in_{port}),')
        glue += f'    wire [{w - 1}:0] w_l1in_{port};\n'
        outs.append(f'w_l1in_{port}')
        ins.append(pre + bus)
    glue += ('    dsdv_gunit_f2r #(.W(249)) u_u_gunit_u_l1in (.clk(clk), .d_i({%s}), .d_o({%s}));\n'
             % (', '.join(ins), ', '.join(outs)))
    return with_module(before_l1(text, glue), 'dsdv_gunit_f2r', unit_sv)


def greq(text, unit_sv=UNIT_SV):
    need('u_u_gunit_u_greq' not in text, 'u_greq already present')
    pre = 'w_u_gunit_u_l1c_g_'
    # only the consumers move: relay inputs `.d(<collector net>`; the collector's own output connections stay
    text, n = re.subn(r'\.d\(%s(a|go|hit)\[' % pre, r'.d(w_greq_g_\1[', text)
    need(n == 12, f'gather request: {n} relay inputs, expected 12 (4 fronts x g_a, g_go, g_hit)')
    left = [m for m in re.findall(r'\.(\w+)\(%s(?:a|go|hit)\b' % pre, text) if not m.startswith('g_')]
    need(not left, f'gather request: other consumers {left}')
    glue = ('    wire [0:0] w_greq_g_go; wire [23:0] w_greq_g_hit; wire [41:0] w_greq_g_a;\n'
            '    dsdv_gunit_f2r #(.W(67)) u_u_gunit_u_greq (.clk(clk), .d_i({%sgo[0], %shit[23:0], %sa[41:0]}), '
            '.d_o({w_greq_g_go[0], w_greq_g_hit, w_greq_g_a}));\n' % (pre, pre, pre))
    return with_module(before_l1(text, glue), 'dsdv_gunit_f2r', unit_sv)


def l1f_sv_pad(text, n):
    need(1 <= n <= 4, f'sv pad depth {n}')
    need('u_hdly_gunit_' not in text, 'sv pad already present')
    decl = '    wire [255:0] sv_lo, sv_hi;\n    wire [13:0]  ctl_lo, ctl_hi;\n'
    old = '.sv(sv_lo), .ctl(ctl_lo),'
    need(text.count(decl) == 1 and text.count(old) == 1, f'band wrapper: {text.count(decl)} declarations, {text.count(old)} u_alo connections')
    pad = ('    wire [255:0] sv_lo_hd;\n    wire [13:0]  ctl_lo_hd;\n'
           f'    ot_dp_hd #(.W(256), .N({n})) u_hdly_gunit_sv (.a(sv_lo), .y(sv_lo_hd));\n'
           f'    ot_dp_hd #(.W(14), .N({n})) u_hdly_gunit_ctl (.a(ctl_lo), .y(ctl_lo_hd));\n')
    return text.replace(decl, decl + pad).replace(old, '.sv(sv_lo_hd), .ctl(ctl_lo_hd),')


BWD_NOPAD_TCL = """
# GUNIT-REGEN 12-31 (gunit_timing_patch.py --bwd-nopad): no hold pad or split on the nets into the front bands' bw_d pins
# (routed FF hold there +375 ps without need for the pre-GRT pads, which cost TT setup).  Runs with the abut marking.
rename ot_abut_dont_touch ot_abut_dont_touch_gunit_base
proc ot_abut_dont_touch {tag} {
  set r [ot_abut_dont_touch_gunit_base $tag]
  set n 0
  foreach i [[ord::get_db_block] getInsts] {
    if {![string match {dsdv_gunit_l1f_ba*} [[$i getMaster] getName]]} continue
    foreach it [$i getITerms] {
      if {![string match {bw_d*} [[$it getMTerm] getName]]} continue
      set net [$it getNet]
      if {$net eq "NULL"} continue
      $net setDoNotTouch 1
      incr n
    }
  }
  puts "OT_GUNIT_BWD_NOPAD $tag nets $n (expected 2048)"
  return $r
}
"""


def bwd_nopad(text):
    need('OT_GUNIT_BWD_NOPAD' not in text, 'bw_d no-pad already present')
    need(len(re.findall(r'^proc ot_abut_dont_touch \{tag\}', text, re.M)) == 1, 'abut_nets.tcl: no ot_abut_dont_touch {tag}')
    return text + BWD_NOPAD_TCL


def patch(text, unit_sv=UNIT_SV, plain_all=False, greq_on=False, l1in_on=False):
    text = (plain_all_relays if plain_all else plain_relays)(status_guard(text))
    text = l1in(text, unit_sv) if l1in_on else gsneg(text, unit_sv)
    return greq(text, unit_sv) if greq_on else text


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('bound_sv')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--plain-all-relays', action='store_true')
    ap.add_argument('--greq', action='store_true')
    ap.add_argument('--l1in', action='store_true')
    ap.add_argument('--l1f-sv-pad', type=int, default=0, metavar='N')
    ap.add_argument('--bwd-nopad', action='store_true')
    a = ap.parse_args(argv)
    p = Path(a.bound_sv)
    src = p.read_text()
    out = patch(src, plain_all=a.plain_all_relays, greq_on=a.greq, l1in_on=a.l1in)
    writes = [(p, out)]
    # every edit is computed before any file is written: a refusal leaves all three untouched
    if a.l1f_sv_pad:
        f = p.parent / 'dsdv_gunit_l1f.sv'
        writes.append((f, l1f_sv_pad(f.read_text(), a.l1f_sv_pad)))
    if a.bwd_nopad:
        f = p.parent.parent / 'abut_nets.tcl'
        writes.append((f, bwd_nopad(f.read_text())))
    if not a.check:
        for f, _ in writes:
            need(f.stat().st_nlink == 1, f'{f} is hard-linked: patch a private kit copy')
        for f, new in writes:
            f.write_text(new)
    n = len(re.findall(r'\bot_dp_rrelay_nl\s+u_rrl_\d+\s*\(', src)) - len(re.findall(r'\bot_dp_rrelay_nl\s+u_rrl_\d+\s*\(', out))
    print('GUNIT_TIMING_PATCH OK (%s): landings 2, relays %d, gsneg %d, greq %d, l1in %d, sv pad %d, bwd nopad %d'
          % ('checked' if a.check else 'written', n, not a.l1in, a.greq, a.l1in, a.l1f_sv_pad, a.bwd_nopad))


if __name__ == '__main__':
    main()
