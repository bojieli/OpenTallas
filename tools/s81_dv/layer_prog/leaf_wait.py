#!/usr/bin/env python3
"""Wait per leaf in front of the norm broadcast (OT_S81SL_RBWAIT), solved from the arrivals of the bound plan.

One rb_v out of ot_s81sl_xrt starts all five leaves of a slice.  Leaf k's XQ beat reaches the slice router (ot_s81sl_rstop) at
    t(i, k) = T(i) + w(i, k) + rb_to_router(i, k) + 4 k
and its XB beat 20 cycles later; a beat is 4 cycles long there.  The router takes one beat at a time: two leaves with overlapping
beats raise the sticky fault and OR their words.  The assembled beat then runs both ways along the ring line of its tier and,
through the V pair, along the line of the other tier; a line side takes one beat a cycle.  w = 0 on all leaves is right only when
the five lanes are equally long, which no built slice has.

arrivals (schema opentallas.s81.slice_arrivals.v1) = counts of the assembled netlist, made by the slice scan for ONE plan:
    plan_sha256, defines_sha256
    slices  {name: {sid, col, tier, rb_to_router [5], cmd_to_router [5], finish_to_rb, rb_wait_bits}}
            rb_wait_bits = width of one wait in the built wrapper (parameter of ot_s81sl_rbw), 0 = no wait block
            finish_to_rb = root write-back edge of ot_s81dv_norm_finish -> rb_v out of ot_s81sl_xrt
    ring    {"a>b": line output of a -> line output of the next slice b}     both directions, 28 entries
    vpair   {"a>b": own beat on a's line outputs -> assembled beat on its partner b's line outputs}     16 entries
Nothing is estimated here: a missing entry, another plan, or a slice without the wait block stops the compile.

margin = cycles by which the arrival of a beat may be wrong in either direction, over its WHOLE path: two beats keep 2 * margin more.  A beat
crosses up to seven ring lanes, so a line margin does not cover one cycle of error per lane; it does not replace exact counts.
Rules (COORD 12-25): the router margin is at least 1.  The line margin is 1 unless the arrivals name the proof that every ring and V lane
has a fixed delay for all clock phases (ring_fixed_delay = {evidence, sha256, lane_types [..], phases "all"}); then the counts are exact
and it is 0.  After silicon start one norm on all 16 slices has to run with the sticky router faults still clear.
"""
import argparse
import hashlib
import itertools
import json
import os
import random
import sys

SCHEMA = 'opentallas.s81.slice_arrivals.v1'
STEP = 4                 # ot_s81sl_vq: leaf k drives its beats 4 k cycles after its rb
XB = 20                  # XB beat after the XQ beat of the same leaf (vq)
BEAT = 4                 # cycles of one beat at the router input
WAIT_LSB = 96            # XFIN_GO body: leaf k = [96 + bits * k +: bits], the rest up to 159 is 0
WAIT_BITS_MAX = 10       # the wait input of ot_s81sl_rbw is 5 x 10 bits (the command body would hold 12)


class LeafWaitError(ValueError):
    pass


def _int(x, what, low=0):
    if type(x) is not int or x < low:
        raise LeafWaitError(f'{what}: integer >= {low} required, got {x!r}')
    return x


def body_bits(waits, bits):
    """the wait field of an XFIN_GO body (mode NORM)"""
    if _int(bits, "width of a wait") > WAIT_BITS_MAX:
        raise LeafWaitError(f"waits of {bits} bits, the wait block takes {WAIT_BITS_MAX} at most")
    if len(waits) != 5:
        raise LeafWaitError('five waits required')
    out = 0
    for k, w in enumerate(waits):
        if _int(w, f'wait of leaf {k}') >= 1 << bits:
            raise LeafWaitError(f'wait of leaf {k} is {w}, the field holds {(1 << bits) - 1}')
        out |= w << (WAIT_LSB + bits * k)
    return out


def body_waits(body, bits):
    return [body >> (WAIT_LSB + bits * k) & ((1 << bits) - 1) for k in range(5)]


