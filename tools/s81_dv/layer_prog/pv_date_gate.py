#!/usr/bin/env python3
"""Date gate for the P.V words of the S81 service block: every word must leave its entry in exactly the cycle the compiler dated.

  pv_date_gate.py TABLE LOG...                 exit 0 all right, 1 a word beside its date, missing or extra, 2 log or table unusable
  pv_date_gate.py --make TABLE CYCLES PLAN     writes TABLE from lower_svc and the plan's cycles table (svc_cycles v3);
                                               needs svc_cycles.py and lower_svc --svc-cycles (PR #1445)

The dates come from the compiler's programme and the lanes of the plan, never from a simulation that was called nominal: a fault
that all runs share would be the reference there.  A word one cycle beside its date raises no fault in the hardware (RTL bench
SVC-PV 12-24), so this comparison is the only guard.

TABLE  one row per window: entry, slice, part (pass 0, pass 1, gather), cycles in programme time as first-last ranges.
LOG    of the 16-slice bench: `PV entry cycle ...` per word, `END`, faults as `EF` / `UPF`, and `PROG file words N last L at C`: the
       last programme word, dated L, was driven in cycle C.  C - L is the offset between the two clocks; it does not use a P.V word.
A programme with other dates (another plan, a moved operand window) needs its own table."""
import collections
import re
import sys
from pathlib import Path

ENTRY = {'W': 5, 'E': 11}
PROG = re.compile(r'PROG \S+ words (\d+) last (\d+) at (\d+)\s*$')


def rows(job, s):
    """[(entry, slice, part, [cycles])] of a dated two-pass programme with the SO gather"""
    import lower_svc as L
    sid = {L.tile_of(i): i for i in range(16)}
    out = []
    for p in s['passes']:
        for half, e in ENTRY.items():
            t0, first = 8 if half == 'W' else 0, p['pv_first_half'][half]
            if p['npv'] != 320 or p['pv_last_half'][half] != first + 319:
                raise ValueError('pv dates: only the H8 drain of 8 tiles x 40 words is described')
            out += [(e, sid[t0 + k], f'pass{p["k"]}', list(range(first + 40 * k, first + 40 * k + 40))) for k in range(8)]
    for t, (a, b, _, half) in s['sot']['arrival'].items():      # 8 beats of 3 words, a beat every 4 cycles, first word at a + 1
        if b != a + 31:
            raise ValueError(f'pv dates: gather window of tile {t} is {a}..{b}')
        out.append((ENTRY[half], sid[t], 'gather', [a + 4 * g + w for g in range(8) for w in (1, 2, 3)]))
    return sorted(out, key=lambda r: (r[0], r[3][0]))


def ranges(c):
    out = []
    for x in c:
        if out and x == out[-1][1] + 1:
            out[-1][1] = x
        else:
            out.append([x, x])
    return ','.join(f'{a}-{b}' for a, b in out)


def dump(rs, head, last):
    return ''.join(f'# {h}\n' for h in head) + f'#last_programme_word\t{last}\nentry\tslice\tpart\tcycles\n' + ''.join(
        f'{e}\t{s}\t{p}\t{ranges(c)}\n' for e, s, p, c in rs)


def load(table):
    """({entry: {cycle: (slice, part)}}, date of the last programme word)"""
    d, last = {}, None
    for l in Path(table).read_text().splitlines():
        f = l.split('\t')
        if f[0] == '#last_programme_word':
            last = int(f[1])
        elif l and l[0] != '#' and f[0] != 'entry':
            for a, b in (r.split('-') for r in f[3].split(',')):
                for c in range(int(a), int(b) + 1):
                    if c in d.setdefault(int(f[0]), {}):
                        raise ValueError(f'two words dated {c} at entry {f[0]}')
                    d[int(f[0])][c] = (int(f[1]), f[2])
    if last is None or sorted({s for e in d.values() for s, _ in e.values()}) != list(range(16)):
        raise ValueError('needs the last programme word and dates for all 16 slices')
    return d, last


