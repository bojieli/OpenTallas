"""x against go at the ROM elements, and the parts of the x word at the BF elements (XS4-RTL 2026-12-26)."""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / 'layer_prog'), str(HERE.parents[0])]
import frame_return_plan as R  # noqa: E402
import frame_schedule_asb as A  # noqa: E402


def sched(x, go, cfg=None, equal=True):
    return dict(station_inputs=dict(e0=dict(added_edges=[x] if equal else [x, x + 1], all_x_inputs_equal_added_edges=equal,
                                            control=dict(go=dict(added_edges=go),
                                                         cfg_v=dict(added_edges=go if cfg is None else cfg)))))


@pytest.mark.parametrize('x,go', [(5, 5), (6, 5), (7, 5), (8, 5), (4, 5)])
def test_date_follows_x(x, go):
    assert R.station_x_edges(sched(x, go), 'e0') == x


@pytest.mark.parametrize('x,go', [(9, 5), (3, 5), (2, 5)])
def test_outside_the_simulated_range_is_refused(x, go):
    with pytest.raises(AssertionError, match='outside the simulated range'):
        R.station_x_edges(sched(x, go), 'e0')


def test_real_element_two_edges_early_is_refused_with_its_frame():
    """u_f_7L01.e4 as traced on the die plan: 6 registers added on x, 8 on go and cfg; one more stage on x cures it"""
    s = sched(6, 8)
    s['station_inputs']['e4'] = s['station_inputs'].pop('e0')
    s['bound_plan'] = dict(frame_instance='u_f_7L01')
    with pytest.raises(AssertionError) as e:
        R.station_x_edges(s, 'e4')
    assert 'u_f_7L01' in str(e.value) and "'e4'" in str(e.value) and '-2' in str(e.value)
    s['station_inputs']['e4']['added_edges'] = [7]
    assert R.station_x_edges(s, 'e4') == 7


def test_unequal_halves_are_refused():
    with pytest.raises(AssertionError, match='unaligned x calendar'):
        R.station_x_edges(sched(5, 5, equal=False), 'e0')


def test_go_against_cfg_is_refused():
    with pytest.raises(AssertionError, match='go and cfg'):
        R.station_x_edges(sched(5, 5, cfg=6), 'e0')


def bf(meta, d492, xa, xb, go=9):
    return dict(x0={'cf.xa': [xa]}, x1={'cf.xb': [xb]}, xb_data={'cf.x2': [d492], 'cf.xa': [xa], 'cf.xb': [xb]},
                xb_meta={'cf.x2': [meta]}, go={'cf.cc': [go]}, cfg={'cf.cc': [go]}, f_prog={'cf.cc': [go]})


def test_bf_word_in_step_passes():
    assert A.bf_input_faults(bf(9, 9, 9, 9)) == []
    assert A.bf_input_faults(bf(8, 8, 8, 8)) == []            # one edge early: go_bf is stable when go samples it


@pytest.mark.parametrize('x', [7, 6])
def test_bf_word_more_than_one_edge_before_go_is_a_fault(x):
    f = A.bf_input_faults(bf(x, x, x, x))
    assert len(f) == 1 and f'{9 - x} edges before go' in f[0]


def test_bf_word_later_than_go_is_a_fault():
    f = A.bf_input_faults(bf(10, 10, 10, 10))
    assert len(f) == 1 and '1 edges after go' in f[0]


# u_f_0L02 e4 and e13, col_h9 r2 e13 (the 492 bits alone), one xa/xb half alone
@pytest.mark.parametrize('p', [(11, 11, 13, 13), (60, 61, 62, 62), (9, 10, 9, 9), (9, 9, 9, 10)])
def test_torn_bf_word_is_a_fault(p):
    assert A.bf_input_faults(bf(*p))


