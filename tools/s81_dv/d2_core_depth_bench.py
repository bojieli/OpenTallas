#!/usr/bin/env python3
"""d2_core_depth_bench.py --work DIR -- each D2 station module equals its base module with extra registers on named inputs.

Lockstep, random inputs: the D2 module on x against the base module on x delayed by the depths xgo_frame_check.DEEPER
declares (green, 0 differences) and against the base module on x undelayed (red control, differences expected).
"""
import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NET = ROOT / 'rtl/dsrom_sys/s81_static_net'
VERILATOR = os.environ.get('VERILATOR', os.path.expanduser('~/.local/opentallas-tools/verilator-5.050/bin/verilator'))
sys.path.insert(0, str(ROOT / 'tools/die_plan'))
from xgo_frame_check import DEEPER, deeper  # noqa: E402


def ports(path):
    head = re.sub(r'//.*', '', path.read_text()).split(');')[0]
    out = []
    for m in re.finditer(r'(input|output)\s+(?:wire|reg|logic)?\s*(?:\[(\d+):0\])?\s*([\w\s,]+?)(?=,\s*(?:input|output)|\s*$)', head):
        for n in m[3].split(','):
            if n.strip():
                out.append((m[1], int(m[2]) + 1 if m[2] else 1, n.strip()))
    return out


def tb(var, base, P, delayed):
    ins = [(w, n) for d, w, n in P if d == 'input' and n not in ('ck', 'rs')]
    outs = [(w, n) for d, w, n in P if d == 'output']
    L = ['module tb(input wire ck);', 'reg rs = 0; integer t = 0, bad = 0;']
    for w, n in ins:
        L.append('reg [%d:0] %s = 0, %s_1 = 0, %s_2 = 0; wire [%d:0] %s_r;' % (w - 1, n, n, n, w - 1, n))
        d = [deeper(var, n, b) if delayed else 0 for b in range(w)]
        L.append('assign %s_r = {%s};' % (n, ', '.join('%s%s[%d]' % (n, '_%d' % d[b] if d[b] else '', b) for b in reversed(range(w)))))
    for w, n in outs:
        L.append('wire [%d:0] v_%s, b_%s;' % (w - 1, n, n))
    for inst, mod, a, o in (('u_v', var, '', 'v_'), ('u_b', base, '_r', 'b_')):
        L.append('%s %s (.ck(ck), .rs(rs), %s);' % (mod, inst, ', '.join(['.%s(%s%s)' % (n, n, a) for _, n in ins] + ['.%s(%s%s)' % (n, o, n) for _, n in outs])))
    L.append('always @(negedge ck) begin')
    for w, n in ins:
        L.append('  %s_2 <= %s_1; %s_1 <= %s;' % (n, n, n, n))
        L.append('  %s <= %d\'({%s});' % (n, w, ', '.join(['$urandom'] * ((w + 31) // 32))))
    L.append('  t <= t + 1; if (t == 4) rs <= 1;')
    for w, n in outs:
        L.append('  if (t > 20 && v_%s !== b_%s) bad <= bad + 1;' % (n, n))
    L.append('  if (t == 2000) begin $display("D2DEPTH differences %0d", bad); $finish; end')
    L += ['end', 'endmodule', '']
    return '\n'.join(L)


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--work', required=True)
    work = Path(a.parse_args().work).resolve()
    fails = 0
    for var in sorted(DEEPER):
        base = var.rsplit('_', 1)[0]
        P = ports(NET / (var + '.sv'))
        assert P == ports(NET / (base + '.sv')), (var, P, ports(NET / (base + '.sv')))
        for mode in ('declared', 'none'):
            d = work / var / mode
            d.mkdir(parents=True, exist_ok=True)
            (d / 'tb.sv').write_text(tb(var, base, P, mode == 'declared'))
            (d / 'main.cpp').write_text('#include "Vtb.h"\n#include "verilated.h"\nint main(){Vtb t; t.ck=0; while(!Verilated::gotFinish()){t.ck=!t.ck; t.eval();} return 0;}\n')
            subprocess.run([VERILATOR, '--cc', '--exe', '--build', '-Wno-fatal', '--top-module', 'tb', 'tb.sv',
                            str(NET / (var + '.sv')), str(NET / (base + '.sv')), 'main.cpp', '-o', 'sim'], cwd=d, check=True, capture_output=True)
            out = subprocess.run([str(d / 'obj_dir/sim')], cwd=d, capture_output=True, text=True, check=True).stdout
            n = int(re.search(r'D2DEPTH differences (\d+)', out)[1])
            ok = (n == 0) == (mode == 'declared')
            fails += not ok
            print('%s %-32s depth %-8s differences %d' % ('ok  ' if ok else 'FAIL', var, mode, n))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
