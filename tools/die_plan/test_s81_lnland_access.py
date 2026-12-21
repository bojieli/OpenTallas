import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s81_lnland_access as access  # noqa: E402


def table():
    return json.loads((access.S81 / access.H2 / 'pins.json').read_bytes())


def test_only_two_data_pins_move_one_pitch():
    source = table()
    prior = copy.deepcopy(source)
    result = access.corrected(source)
    assert source == prior
    assert len(result['pins']) == len(prior['pins']) == 2232
    changes = {a['name']: (a['x'], b['x']) for a, b in zip(source['pins'], result['pins']) if a != b}
    assert changes == {'k_li_d[276]': (56.076, 56.028), 'k_li_d[277]': (56.268, 56.316)}
    assert all(dict(a, x=b['x']) == b for a, b in zip(source['pins'], result['pins']))


@pytest.mark.parametrize('name,x,error', [
    ('ck_k', 56.124, 'geometry'),
    ('k_li_d[276]', 56.028, 'geometry'),
    ('k_li_d[277]', 56.316, 'geometry'),
    ('k_li_d[275]', 56.028, 'track blocked'),
    ('k_li_d[278]', 56.316, 'track blocked'),
    ('k_li_d[278]', 56.268, 'ck_k spacing'),
])
def test_refuse_conflicting_geometry(name, x, error):
    data = table()
    next(p for p in data['pins'] if p['name'] == name)['x'] = x
    with pytest.raises(ValueError, match=error):
        access.corrected(data)


def test_refuse_existing_output(tmp_path):
    with pytest.raises(FileExistsError):
        access.stage(tmp_path)
    assert not list(tmp_path.iterdir())


def test_bad_pin_inventory():
    data = table()
    data['pins'].pop()
    with pytest.raises(ValueError, match='incomplete'):
        access.corrected(data)
    data['pins'].append(data['pins'][0])
    with pytest.raises(ValueError, match='duplicate'):
        access.corrected(data)


def test_typed_landing_inputs(tmp_path):
    out = tmp_path / 'trial'
    access.stage(out)
    recipe = json.loads((out / 'recipes.json').read_bytes())[access.MODULE]
    buses = recipe['land_slots']
    assert set(buses) == {'k_li_r', 'k_rxv', 'k_lo_v', 'k_lo_d', 'n_flt', 'n_lo_r', 'n_li_v', 'n_li_d'}
    assert all(v == {'D': 4, 'form': 'hold_mux'} for v in buses.values())
    assert sum(p['name'].split('[')[0] in buses for p in table()['pins']) == 1114


def test_incomplete_landing_sidecar_fails_closed(tmp_path):
    missing = dict(access.LAND_SLOTS)
    del missing['n_flt']
    (tmp_path / 'land_slots.json').write_text(json.dumps({'buses': missing}))
    with pytest.raises(ValueError, match='hold mux declaration'):
        access.verify(tmp_path)


def test_port_hold_config_preserves_existing_constraints(tmp_path):
    config = tmp_path / 'config.mk'
    prior = 'override export OT_HOLD_MM = 1\noverride export OT_MM_FF_SDC = /work/vclk_ff.sdc\n'
    config.write_text(prior)
    overlay = tmp_path / 'vclk_ff.sdc'
    overlay.write_text('set_input_delay -min -40\n')
    access.enable_port_hold(tmp_path)
    result = config.read_text()
    assert result.startswith(prior)
    assert result.splitlines()[-2:] == ['export OT_HOLD_REPAIR_SCOPE = all', 'export OT_HOLD_SKIP_PORTS = 0']
    assert overlay.read_text() == 'set_input_delay -min -40\n'
    with pytest.raises(ValueError, match='already specified'):
        access.enable_port_hold(tmp_path)
    assert config.read_text() == result


@pytest.mark.parametrize('prior', [
    'override export OT_HOLD_MM = 0\n',
    'override export OT_HOLD_MM = 1\nexport OT_HOLD_SKIP_PORTS = 1\n',
    'override export OT_HOLD_MM = 1\nexport OT_HOLD_REPAIR_SCOPE = internal\n',
])
def test_port_hold_refuses_changed_defaults(tmp_path, prior):
    config = tmp_path / 'config.mk'
    config.write_text(prior)
    with pytest.raises(ValueError):
        access.enable_port_hold(tmp_path)
    assert config.read_text() == prior


@pytest.mark.parametrize('extra', [
    'override export OT_HOLD_MM = 1',
    'override export OT_HOLD_MM := 0',
    'OT_HOLD_MM=0',
    'export OT_HOLD_MM ?= 1',
])
def test_refuse_duplicate_hold_mode(tmp_path, extra):
    config = tmp_path / 'config.mk'
    prior = f'override export OT_HOLD_MM = 1\n{extra}\n'
    config.write_text(prior)
    with pytest.raises(ValueError, match='two-mode'):
        access.enable_port_hold(tmp_path)
    assert config.read_text() == prior