def test_bf_phase_refuses_torn_or_untraced_frames():
    import xs_bf as X
    good = dict(bf_inputs=dict(e4=dict(edges={}, faults=[])))
    bad = dict(bf_inputs=dict(e4=dict(edges={}, faults=[]), e13=dict(edges={}, faults=A.bf_input_faults(bf(60, 61, 62, 62)))))
    X.refuse_torn_bf_word(good, 'asb_x', 'u_f_x')
    with pytest.raises(ValueError, match='torn at u_f_0L02: e13'):
        X.refuse_torn_bf_word(bad, 'asb_x', 'u_f_0L02')
    with pytest.raises(ValueError, match='no traced BF inputs'):
        X.refuse_torn_bf_word({}, 'asb_nx', 'u_f_0L02')
    X.refuse_torn_bf_word({}, 'lp')                            # the flat landed frame is not a die composition


def test_extractor_reads_every_bf_pin():
    pins = dict(x0=['cf.xa'], x1=['cf.xb'], xb_data=['cf.x2', 'cf.xa', 'cf.xb'], xb_meta=['cf.x2'], go=['cf.cc'], cfg=['cf.cc'],
                f_prog=['cf.cc'])
    con, labels, b = {}, {}, 10
    for p, src in pins.items():
        con[p] = []
        for s in src:
            con[p].append(b); labels[b] = {(s, 7 if (p, s) != ('xb_data', 'cf.x2') else 8)}; b += 1
    A.RD_NET.clear(); A.RD_PIN.clear()
    e = A.bf_input_edges(dict(u=dict(connections=con)), labels, 'u')
    assert e['xb_data'] == {'cf.x2': [8], 'cf.xa': [7], 'cf.xb': [7]} and e['xb_meta'] == {'cf.x2': [7]}
    f = A.bf_input_faults(e)
    assert len(f) == 2 and 'different edges' in f[0] and 'after go' in f[1]


def dated():
    path = dict(source='cf.xa', flat_link_edges=5, added_edges=6)
    s = dict(station_inputs=dict(e0=dict(inputs=dict(xs_v=dict(paths=[path])), added_edges=[6],
                                         control=dict(go=dict(added_edges=5), cfg_v=dict(added_edges=5)))),
             bf_inputs=dict(e4=dict(edges=bf(12, 12, 12, 12, go=13), faults=[])))
    d = dict(schema='opentallas.s81.frame_element_dates.v1', frames=dict(u_f_x=dict(elements=dict(e0=dict(x=11, go=10),
                                                                                              e4=dict(x=12, go=13)))))
    return s, d


def test_traced_frame_equals_the_decided_dates():
    assert A.element_date_faults(*dated(), 'u_f_x') == []


@pytest.mark.parametrize('e,k', [('e0', 'x'), ('e0', 'go'), ('e4', 'x'), ('e4', 'go')])
def test_one_edge_off_the_decided_date_is_a_fault(e, k):
    s, d = dated()
    d['frames']['u_f_x']['elements'][e][k] += 1
    f = A.element_date_faults(s, d, 'u_f_x')
    assert len(f) == 1 and f[0].startswith(f'ELEMENT_DATES {e} ')


def test_dates_of_another_frame_schema_or_element_set_are_refused():
    s, d = dated()
    assert A.element_date_faults(s, d, 'u_f_y') and A.element_date_faults(s, dict(d, schema='x'), 'u_f_x')
    del s['bf_inputs']['e4']
    assert A.element_date_faults(s, d, 'u_f_x') == ['ELEMENT_DATES e4 only in the file']


# ---- a phase whose partial sums meet in the return tree of an as-built frame has no programme
def plan_stub(monkeypatch, faults):
    monkeypatch.setattr(R, 'plan_phase', lambda *a, **k: dict(assign_slots=[], faults=faults, ret_words=1, ret=[], emission={}))


@pytest.mark.parametrize('faults,iters,master,stops', [(11, 10, 'col_h10_l4_lp_asb_x', True), (0, 10, 'col_h10_l4_lp_asb_x', False),
                                                       (11, 0, 'col_h10_l4_lp_asb_x', False), (11, 10, 'col_h10_l4_lp', False)])
