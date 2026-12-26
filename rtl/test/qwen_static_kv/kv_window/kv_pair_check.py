#!/usr/bin/env python3
"""Results of run_kv_pair.sh: longest es -> er wait of a pair of embedding reads.  --around FILE: the phases for the second pass."""
import collections
import re
import sys

LIMIT, PLACES = 429, {0: 0, 2: 8, 1: 16, 3: 24}      # refresh order: banks 0-7, 16-23, 8-15, 24-31


def place(b):
    return PLACES[b >> 3] + (b & 7)


def main(argv):
    around = argv[argv.index('--around') + 1] if '--around' in argv else None
    runs, bad = [], []
    for f in [a for a in argv if not a.startswith('--') and a != around]:
        for line in open(f):
            a, _, b = line.partition(':')
            m = re.search(r'lat_code=(\d+) lat_scale=(\d+)', b)
            ok = 'beats=2 wrong=0 still_open=0' in b and 'fault' not in b if not a.startswith('raw') else 'emb_returns=2 ' in b
            if not m:
                bad.append(line.strip())
                continue
            runs.append((a.split(), max(map(int, m.groups())), ok))
    # a swapped pair can also be safe raw pairs only: +1 and +2 are the pairs the endpoint must not read in this order
    top, n, wrong, raw = collections.defaultdict(list), collections.Counter(), collections.Counter(), collections.defaultdict(int)
    for a, w, ok in runs:
        n[a[0]] += 1
        wrong[a[0]] += not ok
        top[a[0], a[1], *a[3:]].append((w, int(a[2])))
        if a[0] == 'raw':
            d = (place(int(a[4])) - place(int(a[3]))) % 32
            raw[d] = max(raw[d], w)
    worst = {v: max((max(x)[0] for k, x in top.items() if k[0] == v), default=0) for v in n}
    if around:
        with open(around, 'w') as o:
            for k, x in top.items():
                if k[0] == 'swap':
                    for p in sorted({(q + e) % 4608 for _, q in sorted(x)[-3:] for e in range(-9, 10)}):
                        o.write(' '.join([k[0], k[1], str(p), *k[2:]]) + '\n')
        return 0
    print('runs', dict(n), 'faulty', dict(wrong), 'longest wait', worst)
    print('raw, by places in the refresh order from the code word to the scale:', dict(sorted(raw.items())))
    good = (not bad and not wrong['swap'] and not wrong['raw'] and worst['swap'] <= LIMIT and n['swap'] >= 32 * 576 and len(raw) == 32
            and wrong['noswap'] and worst['noswap'] > 535 and all((w > LIMIT) == (d in (1, 2)) for d, w in raw.items()))
    print(('PASS' if good else 'FAIL') + ' kv_pair', *bad[:3])
    return not good


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