def validate(doc, plan_sha256):
    """the arrivals of exactly this plan, complete; returns the topology the solver and the check use"""
    if doc.get('schema') != SCHEMA:
        raise LeafWaitError('arrivals: schema ' + str(doc.get('schema')))
    if not plan_sha256 or doc.get('plan_sha256') != plan_sha256:
        raise LeafWaitError(f'arrivals were counted on plan {str(doc.get("plan_sha256"))[:12]}, this programme is for {str(plan_sha256)[:12]}')
    S = doc.get('slices') or {}
    pos = {}
    for n, s in S.items():
        if s.get('tier') not in ('N', 'S') or type(s.get('col')) is not int or not 0 <= s['col'] < 8:
            raise LeafWaitError(n + ': col / tier')
        if (s['col'], s['tier']) in pos:
            raise LeafWaitError('two slices at one place: ' + n)
        pos[s['col'], s['tier']] = n
        for f in ('rb_to_router', 'cmd_to_router'):
            v = s.get(f)
            if not isinstance(v, list) or len(v) != 5:
                raise LeafWaitError(f'{n}: {f} needs five counts')
            for k, x in enumerate(v):
                _int(x, f'{n} leaf {k} {f}')
        _int(s.get('finish_to_rb'), n + ' finish_to_rb')
        if _int(s.get('rb_wait_bits'), n + ' rb_wait_bits') > WAIT_BITS_MAX:
            raise LeafWaitError(f'{n}: rb_wait_bits {s["rb_wait_bits"]}, five fields of {WAIT_BITS_MAX} fit at most')
    if len(pos) != 16 or sorted(s['sid'] for s in S.values()) != list(range(16)):
        raise LeafWaitError(f'{len(pos)} of 16 slices')
    ring, pair = {}, {}
    for (c, t), n in pos.items():
        for d in (1, -1):
            if (c + d, t) in pos:
                key = f'{n}>{pos[c + d, t]}'
                if key not in (doc.get('ring') or {}):
                    raise LeafWaitError('ring count missing: ' + key)
                ring[n, d] = _int(doc['ring'][key], key, 1)
        other = pos[c, 'S' if t == 'N' else 'N']
        key = f'{n}>{other}'
        if key not in (doc.get('vpair') or {}):
            raise LeafWaitError('V pair count missing: ' + key)
        pair[n] = (other, _int(doc['vpair'][key], key, 1))
    bits = {s['rb_wait_bits'] for s in S.values()} - {0}
    if len(bits) > 1:
        raise LeafWaitError(f'wait blocks of different width: {sorted(bits)}')
    return dict(slices=S, pos=pos, ring=ring, pair=pair, wait_bits=max(bits, default=0))


def _line_offsets(topo):
    """(slice, direction) -> cycles from the tier's first slice of that direction to this slice: two beats meet on the line exactly
    when their time at the source minus this offset is equal (both run at the same pace from the later source on)"""
    off = {}
    for t in 'NS':
        for d, cols in ((1, range(8)), (-1, range(7, -1, -1))):
            x = 0
            for c in cols:
                n = topo['pos'][c, t]
                off[n, d] = x
                x += topo['ring'].get((n, d), 0)
    return off


def _lanes(topo, off, n, lines):
    """resources of a beat of slice n with its shift against the router time; lines = 'both' (norm) | 'none' (local stream)"""
    if lines == 'none':
        return []
    out = []
    other, v = topo['pair'][n]
    for at, shift in ((n, 0), (other, v)):
        for d in (1, -1):
            if (at, d) in topo['ring']:
                out.append(((topo['slices'][at]['tier'], d), shift - off[at, d]))
    return out


def _beats(stream):
    return stream.get('beats', (0, XB))