def test_matrix_phase_with_return_collisions_stops(monkeypatch, faults, iters, master, stops):
    from types import SimpleNamespace
    import xs_place as X
    plan_stub(monkeypatch, faults)
    monkeypatch.setattr(X.LX, 'source_frame_schedule', lambda *a: None)
    mat = SimpleNamespace(name='wq_a', fmt='fp8', K=2048)
    run = lambda: X.phase_plan(master, 0o2222, [0, 2, 3, 4], 0, mat, None, 4, iters, frame_instance='u_f_0R01')
    if stops:
        with pytest.raises(ValueError, match='return tree collision at u_f_0R01: wq_a'):
            run()
    else:
        assert run()['faults'] == faults


def test_aproj_phase_with_return_collisions_stops(monkeypatch):
    from types import SimpleNamespace
    import frame_bench as B
    import lower_xs as L
    plan_stub(monkeypatch, 11)
    monkeypatch.setattr(L, 'source_frame_schedule', lambda *a: None)
    monkeypatch.setattr(L, 'frame_cohort', lambda *a: None)
    monkeypatch.setattr(B, 'frame_pairs', lambda m: ([0, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14], [1, 5, 10, 15]))
    with pytest.raises(ValueError, match='return tree collision at u_f_0R01: attn.a_proj has 11 faults'):
        L.frame_programme('col_h10_l4_lp_asb_x', 0o2222, [SimpleNamespace(K=2048)], None, frame_instance='u_f_0R01')


def test_aproj_takes_another_ten_elements_when_the_usual_three_choices_collide(monkeypatch):
    from types import SimpleNamespace
    import frame_bench as B
    import lower_xs as L
    q, tried = [0, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14], []

    class Found(Exception):
        pass

    def plan(master, cand, *a, **k):          # u_f_0R01: elements 6 and 7 collide
        tried.append(cand)
        return dict(assign_slots=[], faults=11 if {6, 7} & set(cand) else 0, ret_words=1, ret=[], emission={})
    monkeypatch.setattr(R, 'plan_phase', plan)
    monkeypatch.setattr(L, 'source_frame_schedule', lambda *a: None)
    monkeypatch.setattr(L, 'frame_cohort', lambda *a: None)
    monkeypatch.setattr(B, 'frame_pairs', lambda m: (q, [1, 5, 10, 15]))
    monkeypatch.setattr(L, 'refuse_faulty_return_plan', lambda *a: (_ for _ in ()).throw(Found(a[3]['faults'])))
    with pytest.raises(Found, match='^0$'):
        L.frame_programme('col_h10_l4_lp_asb_x', 0o2222, [SimpleNamespace(K=2048)], None, frame_instance='u_f_0R01')
    assert tried[-1] == [0, 2, 3, 4, 8, 9, 11, 12, 13, 14] and len(tried) > 3 and tried[:3] == [q[:10], q[2:], q[1:11]]


def test_bf_phase_with_return_collisions_stops(monkeypatch):
    import xs_bf as X
    monkeypatch.setattr(X, 'frame_topology', lambda *a: {})
    monkeypatch.setattr(R, 'compose', lambda *a: ([], []))
    fits = {'1': dict(descriptor={})}
    meas = dict(pv={'e1w.r': [1], 'e1e.r': [1]}, fits=fits, bf_col_form=__import__('bf_col_form').form())
    run = lambda: X.bf_plan('col_h10', [1], [[0], [0]], 0, 1, meas, [0], frame='asb_x', frame_instance='u_f_0R01')
    monkeypatch.setattr(R, 'nfaults', lambda rep: 0)
    assert run()['faults'] == 0
    monkeypatch.setattr(R, 'nfaults', lambda rep: 2)
    with pytest.raises(ValueError, match='u_f_0R01: BF phase has 2 faults'):
        run()


