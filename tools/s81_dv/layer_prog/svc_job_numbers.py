#!/usr/bin/env python3
"""Service jobs that wait at the same time need different numbers.

    svc_job_numbers.py [EDGE:]calendar.json ...      exit 0 no conflict, 1 conflict, 2 unusable input

A service job leaves dsdv_seq_host with 7 bits of its calendar row as its number ({slot, row[6:0]}, j_o); the header of every query frame
carries the same number, and the answer is matched on it.  With more than 128 rows two rows can share it, and a repeated row always does.  The
rule (SVC-RTL 12-26): of all jobs pending at the same time, at most 8, no two agree in the low 7 bits.  The slot bit is not counted on.

A job is pending from its issue up to and including the edge of the later of its two done pulses.  A job without a known end stays pending to
the end of the programme.  Each calendar.json of a layer carries `svc_rows`; with EDGE:, the edge at which the layer starts, several
layers of a die are checked together.
"""
import json
import math
import sys

BITS, PENDING_MAX = 7, 8
MASK = (1 << BITS) - 1


def row_number(r):
    v = r.get('row')
    if type(v) is not int or v < 0:
        raise ValueError(f'service row {v!r}: calendar row index required')
    return v & MASK


def expand(rows):
    """[(issue, end or None, row)] in issue order, one entry per issue: `repeat` = {count, distance} issues a row again"""
    out = []
    for r in rows:
        row_number(r)
        issue, end, rep = r.get('issue'), r.get('end'), r.get('repeat') or dict(count=1, distance=1)
        if type(issue) is not int or not (end is None or type(end) is int and end >= issue):
            raise ValueError(f'service row {r["row"]}: issue {issue!r}, end {end!r}')
        if any(type(rep.get(k)) is not int or rep[k] < 1 for k in ('count', 'distance')):
            raise ValueError(f'service row {r["row"]}: repeat {rep!r}')
        for n in range(rep['count']):
            d = n * rep['distance']
            out.append((issue + d, None if end is None else end + d, r))
    return sorted(out, key=lambda x: x[0])


def check(rows):
    """raises ValueError on the first conflict; returns the largest number of jobs pending at once"""
    for r in rows:
        for h in r.get('headers', ()):
            if h & MASK != row_number(r):
                raise ValueError(f'service row {r["row"]} ({r.get("what", "")}): a query frame header carries number {h & MASK}, the job {row_number(r)}')
    live, most = [], 0
    for issue, end, r in expand(rows):
        live = [x for x in live if x[1] is None or x[1] >= issue]
        for at, until, o in live:
            if row_number(o) == row_number(r):
                what = 'is issued again' if o is r else f'has the same low {BITS} bits as row {o["row"]}'
                raise ValueError(f'service row {r["row"]} ({r.get("what", "")}) {what} at edge {issue}, the job of edge {at} '
                                 + ('has no known end' if until is None else f'ends at {until}'))
        live.append((issue, end, r))
        if len(live) > PENDING_MAX:
            raise ValueError(f'{len(live)} service jobs pending at edge {issue}, at most {PENDING_MAX}')
        most = max(most, len(live))
    return most


def header_number(word):
    """tag field [502:495] of a query frame header; word = {2'd0, d 512, v} as in the QF events"""
    return word >> (1 + 495) & 255


def of_layer(jobs, events, engine):
    """service rows of one compiled layer, dates in edges of the layer: jobs = [(first edge, _, (rows, _, _))]"""
    rows = [dict(row=i, issue=t0 + r['issue'], what=r.get('what', '')) for t0, _, (rr, _, _) in jobs for i, r in enumerate(rr) if r['eng'] == engine]
    done = {}
    for e in events:
        if e.get('kind') == 'SVCDONE':
            done.setdefault(e['inst'], []).append(e['cycle'])
    one = len(rows) == 1 and len(done) == 2 and all(len(v) == 1 for v in done.values())    # else it is not known whose end it is
    for r in rows:
        r['end'] = math.ceil(max(v[0] for v in done.values())) if one else None
        r['headers'] = sorted({header_number(int(e['words'][0][1], 16)) for e in events if e.get('kind') == 'QF' and e.get('words')}) if len(rows) == 1 else []
    check(rows)
    return rows


def join(layers):
    """service rows of several layers of one die: [(edge at which the layer starts, svc_rows)]"""
    return [dict(r, issue=r['issue'] + t, end=None if r['end'] is None else r['end'] + t) for t, rows in layers for r in rows]


def main(argv):
    layers = []
    try:
        for a in argv:
            t, _, path = a.rpartition(':')
            with open(path) as f:
                c = json.load(f)
            if 'svc_rows' not in c:
                raise ValueError(f'{path}: no svc_rows, compiled before this rule')
            layers.append((int(t or 0), c['svc_rows']))
        if not layers:
            raise ValueError('no calendar given')
        rows = join(layers)
        expand(rows)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'UNUSABLE: {exc}', file=sys.stderr)
        return 2
    try:
        most = check(rows)
    except ValueError as exc:
        print(f'FAIL: {exc}')
        return 1
    print(f'PASS: {len(rows)} service rows of {len(layers)} layers, at most {most} pending, {sum(r["end"] is None for r in rows)} without a known end')
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
