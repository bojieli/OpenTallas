"""Every dated window of the S81 svc programme against the RTL's own event order, all 16 slices.

Two derivations that share no code.  Compiler side: svc_arrival_check.Model (start offsets, P.V pads) -> svc_cycles.paths_of ->
lower_svc.  RTL side: walk() below, which follows the words over the lanes register by register as the RTL moves them
(dsdv_svc_rs.sv, dsdv_svc_att.sv, dsdv_svc_sx_hrow.sv) and knows no stretch, no table and no date.  walk() itself is held
against event cycles of the 16-slice RTL bench (svc/lanes_bench.json).

All comparisons are differences to the nominal programme, whose dates the benches proved; so they hold for any stage set."""
import copy
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE), str(ROOT / 'tools/die_plan')]
import lower_svc as L  # noqa: E402
import svc_arrival_check as A  # noqa: E402
import svc_cycles as SC  # noqa: E402
import test_lower_svc_h8 as H8  # noqa: E402

RTL = ROOT / 'rtl/dsrom_sys/s81_dv/svc_rs'
DATA = json.loads((HERE / 'svc/lanes_bench.json').read_text())
S = range(16)
HALF = {s: 'W' if s < 8 else 'E' for s in S}
ENTRY = {'W': 5, 'E': 11}


# ------------------------------------------------------------------------------------------------------------- RTL side
def rom(name, fn):
    t = (RTL / name).read_text()
    t = t[t.index(f'] {fn}('):]
    r = {int(s): int(h, 16) for s, h in re.findall(r"4'd(\d+): *" + fn + r" = \d+'h([0-9a-f]+)", t[:t.index('endfunction')])}
    assert sorted(r) == list(S)
    return r


RS, SX = rom('dsdv_svc_rs_roles.svh', 'rs_role'), rom('dsdv_svc_sx_roles_h8.svh', 'sx_role')
STEP = (1, 2, -1, -2)                                        # neighbour on face N, E, S, W


def parent(s):
    p = (RS[s] >> 8) & 7
    return s + STEP[p - 1] if p else None


def walk(lanes, slices, start, pad):
    """added cycles of every event, counted from the word that causes it at the entry's q pin (GO, or the frame word itself);
    P beats and P words without PIO, P.V words without PVO.  slices = {s: (in, out, pv)} registers and lanes around the att"""
    def lane(k, a, b):
        return lanes[f'{k}_{a:02d}_{b:02d}']

    cs = {}

    def core(s):                                             # centre register: dn tree
        if s not in cs:
            p = parent(s)
            cs[s] = 0 if p is None else core(p) + lane('dn', p, s)
        return cs[s]

    frame = {s: core(s) + slices[s][0] for s in S}           # a word of any frame at the att (q_v)
    go = {s: frame[s] + start[s] for s in S}                 # go_cnt <= gd + gdx: only the GO frame waits
    jcs = {s: go[s] + slices[s][1] for s in S}               # go / pio / jc leave the att; also the score beats
    sm = {s: frame[s] + slices[s][1] for s in S}             # an operand row or SM command at the SM and the SO target
    met, node_t = [], {}

    def operand(u, code):                                    # gather side of dsdv_svc_sx_hrow
        if code == 1:
            return jcs[u]
        f = code - 2
        n = u + STEP[f]
        src = (SX[n] >> (6 + 3 * ((f + 2) % 4))) & 7
        return (node(n) if src == 6 else operand(n, src)) + lane('sg', n, u)

    def node(n):
        if n not in node_t:
            a, b = operand(n, SX[n] & 7), operand(n, (SX[n] >> 3) & 7)
            met.append((n, a - b))
            node_t[n] = max(a, b)
        return node_t[n]

    def scatter(u, f):
        n = u + STEP[f]
        src = (SX[n] >> (24 + 3 * ((f + 2) % 4))) & 7
        return (scatter(n, src - 1) if src <= 4 else own(n)) + lane('ss', n, u)

    def own(u):
        src = (SX[u] >> 19) & 7
        return node(u) if src == 7 else scatter(u, src - 1)

    tap = {}                                                 # complete scores at the slice's SM -> e rows in its P store
    for s in S:
        t = (SX[s] >> 36) & 7
        tap[s] = scatter(s, t - 1) if t <= 4 else own(s)

    def back(s, stop=None, k='pr'):
        t = 0
        while s != stop and parent(s) is not None:
            t += lane(k, s, parent(s))
            s = parent(s)
        return t

    fold = node(9)                                           # rt_v of 09: the root node itself, not the tap of 09
    p_at = {9: fold, 11: fold + lane('pr', 9, 11), 7: fold + lane('pr', 9, 7)}          # P words on the return tree (rs_pface)
    p_at[5] = p_at[7] + lane('pr', 7, 5)
    p_land = {s: p_at[ENTRY[HALF[s]]] + frame[s] for s in S}                             # injected into the dn stream
    leave = {s: go[s] + pad[s] + slices[s][2] for s in S}                                # P.V word enters the return tree
    pv = {s: leave[s] + back(s) for s in S}
    return dict(core=cs, frame=frame, go=go, jcs=jcs, sm=sm, met=met, tap=tap, p_at=p_at, p_land=p_land, leave=leave, pv=pv,
                rt={s: back(s) for s in S}, up={s: back(s, k='up') for s in S}, back=back)


