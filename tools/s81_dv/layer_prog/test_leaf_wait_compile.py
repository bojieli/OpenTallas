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


def test_layer_without_a_priced_norm_is_checked_too(tmp_path, monkeypatch):
    seen, check = [], C.vq_mode_check
    monkeypatch.setattr(C, 'vq_mode_check', lambda die, prog, sub, w: seen.append(sub) or check(die, prog, sub, w))
    out = tmp_path / 'out'
    out.mkdir()
    r = C.compile_layer('head', out, C.die_tree(), 's_0S')
    assert r['smoke'] is None and seen[-1] is None and r['vq_mode']['layer_change'] == 'UNKNOWN'
    assert json.loads((out / 'schedule.json').read_text())['vq_mode'] == r['vq_mode']


def test_bound_programme_needs_the_leaf_depths():
    with pytest.raises(ValueError, match='needs --leaf-routes'):
        C.check_leaf_routes(None, True)
    C.check_leaf_routes(None, False)
    C.check_leaf_routes({}, True)


def routes(tmp_path, dn, up):
    import test_leaf_transport as R
    rows = [R.route(f'u_s_{i // 2}{"SN"[i % 2]}', i, k, dn[k], up[k], 4 - k) for i in range(16) for k in range(5)]
    f = tmp_path / 'routes.json'
    f.write_text(json.dumps(dict(R.report(), leaves=rows)))
    return f


def norm_edges(tmp_path, monkeypatch, dn, up):
    monkeypatch.setenv('OT_S81_SLICE_ARRIVALS', 'none')
    out = tmp_path / 'out'
    out.mkdir()
    r = C.compile_layer('L0', out, C.die_tree(), 's_0S', leaf_routes=None if dn is None else str(routes(tmp_path, dn, up)))
    e = json.loads((out / 'schedule.json').read_text())
    return r['smoke'], e


def test_norm_commands_take_the_lane_depths(tmp_path, monkeypatch):
    dn, up = [13, 15, 24, 21, 24], [8, 13, 20, 22, 28]
    s, _ = norm_edges(tmp_path, monkeypatch, dn, up)
    arrive = {s['normr_issue'][k] + dn[k] + up[k] + 4 - k for k in range(5)}
    assert len(arrive) == 1 and s['normr_issue'] != sorted(s['normr_issue'])
    x = C.XFIN['collector'] + C.BEAT['go_to_partial_normr'] + s['ctl_latency']['edges']
    assert s['last_partial'] == arrive.pop() + x


def test_equal_lanes_keep_the_old_order(tmp_path, monkeypatch):
    s, _ = norm_edges(tmp_path, monkeypatch, [4] * 5, [4] * 5)
    assert [i - s['normr_issue'][0] for i in s['normr_issue']] == [0, 1, 2, 3, 4]


def test_two_norm_commands_on_one_edge_stop(tmp_path, monkeypatch):
    with pytest.raises(ValueError, match=r'leaves .*0, 3.* fall on one edge'):
        norm_edges(tmp_path, monkeypatch, [13, 15, 24, 16, 24], [8, 13, 20, 8, 28])


def test_a_bound_layer_without_a_priced_norm_stops(monkeypatch):
    monkeypatch.setattr(C, 'vq_mode_check', lambda *a: {})
    ops = [dict(op='attn.quant')]
    assert C.vq_layer_record(None, None, None, ops, False)['norms_without_date'] == ['attn.quant']
    with pytest.raises(ValueError, match='attn.quant'):
        C.vq_layer_record(None, None, None, ops, True)
    assert C.vq_layer_record(None, None, dict(op='attn.quant', leaf_waits={}), ops, True)['norms_without_date'] == []


def test_edges_for_the_next_layer(tmp_path, monkeypatch):
    monkeypatch.setenv('OT_S81_SLICE_ARRIVALS', 'none')
    out = tmp_path / 'out'
    out.mkdir()
    r = C.compile_layer('L0', out, C.die_tree(), 's_0S')
    e = r['vq_mode']['edges']
    assert len(e) == r['vq_mode']['leaves'] > 0
    assert all(v['free'] is None or v['free'] > v['first'] for v in e.values()) and any(v['free'] for v in e.values())


def test_bound_control_mode_uses_the_leaf_depths(tmp_path, monkeypatch):
    from layer_prog import bound_control as B
    seen = {}
    monkeypatch.setattr(B, 'compile_control', lambda **k: seen.update(k) or 0)
    x = [w for n in ('bound', 'bound-inventory', 'bound-local-timing', 'bound-source-root', 'bound-asbuilt-manifest', 'native-entry-program')
         for w in (f'--{n}', 'x')]
    monkeypatch.setattr(sys, 'argv', ['c', '--layer', 'L0', '--out', str(tmp_path / 'o'), '--bound-control-only', '--retime-native-entry',
                                      '--leaf-routes', 'r.json', *x])
    with pytest.raises(SystemExit) as e:
        C.main()
    assert e.value.code == 0 and seen['leaf_routes'] == 'r.json'


def test_bound_control_refuses_norm_commands_without_leaf_depths(tmp_path):
    from layer_prog import bound_control as B
    with pytest.raises(ValueError, match='need --leaf-routes'):
        B.compile_control(layer='L0', out=tmp_path / 'o', bound='x', inventory='x', timing='x', source_root='x', asbuilt_manifest='x', entry_program='x')
