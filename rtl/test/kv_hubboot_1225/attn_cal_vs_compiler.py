#!/usr/bin/env python3
"""KV-HG 2026-12-25: the calendar of qkd_attn_cal_gen_r18 against kv_static_programme.attention_calendar, every context 1..8192.
The RTL counts PV_START with PV_LAG in it, the compiler puts PV_LAG into P0 / P1; compared are therefore the absolute ages.
attn_cal_vs_compiler.py SIM D ADD F LAG PAD Z_ADD EXP_ADD PUB_GAP D_QK [law]   (SIM = built bench of these parameters)
law: with the ASTK calendar law of the expanded strip, as every real die compile has it (OT_KV_ASTK_EXPAND=1).  Its LMAX / EXP model the strip's
minima, not the generator's numbers, so with it only the ages that time the pairs, the hub and the result slot are compared."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / 'tools/qwen_kv_die')]
from tools.qwen_kv_die import kv_static_programme as C

sim, d, add, f, lag, pad, za, xa, pg, dq = sys.argv[1], *map(int, sys.argv[2:11])
law = sys.argv[11:] == ['law']
pr = dict(fr_ofs=C.HUB_EXPORT_AFTER_PUB - pg, d_qk=dq, d_rl=d, pv_result_extra=add, f_dly=f, pv_lag=lag, astk_zb_add=za, exp_add=xa, pv_floor=True, service_end_hub=C.HUB_SERVICE_END + pad,
          astk_law=C.astk_law() if law else None)
with tempfile.TemporaryDirectory(dir=os.environ.get('TMPDIR')) as td:
    subprocess.run([sim, f'+dump={td}/d.txt'], check=True, stdout=subprocess.DEVNULL)
    rows = [list(map(int, x.split())) for x in open(f'{td}/d.txt')]
name = ('EXP', 'LMAX', 'Z', 'HUB_LMAX', 'HUB_Z', 'HUB_RECIP', 'HUB_PUB', 'PV_START', 'P0', 'P1', 'R')
bad, seen, skip = {}, set(), 0
for T, *c in rows:
    if not 1 <= T <= 8192:
        continue
    seen.add(T)
    r = dict(zip(name, c))
    try:
        k = C.attention_calendar(T, pr, 1777 + pad)
    except ValueError:                                       # a context the compiler refuses: the RTL has to fault (checked in the bench)
        skip += 1
        continue
    a = {n: r[n] for n in name[:7]} | {'P0 at': r['PV_START'] + r['P0'], 'P1 at': r['PV_START'] + r['P1'], 'R at': r['PV_START'] + r['R']}
    b = {n: k[n] for n in name[:7]} | {'P0 at': k['PV_START'] + k['P0'], 'P1 at': k['PV_START'] + k['P1'], 'R at': k['PV_START'] + k['R']}
    for n in [x for x in a if not (law and x in ('EXP', 'LMAX', 'HUB_LMAX'))]:
        if a[n] != b[n]:
            bad.setdefault(n, []).append((T, a[n], b[n]))
ok = not bad and len(seen) == 8192 and skip == 0
print(f'CAL_COMPILER{" law" if law else ""} {"PASS" if ok else "FAIL"} contexts={len(seen)} refused={skip} ' + '; '.join(f'{n}: {len(x)} contexts, first T={x[0][0]} RTL {x[0][1]} compiler {x[0][2]}' for n, x in bad.items()))