def around(plan, seams=True):
    r = {}
    for k, v in plan['slices'].items():
        r[int(k)] = tuple(v['cut_d'] + v[w] for w in ('seam_in', 'seam_out', 'seam_pv')) if seams else (int(k) % 2,) * 3
    return r


# -------------------------------------------------------------------------------------------------------- compiler side
def offsets(plan, mode):
    """start offsets and pads as svc_arrival_check derives them.  mode 0 = no offset, 'plan', 'limit' = all later until the largest is 511"""
    sl = {int(k): v for k, v in plan['slices'].items()}
    cut, sin, sout, spv = ({s: sl[s][k] for s in S} for k in ('cut_d', 'seam_in', 'seam_out', 'seam_pv'))
    roles, zero = dict(rs=RS, sx=SX), dict.fromkeys(S, 0)
    m = A.Model(roles, lambda k, a, b: plan['lanes'][f'{k}_{a:02d}_{b:02d}'], cut, sin, sout, 0, spv)
    if mode:
        m.solve_start(across=True)
        if mode == 'limit':
            more = A.START_MAX - max(m.start.values())
            m.start = {s: v + more for s, v in m.start.items()}
    nominal = A.Model(roles, lambda k, a, b: 0, zero, zero, zero, 0)
    late = {s: m.pv_at_entry(s, 0) - nominal.pv_at_entry(s, 0) for s in S}
    lat = {h: max(late[s] for s in S if HALF[s] == h) for h in 'WE'}
    start = {s: (m.start or {}).get(s, 0) for s in S}
    return start, {s: lat[HALF[s]] - late[s] for s in S}, lat


def table(tmp_path, plan, start, pad, lat, paths=None):
    name = lambda d: {f'{s:02d}': v for s, v in d.items()}  # noqa: E731
    p, t = tmp_path / 'plan.json', tmp_path / 'cycles.json'
    p.write_text('{}\n')
    t.write_text(json.dumps(dict(
        schema=SC.SCHEMA, plan='test', plan_sha256=SC.plan_sha(p), e_minus_w=0,
        adds=dict(PV_LAT_W=lat['W'], PV_LAT_E=lat['E'], PIO=plan['PIO'], P_ARR=plan['P_ARR']),
        pv_drift={f'{s:02d}': lat[HALF[s]] for s in S},
        paths=paths or SC.paths_of(dict(lanes=plan['lanes'], slices=plan['slices'], start_offsets=name(start), pv_pad=name(pad))))))
    return t, p


def programme(tab=None, plan=None):
    job = H8.synth(8)
    job.timing_profile = 'closing_allq_stages1'
    job.timing = L.SERVICE_TIMING[job.timing_profile]
    if tab:
        job.cycles_table, job.cycles = tab, SC.load(tab, plan)
    s = L.dated_schedule(job, 20, 900, 1700, H8.AG['j_w'], H8.AG['j_e'])
    s['issue'] = s['s_j'] - 2
    return job, L.finish(job, s, dict(H8.AG))


@pytest.fixture(autouse=True)
def stages():
    L.set_stage_dates(1)
    yield
    L.set_stage_dates(0)


