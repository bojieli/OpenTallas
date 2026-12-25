"""The finish-core go limits between programmes: file, chain check, and the file as the layer compiler writes it."""
import json

import pytest

import dv_layer_compile as D
from layer_prog import xfin_limits as L

NAMES = ('u_s_0N', 'u_s_0S')
INPUTS = dict(die_v_sha256='d', bound_plan_sha256='p', arrivals_sha256='a', defines=['OT_S81DV_XF_FLV5'], leaf_waits_sha256='w')


def go(first, last, limit):
    return dict(first_go=first, first_mode='NORM', last_go=last, last_mode='ENG', next_go_not_before=limit)


def layer(tmp_path, name, slices, edit=lambda d: None, **kw):
    """a compiled layer with one programme per entry of slices"""
    out = tmp_path / name
    (out / 'prog').mkdir(parents=True)
    (out / L.SCHEDULE).write_text(name)
    d = dict(schema=L.SCHEMA, layer=name, prog_sha=L.sha256(out / L.SCHEDULE), inputs=dict(INPUTS, **kw), not_lowered=[],
             programmes=[dict(index=k, count=len(slices), layer_cycle0=0, slices=dict({n: dict(none=L.NO_GO) for n in NAMES}, **s))
                         for k, s in enumerate(slices)])
    edit(d)
    (out / L.FILE).write_text(json.dumps(d))
    return L.load(out)


def test_first_go_of_the_next_programme(tmp_path):
    a = layer(tmp_path, 'a', [dict(u_s_0N=go(100, 900, 1500))])
    b = layer(tmp_path, 'b', [dict(u_s_0N=go(40, 40, 600))])
    assert L.check_chain(a + b, [1460]) == dict(u_s_0N=600)
    with pytest.raises(ValueError, match='go at 40 can come 1 cycles too early after the last finish-core go of a a programme 1/1'):
        L.check_chain(a + b, [1459])
    c = layer(tmp_path, 'c', [dict(u_s_0S=go(0, 0, 600))])                      # another slice: free
    assert L.check_chain(a + c, [10]) == dict(u_s_0N=1490, u_s_0S=600)


def test_a_programme_without_a_go_hands_the_limit_on(tmp_path):
    a = layer(tmp_path, 'a', [dict(u_s_0N=go(100, 900, 1500))])
    quiet = layer(tmp_path, 'q', [{}, {}])
    b = layer(tmp_path, 'b', [dict(u_s_0N=go(40, 40, 600))])
    L.check_chain(a + quiet + b, [1000, 200, 260])
    with pytest.raises(ValueError, match='1 cycles too early after the last finish-core go of a a'):
        L.check_chain(a + quiet + b, [1000, 200, 259])
    assert L.check_chain(a + quiet, [1000, 200]) == dict(u_s_0N=300)


def test_the_later_programme_sets_the_limit(tmp_path):
    a, b, c = (layer(tmp_path, n, [dict(u_s_0N=v)]) for n, v in (('a', go(0, 900, 1500)), ('b', go(1500, 1500, 2100)), ('c', go(0, 0, 10))))
    L.check_chain(a + b + c, [0, 2100])
    with pytest.raises(ValueError, match='1 cycles too early after the last finish-core go of b'):
        L.check_chain(a + b + c, [0, 2099])


@pytest.mark.parametrize('off', [None, 12.5, '1460', True])
def test_unknown_start_stops(tmp_path, off):
    a, b = (layer(tmp_path, n, [{}]) for n in 'ab')                             # even when no go is in sight
    with pytest.raises(ValueError, match='earliest start unknown'):
        L.check_chain(a + b, [off])
    with pytest.raises(ValueError, match='1 offsets, 0 given'):
        L.check_chain(a + b, [])


@pytest.mark.parametrize('field', L.SAME)
def test_other_inputs_stop(tmp_path, field):
    a, b = layer(tmp_path, 'a', [{}]), layer(tmp_path, 'b', [{}], **{field: 'other'})
    with pytest.raises(ValueError, match=f'different {field}'):
        L.check_chain(a + b, [9999])


def test_leaf_waits_may_differ_and_slices_may_not(tmp_path):
    a, b = layer(tmp_path, 'a', [{}]), layer(tmp_path, 'b', [{}], leaf_waits_sha256='other')
    L.check_chain(a + b, [0])
    c = layer(tmp_path, 'c', [{}], lambda d: d['programmes'][0]['slices'].pop('u_s_0S'))
    with pytest.raises(ValueError, match=r"\['u_s_0S'\] are in one file only"):
        L.check_chain(a + c, [9999])


