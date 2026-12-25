"""Die-lane delay benches by generator: zero delay = committed bytes; lane table drives the delays; refusals."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import head_bench_lag as B  # noqa: E402

AUTH = json.loads((ROOT / B.AUTH).read_text())
LAT = json.loads((ROOT / 'physical/die_plan/s81_head/lat/s81_head_latency.json').read_text())['lanes']


@pytest.mark.parametrize('bench', sorted(B.BENCHES))
def test_zero_delay_is_the_committed_bench(bench):
    src = (ROOT / B.BENCHES[bench]['tb']).read_text()
    assert B.generate(bench, {}) == src
    assert B.generate(bench, {k: 0 for k in B.BENCHES[bench]['delays']}) == src


@pytest.mark.parametrize('bench', sorted(B.BENCHES))
def test_lane_table_values_appear_and_follow_plus_one(bench):
    d, lanes = B.delays_from_lanes(bench, LAT, AUTH)
    text = B.generate(bench, d)
    for name, n in d.items():
        assert n > 0 and '.N(%d))' % n in text
    for old, new in B.BENCHES[bench]['subs']:
        assert old not in text and new in text
    for name, ids in lanes.items():
        for lid in ids:
            t = {k: v['cycles'] for k, v in LAT.items()}
            t[lid] += 1
            d2, _ = B.delays_from_lanes(bench, t, AUTH, _link(lanes) if bench == 'mesh' else None)
            assert d2[name] == d[name] + 1 and B.generate(bench, d2) != text


def _link(lanes):
    return next(p['out_link'] for p in AUTH['mesh_paths'] if p['lanes'][1] == lanes['LAG_COLL'][0])


def test_mesh_default_path_is_the_authority_worst():
    d, _ = B.delays_from_lanes('mesh', LAT, AUTH)
    assert sum(d.values()) == AUTH['mesh_worst_on_die_cycles']


@pytest.mark.parametrize('bench', sorted(B.NOT_INJECTABLE))
def test_not_injectable_is_refused_not_passed(bench, tmp_path, capsys):
    assert B.main(['gen', '--bench', bench, '--out', str(tmp_path / 'x.sv')]) == 1
    assert 'NOT INJECTABLE' in capsys.readouterr().out and not (tmp_path / 'x.sv').exists()


def test_unknown_delay_refused():
    with pytest.raises(B.BenchError):
        B.generate('mesh', {'LAG_NOPE': 1})
