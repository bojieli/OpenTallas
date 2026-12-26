#!/usr/bin/env python3
"""derive_kvs_tiles_ldx.py: the KV die tile file whose two landing-group modules (qkd_kvs_grp, qkd_kvs_grp_h) run their landing
calendar with the long delay line (LDX 1: LD 0..16, boot word 3 bits [8:4]).

    derive_kvs_tiles_ldx.py            write rtl/qwen_sys/static_kv_die_20261017/<BASE>_ldx.sv
    derive_kvs_tiles_ldx.py --check    exit 1 when the committed file is not what this tool writes

BASE is the tile file the KV die binds.  It is itself not an output of kv_static_die.py --rtl (its parameter order and module
set differ), so its long-line form is derived from it by an exact edit, and BASE stays untouched.  The derived file has the
same module names: a bind takes one of the two files, never both.  kv_static_die.py has the same option for the files it does
write (OT_KV_LCAL_LDX=1, suffix _ldx)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIR = 'rtl/qwen_sys/static_kv_die_20261017/'
BASE = DIR + 'qkd_kvs_tiles_hroot_ff_k_hl_mu_ba_n32_pj_nc32.sv'
OUT = BASE[:-3] + '_ldx.sv'
GROUPS = ('qkd_kvs_grp', 'qkd_kvs_grp_h')
OLD = 'qkd_kv_landing_cal #(.SAME_CLOCK(1), .MUT(0), .PH0(0)) u_lcal ('
NEW = 'qkd_kv_landing_cal #(.SAME_CLOCK(1), .MUT(0), .PH0(0), .LDX(1)) u_lcal ('
NOTE = ('// LDX form: DERIVED by tools/qwen_kv_die/derive_kvs_tiles_ldx.py from ' + BASE.rsplit('/', 1)[1] + ' (do not edit).\n'
        '// Only difference: .LDX(1) on u_lcal of ' + ' and '.join(GROUPS) + '.\n')


def derive(text):
    out = text
    for g in GROUPS:
        m = re.search(r'^module ' + g + r' \(.*?^endmodule', out, re.S | re.M)
        if not m or m[0].count(OLD) != 1:
            raise SystemExit(f'derive_kvs_tiles_ldx: {g}: the calendar instance is not the expected one')
        out = out[:m.start()] + m[0].replace(OLD, NEW) + out[m.end():]
    if len(re.findall(r'\bqkd_kv_landing_cal\b\s*#?\s*\(', out)) != len(GROUPS):
        raise SystemExit('derive_kvs_tiles_ldx: a calendar instance outside the group modules')
    head, sep, rest = out.partition('\n')
    return head + sep + NOTE + rest


def main():
    if sys.argv[1:] not in ([], ['--check']):
        raise SystemExit(__doc__)
    txt = derive((ROOT / BASE).read_text())
    p = ROOT / OUT
    if sys.argv[1:]:
        if not p.exists() or p.read_text() != txt:
            print('STALE: regenerate with derive_kvs_tiles_ldx.py')
            return 1
        print('RTL current')
        return 0
    p.write_text(txt)
    print('wrote ' + OUT)
    return 0


if __name__ == '__main__':
    sys.exit(main())