def solve(topo, start, families=(0, XB), others=(), margin=1, line_margin=None, tries=200):
    """start {slice: edge at which rb_v leaves ot_s81sl_xrt} -> {slice: [5 waits]}; others = fixed beats of further sources
    [{slice, t (router edge of the first beat), beats (offsets), lines 'both' | 'none', what}].  Slices absent from start send no norm."""
    lm = margin if line_margin is None else line_margin
    limit = {n: (1 << s['rb_wait_bits']) - 1 for n, s in topo['slices'].items()}      # 0 without the block
    S, off = topo['slices'], _line_offsets(topo)
    gapr, gapl = BEAT + 2 * margin, 1 + 2 * lm
    jobs = [(start[n] + S[n]['rb_to_router'][k] + STEP * k, n, k) for n in start for k in range(5)]
    lanes = {n: _lanes(topo, off, n, 'both') for n in S}
    base_r, base_l = {}, {}
    for o in others:
        for b in _beats(o):
            base_r.setdefault(o['slice'], set()).update(range(o['t'] + b - gapr + 1, o['t'] + b + gapr))      # edges no first beat may take
            for lane, sh in _lanes(topo, off, o['slice'], o.get('lines', 'both')):
                base_l.setdefault(lane, set()).add(o['t'] + b + sh)

    def place(order):
        router = {n: set(v) for n, v in base_r.items()}
        line = {ln: set(v) for ln, v in base_l.items()}
        got, end = {}, 0
        for e, n, k in order:
            for t in range(e, e + limit[n] + 1):
                if any(t + f in router.get(n, ()) for f in families):
                    continue
                if any(t + f + sh + g in line.get(lane, ()) for f in families for lane, sh in lanes[n] for g in range(1 - gapl, gapl)):
                    continue
                break
            else:
                return None
            router.setdefault(n, set()).update(x for f in families for x in range(t + f - gapr + 1, t + f + gapr))
            for lane, sh in lanes[n]:
                line.setdefault(lane, set()).update(t + f + sh for f in families)
            got[n, k] = t - e
            end = max(end, t + max(families) + BEAT)
        return end, got
    rng, best = random.Random(1), None
    jobs.sort()
    for i in range(tries):
        order = jobs if i == 0 else sorted(jobs, key=lambda j: j[0] + rng.uniform(0, 4 * (i % 25)))
        r = place(order)
        if r and (best is None or (r[0], max(r[1].values())) < (best[0], max(best[1].values()))):
            best = r
    if best is None:
        raise LeafWaitError(f'no waits of {topo["wait_bits"]} bits keep the beats apart (margin router {margin}, line {lm})'
                            + (', slices without the wait block (OT_S81SL_RBWAIT): ' + ', '.join(sorted(n for n in start if not limit[n]))
                               if any(not limit[n] for n in start) else ''))
    waits = {n: [best[1][n, k] for k in range(5)] for n in start}
    return dict(waits=waits, end=best[0], end_without_waits=max(j[0] for j in jobs) + max(families) + BEAT,
                margin=margin, line_margin=lm)


def collisions(topo, start, waits, families=(0, XB), others=(), margin=0, line_margin=None):
    """every pair of beats that is too close, found by walking each beat from stop to stop (not with the solver's line offsets)"""
    lm = margin if line_margin is None else line_margin
    S, at = topo['slices'], {}
    srcs = [(n, start[n] + waits[n][k] + S[n]['rb_to_router'][k] + STEP * k, families, 'both', f'norm {n} leaf {k}', False)
            for n in start for k in range(5)]
    srcs += [(o['slice'], o['t'], _beats(o), o.get('lines', 'both'), o.get('what', 'other'), bool(o.get('window'))) for o in others]
    for n, t0, fams, lines, what, win in srcs:
        for f in fams:
            t, who = t0 + f, f'{what} +{f}'
            at.setdefault(('router', n), []).append((t, who, what, win))
            if lines == 'none':
                continue
            other, v = topo['pair'][n]
            for frm, tt in ((n, t), (other, t + v)):
                at.setdefault(('line stop', frm), []).append((tt, who, what, win))       # own + assembled in one cycle
                for d, side in ((1, 'E'), (-1, 'W')):
                    cur, u = frm, tt
                    while (cur, d) in topo['ring']:
                        at.setdefault(('line ' + side, cur), []).append((u, who, what, win))
                        u += topo['ring'][cur, d]
                        cur = topo['pos'][S[cur]['col'] + d, S[cur]['tier']]
    bad = []
    for place, beats in at.items():
        need = BEAT + 2 * margin if place[0] == 'router' else 1 + 2 * lm
        beats.sort()
        for i, a in enumerate(beats):
            for b in itertools.islice(beats, i + 1, None):
                if b[0] - a[0] >= need:
                    break
                if a[3] and b[3]:                 # two vs windows: vs_stream_conflicts compares their beats exactly
                    continue
                if a[2] != b[2] or b[0] == a[0]:
                    bad.append(dict(place=place[0], slice=place[1], a=a[1], b=b[1], cycles=(a[0], b[0]), need=need))
    return bad


def proven_line_margin(doc):
    p = doc.get('ring_fixed_delay')
    if p is None:
        return 1
    if not isinstance(p, dict) or p.get('phases') != 'all' or not p.get('evidence') or not p.get('lane_types') \
            or len(str(p.get('sha256'))) != 64:
        raise LeafWaitError('ring_fixed_delay: evidence, its sha256, the lane types and phases = all are required')
    return 0


