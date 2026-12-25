"""Waits per leaf in front of the norm broadcast (layer_prog/leaf_wait.py)."""
import copy
from pathlib import Path
import random
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_wait as W

SHA = 'a' * 64
# rb_to_router of plan T28 (slice_router_arrival_1225a.txt); ring and V counts are T28 lane lengths plus an ASSUMED 2 per stop and
# 3 per bridge.  Test data for the solver, not a timing source.
RB = {'0N': [21, 28, 48, 45, 55], '0S': [19, 27, 29, 37, 56], '1N': [27, 14, 49, 33, 48], '1S': [18, 23, 32, 42, 53],
      '2N': [90, 23, 54, 42, 55], '2S': [23, 27, 32, 38, 52], '3N': [23, 32, 45, 49, 56], '3S': [31, 22, 38, 39, 51],
      '4N': [103, 24, 58, 46, 55], '4S': [35, 33, 46, 45, 55], '5N': [24, 23, 49, 34, 47], '5S': [26, 18, 42, 41, 50],
      '6N': [32, 24, 53, 38, 52], '6S': [22, 25, 34, 41, 44], '7N': [35, 26, 50, 41, 50], '7S': [18, 27, 33, 38, 56]}
EAST = {'N': [17, 18, 17, 19, 24, 13, 18], 'S': [16, 15, 20, 22, 22, 10, 18]}
WEST = {'N': [14, 18, 15, 20, 25, 14, 21], 'S': [14, 15, 15, 22, 24, 8, 19]}
PAIR = {'N': [48, 50, 59, 148, 366, 49, 229, 51], 'S': [48, 48, 56, 151, 372, 48, 234, 46]}


def name(c, t):
    return f's_{c}{t}_C'


PROOF = dict(evidence='test only', sha256='d' * 64, lane_types=['ot_s81_land'], phases='all')


def doc(bits=7, proof=PROOF):
    sl = {name(int(k[0]), k[1]): dict(sid=2 * int(k[0]) + (k[1] == 'N'), col=int(k[0]), tier=k[1], rb_to_router=list(v),
                                      cmd_to_router=list(v), finish_to_rb=30, rb_wait_bits=bits) for k, v in RB.items()}
    ring = {f'{name(c, t)}>{name(c + 1, t)}': EAST[t][c] for t in 'NS' for c in range(7)}
    ring.update({f'{name(c + 1, t)}>{name(c, t)}': WEST[t][c] for t in 'NS' for c in range(7)})
    pair = {f'{name(c, t)}>{name(c, "S" if t == "N" else "N")}': PAIR[t][c] for t in 'NS' for c in range(8)}
    return dict(schema=W.SCHEMA, plan_sha256=SHA, defines_sha256='b' * 64, slices=sl, ring=ring, vpair=pair, **(dict(ring_fixed_delay=proof) if proof else {}))


START = {n: 1000 for n in doc()['slices']}
ZERO = {n: [0] * 5 for n in START}


def test_no_waits_collide_at_router_and_on_the_lines():
    bad = W.collisions(W.validate(doc(), SHA), START, ZERO)
    assert {b['place'] for b in bad} >= {'router', 'line E', 'line W'}


@pytest.mark.parametrize('families', [(0,), (0, 20)])
@pytest.mark.parametrize('spread', [0, 40])
def test_solution_has_no_collision(families, spread):
    rng = random.Random(spread)
    start = {n: 1000 + rng.randint(0, spread) for n in START}
    r = W.waits_for(doc(), SHA, start, families)
    assert all(0 <= w <= 127 for v in r['waits'].values() for w in v)
    assert W.collisions(W.validate(doc(), SHA), start, r['waits'], families, margin=1, line_margin=0) == []


def test_any_single_count_may_be_wrong_by_one_at_the_router():
    """margin 1: each leaf count one off, in every sign combination per slice, still no two beats at one router"""
    import itertools
    r = W.waits_for(doc(), SHA, START)
    for n in START:
        for e in itertools.product((-1, 0, 1), repeat=5):
            d = doc()
            d['slices'][n]['rb_to_router'] = [a + b for a, b in zip(RB[n[2:4]], e)]
            assert not [b for b in W.collisions(W.validate(d, SHA), {n: 1000}, r['waits']) if b['place'] == 'router']


def test_wait_wrong_by_one_is_found():
    """without margin the schedule is tight: one wait off by one in either direction must be reported for some leaf"""
    topo = W.validate(doc(), SHA)
    r = W.solve(topo, START, margin=0)
    for step in (1, -1):
        hit = 0
        for n in START:
            for k in range(5):
                w = copy.deepcopy(r['waits']); w[n][k] += step
                hit += bool(W.collisions(topo, START, w))
        assert hit >= 20


