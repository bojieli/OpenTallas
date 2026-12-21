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


@pytest.mark.parametrize('module,count', [(access.MODULE, 2232), (access.STATUS_MODULE, 2236)])
def test_both_faces_only_shift_four_ports(module, count):
    src = json.loads((access.S81 / 'cores/h2' / module / 'pins.json').read_bytes())
    before = copy.deepcopy(src)
    candidate = access.corrected(src, module=module, both_faces=True)
    assert src == before
    assert len(candidate['pins']) == count
    actual = {a['name']: (a['x'], b['x']) for a, b in zip(src['pins'], candidate['pins']) if a != b}
    assert actual == {
        'k_li_d[276]': (56.076, 56.028), 'k_li_d[277]': (56.268, 56.316),
        'n_lo_d[276]': (56.076, 56.028), 'n_lo_d[277]': (56.268, 56.316),
    }
    assert all(dict(a, x=b['x']) == b for a, b in zip(src['pins'], candidate['pins']))
    slots = access.landing_slots(module)
    assert ('n_st' in slots) == (module == access.STATUS_MODULE)
    assert all(v == {'D': 4, 'form': 'hold_mux'} for v in slots.values())
    assert sum(p['name'].split('[')[0] in slots for p in candidate['pins']) == (count - 4) // 2


@pytest.mark.parametrize('module', [access.MODULE, access.STATUS_MODULE])
@pytest.mark.parametrize('name,x,error', [
    ('ck_n', 56.124, 'geometry'),
    ('n_lo_d[276]', 56.028, 'geometry'),
    ('n_lo_d[277]', 56.316, 'geometry'),
    ('n_lo_d[275]', 56.028, 'track blocked'),
    ('n_lo_d[278]', 56.316, 'track blocked'),
    ('n_lo_d[278]', 56.268, 'ck_n spacing'),
])
def test_both_faces_reject_north_drift(module, name, x, error):
    data = json.loads((access.S81 / 'cores/h2' / module / 'pins.json').read_bytes())
    next(p for p in data['pins'] if p['name'] == name)['x'] = x
    with pytest.raises(ValueError, match=error):
        access.corrected(data, module=module, both_faces=True)


def test_status_requires_explicit_pair():
    with pytest.raises(ValueError, match='both H2 faces'):
        access.corrected(table(), module=access.STATUS_MODULE)
    with pytest.raises(ValueError, match='module'):
        access.corrected(table(), module=access.STATUS_MODULE, both_faces=True)


@pytest.mark.parametrize('module', [access.MODULE, access.STATUS_MODULE])
def test_new_parent_scope_required(tmp_path, module):
    parent = 'dsdv_slice_lepe_mu_LP__t2'
    ref = {'module': module, 'pins_file': 'new/pins.json'}
    plan = {'die': {'name': 's81'}, 'partition_types': {parent: {'hard_cores': [ref]}}}
    (tmp_path / 'core.json').write_text(json.dumps({'module': module, 'plan_type': parent}))
    budget = access.io_hold_qualification.core_kit_budget(plan, module, parent)
    (tmp_path / 'budget.json').write_text(json.dumps(budget))
    access.check_hold_scope(tmp_path, plan, module)
    ref['pins_file'] = 'old/pins.json'
    with pytest.raises(ValueError, match='stale'):
        access.check_hold_scope(tmp_path, plan, module)
    ref['pins_file'] = 'new/pins.json'
    budget['io_hold']['requires_parent'] = False
    (tmp_path / 'budget.json').write_text(json.dumps(budget))
    with pytest.raises(ValueError, match='hold obligation'):
        access.check_hold_scope(tmp_path, plan, module)
