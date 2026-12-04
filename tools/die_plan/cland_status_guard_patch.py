#!/usr/bin/env python3
# FUND-GUNIT: set STATUS_REG=1, GUARD_REG=1 on the count-aligned landings of ONE kit RTL file (private kit copy only).
# usage: cland_status_guard_patch.py KIT/rtl/s81p_gunit__t1_bound.sv [--check]   (idempotent; default of the RTL is 0)
import re, sys
p = sys.argv[1]; t = open(p).read()
want = ('u_cland_flt_i0', 'u_cland_xtier_i0')
n = 0
def fix(m):
    global n
    head, params, inst = m.group(1), m.group(2), m.group(3)
    if inst not in want: return m.group(0)
    if 'STATUS_REG' in params or 'GUARD_REG' in params:
        assert '.STATUS_REG(1)' in params and '.GUARD_REG(1)' in params, (inst, params)
        n += 1; return m.group(0)
    n += 1
    return f'{head}{params}, .STATUS_REG(1), .GUARD_REG(1)) {inst} ('
t2 = re.sub(r'(ot_dp_clk_landing_cas #\()((?:\.\w+\([^()]*\)(?:, )?)+)\) (\w+) \(', fix, t)
assert n == len(want), f'matched {n} of {len(want)} count-aligned landings'
if '--check' not in sys.argv: open(p, 'w').write(t2)
print(f'OK {n} landings STATUS_REG=1 GUARD_REG=1 ({"checked" if "--check" in sys.argv else "written"})')