# two BF pairs whose words meet at the root unless the second one starts later (real return calculation)
def _bf_two(monkeypatch, link_b):
    import xs_bf as X
    leaf = lambda a, la, b, lb: dict(a=a, b=b, link_a=la, link_b=lb)
    topo = dict(root='n2', root_link=0, win=2, rst=1, cf=2, r1_skew=True,
                nodes=dict(n0=leaf('e1w.r', 1, 'e1e.r', 9), n1=leaf('e5w.r', link_b, 'e5e.r', link_b + 8), n2=leaf('n0', 1, 'n1', 1)))
    monkeypatch.setattr(X, 'frame_topology', lambda *a: topo)
    meas = dict(pv={k: [320] for k in ('e1w.r', 'e1e.r', 'e5w.r', 'e5e.r')}, bf_col_form=__import__('bf_col_form').form(),
                fits={p: dict(descriptor=dict(off=4)) for p in ('1', '5')})
    return X.bf_plan('col_h10', [1, 5], [[1.0], [2.0], [3.0], [4.0]], 0, 1, meas, [0, 0], frame='asb_x', frame_instance='u_f_t')


def test_bf_column_starts_later_when_its_words_would_collide(monkeypatch):
    free, hit = _bf_two(monkeypatch, 5), _bf_two(monkeypatch, 1)
    assert free['faults'] == 0 and 'start_shift' not in free and [d['off'] for d in free['desc'].values()] == [4, 4]
    s = hit['start_shift']
    assert hit['faults'] == 0 and hit['ret_words'] == 4 and any(s.values())
    assert {p: d['off'] - 4 for p, d in hit['desc'].items()} == s          # programme and calendar move together
    assert [w for w in hit['emission']['leaves']['e5w.r']] == [320 + s['5']] and hit['emission']['leaves']['e1w.r'] == [320 + s['1']]


def test_bf_start_shifts_try_the_smallest_delay_first():
    import xs_bf as X
    v = X.bf_start_shifts(3)
    assert len(v) == 8 ** 3 - 1 and v[:3] == [(0, 0, 1), (0, 1, 0), (1, 0, 0)] and v[-1] == (7, 7, 7)


@pytest.mark.parametrize('pin', ['go', 'cfg', 'f_prog'])
def test_bf_command_pins_on_different_edges_are_a_fault(pin):
    f = A.bf_input_faults(dict(bf(9, 9, 9, 9), **{pin: {'cf.cc': [10]}}))
    assert any('go / cfg / f_prog arrive in different edges [9, 10]' in m for m in f)


def test_frame_topology_refuses_a_schedule_with_a_torn_word(monkeypatch, tmp_path):
    import json

    import lower_xs
    import xs_bf as X
    p = tmp_path / 's.json'
    monkeypatch.setattr(lower_xs, 'source_frame_schedule', lambda *a: p)
    sch = dict(source_sha256={}, topology=dict(master='col_h9'), bf_inputs=dict(e4=dict(edges={}, faults=[])))
    p.write_text(json.dumps(sch))
    assert X.frame_topology('col_h9', 'asb_x', 'u_f_t') == dict(master='col_h9')
    sch['bf_inputs']['e4']['faults'] = A.bf_input_faults(bf(60, 61, 62, 62))
    p.write_text(json.dumps(sch))
    with pytest.raises(ValueError, match='torn at u_f_t: e4'):
        X.frame_topology('col_h9', 'asb_x', 'u_f_t')
    del sch['bf_inputs']
    p.write_text(json.dumps(sch))
    with pytest.raises(ValueError, match='no traced BF inputs'):
        X.frame_topology('col_h9', 'asb_x', 'u_f_t')


def test_a_difference_from_the_decided_dates_fails_the_extraction():
    """main() needs a bound die, so its verdict is read from the source: the differences go into the list that decides PASS"""
    import ast
    import inspect
    m = ast.parse(inspect.getsource(A.main)).body[0]
    add = [n for n in ast.walk(m) if isinstance(n, ast.AugAssign) and getattr(n.target, 'id', '') == 'fails'
           and isinstance(n.value, ast.Call) and getattr(n.value.func, 'id', '') == 'element_date_faults']
    assert len(add) == 1
    verdict = [n.lineno for n in ast.walk(m) if isinstance(n, ast.Name) and n.id == 'fails' and isinstance(n.ctx, ast.Load)]
    assert max(verdict) > add[0].lineno
    assert not [n for n in ast.walk(m) if isinstance(n, ast.Assign) and n.lineno > add[0].lineno
                and any(getattr(t, 'id', '') == 'fails' for t in n.targets)]
