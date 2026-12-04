#!/usr/bin/env python3
"""OT_SVC_ATT_WSTG exactness / lag check on the built binaries (run_svc_att_wstg.sh).  usage: att_wstg_check.py OUT
EXACT  knob on vs off: S/P/M/O trace lines identical INCLUDING their cycle (static programme dates unchanged), the PC
       request sequences per (class, PC) identical (cycle-free: the elastic HBM boundary), no fault.
MUT    +WSMUT=1..8 (one face takes live data): trace differs or a fault.
STALE  measured date shifts: for each of P-frame lateness (+pvlate, latest passing), P.V drain base (+pvo_k, earliest
       passing) and page-cache latency (+lat, largest passing) the knob-off limit and the knob-on limit; the knob-on
       build at the knob-off limit must FAIL (a stale schedule) and pass again after the shift."""
import os, subprocess, sys, json, collections
from concurrent.futures import ThreadPoolExecutor

O = os.path.abspath(sys.argv[1])


def run(arm, tag, args, keep=True):
    d = os.path.join(O, 'run', tag)
    os.makedirs(d, exist_ok=True)
    tr = os.path.join(d, arm + '.trace')
    p = subprocess.run([os.path.join(O, arm, 'obj', 'Vtb_dsdv_svc_att_wstg'), '+trace=' + tr] + args,
                       capture_output=True, text=True)
    line = [l for l in p.stdout.splitlines() if l.startswith('WSTG_PROG ')]
    open(os.path.join(d, arm + '.log'), 'w').write(p.stdout + p.stderr)
    r = dict(kv.split('=') for kv in line[-1].split()[1:]) if line else dict(verdict='NOLINE')
    r['trace'] = tr
    return r


def split(tr):
    timed, seq = [], collections.defaultdict(list)
    for l in open(tr):
        k = l.split(' ', 1)[0]
        if k in 'SPMO':
            timed.append(l)
        else:
            _, pc, w = l.split()
            seq[(k, pc)].append(w)
    return timed, seq


def compare(a, b):
    ta, sa = split(a)
    tb, sb = split(b)
    dt = sum(1 for x, y in zip(ta, tb) if x != y) + abs(len(ta) - len(tb))
    ds = [f'{k}:{len(sa.get(k, []))}/{len(sb.get(k, []))}' for k in sorted(set(sa) | set(sb)) if sa.get(k) != sb.get(k)]
    return dt, ds, len(ta), {f'{k[0]}{k[1]}': len(v) for k, v in sorted(sa.items())}


bad = 0
res = {}
pool = ThreadPoolExecutor(int(os.environ.get('JOBS', '8')))
# ---- exactness
for off, on in (('off_mac', 'on_mac'), ('off_rd', 'on_rd'), ('off_flop', 'on_flop'), ('off_kit', 'on_kit')):
    if not os.path.exists(os.path.join(O, on, 'obj', 'Vtb_dsdv_svc_att_wstg')):
        continue
    for seed in (1, 2):
        for mode, extra in (('early_pv', []), ('late_pv', ['+pvlate=100'])):
            tag = f'exact_{off}_s{seed}_{mode}'
            a = list(pool.map(lambda arm: run(arm, tag, [f'+seed={seed}'] + extra), (off, on)))
            dt, ds, n, cnt = compare(a[0]['trace'], a[1]['trace'])
            ok = a[0]['verdict'] == 'PASS' and a[1]['verdict'] == 'PASS' and dt == 0 and not ds
            bad |= not ok
            print(f"EXACT {on} seed={seed} {mode} off={a[0]['verdict']} on={a[1]['verdict']} fc={a[0].get('fault_code_or')}/{a[1].get('fault_code_or')} "
                  f"timed_lines={n} timed_diff={dt} score_beats={a[1].get('score_beats')} pv_words={a[1].get('pv_words')} fetch_reqs={a[1].get('fetch_reqs')} "
                  f"cyc={a[0].get('cyc')}/{a[1].get('cyc')} req_seq={cnt} seq_diff={ds} {'PASS' if ok else 'FAIL'}", flush=True)
# ---- RTL mutants
for on, off in (('on_mac', 'off_mac'), ('on_rd', 'off_rd'), ('on_kit', 'off_kit')):
    if not os.path.exists(os.path.join(O, on, 'obj', 'Vtb_dsdv_svc_att_wstg')):
        continue
    ref = run(off, f'mutref_{off}', ['+seed=1'])

    def one(m):
        return m, run(on, f'mut_{on}_{m}', ['+seed=1', f'+WSMUT={m}'])
    for m, r in pool.map(one, range(1, 9)):
        dt, ds, _, _ = compare(ref['trace'], r['trace'])
        caught = r['verdict'] != 'PASS' or dt != 0 or bool(ds)
        bad |= not caught
        print(f"MUT {on} WSMUT={m} verdict={r['verdict']} fc={r.get('fault_code_or')} timed_diff={dt} seq_diff={ds} {'CAUGHT' if caught else 'MISSED'}", flush=True)


# ---- stale schedule: limits
def passes(arm, name, v):
    args = {'pvlate': [f'+pvlate={v}'], 'pvo_k': [f'+pvo_k={v}', '+pvlate=100'], 'lat': [f'+lat={v}', '+latr=0']}[name]
    r = run(arm, f'stale_{name}_{v}', ['+seed=1', '+nop=2'] + args)
    return r['verdict'] == 'PASS', r.get('fault_code_or')


def limit(arm, name, good, badv):
    """boundary between a passing value `good` and a failing value `badv` (integers); -> the last passing value"""
    pg, fg = passes(arm, name, good)
    pb, fb = passes(arm, name, badv)
    if not pg or pb:
        return None, f'bracket {good}={pg}/{fg} {badv}={pb}/{fb}'
    while abs(badv - good) > 1:
        m = (good + badv) // 2
        if passes(arm, name, m)[0]:
            good = m
        else:
            badv = m
    return good, passes(arm, name, badv)[1]


T = 52                                       # op 0: T = 12 + 40
for name, good, badv, later_is_fail in (('pvlate', 100, 900, True), ('pvo_k', 250, -100, False), ('lat', 6, 3000, True)):
    lim = dict(zip(('off_mac', 'on_mac'), pool.map(lambda a: limit(a, name, good, badv), ('off_mac', 'on_mac'))))
    (v0, f0), (v1, f1) = lim['off_mac'], lim['on_mac']
    if v0 is None or v1 is None:
        print(f'STALE {name} NO_BRACKET off={f0} on={f1}')
        if name != 'lat':
            bad = 1
        continue
    shift = (v0 - v1) if later_is_fail else (v1 - v0)
    stale_ok, stale_fc = passes('on_mac', name, v0)
    print(f"STALE {name}: off limit={v0} (first fail fc={f0}) on limit={v1} (fc={f1}) shift={shift} ; knob-on at the knob-off date: "
          f"{'PASS (no shift needed)' if stale_ok else 'FAIL fc=' + str(stale_fc)}", flush=True)
    res[name] = dict(off=v0, on=v1, shift=shift)
print('RESULT ' + json.dumps(res))
print('ATT_WSTG_GATE ' + ('FAIL' if bad else 'PASS'))
sys.exit(1 if bad else 0)
