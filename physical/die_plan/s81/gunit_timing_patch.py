#!/usr/bin/env python3
"""S81 gunit__t1: three timing edits on a kit's bound netlist (GUNIT-REGEN 12-29).  Opt-in: nothing calls this by default.

  gunit_timing_patch.py KIT/rtl/s81p_gunit__t1_bound.sv [--check]

1. STATUS_REG=1, GUARD_REG=1 on the two count-aligned input landings (flt, xtier).
2. Five reset relays on failing hops: ot_dp_rrelay_nl (posedge state + falling-edge q) -> ot_dp_rrelay (one posedge flop).
   Same number of rising-edge cycles; one flop fewer, so compare chains by rising-edge flops, not by flop count.
3. dsdv_gunit_gsneg (from rtl/dsrom_sys/s81_dv/unit/dsdv_gunit.sv) between u_l1c's gather reply and u_l1:
   +1 cycle on s_v / s_d, so the compiler's RW_GAP is +1 (OT_GUNIT_PARENT_DEFINES=OT_S81_GUNIT_GSNEG in lower_gu.py).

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


def patch(text, unit_sv=UNIT_SV):
    return gsneg(plain_relays(status_guard(text)), unit_sv)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('bound_sv')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args(argv)
    p = Path(a.bound_sv)
    out = patch(p.read_text())
    if not a.check:
        need(p.stat().st_nlink == 1, f'{p} is hard-linked: patch a private kit copy')
        p.write_text(out)
    print('GUNIT_TIMING_PATCH OK (%s): landings 2, relays %d, gsneg 1' % ('checked' if a.check else 'written', len(RELAYS)))


if __name__ == '__main__':
    main()
