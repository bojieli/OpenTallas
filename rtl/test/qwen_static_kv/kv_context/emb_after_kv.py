#!/usr/bin/env python3
"""emb_after_kv.py cases ORDER_DIR | check ORDER_DIR READS LATENCIES : see run_emb_after_kv.sh"""
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parents[4])]
from tools.qwen_kv_die import kv_static_programme as K  # noqa: E402

LIMIT, REACH = 535, 43                                          # calendar's return time; edges after a refresh command at which a read still waits long
FIRST_LAYER = 4160 % 4608                                       # a run of one layer starts this much earlier in the refresh round than the second layer
IDLE = [4 * s + b for s in (0, 1, 4, 5, 2, 3, 6, 7) for b in range(4)]


def sent():
    """(first, second) bank as the endpoint sends the pair (qkd_static_kv_pc_es_merge: scale first if the code bank is 8..11, or 12..15 below it)"""
    return {(s, c) if 8 <= c < 12 or 12 <= c < s else (c, s) for c in range(32) for s in range(12, 16)}


def orders(folder):
    """[(context, phase, write, last access, [(edge, bank)])]"""
    out = []
    for f in sorted(Path(folder).glob('*.txt')):
        t = f.read_text().split('\n')
        case, last = t[0].split(), [x for x in t if x.startswith('LAST')]
        if len(case) != 4 or len(last) != 1 or not any(x.startswith('CTX PASS') for x in t):
            raise SystemExit(f'{f}: no complete passing run')
        out.append((*map(int, case[1:]), int(last[0].split()[2]), [tuple(map(int, x.split()[1:])) for x in t if x.startswith('R ')]))
    return out


def risky(run):
    """[(edge of the first refresh, first bank, second bank)] of the pairs two refreshes apart, after the last access"""
    pairs, last, seq = sent(), run[3], run[4]
    return [(a[0], a[1], c[1]) for a, c in zip(seq, seq[2:]) if c[0] > last and (a[1], c[1]) in pairs]


def main():
    runs = orders(sys.argv[2])
    if not runs or {(IDLE[i], IDLE[(i + 2) % 32]) for i in range(32)} & sent():
        raise SystemExit('no runs, or a pair two refreshes apart in the idle order')
    found = [(e - r[3], e, a, b, r) for r in runs for e, a, b in risky(r)]
    end = max(f[0] for f in found) + REACH
    if sys.argv[1] == 'cases':
        worst = {}
        for d, e, a, b, r in found:
            if r[0] == 8192 and r[2] == 560:
                worst[a, b] = max(worst.get((a, b), (0,)), (d, e, r[1], r[3]))
        for (a, b), (d, e, k, last) in sorted(worst.items()):
            print('late', (k + FIRST_LAYER) % 4608, e - 20, a, b)
            print('late', (k + FIRST_LAYER) % 4608, e + REACH - 8, a, b)
            for off in range(0, 4608, 48):                       # every part of the round at the two allowed distances
                for name, dist in (('settle', K.EMB_SETTLE), ('frame', 2869)):
                    print(name, off + d % 48, 2770 + dist, a, b)
        return
    lat = [re.match(r'(\w+) PAIR phase (\d+) issue (\d+) banks (\d+) (\d+) answers (\d+) after (-?\d+) (-?\d+)', x) for x in Path(sys.argv[4]).read_text().splitlines()]
    want = len(Path(sys.argv[3]).read_text().splitlines())
    bad = [] if len(lat) == want and all(lat) else [f'{len(lat)} of {want} reads reported']
    top = {}
    for m in filter(None, lat):
        w = max(int(m[7]), int(m[8]))
        if m[6] != '2':
            bad.append(m[0])
        top.setdefault(m[1], []).append(w)
        if (w > LIMIT) != (m[1] == 'late'):
            bad.append(m[0])
    print(f'{len(runs)} orders; last risky refresh {end - REACH} edges after the last access, last late issue {end}, compiler: {K.EMB_DISTURBED}, frames need {K.EMB_SETTLE}')
    print('\n'.join(f'{n}: {len(v)} reads, longest wait {min(v)} .. {max(v)}' for n, v in top.items()))
    if end > K.EMB_DISTURBED:
        bad.append(f'late reads up to {end} edges after the last access, compiler assumes {K.EMB_DISTURBED}')
    if set(top) != {'late', 'settle', 'frame'}:
        bad.append(f'read groups {sorted(top)}')
    print('\n'.join(bad[:12]))
    print('EMB-AFTER-KV', 'FAIL' if bad else 'PASS')
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
