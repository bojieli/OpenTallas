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
    plan.write_bytes(PLAN.read_bytes())
    spots = tmp_path / 's81_head'
    spots.mkdir()
    original = spots / 'hd_spn.tsv'
    table = (Path(wave.__file__).parent / 'die_spots/s81_head/hd_spn.tsv').read_bytes()
    for bad in (table.splitlines(keepends=True)[0], table[:table.rfind(b'\n', 0, -1)],
                table.replace(b'120.420', b'120.421')):
        original.write_bytes(bad)
        with pytest.raises(ValueError, match='spine reservations'):
            wave.write(plan, output, tmp_path)
    original.write_bytes(table)
    changed = json.loads(plan.read_text())
    changed['partition_types']['hd_tile']['cells'] = 0
    plan.write_text(json.dumps(changed))
    with pytest.raises(ValueError, match='do not match'):
        wave.write(plan, output, tmp_path)
    plan.write_bytes(PLAN.read_bytes())
    clone = spots / 'hd_spn_root.tsv'
    monkeypatch.setattr(wave, 'build', lambda doc, path: {'ok': True})
    with pytest.raises(FileExistsError):
        wave.write(plan, plan, tmp_path)
    assert not clone.exists()
    with pytest.raises(ValueError, match='directory'):
        wave.write(plan, spots / 'out.json', tmp_path)
    def fail_write(result, out, **kwargs):
        out.write('{')
        raise OSError('short write')

    with monkeypatch.context() as m:
        m.setattr(wave.json, 'dump', fail_write)
        with pytest.raises(OSError, match='short write'):
            wave.write(plan, output, tmp_path)
    assert not output.exists() and not clone.exists()
    wave.write(plan, output, tmp_path)
    assert json.loads(output.read_text()) == {'ok': True}
    assert original.read_bytes() == clone.read_bytes()
    with pytest.raises(FileExistsError):
        wave.write(plan, tmp_path / 'other.json', tmp_path)
    assert not (tmp_path / 'other.json').exists()
    assert plan.read_bytes() == PLAN.read_bytes()


def test_stale_inputs():
    original = json.loads(PLAN.read_text())
    original['partition_types']['hd_lep0N']['reset']['local_taps_um'][6][0] += 1
    with pytest.raises(ValueError, match='LEP tap 6'):
        wave.build(original, PLAN)
    original['partition_types'][wave.ROOT] = {}
    with pytest.raises(ValueError, match='unsplit'):
        wave.build(original, PLAN)
