"""S81-PLAN-1 11-10: the S81 static control lanes are scheduled from the bound depths (bound_ctl_lanes); +-1 on any lane
moves exactly its terms, a missing / unbound lane fails closed, and lower_bk's rank tree dates the query fan-out and
the child legs from them."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from layer_prog import bound_ctl_lanes as BC  # noqa: E402
from layer_prog import lower_bk as LB  # noqa: E402

# bind6 / final 65648816 depths for the timed lanes (other lanes 1)
BASE = dict(tl__bk_sel__s_0N_LP=58, ca__s_0N_LP__bk_sel=59, cb__s_0N_LP__bk_sel=58, qc__iqf__s_0N_LP=76,
            ql__s_0N_LP__iqf=77, tp__bk_sel__s_7N_LP=37, tp__bk_sel__s_7S_LP=50, tp__s_0S_LP__s_0N_LP=40,
            tp__s_7N_LP__bk_sel=60, idx__svc_14__bk_sel=102, idx__s_3S_C__iqf=62, unit__seqhost__s_0N_LP=77,
            unit__seqhost__s_0S_LP=41, unit__seqhost__s_7N_LP=89, unit__seqhost__s_7S_LP=53,
            ctrl__s_0N_LP__seqhost=78, unit__s_7N_LP__seqhost=88)


def bind(**over):
    v = {k: BASE.get(k, 1) for k in BC.LANES}
    v.update(over)
    return dict(buses=[dict(lane=k, bound_stages=n, plan_cycles=n) for k, n in v.items()] +
                [dict(lane='rt_E0_in_0', bound_stages=5, plan_cycles=5)])


def test_load_and_fail_closed(tmp_path):
    a = BC.load(bind())
    assert a['qc__iqf__s_0N_LP'] == 76 and set(a) == set(BC.LANES)
    (tmp_path / 'bind_latency.json').write_text(json.dumps(bind()))
    assert BC.load(tmp_path) == a
    b = bind()
    b['buses'][0]['plan_cycles'] += 1
    with pytest.raises(ValueError):
        BC.load(b)
    b = bind()
    b['buses'] = [x for x in b['buses'] if x['lane'] != 'tp__s_7N_LP__bk_sel']
    with pytest.raises(ValueError):
        BC.load(b)


def test_every_event_class_has_a_reader():
    # TYPE-SAFE-5 11-10 06:25: the 30 control lanes with no class-map row (attn hub->svc already had one)
    ts5 = ['ca__s_0N_LP__bk_sel', 'cb__s_0N_LP__bk_sel', 'ctrl__s_0N_C__seqhost', 'ctrl__s_0N_LP__seqhost',
           'flt__gunit__s_3N_C', 'idx__s_3S_C__iqf', 'idx__svc_14__bk_sel', 'qc__iqf__s_0N_LP', 'ql__s_0N_LP__iqf',
           'tl__bk_sel__s_0N_LP', 'tp__bk_sel__s_7N_LP', 'tp__bk_sel__s_7S_LP', 'tp__s_0S_LP__s_0N_LP',
           'tp__s_7N_LP__bk_sel', 'unit__s_7N_LP__seqhost', 'unit__seqhost__eng', 'unit__seqhost__gunit',
           'unit__seqhost__s_0N_C', 'unit__seqhost__s_0N_LP', 'unit__seqhost__s_0S_LP', 'unit__seqhost__s_7N_LP',
           'unit__seqhost__s_7S_LP', 'unit__seqhost__svc_11', 'unit__seqhost__svc_5', 'unit__svc_11__seqhost',
           'unit__svc_5__seqhost', 'vid_seqhost__svc_0', 'vid_svc_1__seqhost', 'attn__svc_5__s_3S_C',
           'attn__svc_11__s_4S_C']
    assert len(ts5) == 30 and set(ts5) <= set(BC.LANES)


def test_terms_and_plus_minus_one():
    t = BC.idxnet(BC.load(bind()))
    assert t['tree_legs'] == {2: 846, 3: 845}
    assert t['query_lane'] == 153 and BC.query_offset(t, 0) == 0 and BC.query_offset(t, 2) == 2 * 882
    assert BC.tp4_on_die(t) == 50 + 60
    for lane, field in (('tl__bk_sel__s_0N_LP', 'tree'), ('qc__iqf__s_0N_LP', 'q'), ('ql__s_0N_LP__iqf', 'q'),
                        ('tp__bk_sel__s_7S_LP', 'tp'), ('tp__s_7N_LP__bk_sel', 'tp')):
        for d in (1, -1):
            u = BC.idxnet(BC.load(bind(**{lane: BASE[lane] + d})))
            if field == 'tree':
                assert max(u['tree_legs'].values()) == 846 + d
            elif field == 'q':
                assert BC.query_offset(u, 3) == BC.query_offset(t, 3) + 3 * d
            else:
                assert BC.tp4_on_die(u) == 110 + d
    # the shorter hop of each TP4 pair does not move the static date until it becomes the longest
    assert BC.tp4_on_die(BC.idxnet(BC.load(bind(tp__bk_sel__s_7N_LP=38)))) == 110


def rx_book(start=0, delay=4, turn=20, rx=('7N', '0N'), tx='7N'):
    term = lambda n: dict(edges=n, source='test value')
    return dict(schema=BC.RX_BOOK_SCHEMA, paths=[dict(tx=tx, rx=r, sender_start=term(start), event_delay=term(delay),
                                                      turnaround=term(turn)) for r in rx])


def test_mu_rx_window():
    m = BC.mu_transport(BC.load(bind()))
    assert m['7N'] == dict(out=89, ret=88) and m['0S'] == dict(out=41)
    need = 4 + 1 + 89 + 20 + 88 + 1
    assert BC.required_return_latency(m, rx_book()) == need
    assert BC.judge_return_latency(m, rx_book(), need)['advisories'] == []
    assert len(BC.judge_return_latency(m, rx_book(), need - 1)['advisories']) == 1
    for kw in (dict(start=1), dict(delay=5), dict(turn=21)):
        assert BC.required_return_latency(m, rx_book(**kw)) == need + 1
    assert BC.required_return_latency(m, rx_book(start=-1)) == need - 1
    for lane in ('unit__seqhost__s_7N_LP', 'unit__s_7N_LP__seqhost'):
        n = BC.mu_transport(BC.load(bind(**{lane: BASE[lane] + 1})))
        assert BC.required_return_latency(n, rx_book()) == need + 1


def test_mu_rx_sender_lane_and_worst_path():
    m = BC.mu_transport(BC.load(bind()))
    # the out lane is the sender's: 0S (41) -> 7N, never the receiver's own (89)
    assert BC.rx_arrivals(m, rx_book(tx='0S')) == {'7N': 4 + 1 + 41 + 20 + 88, '0N': 4 + 1 + 41 + 20 + 78}
    # several paths into one end LP: the worst counts, first or last in the book
    worst, short = rx_book(turn=300), rx_book()
    for paths in (worst['paths'] + short['paths'], short['paths'] + worst['paths']):
        b = dict(worst, paths=paths)
        assert BC.rx_arrivals(m, b) == {'7N': 4 + 1 + 89 + 300 + 88, '0N': 4 + 1 + 89 + 300 + 78}
        assert BC.required_return_latency(m, b) == 483


def test_mu_rx_book_has_no_defaults():
    m = BC.mu_transport(BC.load(bind()))
    for k in BC.RX_TERMS:
        for bad in (None, dict(edges=3), dict(source='x'), dict(edges=3, source=' '), dict(edges=True, source='x')):
            b = rx_book()
            b['paths'][0][k] = bad
            with pytest.raises(ValueError, match=k):
                BC.required_return_latency(m, b)
    for b in (None, {}, rx_book(rx=('7N',)), rx_book(rx=('7N', '0N', '0S')), rx_book(tx='9N'), rx_book(start=-999)):
        with pytest.raises(ValueError):
            BC.required_return_latency(m, b)


def test_rl_field_width_from_rtl(tmp_path):
    bits, at = BC.rl_field()
    assert bits == 24 and len(at) == 2
    for f, w in zip(BC.RL_RTL, (24, 9)):
        (tmp_path / f).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / f).write_text(f'// crl\n    reg [{w - 1}:0] cs, crl; reg armed;\n')
    assert BC.rl_field(tmp_path) == (9, [f + ':2' for f in BC.RL_RTL])
    m = BC.mu_transport(BC.load(bind()))
    j = lambda turn: BC.judge_return_latency(m, rx_book(turn=turn), 804, tmp_path)
    assert (j(328)['required_RL'], j(328)['fits']) == (511, True)
    assert (j(329)['required_RL'], j(329)['fits']) == (512, False)
    (tmp_path / BC.RL_RTL[0]).write_text('reg [23:0] cs;\n')
    with pytest.raises(ValueError, match='crl'):
        BC.rl_field(tmp_path)


def test_pipeline_compile_rl(tmp_path):
    from layer_prog import pipeline_boot as PB
    (tmp_path / 'bind_latency.json').write_text(json.dumps(bind()))
    bk = dict(native_mu_bind_latency='bind_latency.json')
    run = lambda rl, book: PB.rx_latency(bk, dict(native_mu_rx_book=book), dict(return_latency=rl), tmp_path)
    fit = (1 << 24) - 1 - (203 - 20)                                  # turnaround that needs RL 2**24 - 1
    assert run(203, rx_book())[0] == [] and run(203, rx_book())[1]['advisories'] == []
    assert run(202, rx_book())[0] == [] and len(run(202, rx_book())[1]['advisories']) == 1
    assert run(804, rx_book(turn=fit))[0] == []
    assert [g['cause'] for g in run(804, rx_book(turn=fit + 1))[0]] == ['native_MU_return_latency_exceeds_boot_field']
    assert run(804, None)[0] == [] and run(804, None)[1]['not_known'] and run(804, None)[1]['required_RL'] is None
    stop, note = PB.rx_latency({}, {}, dict(return_latency=804), tmp_path)
    assert stop == [] and note['not_known']


def _plan(tmp_path):
    p = tmp_path / 'plan.json'
    p.write_text(json.dumps(dict(latency=dict(lanes={k: dict(cycles=BASE[k]) for k in BC.MU_LANES}))))
    return p


def test_plan_command(tmp_path, capsys):
    from layer_prog import rx_return_need as RN
    p, b = _plan(tmp_path), tmp_path / 'book.json'

    def run(book, *x):
        b.write_text(json.dumps(book))
        rc = RN.main([str(p), '--book', str(b), *map(str, x)])
        return rc, json.loads(capsys.readouterr().out)
    fit = (1 << 24) - 1 - (203 - 20)
    rc, r = run(rx_book(), '--kit', 196, '--kit-to-return', 7)
    assert rc == 0 and r['program_RL'] == r['required_RL'] == 203 and not r['advisories']
    rc, r = run(rx_book(), '--rl', 202)
    assert rc == 0 and r['advisories']                               # advisory only
    assert run(rx_book(turn=fit))[0] == 0
    assert run(rx_book(turn=fit + 1))[0] == 1                        # one above the register
    rc, r = run(rx_book())
    assert rc == 0 and r['not_known'] == ['program RL (KIT issue)']
    assert RN.main([str(p), '--rl', '804']) == 0                     # no book: not known, no default
    r = json.loads(capsys.readouterr().out)
    assert r['required_RL'] is None and r['not_known'] and r['longest_out_plus_return'] == 177
    d = json.loads(p.read_text())
    del d['latency']['lanes']['unit__s_7N_LP__seqhost']
    p.write_text(json.dumps(d))
    assert RN.main([str(p)]) == 2                                    # not a usable plan


def test_svc_cross_check():
    a = BC.load(bind(unit__seqhost__svc_5=9, unit__svc_5__seqhost=10, unit__seqhost__svc_11=15,
                     unit__svc_11__seqhost=16))
    ok = {lk: dict(age_edges=a[ln], legacy_age_edges=40) for lk, ln in BC.SVC_LINKS.items()}
    assert BC.svc_cross_check(a, ok) == {}
    bad = dict(ok, jd_W={'legacy_age_edges': 47})
    assert set(BC.svc_cross_check(a, bad)) == {'jd_W'}
    bad = dict(ok, jw_E_l0=dict(age_edges=16, legacy_age_edges=42))
    assert set(BC.svc_cross_check(a, bad)) == {'jw_E_l0'}


def _fx(tmp, q4=512, seed=3):
    rng = np.random.default_rng(seed)
    n = 4 * q4
    s = (-(1.0 + rng.random(n))).astype(np.float32)
    s = (s.view(np.uint32) & 0xFFFF0000).view(np.float32).astype(np.float64)
    kr = min(LB.K_MAX, q4)
    loc = np.concatenate([np.sort(LB.topk_lowest_index(LB.bf16_key(s[r * q4:(r + 1) * q4]),
                                                       np.arange(r * q4, (r + 1) * q4), kr)) for r in range(4)])
    (tmp / 'ops').mkdir()
    s.tofile(tmp / 'ops/attn.idx.score.bin')
    loc.astype(np.int64).tofile(tmp / 'ops/attn.idx.topk_local.bin')
    (tmp / 'ops.json').write_text(json.dumps({'attn.idx.score': dict(dtype='float64', shape=[n]),
                                              'attn.idx.topk_local': dict(dtype='int64', shape=[len(loc)])}))
    return tmp


def test_rank_tree_query_offset_from_bind(tmp_path):
    fx = _fx(tmp_path)
    t = BC.idxnet(BC.load(bind()))
    q = lambda h: BC.query_offset(t, h)
    plans, summ = LB.job_rank_tree_rd(fx, k_dies=3, t_q=200, leg=846, q_off=q)
    assert summ['closure']
    for d, p in plans.items():
        assert p['e0'] == 200 + q(p['depth'])
    t1 = BC.idxnet(BC.load(bind(ql__s_0N_LP__iqf=78)))
    p1, _ = LB.job_rank_tree_rd(fx, k_dies=3, t_q=200, leg=846, q_off=lambda h: BC.query_offset(t1, h))
    assert all(p1[d]['e0'] == plans[d]['e0'] + plans[d]['depth'] for d in plans)
    legacy, _ = LB.job_rank_tree_rd(fx, k_dies=3, t_q=200, leg=846)
    assert all(legacy[d]['e0'] == 200 + 846 * legacy[d]['depth'] for d in legacy)


def test_hwin_book_bound_transport():
    from layer_prog import native_hwin_calendar as NH
    bt = BC.hwin_bound_transport(BC.load(bind()))
    assert bt == {'s_0N': 77, 's_0S': 41, 's_7N': 89, 's_7S': 53}
    ev = dict(event=0, kind=0, endpoint=2, endpoint_name='s_0N', pin_visible_after_edge=500)
    led = dict(events=[ev], clock_reset_identity='ck')
    row = lambda tr: dict(ev, consumer_sampling_edge=500 + tr, transport_edges=tr, consumer_source='lep')
    book = lambda tr: dict(schema='opentallas.s81.native_hwin_consumer_booking.v1', clock_reset_identity='ck',
                           resource=['r'], events=[row(tr)])
    assert NH.check_consumer_book(led, book(77), ('r',), bound_transport=bt) == []
    for d in (1, -1):
        p = NH.check_consumer_book(led, book(77 + d), ('r',), bound_transport=bt)
        assert [x['cause'] for x in p] == ['native_HWIN_consumer_transport_not_bound_depth']
    assert NH.check_consumer_book(led, book(76), ('r',)) == []        # legacy call unchanged


def test_query_relay_cycle_must_be_booked():
    plan = lambda defs, book=None, buses=('lepk_o0', 'ql_o0'): dict(
        latency=dict(lanes={}, **({} if book is None else dict(lep_query_relay={'lep': dict(cycles=book)}))),
        partition_types={'lep': dict(verilog_defines=defs, buses=[dict(name=b) for b in buses])})
    on = ['OT_S81SL_LEP_CRP2', 'OT_S81SL_LEP_RXQ1']
    assert BC.query_relay_cycles(plan([])) == 0 and BC.query_relay_cycles(plan(on, 1)) == 1
    assert BC.query_relay_cycles(plan(on, buses=('lepk_o0',))) == 0          # lepw_mus_LP: no query port
    for bad in (plan(on), plan(on, 0), plan(on, 2), plan([], 1), plan(on, 1, buses=('lepk_o0',))):
        with pytest.raises(ValueError, match='lep_query_relay'):
            BC.query_relay_cycles(bad)
    a = BC.load(bind())
    t0, t1 = BC.idxnet(a), BC.idxnet(a, query_relay=1)
    assert [BC.query_offset(t1, h) - BC.query_offset(t0, h) for h in range(4)] == [0, 0, 1, 2]


T2 = dict(KT=10, KB=0x0405080a, SRS=12, SQS=2)


def stages(**kw):
    return {k: kw.get(k, 0) for k in LB.IRG_STAGES}


def reader_asbuilt(d, **kw):
    """table slice -> as-built file; kw: slice = its list of defines (default: no stages)"""
    t = {}
    for sl in LB.READER_SLICES:
        t[sl] = f'asbuilt_{sl}.json' if sl in kw else 'asbuilt_plain.json'
        (d / t[sl]).write_text(json.dumps(dict(defines=kw.get(sl, ['OT_SVC_H8', 'OT_SVC_SRX=7']))))
    f = d / 'readers.json'
    f.write_text(json.dumps(t))
    return f


def rate_record(d, **kw):
    """a complete record of the index readers' rate; kw overrides its fields (None = field left out)"""
    log = d / 'rate.log'
    log.write_text('late 0\n')
    r = dict(schema=LB.RATE_SCHEMA, P=9, T0=1200, late_words=0,
             conditions=dict(controller_rtl=True, refresh=True, reader_load=True, address_sequence=True),
             stage_sets=[stages(), stages(**T2)],
             sources=[dict(file='rate.log', sha256=hashlib.sha256(log.read_bytes()).hexdigest())])
    r.update(kw)
    f = d / 'rate.json'
    f.write_text(json.dumps({k: v for k, v in r.items() if v is not None}))
    return f