def test_checker_agrees_with_brute_force_occupancy():
    """independent count: one set entry per place and cycle, 4 cycles a beat at the router"""
    topo, d = W.validate(doc(), SHA), doc()
    rng = random.Random(5)
    for _ in range(30):
        waits = {n: [rng.randint(0, 90) for _ in range(5)] for n in START}
        occ, clash = {}, False
        for n in START:
            c, t = int(n[2]), n[3]
            for k in range(5):
                for f in (0, 20):
                    at = 1000 + waits[n][k] + RB[n[2:4]][k] + 4 * k + f
                    for x in range(4):
                        clash |= occ.setdefault(('r', n, at + x), (n, k)) != (n, k)
                    o = 'S' if t == 'N' else 'N'
                    for tier, t0 in ((t, at), (o, at + d['vpair'][f'{n}>{name(c, o)}'])):
                        for ages, step, side in ((EAST[tier], 1, 'E'), (WEST[tier], -1, 'W')):
                            u, x = t0, c
                            while 0 <= x + step < 8:
                                clash |= occ.setdefault((side, tier, x, u), (n, k, f, t0)) != (n, k, f, t0)
                                u += ages[x] if step == 1 else ages[x - 1]
                                x += step
        assert clash == bool(W.collisions(topo, START, waits))


def test_second_source_is_kept_clear():
    """a vs stream of the same slice is fixed; the norm goes around it, and leaving the norm where it was collides"""
    topo = W.validate(doc(), SHA)
    alone = W.waits_for(doc(), SHA, START)
    n = name(2, 'S')
    t = 1000 + alone['waits'][n][1] + RB['2S'][1] + 4 + 2
    vs = [dict(slice=n, t=t, beats=(0,), lines='none', what='vs um_q')]
    assert W.collisions(topo, START, alone['waits'], others=vs)
    r = W.waits_for(doc(), SHA, START, others=vs)
    assert not W.collisions(topo, START, r['waits'], others=vs, margin=1, line_margin=0)


def test_vs_window_keeps_the_norm_out():
    topo, n = W.validate(doc(), SHA), name(5, 'N')
    win = [W.vs_window(n, topo['slices'][n], k, 1030, 19, 30) for k in range(2)]
    assert W.collisions(topo, START, W.waits_for(doc(), SHA, START)['waits'], others=win)
    r = W.waits_for(doc(10), SHA, START, others=win)
    lo, hi = 1030 + RB['5N'][0], 1030 + RB['5N'][0] + 49
    for k in range(5):
        for f in (0, 20):
            t = 1000 + r['waits'][n][k] + RB['5N'][k] + 4 * k + f
            assert t + 4 <= lo or t > hi


def test_vs_commands_of_one_stream():
    s = doc()['slices'][name(4, 'S')]
    now = [(k, 'QB', 100 + k) for k in range(5)]            # one command an edge, as issued without arrivals
    assert W.vs_stream_conflicts(s, now)
    e = W.vs_offsets(s, {101, 102}, 100, range(5))
    assert not W.vs_stream_conflicts(s, [(k, 'QB', c) for k, c in e.items()]) and not {101, 102} & set(e.values())
    assert len(set(e.values())) == 5
    late = dict(e); k = min(e, key=e.get); near = min((x for x in e if x != k), key=lambda x: abs(e[x] + s['cmd_to_router'][x] + 4 * x - e[k] - s['cmd_to_router'][k] - 4 * k))
    late[k] += e[near] + s['cmd_to_router'][near] + 4 * near - e[k] - s['cmd_to_router'][k] - 4 * k
    assert W.vs_stream_conflicts(s, [(x, 'QB', c) for x, c in late.items()])


def test_vq_mode_is_held_until_the_vector_is_sent():
    for k in range(5):
        free = 200 + 40 + 24 + 4 * k
        assert not W.vq_mode_conflicts({('s', k): [(free, 900, 'b'), (100, 200, 'a')]})
        assert len(W.vq_mode_conflicts({('s', k): [(100, 200, 'a'), (free - 1, 900, 'b')]})) == 1


def held(span):
    """leaf 0 of one slice held off by another stream: wait = span - 5"""
    n = name(0, 'S')
    at = min(1000 + RB['0S'][k] + 4 * k for k in range(5))
    return n, [dict(slice=n, t=at - 10, beats=tuple(range(span)), lines='none', what='block')]


def test_longest_wait_and_one_more():
    n, block = held(1028)
    assert W.waits_for(doc(10), SHA, {n: 1000}, families=(0,), others=block)['waits'][n][0] == 1023
    with pytest.raises(W.LeafWaitError, match='no waits of 10 bits'):
        W.waits_for(doc(10), SHA, {n: 1000}, families=(0,), others=held(1029)[1])