VS_STREAM = ('QB', 'SW')      # vs ops whose results leave through vq as one beat per command (um stream)


def vs_offsets(sl, avoid, first, leaves):
    """issue edges for one stream command per leaf: the beats (vq adds 4 k) reach the router BEAT + 2 apart -> {leaf: edge}"""
    out, used = {}, []
    for k in leaves:
        e = first
        while e in avoid or e in out.values() or any(abs(e + sl['cmd_to_router'][k] + STEP * k - x) < BEAT + 2 for x in used):
            e += 1
        out[k] = e
        used.append(e + sl['cmd_to_router'][k] + STEP * k)
    return out


def vs_stream_conflicts(sl, cmds):
    """cmds [(leaf, op, edge at the slice)]: same op = same time inside the leaf, so the distance at the router is exact"""
    at = sorted((c + sl['cmd_to_router'][k] + STEP * k, k, op) for k, op, c in cmds)
    return [(a, b) for i, a in enumerate(at) for b in at[i + 1:] if a[2] == b[2] and b[0] - a[0] < BEAT + 2]


VQ_SEND = 40        # last sub-beat of a vector -> next mode command, at the pins of u_vq, with XB (+ 4 k); every distance 1..90 simulated
                    # (hub evidence/S81-LINT/vq_spacing_sim_1225.log); a shorter one gives wrong words, often without a fault bit
VQ_RESERVE = 24     # data and command stages inside the leaf differ between the leaf types; not counted per leaf


def vq_mode_conflicts(vectors):
    """vectors {(slice, leaf): [(mode edge, last sub-beat edge, name)]}.  u_vq holds one mode / index register and reads it while it sends:
    the next mode command must reach the leaf after the vector before it has left"""
    bad = []
    for (inst, k), v in sorted(vectors.items()):
        v = sorted(v)
        for a, b in zip(v, v[1:]):
            free = a[1] + VQ_SEND + VQ_RESERVE + STEP * k
            if b[0] < free:
                bad.append(f'{inst} leaf {k}: {b[2]} sets the u_vq mode at {b[0]}, {a[2]} is sent until {free}')
    return bad


def vs_window(slice_name, sl, leaf, at_slice, dur, tail):
    """the router (and lines) are kept free of norm beats from the command until its result can have left: the exact edge inside is
    not modelled, dur + tail is an upper bound"""
    return dict(slice=slice_name, t=at_slice + sl['cmd_to_router'][leaf], beats=tuple(range(dur + tail + STEP * leaf + 1)), window=True,
                what=f'vs stream {slice_name} leaf {leaf}')


def waits_for(doc, plan_sha256, start, families=(0, XB), others=(), margin=1):
    """solve + check with the margins of the rules above"""
    if margin < 1:
        raise LeafWaitError('one cycle of margin at the slice router is required')
    line_margin = proven_line_margin(doc)
    topo = validate(doc, plan_sha256)
    unknown = set(start) - set(topo['slices'])
    for n, t in start.items():
        if type(t) is not int:
            raise LeafWaitError(f'{n}: rb edge {t!r} is not a whole cycle')
    if unknown:
        raise LeafWaitError('start edge for an unknown slice: ' + ', '.join(sorted(unknown)))
    r = solve(topo, start, families, others, margin, line_margin)
    bad = collisions(topo, start, r['waits'], families, others, margin, line_margin)
    if bad:
        raise LeafWaitError(f'{len(bad)} beat collisions, first {bad[0]}')
    r['wait_bits'] = topo['wait_bits']
    r['rb_done'] = {n: start[n] + max(w) for n, w in r['waits'].items()}     # the next NORM XFIN_GO of a slice loads after this edge
    r['source'] = dict(plan_sha256=doc['plan_sha256'], defines_sha256=doc.get('defines_sha256'),
                       arrivals_sha256=hashlib.sha256(json.dumps(doc, sort_keys=True).encode()).hexdigest())
    return r


def load(env=None):
    """OT_S81_SLICE_ARRIVALS: a file, or the word none (no waits, recorded as such).  Unset stops, like an unset define list."""
    path = (os.environ if env is None else env).get('OT_S81_SLICE_ARRIVALS')
    if not path:
        raise LeafWaitError('OT_S81_SLICE_ARRIVALS is not set: the norm needs the arrivals of the bound plan (or the word none)')
    if path == 'none':
        return None
    with open(path) as f:
        return json.load(f)