def put(v):
    return lambda d: d['programmes'][0]['slices'].update(u_s_0N=v)


@pytest.mark.parametrize('edit,why', [
    (put(go(5, 4, 9)), 'nor a reason'), (put(go(4, 9, 9)), 'nor a reason'),
    (put(None), 'nor a reason'), (put(dict(none='')), 'nor a reason'), (put(dict(go(1, 2, 3), next_go_not_before=None)), 'nor a reason'),
    (put({k: v for k, v in go(1, 2, 3).items() if k != 'next_go_not_before'}), 'nor a reason'),
    (lambda d: d.update(schema='x'), 'schema'), (lambda d: d.update(prog_sha='0'), 'made for another schedule.json'),
    (lambda d: d.update(not_lowered=['ffn.quant']), 'ffn.quant is not in the programme'),
    (lambda d: d['programmes'].pop(), 'programmes missing'), (lambda d: d.update(programmes=[]), 'programmes missing')])
def test_incomplete_or_old_file_stops(tmp_path, edit, why):
    with pytest.raises(ValueError, match=why):
        layer(tmp_path, 'a', [{}, {}], edit)


def test_goes_are_put_into_their_job(tmp_path):
    f = tmp_path / 's'; f.write_text('x')
    row = lambda c, lim, inst='u_s_0N', mode='NORM': dict(inst=inst, go=c, mode=mode, next_go_not_before=lim)
    jobs = [(100, {100, 195}), (300, {300, 390, 500})]
    d = L.document([row(200, 700), row(395, 900, mode='ENG'), row(505, 800)], NAMES, jobs, lambda i, c: c - 5, dict(INPUTS), 'L0', f)
    p, q = d['programmes']
    assert (p['index'], p['count'], p['layer_cycle0'], q['index'], q['layer_cycle0']) == (0, 2, 100, 1, 300)
    assert p['slices'] == dict(u_s_0N=dict(first_go=100, first_mode='NORM', last_go=100, last_mode='NORM', next_go_not_before=600), u_s_0S=dict(none=L.NO_GO))
    assert q['slices']['u_s_0N'] == dict(first_go=95, first_mode='ENG', last_go=205, last_mode='NORM', next_go_not_before=600)
    half = L.document([dict(inst='u_s_0N', go=200.5, mode='ENG', next_go_not_before=700.5)], NAMES, jobs, lambda i, c: 195, dict(INPUTS), 'L0', f)
    assert half['programmes'][0]['slices']['u_s_0N']['first_go'] == 100 and half['programmes'][0]['slices']['u_s_0N']['next_go_not_before'] == 601
    with pytest.raises(ValueError, match='issued by 0 jobs'):
        L.document([row(201, 700)], NAMES, jobs, lambda i, c: c - 5, dict(INPUTS), 'L0', f)
    with pytest.raises(ValueError, match='inputs'):
        L.document([], NAMES, jobs, None, dict(INPUTS, more=1), 'L0', f)


def test_the_compiler_writes_it(tmp_path, monkeypatch):
    monkeypatch.setenv('OT_S81_SLICE_ARRIVALS', 'none')
    out = tmp_path / 'out'
    D.compile_layer('L0', out, D.die_tree(), 's_0S')
    d = json.loads((out / L.FILE).read_text())
    assert d['not_lowered'] == ['ffn.quant'] and len(d['programmes'][0]['slices']) == 16
    with pytest.raises(ValueError, match='ffn.quant is not in the programme'):
        L.load(out)
    d['not_lowered'] = []; (out / L.FILE).write_text(json.dumps(d))             # look past the open norm
    progs = L.load(out)
    sch = json.loads((out / 'schedule.json').read_text())
    t0 = d['programmes'][0]['layer_cycle0']
    go = [e['cycle'] for e in sch['events'] if e['inst'] == 'u_s_0S' and e.get('dir') == 'in' and str(e.get('tag')).endswith('.XFIN_GO')]
    s = progs[0][2]['u_s_0S']
    assert len(go) == 1 and s['first_go'] == s['last_go'] == int(go[0]) - t0 and s['first_mode'] == 'NORM' and s['next_go_not_before'] > s['last_go']
    assert L.FILE in json.loads((out / 'manifest.json').read_text())['files']
    fits = s['next_go_not_before'] - s['first_go']
    one = [progs[0]]
    L.check_chain(one * 2, [fits])
    with pytest.raises(ValueError, match='1 cycles too early'):
        L.check_chain(one * 2, [fits - 1])
