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
        assert json.loads((out / 'recipes.json').read_text())[mod]['rf1_access_m9'] is True
        path = out / Path(rel).name
        for h in refs:
            assert h['pins_file'] == str(path)
            assert h['obs_max'] == 'M9'
            h.update(pins_file=rel, obs_max='M6')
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
    clk = 'place_pin -pin_name {clk} -layer M5 -location {103.6440 163.9200} -pin_size {0.0240 0.4800}'
    data = 'place_pin -pin_name {dl_w[835]} -layer M5 -location {103.7880 164.1180} -pin_size {0.0240 0.0840}'
    xrt.verify_access([clk, data])
    xrt.verify_access([clk.replace('0.0240 0.48', '0.0480 0.48'), data])      # kit generated before 2026-12-25
    for lines in ([clk.replace('0.0240 0.48', '0.0360 0.48'), data],
                  [clk, data.replace('103.7880', '103.7400')], [clk, data, data]):
        with pytest.raises(ValueError):
            xrt.verify_access(lines)


def test_m9_preflight_detects_ceiling_and_track_drift(tmp_path):
    cfg = tmp_path / 'config.mk'
    cfg.write_text('export MAX_ROUTING_LAYER = M9\n')
    tracks = tmp_path / 'make_tracks.tcl'
    valid = ''.join(f'make_tracks M{i} -x_offset 0.04 -x_pitch 0.08 -y_offset 0.04 -y_pitch 0.08\n'
                    for i in (9, 8))
    tracks.write_text(valid)
    xrt.verify_stack(tmp_path)
    tracks.write_text(valid.splitlines()[0] + '\n')
    with pytest.raises(ValueError, match='M8 tracks'):
        xrt.verify_stack(tmp_path)
    tracks.write_text(valid)
    cfg.write_text('export MAX_ROUTING_LAYER = M6\n')
    with pytest.raises(ValueError, match='effective stack'):
        xrt.verify_stack(tmp_path)


@pytest.mark.parametrize('orientation', ('R0', 'MX', 'MY', 'R180'))
def test_child_frame_projects_offsets_and_mirrors(orientation):
    import schema

    parent = object.__new__(schema.Plan)
    parent.parts = {'die_inst': dict(type='slot', orient=orientation, origin_um=[100, 200])}
    core = dict(module='ot_s81sl_xrt1', origin_um=[10, 20], track_offset_um=[.108, .036],
                outline_um=[20, 30], orient='MX', inst='u_xr')
    parent.types = {'slot': dict(outline_um=[100, 120], hard_cores=[core])}
    child, patterns = xrt.child_frame(parent, 'ot_s81sl_xrt1')
    assert patterns == ['^slot$']
    assert list(child.parts) == ['die_inst/u_xr']
    for x, y in [(0, 0), (12, 15), (20, 30)]:
        expected = parent.to_die('die_inst', (10.108 + x, 20.036 + 30 - y))
        assert child.to_die('die_inst/u_xr', (x, y)) == pytest.approx(expected)
        assert child.to_type('die_inst/u_xr', expected) == pytest.approx((x, y))
