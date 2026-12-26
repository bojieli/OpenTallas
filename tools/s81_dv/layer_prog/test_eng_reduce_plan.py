"""Engram REDUCE dates of all 16 slices: the partials of a slice meet, no two beats of a tier share an edge, else a stop."""
import copy

import pytest

import leaf_transport as T
import test_leaf_transport as R


def table(params=None):
    rows = R.report()['leaves']
    for r in rows:       # slices with different ways, as a bound plan has them
        r['xr_command_to_leaf_boundary_edges'] += (r['sid'] * 7 * (r['leaf'] + 1)) % 53
        r['vn_b_partial_to_xr_input_edges'] += (r['sid'] * 5 + 13 * r['leaf']) % 41
    rep = dict(R.report(), leaves=rows)
    ctl = {n: 60 + 19 * abs(int(n[4]) - 4) + 5 * (int(n[4]) > 4) for n in T.slices(rep)}      # the line leaves column 4 both ways
    return T.summary(rep, params or {n: '' for n in T.slices(rep)}, ctl)


def test_all_slices_meet_and_no_edge_is_shared():
    tab = table()
    beats = T.eng_reduce_plan(tab, 1000)
    assert {b['slice'] for b in beats} == set(tab) and len(tab) == 16
    assert len({(b['tier'], b['issue']) for b in beats}) == len(beats)
    done = T.eng_check(tab, beats)
    assert 0 < max(done.values()) - min(done.values()) <= T.ENG_SHIFT_MAX      # > 0: without shifts this table collides
    with pytest.raises(ValueError, match='no slice shifts'):
        T.eng_reduce_plan(tab, 1000, limit=0)


def test_a_missed_meeting_stops():
    tab = table()
    beats = T.eng_reduce_plan(tab, 1000)
    late = copy.deepcopy(tab)
    late['u_s_3N']['eng_in'][2] += 1                         # one more station inside a leaf than the dates know
    with pytest.raises(ValueError, match='u_s_3N miss each other'):
        T.eng_check(late, beats)
    with pytest.raises(ValueError, match='not all five'):
        T.eng_check(tab, beats[1:])
    with pytest.raises(ValueError, match='commanded twice'):
        T.eng_check(tab, beats + [dict(beats[0], issue=5000)])


def test_two_slices_on_one_edge_stop():
    tab = table()
    beats = T.eng_reduce_plan(tab, 1000)
    a = beats[0]
    move = [b for b in beats if b['tier'] == a['tier'] and b['slice'] != a['slice']][0]
    d = a['issue'] - move['issue']
    bad = [dict(b, issue=b['issue'] + d) if b['slice'] == move['slice'] else b for b in beats]
    with pytest.raises(ValueError, match='share edge'):
        T.eng_check(tab, bad)


def test_inner_stations_move_the_leaf_earlier():
    p = {n: '' for n in table()}
    p['u_s_3N'] = ".LF_CS_PVS_D(20'h00100), .LF_CS_VSP_D(20'h00100), .LF_CS_VER_D(20'h00100)"
    a, b = table(), table(p)
    issue = lambda t: {k: x['issue'] for x in T.eng_reduce_plan(t, 0) if x['slice'] == 'u_s_3N' for k in range(5) if x['mask'] >> k & 1}  # noqa: E731
    x, y = issue(a), issue(b)
    assert (y[2] - y[0]) - (x[2] - x[0]) == -4               # 2 PVS + VSP + VER


def test_taken_line_edges_are_kept_free():
    tab = table()
    used = {b['issue'] for b in T.eng_reduce_plan(tab, 1000) if b['tier'] == 'N'}
    e = min(used)
    assert e not in {b['issue'] for b in T.eng_reduce_plan(tab, 1000, {'N': {e}}) if b['tier'] == 'N'}


def lone(tab, sl, avoid=()):
    """what the compile of one slice writes, for a table of all slices"""
    import json
    import types

    import lower_vs as L
    die = types.SimpleNamespace(slices=lambda: {n: dict(sid=s['sid'], params='') for n, s in tab.items()})
    layer = sorted(json.loads((L.ROOT / 'results/arch/s81_dv_1016/eng/kv_rowmap.json').read_text())['layers'])[0]
    ctx = dict(layer=layer, slice=sl, leaf_route_summary=tab, line_avoid={sl[-1]: frozenset(avoid)})
    r = L.lower(die, dict(op='eng.dot', start=1000, end=1100, id='x'), ctx)
    assert [(b['issue'], b['mask']) for b in r['eng_reduce']['beats']] == [
        (x['issue'], int(x['what'].split()[-1], 2)) for x in r['rows'] if 'REDUCE' in x['what']]
    return r['eng_reduce']