def drop(f):
    d = doc(); f(d); return d


@pytest.mark.parametrize('bad, text', [
    (lambda d: d.update(plan_sha256='c' * 64), 'this programme is for'),
    (lambda d: d.update(schema='x'), 'schema'),
    (lambda d: d['slices'].pop('s_3N_C'), '15 of 16'),
    (lambda d: d['ring'].pop('s_3N_C>s_4N_C'), 'ring count missing'),
    (lambda d: d['vpair'].pop('s_4N_C>s_4S_C'), 'V pair count missing'),
    (lambda d: d['slices']['s_1S_C'].pop('finish_to_rb'), 'finish_to_rb'),
    (lambda d: d['slices']['s_1S_C']['rb_to_router'].__setitem__(2, None), 'integer'),
    (lambda d: d['slices']['s_1S_C'].pop('rb_wait_bits'), 'rb_wait_bits'),
    (lambda d: d['slices']['s_1S_C'].update(rb_wait_bits=11), 'fit at most'),
    (lambda d: d['slices']['s_1S_C'].update(rb_wait_bits=10), 'different width'),
    (lambda d: d['slices']['s_0S_C'].update(rb_wait_bits=0), 'without the wait block .*s_0S_C'),
    (lambda d: d['slices']['s_4N_C'].update(rb_to_router=[400, 24, 58, 46, 55]), None),
])
def test_incomplete_or_foreign_arrivals_stop(bad, text):
    if text is None:            # one very long lane alone needs no wait of the others: must still solve
        assert W.waits_for(drop(bad), SHA, START)
        return
    with pytest.raises(W.LeafWaitError, match=text):
        W.waits_for(drop(bad), SHA, START)


def test_too_dense_stops():
    vs = [dict(slice=name(1, 'S'), t=900 + 4 * i, beats=(0,), lines='none') for i in range(100)]
    with pytest.raises(W.LeafWaitError, match='no waits of 7 bits'):
        W.waits_for(doc(), SHA, START, others=vs)


@pytest.mark.parametrize('bits', [7, 10])
def test_field(bits):
    w = [0, 1, (1 << bits) - 1, 64, 5]
    body = W.body_bits(w, bits)
    assert W.body_waits(body, bits) == w and body & ((1 << 96) - 1) == 0 and body >> (96 + 5 * bits) == 0 and body >> 160 == 0
    assert (body << 26) >> 122 & 0x7F == 0 and (body << 26) >> (122 + bits) & 0x7F == 1          # payload186 p[122 + bits k +: bits]
    with pytest.raises(W.LeafWaitError, match=str(1 << bits)):
        W.body_bits([0, 0, 0, 0, 1 << bits], bits)


def test_wait_of_1024_is_refused():
    assert W.body_waits(W.body_bits([1023] * 5, 10), 10) == [1023] * 5
    with pytest.raises(W.LeafWaitError, match='wait of leaf 2 is 1024'):
        W.body_bits([0, 0, 1024, 0, 0], 10)
    for bits in (11, 12):       # a wider field would hold it, the wait block would not
        with pytest.raises(W.LeafWaitError, match='takes 10 at most'):
            W.body_bits([0, 0, 1024, 0, 0], bits)


def test_line_margin_needs_the_wide_field():
    """one cycle of margin on the ring lines: 3 cycles per beat instead of 1; 7 bits must stop, 10 bits hold"""
    with pytest.raises(W.LeafWaitError, match='no waits of 7 bits'):
        W.waits_for(doc(proof=None), SHA, START)
    r = W.waits_for(doc(10, None), SHA, START)
    assert 127 < max(max(w) for w in r['waits'].values()) < 1024


def test_margins_are_not_optional():
    assert W.waits_for(doc(), SHA, START)['line_margin'] == 0
    with pytest.raises(W.LeafWaitError, match='router is required'):
        W.waits_for(doc(), SHA, START, margin=0)
    for bad in ({}, dict(PROOF, phases='rising'), dict(PROOF, sha256='1'), dict(PROOF, lane_types=[]), dict(PROOF, evidence='')):
        with pytest.raises(W.LeafWaitError, match='ring_fixed_delay'):
            W.waits_for(dict(doc(), ring_fixed_delay=bad), SHA, START)


def test_missing_arrivals_variable_stops():
    with pytest.raises(W.LeafWaitError, match='is not set'):
        W.load({})
    assert W.load({'OT_S81_SLICE_ARRIVALS': 'none'}) is None