# ---------------------------------------------------------------------------------------------------------- comparison
TILE = {L.tile_of(s): s for s in S}


def deviations(w, ref, got, plan):
    """every date of the programme `got` that is not where the RTL-side events w put it; [(quantity, slice, cycles off)]"""
    out = []

    def same(what, s, dated, event):
        if dated != event:
            out.append((what, s, dated - event))

    def need(what, s, spare):
        if spare < 0:
            out.append((what, s, spare))

    # P and P.V, per pass: PO / PVO count from the slice's own go
    late = plan['PIO'] + plan['P_ARR']
    for k, (r, g) in enumerate(zip(ref['passes'], got['passes'])):
        for s in S:
            h = HALF[s]
            same(f'P.V first word, pass {k}', s, g['pv_first_half'][h] - g['go'] - (r['pv_first'] - r['go']), late + w['pv'][s])
            same(f'P.V last word, pass {k}', s, g['pv_last_half'][h] - g['go'] - (r['pv_last'] - r['go']), late + w['pv'][s])
            need('PIO: e row in the P store before the P beat reads it', s, plan['PIO'] - (w['tap'][s] - w['jcs'][s]))
            need('P_ARR: P word landed before the slice reads it', s, plan['P_ARR'] - (w['p_land'][s] - w['go'][s]))
        for n in (5, 7, 9, 11):                              # pwin = [pio, pvo) of the slice the word passes
            need('P word passes inside pwin', n, w['p_at'][n] - w['jcs'][n])
            need('P word passes before pwin ends', n, plan['P_ARR'] - (w['p_at'][n] - w['jcs'][n]))
            for s in S:
                x = s
                while x is not None and x != n:
                    x = parent(x)
                if x == n:
                    need('P.V word passes after pwin', n, w['leave'][s] + w['back'](s, n) - w['jcs'][n])
    # frames that land in a slice before its go, and the next pass / SO part after the last P.V word at BOTH entries
    for s in S:
        need('q / window / selected rows before go', s, w['go'][s] - w['frame'][s])
    last = [max(p['go'] - r['go'] + r['pv_last'] + late + w['pv'][s] for s in S) for p, r in zip(got['passes'], ref['passes'])]
    need('ATTN_Q1 after the P.V of pass 0', None, got['at']['ATTN_Q1'] - last[0] - 1)
    need('GO.1 after the P.V of pass 0', None, got['passes'][1]['go'] - last[0] - 1)
    need('SMJ_SO after the P.V of pass 1', None, got['at']['SMJ_SO'] - last[1] - 1)
    # SO target: its clock starts when the SOT frame reaches the slice's core, which no start offset and no att seam delays
    a, b = ref['sot'], got['sot']
    done = {h: 0 for h in 'WE'}
    done0 = dict(done)
    for t, s in TILE.items():
        x, y, op = a['heads'][t], b['heads'][t], f'SMJ_OP{t}'
        moved = (got['at'][op] - b['pw1']) - (ref['at'][op] - a['pw1']) + w['sm'][s] - w['core'][s]
        same('SO row window opens', s, y['first'] - x['first'], moved)
        same('SO row window closes', s, y['last'] - x['last'], moved)
        need('gather read after the last row', s, y['read'] - y['last'] - 2)
        shown = (b['arrival'][t][0] - b['pw1'] - y['read']) - (a['arrival'][t][0] - a['pw1'] - x['read'])
        same('gather word at the entry', s, shown, w['core'][s] + w['rt'][s])
        need('gather word inside the entry stamp', s, min(b['arrival'][t][0] - b['entry_window'][0], b['entry_window'][1] - b['arrival'][t][1]))
        d = L.so_depth()[s][1]
        done0[HALF[s]] = max(done0[HALF[s]], a['pw1'] + x['retire'] + 10 * d)
        done[HALF[s]] = max(done[HALF[s]], b['pw1'] + y['retire'] + 10 * d + w['core'][s] + w['up'][s])
    for h in 'WE':
        same(f'done of half {h}', None, b['done'][h] - a['done'][h], done[h] - done0[h])
        arr = sorted(x[:2] for x in b['arrival'].values() if x[3] == h)
        need('gather words of two heads apart', None, min(n[0] - m[1] - 1 for m, n in zip(arr, arr[1:])))
        need('gather words after the P.V', None, arr[0][0] - last[1] - 1)
    return out


