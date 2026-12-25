"""controls of the bound QC token calendar: table strictness, a changed input changes the result, unset = native lowering"""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dv_lower as D             # noqa: E402
import dv_lower_vec as V         # noqa: E402
import qc_bound_table as T       # noqa: E402

LISTS = ('cmd_to_ctl ctl_to_su su_to_lane lane_loop lane_to_adder lane_to_vm lane_to_ctl lane_to_stm adder_to_sc adder_to_ctl '
         'ctl_to_vm ctl_to_out').split()
HOPS = 'hop_cmd hop_hr hop_ret hop_st_up hop_st_dn hop_sc_dn hop_ch_out'.split()


def table(tmp_path, change=None, drop=None):
    v = {n: T.row([20] * D.NSLICE, 'test') for n in LISTS}
    v.update({n: T.row([30] * (D.NSLICE - 1), 'test') for n in HOPS})
    if change:
        v[change[0]]['value'][change[1]] += change[2]
    if drop:
        del v[drop]
    p = tmp_path / 't.json'
    p.write_text(json.dumps(dict(schema=T.SCHEMA, values=v)))
    return D.Bound(str(p))


def silu_end(monkeypatch, b):
    monkeypatch.setattr(D, 'BOUND', b)
    return max(x['edge_ref'] for x in V.lower_vec('silu')['expected']['x'])


def test_unset_is_native():
    b = D.Bound('')
    assert not b and b.run('hop_cmd', 0, 11) == 0 and b.mx('lane_loop') == 0


def test_missing_value_stops(tmp_path, monkeypatch):
    for n in ('hop_cmd', 'lane_loop', 'lane_to_stm'):
        with pytest.raises(D.BoundError, match=n):
            silu_end(monkeypatch, table(tmp_path, drop=n))


@pytest.mark.parametrize('bad', [dict(value=None), dict(source=''), dict(status=None), dict(value=[1.5] * 12), dict(value=[1] * 11)])
def test_incomplete_row_stops(tmp_path, bad):
    b = table(tmp_path)
    b.v['lane_loop'] = dict(b.v['lane_loop'], **bad)
    with pytest.raises(D.BoundError, match='lane_loop'):
        b.at('lane_loop', 0)


def test_changed_input_changes_result(tmp_path, monkeypatch):
    base = silu_end(monkeypatch, table(tmp_path))
    # the operand loop is walked by both dependent passes; one command hop moves every farther slice once a pass or stream
    more = [silu_end(monkeypatch, table(tmp_path, change=('lane_loop', s, 7))) for s in range(D.NSLICE)]
    assert min(more) > base
    assert silu_end(monkeypatch, table(tmp_path, change=('hop_cmd', 0, 9))) == base + 9


def test_extra_rules(tmp_path):
    t = dict(values=dict(a=T.row([1, 2], 'x'), n=T.row(5, 'x')), sources={})
    p = tmp_path / 'e.json'

    def ap(v):
        p.write_text(json.dumps(dict(values=v)))
        return T.apply_extra(copy.deepcopy(t), p)['values']
    r = dict(value=1, source='s', status='DOCUMENT')
    assert ap(dict(a=dict(r, op='add')))['a']['value'] == [2, 3]
    assert ap(dict(n=r))['n']['replaces'] == 5
    for bad in (dict(zz=r), dict(n=dict(value=1, source='s')), dict(a=dict(r, op='add', value=[1]))):
        with pytest.raises(T.TableError):
            ap(bad)


def test_missing_crossing_stops():
    p = T.Paths(dict(landing=[dict(sink='dvs_W5.u_core.u_sub.u_b', members=[dict(source='dvs_W5.u_core.u_sub.u_a.q', sink_port='d',
                                                                             asbuilt_stages=2, landed_stages=9)])]))
    assert p.mx('u_a.q', 'u_b.d', 'W5') == 9
    with pytest.raises(T.TableError):
        p.mx('u_a.q', 'u_b.x', 'W5')
