"""RF1 clock access trial regressions."""
import gzip
import hashlib
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s81_xrt_access as xrt  # noqa: E402


def test_trial_stages_exactly_one_m5_move_per_master(tmp_path):
    with gzip.open(xrt.PLAN) as stream:
        original = json.load(stream)
    out = tmp_path / 'trial'
    plan = json.loads(xrt.stage(out).read_text())
    for mod, count in zip(xrt.MODULES, (14, 2)):
        refs = [h for p in plan['partition_types'].values()
                for h in p.get('hard_cores', []) if h['module'] == mod]
        assert len(refs) == count
        rel = f'inputs/core_pins/{mod}_rf1.json'
        path = out / Path(rel).name
        for h in refs:
            assert h['pins_file'] == str(path)
            h['pins_file'] = rel
        old = json.loads((xrt.S81 / rel).read_text())
        new = json.loads(path.read_text())
        assert new['pinhash'] == hashlib.sha256(
            json.dumps(new['pins'], sort_keys=True).encode()).hexdigest()[:12]
        assert len(new['pins']) == len(old['pins'])
        assert [p for p, q in zip(new['pins'], old['pins']) if p != q] == [
            dict(name='dl_w[835]', layer='M5', x=103.788, y=164.118)]
        # The new clock-to-data gap is 108 nm, with both centres on M5.
        x = {p['name']: round(p['x'] * 1000) for p in new['pins']}
        assert (x['dl_w[835]'] - 12) % 48 == (x['clk'] - 12) % 48 == 0
        assert x['dl_w[835]'] - 12 - x['clk'] - 24 == 108
    assert plan == original
    with pytest.raises(FileExistsError):
        xrt.stage(out)


@pytest.mark.parametrize('name,x', [('clk', 103.692), ('dl_w[835]', 103.788),
                                    ('dl_w[833]', 103.548), ('dl_w[837]', 103.788)])
def test_refuse_drift_or_occupied_tracks(name, x):
    table = json.loads((xrt.S81 / 'inputs/core_pins/ot_s81sl_xrt1_rf1.json').read_text())
    next(p for p in table['pins'] if p['name'] == name)['x'] = x
    with pytest.raises(ValueError):
        xrt.corrected(table)


def test_placed_dimensions_preserve_geom21():
    clk = 'place_pin -pin_name {clk} -layer M5 -location {103.6440 163.9200} -pin_size {0.0480 0.4800}'
    data = 'place_pin -pin_name {dl_w[835]} -layer M5 -location {103.7880 164.1180} -pin_size {0.0240 0.0840}'
    xrt.verify_access([clk, data])
    for lines in ([clk.replace('0.0480', '0.0240'), data],
                  [clk, data.replace('103.7880', '103.7400')], [clk, data, data]):
        with pytest.raises(ValueError):
            xrt.verify_access(lines)