class Prog:
    def __init__(self, goes):
        self.templates, self.tnames, self.rows, self.events = [], [], [], []
        for n, t in goes:
            c = doc()['slices'][n]
            tix = self.template('attn.XFIN_GO.' + n, 1 << c['sid'] | 1 << 16 | 0x358637BD << 26)
            self.rows.append(dict(eng=0, issue=t - 100, arg=tix, tix=tix, what='XFIN_GO ' + n))
            self.events.append(dict(kind='CTL', dir='in', inst=n, cycle=t, payload=f'template {tix}'))

    def template(self, nm, p):
        if p in self.templates:
            return self.templates.index(p)
        self.templates.append(p); self.tnames.append(nm)
        return len(self.templates) - 1


def test_apply_changes_only_the_wait_field():
    p = Prog([(n, 900) for n in START])
    old = {n: p.templates[r['tix']] for n, r in zip(START, p.rows)}
    r = W.apply(p, doc(), SHA, START, (0,))
    for n, row, e in zip(START, p.rows, p.events):
        new = p.templates[row['tix']]
        assert W.body_waits(new >> 26, 7) == r['waits'][n] and new & ((1 << 122) - 1) == old[n]
        assert e['payload'] == f"template {row['tix']}" and row['arg'] == row['tix'] and row['issue'] == 800


def test_apply_refuses_early_next_go_context_and_shared_word():
    r = W.waits_for(doc(), SHA, START)
    n = max(r['waits'], key=lambda x: max(r['waits'][x]))
    done = 1000 + max(r['waits'][n])
    with pytest.raises(W.LeafWaitError, match='overwrites the waits'):
        W.apply(Prog([(m, 900) for m in START] + [(n, done)]), doc(), SHA, START, (0,))
    W.apply(Prog([(m, 900) for m in START] + [(n, done + 1)]), doc(), SHA, START, (0,))
    p = Prog([(m, 900) for m in START]); [x.update(arg=x['arg'] | 1 << 7) for x in p.rows]
    with pytest.raises(W.LeafWaitError, match='user context'):
        W.apply(p, doc(), SHA, START, (0,))
    p = Prog([(m, 900) for m in START]); p.templates[0] |= 1 << 15
    with pytest.raises(W.LeafWaitError, match='one slice'):
        W.apply(p, doc(), SHA, START, (0,))


@pytest.mark.parametrize('bad, text', [
    (lambda s: s.update({name(0, 'N'): 1000.5}), 'not a whole cycle'),
    (lambda s: s.update(s_9N_C=1000), 'unknown slice'),
])
def test_bad_start_edges_stop(bad, text):
    s = dict(START); bad(s)
    with pytest.raises(W.LeafWaitError, match=text):
        W.waits_for(doc(), SHA, s)


def test_go_must_come_before_the_norm_result():
    W.apply(Prog([(m, 999) for m in START]), doc(), SHA, START, (0,))
    with pytest.raises(W.LeafWaitError, match='XFIN_GO reaches the slice at 1000'):
        W.apply(Prog([(m, 1000) for m in START]), doc(), SHA, START, (0,))


def test_used_wait_field_is_not_overwritten():
    n = max(START, key=lambda m: any(W.waits_for(doc(), SHA, START)['waits'][m]))
    p = Prog([(m, 900) for m in START])
    p.templates[p.rows[list(START).index(n)]['tix']] |= 1 << (26 + W.WAIT_LSB)
    with pytest.raises(W.LeafWaitError, match='already uses the wait field'):
        W.apply(p, doc(), SHA, START, (0,))


def test_final_check_is_used_with_the_margin(monkeypatch):
    """the solver is replaced by one that returns waits without margin: only the check after it can refuse them"""
    topo = W.validate(doc(), SHA)
    tight = W.solve(topo, START, margin=0)
    assert not W.collisions(topo, START, tight['waits']) and W.collisions(topo, START, tight['waits'], margin=1, line_margin=0)
    monkeypatch.setattr(W, 'solve', lambda *a, **k: tight)
    with pytest.raises(W.LeafWaitError, match='beat collisions'):
        W.waits_for(doc(), SHA, START)


def solved():
    return dict(status='SOLVED', rb_edge={'a': 130}, finish_edge={'a': 100}, finish_to_rb={'a': 30}, waits={'a': [0] * 5}, rb_after_cmd={'a': [0] * 5})


def test_result_check():
    W.check_result(solved()); W.check_result(dict(status='NONE'))
    for f in ('rb_edge', 'finish_edge', 'finish_to_rb', 'waits', 'rb_after_cmd'):
        r = solved(); r.pop(f)
        with pytest.raises(W.LeafWaitError, match='of every slice'):
            W.check_result(r)
    with pytest.raises(W.LeafWaitError, match='start edge 100 is not'):
        W.check_result(dict(solved(), rb_edge={'a': 100}))