def _scan(tmp_path, rec):
    fx = tmp_path / f'fixtures{len(list(tmp_path.glob("fixtures*")))}'
    fx.mkdir()
    _fx(fx)
    straps = dict(uid=0x5B, ik=4, ek=5)
    die = type('Die', (), dict(links={}, strap=lambda self, inst, k: straps[k]))()
    return LB.lower(die, dict(op='attn.idx.topk_local', start=200.0, end=900.0),
                    dict(layer='L20', fixtures=fx, idx_tree='rd', shard_k=3, idx_reader_asbuilt=reader_asbuilt(tmp_path),
                         **({} if rec is None else dict(idx_reader_rate=rec))))


COND = dict(controller_rtl=True, refresh=True, reader_load=True, address_sequence=True)


@pytest.mark.parametrize('kw,why', [
    (None, 'none given'), (dict(schema='x'), 'no record of schema'), (dict(P=None), 'P None'), (dict(P=1), 'P 1'), (dict(P=16), 'P 16'),
    (dict(P=True), 'P True'), (dict(T0=3), 'T0 3'), (dict(T0=1 << 16), 'T0 65536'), (dict(late_words=1), 'late_words 1'),
    (dict(late_words=None), 'late_words None'), (dict(sources=[]), 'no sources'), (dict(sources=[dict(file='nix', sha256='0')]), 'not found'),
    (dict(sources=[dict(file='rate.log', sha256='0' * 64)]), 'not the file')]
    + [(dict(conditions=dict(COND, **{k: False})), 'measured without ' + k) for k in COND])