def check_result(r):
    """stop when solved waits reach the u_vq mode check incomplete: a slice without its waits, or a start edge without the slice's own delay"""
    if r.get('status') != 'SOLVED':
        return
    rb = r.get('rb_edge') or {}
    for f in ('waits', 'finish_edge', 'finish_to_rb', 'rb_after_cmd'):
        if not rb or set(r.get(f) or {}) != set(rb):
            raise LeafWaitError(f'solved waits without {f} of every slice')
    for n, t in rb.items():
        if t != r['finish_edge'][n] + r['finish_to_rb'][n]:
            raise LeafWaitError(f'{n}: start edge {t} is not the finish edge {r["finish_edge"][n]} + finish_to_rb {r["finish_to_rb"][n]}')


def _is_norm_go(payload):
    return payload >> 16 & 0x1F == 1 and not payload >> (26 + 32) & 1


def norm_goes(prog, engines):
    """{slice: [(row, event)]} of every NORM XFIN_GO the programme issues, each row matched to its arrival at the slice"""
    ev = {}
    for e in prog.events:
        if e.get('kind') == 'CTL' and e.get('dir') == 'in' and str(e.get('payload', '')).startswith('template '):
            ev.setdefault((int(e['payload'].split()[1].rstrip(';')), e['inst']), []).append(e)
    out = {}
    for r in prog.rows:
        if r['eng'] not in engines or not _is_norm_go(prog.templates[r['tix']]):
            continue
        mine = [(k[1], e) for k, v in ev.items() if k[0] == r['tix'] for e in v]
        sids = [i for i in range(16) if prog.templates[r['tix']] >> i & 1]
        if len(sids) != 1 or len({n for n, _ in mine}) != 1:
            raise LeafWaitError(f"NORM XFIN_GO row '{r.get('what')}' must address one slice: its waits belong to that slice's lanes")
        out.setdefault(mine[0][0], []).append(r)
    arrive = {n: sorted((e for k, v in ev.items() if k[1] == n and _is_norm_go(prog.templates[k[0]]) for e in v),
                        key=lambda e: e['cycle']) for n in out}
    for n, rows in out.items():
        rows.sort(key=lambda r: r['issue'])
        if len(rows) != len(arrive[n]):
            raise LeafWaitError(f'{n}: {len(rows)} NORM XFIN_GO rows, {len(arrive[n])} arrivals')
    return {n: list(zip(rows, arrive[n])) for n, rows in out.items()}


def apply(prog, doc, plan_sha256, start, engines, families=(0, XB), others=(), margin=1, which=0):
    """put the waits into the XFIN_GO words of one norm (the which-th of every slice in start)"""
    r = waits_for(doc, plan_sha256, start, families, others, margin)
    goes = norm_goes(prog, engines)
    for n, w in r['waits'].items():
        if len(goes.get(n, ())) <= which:
            raise LeafWaitError(n + ': no NORM XFIN_GO for this norm')
        row, ev = goes[n][which]
        if ev['cycle'] >= start[n]:
            raise LeafWaitError(f'{n}: XFIN_GO reaches the slice at {ev["cycle"]}, its rb leaves at {start[n]}')
        for later, lev in goes[n][which + 1:]:
            if lev['cycle'] <= r['rb_done'][n]:
                raise LeafWaitError(f'{n}: the next NORM XFIN_GO at {lev["cycle"]} overwrites the waits, the last leaf starts at {r["rb_done"][n]}')
        if not any(w):
            continue
        if row['arg'] >> 7:
            raise LeafWaitError(n + ': XFIN_GO row carries a user context, which overwrites the wait field')
        old = prog.templates[row['tix']]
        if old >> (26 + WAIT_LSB):
            raise LeafWaitError(n + ': XFIN_GO word already uses the wait field')
        tix = prog.template(prog.tnames[row['tix']] + '.wait', old | body_bits(w, r['wait_bits']) << 26)
        ev['payload'] = f'template {tix}'
        row['tix'], row['arg'] = tix, tix & 0x7F
    return r


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('arrivals'); ap.add_argument('--plan-sha256', required=True)
    ap.add_argument('--margin', type=int, default=1)
    a = ap.parse_args()
    doc = json.load(open(a.arrivals))
    r = waits_for(doc, a.plan_sha256, {n: 0 for n in doc['slices']}, margin=a.margin)
    json.dump(r, sys.stdout, indent=1)


if __name__ == '__main__':
    main()
