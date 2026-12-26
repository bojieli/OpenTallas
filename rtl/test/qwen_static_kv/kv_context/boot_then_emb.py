#!/usr/bin/env python3
"""boot_then_emb.py cases ORDER_DIR | check ORDER_DIR READS LATENCIES STEP : see run_boot_then_emb.sh"""
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[4])]
from emb_after_kv import IDLE, LIMIT, REACH, sent  # noqa: E402
from tools.qwen_static_kv import program_target_frames as PTF  # noqa: E402

GATEWAY = 65            # edges after BOOT_END at which qkd_embgw_boot_s releases reads by itself


def load(folder):
    """{case: [(edges after the last boot write, refreshed bank)]} of the good runs, [bad runs]: a fault, a lost word or no result is bad, never skipped"""
    good, bad = {}, []
    for f in sorted(Path(folder).glob('*.txt')):
        t = f.read_text().split('\n')
        last = [int(x.split()[1]) for x in t if x.startswith('LAST')]
        seq = [(int(x.split()[1]) - last[0], int(x.split()[2])) for x in t if x.startswith('R ')] if len(last) == 1 else []
        if any(c[0] - b[0] < 100 for b, c in zip(seq, seq[1:])):        # refreshes are 144 edges apart; a doubled trace would hide the pairs two apart
            raise SystemExit(f'{f}: refreshes closer than 100 edges')
        if any(x.startswith('BOOT PASS') for x in t) and seq and seq[-1][0] > PTF.EMB_BOOT_WAIT:
            good[f.stem] = seq
        else:
            bad.append(f.stem)
    return good, bad


def expected(step):
    """names of the order runs run_boot_then_emb.sh starts at STEP: 60 per refresh phase (rate, bank pattern, first bank)"""
    return {f'{g}_{b}_{s}_{k}' for k in range(0, 4608, step) for g in (2, 37, 128) for s in (0, 1, 5, 12) for b in (0, 12, 15, 22, 23)}


def main():
    good, bad = load(sys.argv[2])
    pairs = sent()
    risky = [(a[0], a[1], c[1], n) for n, s in good.items() for a, c in zip(s, s[2:]) if c[0] > 0 and (a[1], c[1]) in pairs]
    changed = max([e for s in good.values() for (e, a), (_, b) in zip(s, s[1:]) if e > 0 and IDLE[(IDLE.index(a) + 1) % 32] != b] + [0])
    worst = {}
    for e, a, b, n in risky:
        worst[a, b] = max(worst.get((a, b), (e, n)), (e, n))
    if sys.argv[1] == 'cases':
        for (a, b), (e, n) in sorted(worst.items()):
            if e >= 80:                                 # the read has to come behind the last acknowledge
                print('late', *n.split('_'), e - 20, a, b)
                print('late', *n.split('_'), e + REACH - 8, a, b)
            for off in range(0, 4608, 48):
                print('wait', *n.split('_')[:3], off, PTF.EMB_BOOT_WAIT, a, b)
        return
    out = [f'{len(bad)} runs with a fault, a lost word or no result: {bad[:5]}'] if bad or not good else []
    want_runs, ran = expected(int(sys.argv[5])), set(good) | set(bad)
    if ran != want_runs:          # a run that left no file at all is in neither list above
        out.append(f'order runs: {len(want_runs - ran)} of {len(want_runs)} missing, {len(ran - want_runs)} unexpected: {sorted(want_runs ^ ran)[:5]}')
    end = max([r[0] for r in risky] + [0]) + REACH
    lat = [re.match(r'(\w+) (\S+) PAIR issue (\d+) banks \d+ \d+ answers (\d) after (-?\d+) (-?\d+)', x) for x in Path(sys.argv[4]).read_text().splitlines()]
    want = [x.split() for x in Path(sys.argv[3]).read_text().splitlines()]
    if len(lat) != len(want) or not all(lat):
        out.append(f'{sum(map(bool, lat))} of {len(want)} reads reported')
    asked = {'_'.join(w[1:]): int(w[5]) for w in want}
    top = {}
    for m in filter(None, lat):
        w = max(int(m[5]), int(m[6]))
        top.setdefault(m[1], []).append(w)
        if m[4] != '2' or (w > LIMIT) != (m[1] == 'late') or int(m[3]) != asked[m[2]]:
            out.append(m[0])
    if set(top) != {'late', 'wait'}:
        out.append(f'read groups {sorted(top)}')
    print(f'{len(good)} good boots, {len(bad)} bad; {len(risky)} risky pairs, a read is late if issued up to {end} edges after the last boot write; order changed up to '
          f'{changed}; the gateway releases reads after {GATEWAY}, the HOST waits {PTF.EMB_BOOT_WAIT}')
    print('\n'.join(f'{n}: {len(v)} reads, longest wait {min(v)} .. {max(v)}' for n, v in top.items()))
    if max(end, changed) > PTF.REFRESH_ROUND:
        out.append('the order stays changed for more than one refresh round')
    print('\n'.join(out[:12]))
    print('BOOT-THEN-EMB', 'FAIL' if out else 'PASS')
    sys.exit(bool(out))


if __name__ == '__main__':
    main()
