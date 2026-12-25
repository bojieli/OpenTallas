"""The leaf waits through the whole layer compiler (dv_layer_compile.compile_layer), one slice, arrivals of the tree's own plan."""
import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
os.environ.setdefault('OT_S81_SELECTED_DEFINES', 'none')
import dv_layer_compile as C  # noqa: E402
import test_leaf_wait as T  # noqa: E402


def build(tmp_path, monkeypatch, bits=7, sha=None, define=True, cmd=None):
    tree = C.die_tree()
    d = T.doc()
    d['plan_sha256'] = sha or C.sha256(tree / 'results/arch/s81_dv_1016/p4l/plan.json')
    for s in d['slices'].values():
        s['rb_wait_bits'] = bits
        s['cmd_to_router'] = cmd or s['cmd_to_router']
    f = tmp_path / 'arrivals.json'
    f.write_text(json.dumps(d))
    monkeypatch.setenv('OT_S81_SLICE_ARRIVALS', str(f))
    monkeypatch.setattr(C, 'SELECTED_DEFINES', ('OT_S81SL_RBWAIT',) if define else ())
    out = tmp_path / 'out'
    out.mkdir()
    r = C.compile_layer('L0', out, tree, 's_0S')
    rows = [x for j in json.loads((out / 'prog/calendar.json').read_text())['job'] for x in j['rows']]
    return r['smoke']['leaf_waits'], rows


def test_waits_reach_the_programme(tmp_path, monkeypatch):
    w, _ = build(tmp_path, monkeypatch)
    assert w['status'] == 'SOLVED' and any(w['waits']['u_s_0S'])


def test_vs_commands_are_spread(tmp_path, monkeypatch):
    _, rows = build(tmp_path, monkeypatch, cmd=[40, 35, 30, 25, 20])
    at = sorted(x['issue'] for x in rows if 'attn.z_quant QB' in str(x.get('what')))
    assert len(at) == 5 and min(b - a for a, b in zip(at, at[1:])) >= 6


def test_unspread_vs_commands_stop(tmp_path, monkeypatch):
    LW = sys.modules['leaf_wait']
    monkeypatch.setattr(LW, 'vs_offsets', lambda sl, avoid, first, leaves: {k: first + i for i, k in enumerate(leaves)})
    with pytest.raises(ValueError, match='two leaves meet at the slice router'):
        build(tmp_path, monkeypatch, cmd=[40, 35, 30, 25, 20])


@pytest.mark.parametrize('kw,why', [(dict(sha='f' * 64), 'arrivals were counted on plan'),
                                    (dict(define=False), 'not in the selected define list')])
def test_wrong_inputs_stop(tmp_path, monkeypatch, kw, why):
    with pytest.raises(ValueError, match=why):
        build(tmp_path, monkeypatch, **kw)


def test_mode_command_before_the_vector_has_left_stops(tmp_path, monkeypatch):
    """the wait delays the norm of a leaf, the next command does not move: with a slower norm the QB meets it"""
    w, _ = build(tmp_path, monkeypatch)
    y0 = C.BEAT['rstd_to_y0']
    monkeypatch.setitem(C.BEAT, 'rstd_to_y0', y0 + 6500)
    (tmp_path / 'b').mkdir()
    with pytest.raises(ValueError, match='sets the u_vq mode'):
        build(tmp_path / 'b', monkeypatch)


def test_a_norm_that_is_not_lowered_stops_a_bound_programme():
    ops = [dict(op='attn.quant'), dict(op='ffn.quant'), dict(op='ffn.up')]
    assert C.norms_without_date(ops, 'attn', bound=False) == ['ffn.quant']
    with pytest.raises(ValueError, match='ffn.quant'):
        C.norms_without_date(ops, 'attn', bound=True)
    assert C.norms_without_date(ops[:1], 'attn', bound=True) == []


def test_layer_records_its_open_norm(tmp_path, monkeypatch):
    tree = C.die_tree()
    monkeypatch.setenv('OT_S81_SLICE_ARRIVALS', 'none')
    out = tmp_path / 'out'
    out.mkdir()
    r = C.compile_layer('L0', out, tree, 's_0S')
    assert r['smoke']['vq_mode']['norms_without_date'] == ['ffn.quant'] and r['smoke']['vq_mode']['layer_change'] == 'UNKNOWN'


def test_start_edge_holds_the_slices_own_delay(tmp_path, monkeypatch):
    """finish_to_rb of the arrivals moves the start edge by exactly as much"""
    at, d = {}, T.doc()
    for x in (30, 71):
        for s in d['slices'].values():
            s['finish_to_rb'] = x
        monkeypatch.setattr(T, 'doc', lambda d=d: json.loads(json.dumps(d)))
        (tmp_path / str(x)).mkdir()
        w, _ = build(tmp_path / str(x), monkeypatch)
        at[x] = w['rb_edge']['u_s_0S']
        assert at[x] == w['finish_edge']['u_s_0S'] + x
    assert at[71] - at[30] == 41


@pytest.fixture
def mode_args(tmp_path, monkeypatch):
    """the arguments of the real mode check, taken from one compiled layer"""
    got, real = [], C.vq_mode_check
    monkeypatch.setattr(C, 'vq_mode_check', lambda *a: got.append(a) or real(*a))
    build(tmp_path, monkeypatch)
    monkeypatch.setattr(C, 'vq_mode_check', real)
    return got[0]


def test_mode_check_counts_the_waits(mode_args):
    die, prog, sub, w = mode_args
    C.vq_mode_check(die, prog, sub, w)
    late = dict(w, waits={n: [x + 6500 for x in v] for n, v in w['waits'].items()})
    with pytest.raises(ValueError, match='sets the u_vq mode'):
        C.vq_mode_check(die, prog, sub, late)
    with pytest.raises(ValueError, match='solved waits without waits'):
        C.vq_mode_check(die, prog, sub, {k: v for k, v in w.items() if k != 'waits'})


def test_command_after_a_norm_without_a_date_stops(mode_args):
    die, prog, sub, w = mode_args
    other = 'u_s_7N'
    f = ('rb_edge', 'waits', 'finish_edge', 'finish_to_rb', 'rb_after_cmd')
    moved = dict(w, **{k: {other: w[k]['u_s_0S']} for k in f})          # the date belongs to another slice, this one's norm has none
    with pytest.raises(ValueError, match='follows a norm whose end is not known'):
        C.vq_mode_check(die, prog, dict(sub, slice=other), moved)


def test_none_is_refused_for_a_bound_plan(monkeypatch):
    monkeypatch.setenv('OT_S81_SLICE_ARRIVALS', 'none')
    assert C.norm_leaf_waits(None, None, None, None, False)['status'] == 'NONE'
    with pytest.raises(ValueError, match='needs the arrivals of that plan'):
        C.norm_leaf_waits(None, None, None, None, False, bound=True)


def test_arrivals_with_exchanged_sids_stop(tmp_path, monkeypatch):
    d = T.doc()
    a, b = d['slices'][T.name(0, 'S')], d['slices'][T.name(0, 'N')]
    a['sid'], b['sid'] = b['sid'], a['sid']
    monkeypatch.setattr(T, 'doc', lambda: json.loads(json.dumps(d)))
    with pytest.raises(ValueError, match='another sid'):
        build(tmp_path, monkeypatch)