def check(table, log):
    """list of findings, empty = every P.V word at its date.  Raises ValueError if the log or the table cannot be judged"""
    want, last = load(table)
    prog, end, faults, got = [], 0, 0, collections.defaultdict(collections.Counter)
    for l in Path(log).read_text().splitlines():
        f = l.split()
        if not f:
            continue
        if f[0] == 'PV':
            got[int(f[1])][int(f[2])] += 1
        elif f[0] == 'PROG':
            m = PROG.match(l)
            prog += [tuple(map(int, m.groups()))] if m else []
        end += f[0] == 'END'
        faults += f[0] in ('EF', 'UPF')
    if len(prog) != 1:
        raise ValueError(f'{len(prog)} PROG lines, the clock offset is unknown')
    if prog[0][1] != last:
        raise ValueError(f'the last programme word is dated {prog[0][1]}, the table is for a programme that ends at {last}')
    off, err = prog[0][2] - last, []
    if not end:
        err.append('the run has no END')
    if faults:
        err.append(f'{faults} faults')
    for e in sorted(set(got) - set(want)):
        err.append(f'entry {e} has {sum(got[e].values())} words, none dated')
    lost = collections.defaultdict(list)
    dated = collections.Counter()
    for e, w in want.items():
        for c, k in w.items():
            dated[k[0]] += 1
            if not got[e][c + off]:
                lost[(k[0], k[1], e)].append(c)
        extra = {c - off: n - ((c - off) in w) for c, n in got[e].items() if n > ((c - off) in w)}
        if extra:
            err.append(f'entry {e}: {sum(extra.values())} words at cycles without a date: {ranges(sorted(extra))}')
    for (s, p, e), c in sorted(lost.items()):
        err.append(f'slice {s} {p} at entry {e}: no word at {len(c)} dated cycles: {ranges(c)}')
    for s, n in sorted(dated.items()):
        if sum(len(c) for (k, _, _), c in lost.items() if k == s) == n:
            err.append(f'slice {s} has no word at any of its dates')
    return err


def programme(L, SC, H, cycles, plan):
    """the bench programme with this plan's dates: two passes and the SO part"""
    j = H.synth(heads=8)
    j.owner = (1 << 18) | (L.USER << 8) | j.tag
    j.frames = j._frames()
    j.timing_profile = 'closing_allq_stages1'
    j.timing = L.SERVICE_TIMING[j.timing_profile]
    j.cycles_table, j.cycles = cycles, SC.load(cycles, plan)
    s = L.dated_schedule(j, 20, 900, 1700, H.AG['j_w'], H.AG['j_e'])
    s['issue'] = s['s_j'] - 2
    return L.finish(j, s, dict(H.AG)), j


def make(table, cycles, plan, name):
    import json
    sys.path[:0] = [str(Path(__file__).resolve().parent)]
    try:
        import svc_cycles as SC
    except ImportError:
        raise SystemExit("pv_date_gate --make: svc_cycles.py is not in this tree (PR #1445); judging a log does not need it")
    import lower_svc as L
    import test_lower_svc_h8 as H
    was = L.SVC_STAGES
    L.set_stage_dates(1)                                        # the common stage set of the placed blocks
    try:
        s, j = programme(L, SC, H, cycles, plan)
    finally:
        L.set_stage_dates(was)
    Path(table).write_text(dump(rows(j, s), [
        f'dates of the P.V words, {name}; made by pv_date_gate.py --make, no simulation in it',
        f'cycles table sha256 {j.cycles["table_sha256"]}, lanes sha256 {json.loads(Path(cycles).read_text())["plan_sha256"]}',
    ], max(c for c, _ in s['words'])))


def main(a):
    if a[:1] == ['--make'] and len(a) in (4, 5):
        make(a[1], a[2], a[3], a[4] if len(a) == 5 else Path(a[3]).name)
        return 0
    if len(a) < 2:
        print(__doc__)
        return 2
    rc = 0
    for log in a[1:]:
        try:
            err = check(a[0], log)
        except (ValueError, OSError) as x:
            print(f'{log}: NOT JUDGED: {x}')
            rc = 2
            continue
        print(f'{log}: ' + ('PASS' if not err else 'FAIL: ' + '; '.join(err)))
        rc = max(rc, int(bool(err)))
    return rc


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