PLANS = sorted(DATA['plans'])


@pytest.mark.parametrize('mode', [0, 'plan', 'limit'])
@pytest.mark.parametrize('name', PLANS)
def test_every_date_is_where_the_rtl_puts_the_event(tmp_path, name, mode):
    plan = copy.deepcopy(DATA['plans'][name])
    start, pad, lat = offsets(plan, mode)
    w = walk(plan['lanes'], around(plan), start, pad)
    if mode:
        assert all(d == 0 for _, d in w['met']) and len(w['met']) == 15          # both operands of every exchange node
    else:
        assert any(d for _, d in w['met'])                                       # why the offsets exist
        plan['PIO'], plan['P_ARR'] = 999, 999                                    # exchange not aligned: only the other dates count
    if mode == 'plan':
        assert {f'{s:02d}': v for s, v in start.items()} == plan['start_offsets']
        assert {f'{s:02d}': v for s, v in pad.items()} == plan['pv_pad']
    if mode == 'limit':
        assert max(start.values()) == 511
    (_, ref), (_, got) = programme(), programme(*table(tmp_path, plan, start, pad, lat))
    assert deviations(w, ref, got, plan) == []


# -------------------------------------------------------------------------------------------------------- red controls
def case(tmp_path, name='T29rows', mode='plan'):
    plan = copy.deepcopy(DATA['plans'][name])
    start, pad, lat = offsets(plan, mode)
    return plan, start, pad, lat, walk(plan['lanes'], around(plan), start, pad)


@pytest.mark.parametrize('name', PLANS)
def test_red_the_old_formula_books_the_offset_into_the_row_windows(tmp_path, name):
    plan, start, pad, lat, w = case(tmp_path, name)
    tab, p = table(tmp_path, plan, start, pad, lat)
    paths = json.loads(tab.read_text())['paths']
    for q in paths.values():
        q['in'], q['start'] = q['in'] + q['start'], 0                            # svc_cycles v2
    (_, ref), (_, got) = programme(), programme(*table(tmp_path, plan, start, pad, lat, paths))
    off = deviations(w, ref, got, plan)
    assert {what for what, _, _ in off} == {'SO row window opens', 'SO row window closes'}
    assert {s: d for what, s, d in off if what.endswith('opens')} == {s: v for s, v in start.items() if v}
    assert sum(v > L.SOT_SLACK for v in start.values()) == 15                    # outside the window: 15 of 16 slices


def test_red_each_rtl_step_is_seen(tmp_path):
    """one event of the RTL side moved by one cycle: a date of that slice no longer fits"""
    plan, start, pad, lat, w = case(tmp_path)
    (_, ref), (_, got) = programme(), programme(*table(tmp_path, plan, start, pad, lat))
    for s in S:
        inn, out, pvo = around(plan)[s]
        for kind, sl, st, pd in (('start', None, 1, 0), ('pad', None, 0, 1), ('in', (inn + 1, out, pvo), 0, 0),
                                 ('out', (inn, out + 1, pvo), 0, 0), ('pv', (inn, out, pvo + 1), 0, 0)):
            sls = dict(around(plan))
            if sl:
                sls[s] = sl
            v = walk(plan['lanes'], sls, dict(start, **{}) | {s: start[s] + st}, dict(pad) | {s: pad[s] + pd})
            off = {(what.split(',')[0], x) for what, x, _ in deviations(v, ref, got, plan)}
            if kind in ('start', 'pad', 'in', 'pv'):
                assert ('P.V first word', s) in off, (kind, s)
            if kind in ('in', 'out'):
                assert ('SO row window opens', s) in off, (kind, s)
            if kind in ('start', 'pad', 'pv'):
                assert ('SO row window opens', s) not in off, (kind, s)


