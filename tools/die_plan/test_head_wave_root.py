import copy
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import head_wave_root as wave

PLAN = Path(__file__).resolve().parents[2] / 'physical/die_plan/s81_head/die_plan.json'


def test_full_head_contract(tmp_path):
    original = json.loads(PLAN.read_text())
    untouched = copy.deepcopy(original)
    result = wave.build(original, PLAN)
    assert original == untouched
    types = result['partition_types']
    assert [p['name'] for p in result['partitions'] if p['type'] == wave.ROOT] == ['sp3']
    assert types[wave.ROOT]['clock'] == types['hd_spn']['clock']
    assert 'rtl/lib/ot_reset_sync.sv' not in types['hd_host']['sources']
    # Reverse exactly the intended deltas and compare every other field.
    del types[wave.ROOT]
    for part in result['partitions']:
        if part['name'] == 'sp3':
            part['type'] = wave.SPINE
    del types[wave.SPINE]['reset']['wavefront_min_depth']
    src = original['partition_types']['hd_host']['sources']
    name = 'rtl/lib/ot_reset_sync.sv'
    types['hd_host']['sources'].insert(src.index(name), name)
    for i, (old, new) in wave.LEP.items():
        assert types['hd_lep0N']['reset']['local_taps_um'][i] == new
        types['hd_lep0N']['reset']['local_taps_um'][i] = old
    assert result == original


def test_output_creation_and_conflicts(tmp_path, monkeypatch):
    plan = tmp_path / 'input.json'
    output = tmp_path / 'output.json'
    plan.write_text('{}')
    spots = tmp_path / 's81_head'
    spots.mkdir()
    original = spots / 'hd_spn.tsv'
    original.write_bytes(b'x0\ty0\tx1\ty1\n0\t0\t1.620\t0.270\n')
    clone = spots / 'hd_spn_root.tsv'
    monkeypatch.setattr(wave, 'build', lambda doc, path: {'ok': True})
    with pytest.raises(FileExistsError):
        wave.write(plan, plan, tmp_path)
    assert not clone.exists()
    with pytest.raises(ValueError, match='directory'):
        wave.write(plan, spots / 'out.json', tmp_path)
    wave.write(plan, output, tmp_path)
    assert json.loads(output.read_text()) == {'ok': True}
    assert original.read_bytes() == clone.read_bytes()
    with pytest.raises(FileExistsError):
        wave.write(plan, tmp_path / 'other.json', tmp_path)
    assert not (tmp_path / 'other.json').exists()
    assert plan.read_text() == '{}'


def test_stale_inputs():
    original = json.loads(PLAN.read_text())
    original['partition_types']['hd_lep0N']['reset']['local_taps_um'][6][0] += 1
    with pytest.raises(ValueError, match='LEP tap 6'):
        wave.build(original, PLAN)
    original['partition_types'][wave.ROOT] = {}
    with pytest.raises(ValueError, match='unsplit'):
        wave.build(original, PLAN)
