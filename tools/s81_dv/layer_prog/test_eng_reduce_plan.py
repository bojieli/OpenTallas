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