@pytest.mark.parametrize('name', PLANS)
def test_red_p_path_dates_below_the_need_are_seen(tmp_path, name):
    plan, start, pad, lat, w = case(tmp_path, name)
    need_pio = max(w['tap'][s] - w['jcs'][s] for s in S)
    need_arr = max(w['p_land'][s] - w['go'][s] for s in S)
    for key, need in (('PIO', need_pio), ('P_ARR', need_arr)):
        for v, n in ((need, 0), (need - 1, 1)):
            q = dict(plan, **{key: v})
            (_, ref), (_, got) = programme(), programme(*table(tmp_path, q, start, pad, lat))
            assert sum(x[0].startswith(key) for x in deviations(w, ref, got, q)) >= n
            assert n or not deviations(w, ref, got, q)


# ----------------------------------------------------------------------------- the RTL side against the RTL simulation
@pytest.mark.parametrize('name', PLANS)
def test_the_walk_gives_the_cycles_of_the_rtl_bench(name):
    plan, nom, run = DATA['plans'][name], DATA['bench']['nominal'], DATA['bench'][name]
    sl = around(plan, seams=False)                           # bench slices: odd ones cut 1 + 1, no seam lanes
    w = walk(plan['lanes'], sl, dict(enumerate(run['start'])), dict(enumerate(run['pad'])))
    z = walk(dict.fromkeys(plan['lanes'], 0), sl, dict(enumerate(nom['start'])), dict(enumerate(nom['pad'])))
    dp = {k: run[k] - nom[k] for k in ('PIO', 'PO', 'PVO')}
    event = dict(GO=('jcs', 0), TAP=('tap', 0), PBW=('tap', 0), PFIRE=('jcs', dp['PIO']), PLAND=('p_land', dp['PIO']), PFEED=('go', dp['PO']))
    a, b = nom['pass_1'], run['pass_1']
    base = b['GO'][6] - a['GO'][6] - (w['jcs'][6] - z['jcs'][6])
    seen = 0
    for ev, (k, late) in event.items():
        for s in S:
            if a[ev][s] >= 0:
                assert b[ev][s] - a[ev][s] - base == w[k][s] - z[k][s] + late, (ev, s)
                seen += 1
    assert seen == 5 * 16 + 8                                # e rows are stored only in the 8 slices of the pass
    for s in S:
        n = 'WE'.index(HALF[s])
        assert b['PV'][n] - a['PV'][n] - base == w['pv'][s] - z['pv'][s] + dp['PVO'], s


# --------------------------------------------------------------------------- what the walk takes from the RTL, as text
def test_the_rtl_still_moves_the_words_this_way():
    att, rs = ((RTL / f).read_text() for f in ('dsdv_svc_att.sv', 'dsdv_svc_rs.sv'))
    waits = re.findall(r'(\w+) <= gd(?:_s)?;', att)
    assert set(waits) == {'x_gc', 'go_cnt'}                  # start delay: the GO and the row export, no other frame
    assert re.search(r"sm_rv <= !f_hdr\[13\] \|\| f_hdr\[14 \+ tile\];", att)     # operand rows pass at once
    assert re.search(r"dsdv_svc_sot u_sot \(.*?\.q_v\(cs\[0\]\), \.q_d\(cs\[512:1\]\)", rs, re.S)          # SOT: from the core register
    assert 'wire pwin = pon && jcs >= pio && jcs < pvo_j;' in rs
    assert re.search(r'wire rtp0? = rt_v && pwin;', rs)      # P words: from the root node's result
    assert re.search(r'gw_v \? gw_d : pp_v \? pp_d : a_pv_stamped', rs)           # gather words do not pass the att's P.V output


def test_no_row_export_frame_is_sent():
    """frame type 11 (dsdv_svc_att ROWX = 1).  Whoever adds it owes one more date: the export ends start offset + P.V pad later than
    XO + NXW say, and the next GO frame must wait for that end (RTL fault 25).  Nothing here dates it"""
    job, s = programme()
    kinds, left = set(), 0
    for _, w in sorted(s['words']):
        if left:
            left -= 1
            continue
        kinds.add(w >> 508)
        left = (w >> 480) & 4095
    assert left == 0 and kinds == {1, 2, 3, 9, 12, 13, 14}
    calls = re.findall(r'\bhdr\((\w+)', re.sub(r'def hdr\(.*', '', (HERE / 'lower_svc.py').read_text()))
    assert set(calls) == {'1', '2', '3', '5', '6', '7', '9', '12', '13'}
    assert re.search(r'parameter integer ROWX = 0,', (RTL / 'dsdv_svc_att.sv').read_text())