def test_scan_job_needs_a_measured_rate(tmp_path, kw, why):
    r = _scan(tmp_path, None if kw is None else rate_record(tmp_path, **kw))
    assert 'index scan job not emitted' in r['gap']['missing'] and why in r['gap']['missing']
    assert 'idx_frame' not in r and not r.get('events') and not r.get('rows') and 'tx_job' not in r


def test_scan_job_carries_the_measured_rate(tmp_path):
    a, b = (_scan(tmp_path, rate_record(tmp_path, P=p, T0=t0)) for p, t0 in ((9, 1200), (12, 1500)))
    for r, p, t0 in ((a, 9, 1200), (b, 12, 1500)):
        spec = int(r['idx_frame'][1], 16)
        assert (spec >> 81 & 0xFFFF, spec >> 97 & 0xF) == (t0, p) and r['reader_rate']['P'] == p
    ev = [next(e for e in r['events'] if e['port'] == 'vi_s') for r in (a, b)]
    assert ev[1]['cycle'] - ev[0]['cycle'] == 300                      # first beat follows T0
    w = [e['words'] for e in ev]
    words = -(-LB.shard_range(512, 3, 0)[1] // 16)                   # die 0 starts at key 0
    assert (w[1][-1][0] - w[1][0][0]) - (w[0][-1][0] - w[0][0][0]) == 3 * (words - 1)     # P cycles a word


def test_scan_frame_has_no_default_rate():
    with pytest.raises(TypeError):
        LB.idx_tree_frame({}, 0x30)


def _relay_plan(*types):
    """types = (name, RXQ1 selected); each has a query port and books what it selects"""
    return dict(latency=dict(lanes={}, lep_query_relay={n: dict(cycles=1) for n, on in types if on}),
                partition_types={n: dict(verilog_defines=['OT_S81SL_LEP_RXQ1'] if on else [], buses=[dict(name='ql_o0')])
                                 for n, on in types})


def test_booked_query_relay_reaches_the_reader_start(tmp_path):
    """bind + plan files -> the compiler's lowering context -> lower_bk.lower: one relayed hop starts one edge later"""
    import dv_layer_compile as C
    fx = _fx(tmp_path)
    (tmp_path / 'bind').mkdir()
    (tmp_path / 'bind/bind_latency.json').write_text(json.dumps(bind()))
    straps = dict(uid=0x5B, ik=4, ek=5)
    die = type('Die', (), dict(links={}, strap=lambda self, inst, k: straps[k]))()
    kd = 4
    depth = {d: p['depth'] for d, p in LB.job_rank_tree_rd(fx, k_dies=kd, t_q=200)[0].items()}
    assert {0, 1, 2} <= set(depth.values())

    def starts(*types):
        f = tmp_path / 'plan.json'
        f.write_text(json.dumps(_relay_plan(*types)))
        ctx = dict(layer='L20', fixtures=fx, idx_tree='rd', shard_k=kd, idx_reader_rate=rate_record(tmp_path), idx_reader_asbuilt=reader_asbuilt(tmp_path), **C.bound_control_ctx(tmp_path / 'bind', f))
        out = {}
        for d in depth:
            r = LB.lower(die, dict(op='attn.idx.topk_local', start=200.0, end=900.0), dict(ctx, shard_die=d))
            out[d] = next(e['cycle'] for e in r['events'] if e['port'] == 'vi_s')
        return out
    base = starts(('lep', False))
    for types in ([('lep', True)], [('lep_a', True), ('lep_b', False)], [('lep_a', False), ('lep_b', True)]):
        got = starts(*types)                                         # two types: the slower one dates every hop
        assert {d: got[d] - base[d] for d in depth} == {d: max(h - 1, 0) for d, h in depth.items()}


def test_rx_return_need_stops_on_unbooked_relay(tmp_path, capsys):
    from layer_prog import rx_return_need as RN
    p = dict(latency=dict(lanes={k: dict(cycles=BASE.get(k, 1)) for k in BC.LANES}),
             partition_types={'lep': dict(verilog_defines=['OT_S81SL_LEP_RXQ1'], buses=[dict(name='ql_o0')])})
    f = tmp_path / 'p.json'
    f.write_text(json.dumps(p))
    assert RN.main([str(f)]) == 2 and 'lep_query_relay' in capsys.readouterr().err
    p['latency']['lep_query_relay'] = {'lep': dict(cycles=1)}
    f.write_text(json.dumps(p))
    assert RN.main([str(f)]) == 0


STAGED = ['OT_IRG_KT=10', "OT_IRG_KB=32'h0405080a", 'OT_IRG_SRS=12', 'OT_IRG_SQS=2']


@pytest.mark.parametrize('kw', [{}, dict(svc_4=STAGED), dict(svc_4=STAGED + ['OT_IRG_RSX=2']), {sl: STAGED for sl in LB.READER_SLICES}])
def test_rate_holds_for_measured_reader_forms_also_mixed(tmp_path, kw):
    assert LB.reader_rate(rate_record(tmp_path), reader_asbuilt(tmp_path, **kw)) == (9, 1200)


@pytest.mark.parametrize('defines, why', [
    (STAGED[:-1], 'not measured with the reader stages of svc_14: KT 10'), (STAGED[:-1] + ['OT_IRG_SQS=3'], 'not measured with'),
    (STAGED + ['OT_IRG_LWS=1'], 'not measured with'), (STAGED + ['OT_IRG_LRQ=2'], 'not measured with'),
    (STAGED + ['OT_IRG_QCS=2'], 'not measured with'), (STAGED + ['OT_IRG_IH=2'], 'no known stage'), (STAGED + ['OT_IRG_XX=1'], 'no known stage'), (STAGED + ['OT_IRG_KT=10'], 'stands twice'),
    (['OT_IRG_KT=abc'], 'no number'), (['OT_IRG_KT'], 'no number'), ([], 'no list `defines`')])
def test_rate_refused_for_another_reader_form(tmp_path, defines, why):
    with pytest.raises(LB.ReaderRateError, match=why):
        LB.reader_rate(rate_record(tmp_path), reader_asbuilt(tmp_path, svc_14=defines))


def test_unstaged_reader_needs_its_own_measurement(tmp_path):
    f = rate_record(tmp_path, stage_sets=[stages(**T2)])
    assert LB.reader_rate(f, reader_asbuilt(tmp_path, **{sl: STAGED for sl in LB.READER_SLICES})) == (9, 1200)
    with pytest.raises(LB.ReaderRateError, match='without stages, as in svc_0'):
        LB.reader_rate(f, reader_asbuilt(tmp_path, svc_2=STAGED))


@pytest.mark.parametrize('sets', [None, [], [dict(KT=10)], [dict(stages(), KT='10')], [dict(stages(), XX=0)]])
def test_record_must_list_its_reader_forms(tmp_path, sets):
    with pytest.raises(LB.ReaderRateError, match='stage_sets must list'):
        LB.reader_rate(rate_record(tmp_path, stage_sets=sets), reader_asbuilt(tmp_path))


def test_reader_forms_unknown_is_a_refusal(tmp_path, monkeypatch):
    rec, t = rate_record(tmp_path), reader_asbuilt(tmp_path)
    monkeypatch.delenv('OT_IDX_READER_ASBUILT', raising=False)
    with pytest.raises(LB.ReaderRateError, match='no as-built files'):
        LB.ctx_reader_rate(dict(idx_reader_rate=rec))
    monkeypatch.setenv('OT_IDX_READER_ASBUILT', str(t))
    assert LB.ctx_reader_rate(dict(idx_reader_rate=rec))[:2] == (9, 1200)
    d = json.loads(t.read_text())
    for bad in ({k: v for k, v in d.items() if k != 'svc_6'}, dict(d, svc_1='asbuilt_plain.json'), dict(d, svc_6='nix.json')):
        t.write_text(json.dumps(bad))
        with pytest.raises(LB.ReaderRateError, match='stages of the bound index readers unknown'):
            LB.reader_rate(rec, t)
