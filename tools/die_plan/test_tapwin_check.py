import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tapwin_check as T  # noqa: E402

PLAN = dict(partitions=[dict(name='a', type='street'), dict(name='b', type='bridge'), dict(name='c', type='one')],
            clock=dict(tap_window=dict(window_ps=180., per_type_ps=dict(street=100.), per_port_ps=dict(bridge=dict(clk=40., clk_t1=60.)))))


def arrivals(moved=0.):
    """window per port of taps from arrivals, as die_sta_related measures it (late of the others - own early)"""
    arr = {'street': dict(clk=0., clk_t1=30., clk_t2=100. + moved), 'bridge': dict(clk=0., clk_t1=40.), 'one': dict(clk=5.)}
    return {t: {p: max([0.] + [q - v for o, q in r.items() if o != p]) for p, v in r.items()} for t, r in arr.items()}


def run(tmp_path, meas, *x):
    (tmp_path / 'plan.json').write_text(json.dumps(PLAN))
    (tmp_path / 'm.json').write_text(json.dumps(dict(per_port_ps=meas)))
    return T.main(['--plan', str(tmp_path / 'plan.json'), '--measured', str(tmp_path / 'm.json'), '--out', str(tmp_path / 'r.json'), *x])


def test_exactly_on_the_window_passes(tmp_path):
    assert run(tmp_path, arrivals()) == 0


def test_one_tap_moved_out_fails_and_names_the_type(tmp_path, capsys):
    assert run(tmp_path, arrivals(moved=1.)) == 1
    assert 'TAPWIN RED street clk: measured above' in capsys.readouterr().out
    f = json.loads((tmp_path / 'r.json').read_text())
    assert not f['passed'] and [(x['type'], x['port'], x['measured_ps']) for x in f['findings']] == [('street', 'clk', 101.)]


def test_port_row_wins_over_type_and_default(tmp_path):
    m = arrivals()
    m['bridge']['clk'] = 41.
    assert run(tmp_path, m) == 1


@pytest.mark.parametrize('drop', [('street',), ('one',), ('bridge', 'clk_t1')])
def test_missing_measurement_is_red(tmp_path, drop):
    m = arrivals()
    (m.pop(drop[0]) if len(drop) == 1 else m[drop[0]].pop(drop[1]))
    assert run(tmp_path, m) == 1


def test_window_the_kit_really_has(tmp_path):
    sdc = tmp_path / 'constraint.sdc'
    sdc.write_text('set_clock_latency -source -early -clock clk -90.0000 [get_ports {clk clk_t1 clk_t2}]\n'
                   'set_clock_latency -source -late -clock clk 0.0000 [get_ports {clk clk_t1 clk_t2}]\n')
    assert run(tmp_path, arrivals(), '--kit-sdc', f'street={sdc}') == 1          # plan says 100, the kit was built with 90
    sdc.write_text(sdc.read_text().replace('-90', '-100'))
    assert run(tmp_path, arrivals(), '--kit-sdc', f'street={sdc}') == 0
    m = arrivals()
    del m['street']['clk_t1']
    assert run(tmp_path, m, '--kit-sdc', f'street={sdc}') == 1
    sdc.write_text('create_clock clk\n')
    assert run(tmp_path, arrivals(), '--kit-sdc', f'street={sdc}') == 2


def test_nan_is_refused(tmp_path):
    m = arrivals()
    m['street']['clk'] = float('nan')
    assert run(tmp_path, m) == 2


@pytest.mark.parametrize('order', [('m.json', 'n.json'), ('n.json', 'm.json')])
def test_several_measurements_count_with_the_worst(tmp_path, order):
    assert run(tmp_path, arrivals()) == 0
    (tmp_path / 'n.json').write_text(json.dumps(dict(per_port_ps=arrivals(moved=1.))))
    files = [x for f in order for x in ('--measured', str(tmp_path / f))]
    assert T.main(['--plan', str(tmp_path / 'plan.json'), *files]) == 1