def test_slices_compiled_one_by_one_give_the_common_plan():
    tab = table()
    recs = [lone(tab, n) for n in tab]
    want = {(b['slice'], b['issue'], b['mask']) for b in T.eng_reduce_plan(tab, 1000)}
    assert {(b['slice'], b['issue'], b['mask']) for r in recs for b in r['beats']} == want
    assert len(set(T.eng_join(recs).values())) > 1
    with pytest.raises(ValueError, match='15 slices given'):
        T.eng_join(recs[1:])
    with pytest.raises(ValueError, match='given twice'):
        T.eng_join(recs + recs[:1])


def test_slices_with_different_reserved_edges_are_stopped_by_the_join():
    tab = table()
    base = {n: lone(tab, n) for n in tab}
    hit = 0
    for n in tab:                                    # one slice alone saw a collision on its first beat and moves away
        try:
            r = lone(tab, n, {base[n]['beats'][0]['issue']})
        except ValueError:
            continue
        try:
            T.eng_join([r if m == n else base[m] for m in tab])
        except ValueError as e:
            assert 'share edge' in str(e)
            hit += 1
    assert hit


def test_the_compile_of_a_slice_checks_its_own_meeting():
    tab = table()
    tab['u_s_3N'] = dict(tab['u_s_3N'], eng_ctls=[(0, 31)])          # one beat for five leaves of different ways
    with pytest.raises(ValueError, match='miss each other'):
        lone(tab, 'u_s_3N')


def test_compile_layer_gives_the_real_table(tmp_path, monkeypatch):
    """compile_layer: leaf ways from the report, line lengths from ctl_path, and the check sees that table"""
    import json
    import types

    import dv_layer_compile as D
    seen = []

    class Stop(Exception):
        pass

    def check(routes, bound):
        seen.append(routes)
        raise Stop
    rep = R.report()
    (tmp_path / 'r.json').write_text(json.dumps(rep))
    names = T.slices(rep)
    die = types.SimpleNamespace(timing_contract={}, die_source={}, slices=lambda: {n: dict(sid=i, params='') for i, n in enumerate(names)})
    monkeypatch.setattr(D, 'Die', lambda *a, **k: die)
    monkeypatch.setattr(D, 'xfin_added', lambda *a: (0, 0))
    monkeypatch.setattr(D, 'layer_schedule', lambda *a, **k: dict(ops=[]))
    monkeypatch.setattr(D, 'Prog', lambda d: types.SimpleNamespace())
    monkeypatch.setattr(D, 'family_lowerings', lambda: [])
    monkeypatch.setattr(D, 'ctl_path', lambda d, n: dict(edges=30.5 + int(n[4])))
    monkeypatch.setattr(D, 'check_leaf_routes', check)
    for v in ('OT_S81_SELECTED_SOURCE_ROOT', 'OT_S81_FRAME_BOUND_PLAN'):
        monkeypatch.setenv(v, '')
    with pytest.raises(Stop):
        D.compile_layer('L0', tmp_path / 'out', tmp_path, leaf_routes=str(tmp_path / 'r.json'))
    assert seen[0] == T.summary(rep, {n: '' for n in names}, {n: 31 + int(n[4]) for n in names})


def test_the_vs_plan_waits_for_the_stations_inside_a_leaf(monkeypatch):
    """plan(): an op behind stations ends later on that leaf, and the next op of the leaf waits for it"""
    import types

    import lower_vs as L
    monkeypatch.setattr(L, 'gu_weights_vo_edge', lambda sched: (None, None))
    sched = dict(ops=[dict(op='attn.q_rope', start=100, end=101), dict(op='attn.z_quant', start=101, end=102)])

    def leaves(params):
        die = types.SimpleNamespace(slices=lambda: {'u_s_0S': dict(sid=0, params=params)})
        p = L.plan(die, sched, 'u_s_0S')
        return p['attn.q_rope']['leaves'], p['attn.z_quant']['leaves']
    q0, z0 = leaves('')
    q1, z1 = leaves(".LF_CS_PVS_D(20'h00300), .LF_CS_VSP_D(20'h00200)")
    assert {k: q1[k]['end'] - q0[k]['end'] for k in q0} == {0: 0, 1: 0, 2: 10, 3: 0, 4: 0}
    assert z1[2]['cmd'] >= q1[2]['end'] + L.GUARD and z1[2]['cmd'] - z0[2]['cmd'] == 10
