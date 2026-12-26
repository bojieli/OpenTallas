import hashlib
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rf1_stage_child as child  # noqa: E402


def fixture(root, module):
    file = f'{module}_rf1.json'
    table = child.xrt.corrected(json.loads((child.xrt.S81 / 'inputs/core_pins' / file).read_text()))
    table['lef'] = 'physical/routed/parent.lef'
    (root / file).write_text(json.dumps(table))
    core = dict(module=module, pins_file=file, lef=table['lef'], obs_max='M9',
                outline_um=[207.36, 164.16], inst='u_c.u_xr', orient='MX', origin_um=[10.0, 24.0])
    return dict(die=dict(name='s81'), partitions=[dict(name='p', type='A'), dict(name='q', type='B')],
                partition_types={t: dict(hard_cores=[core.copy()]) for t in ('A', 'B')})


@pytest.mark.parametrize('module', child.xrt.MODULES)
def test_stage_retains_parent_placement_and_clock(tmp_path, module):
    plan = fixture(tmp_path, module)
    parent = tmp_path / 'parent.json'
    parent.write_text(json.dumps(plan))
    digest = hashlib.sha256(parent.read_bytes()).hexdigest()
    out = tmp_path / 'private'
    pins = child.stage(parent, tmp_path, digest, module, out)
    assert (out / 'DO_NOT_COUNT').exists()
    assert json.loads((out / 'recipes.json').read_text())[module]['rf1_access_m9']
    staged = json.loads((out / 'child_plan.json').read_text())
    for t, item in staged['partition_types'].items():
        row = item['hard_cores'][0]
        table = json.loads(Path(row['pins_file']).read_text())
        assert table['pins'] == pins and table['lef'] == row['lef']
        assert row['lef'].endswith(f'/rf1/{module}_rf1_contract.lef')
        old = plan['partition_types'][t]['hard_cores'][0]
        row.update(pins_file=old['pins_file'], lef=old['lef'])
    assert staged == plan == json.loads(parent.read_text())


@pytest.mark.parametrize('problem', ['missing', 'stack', 'moved', 'digest'])
def test_refuse_invalid_parent(tmp_path, problem):
    module = child.xrt.MODULES[1]
    plan = fixture(tmp_path, module)
    if problem == 'missing':
        plan['partitions'].clear()
    elif problem == 'stack':
        plan['partition_types']['B']['hard_cores'][0]['obs_max'] = 'M6'
    elif problem == 'moved':
        file = tmp_path / f'{module}_rf1.json'
        table = json.loads(file.read_text())
        table['pins'][0]['x'] += 0.048
        file.write_text(json.dumps(table))
    parent = tmp_path / 'plan.json'
    parent.write_text(json.dumps(plan))
    digest = '0' * 64 if problem == 'digest' else hashlib.sha256(parent.read_bytes()).hexdigest()
    with pytest.raises(ValueError):
        child.stage(parent, tmp_path, digest, module, tmp_path / 'private')
    assert not (tmp_path / 'private').exists()


def test_refuse_reimported_stack_or_shape_change():
    pins = [dict(name='dl_w[835]', layer='M5', x=103.788, y=164.118),
            dict(name='clk', layer='M5', x=103.644, y=163.920)]
    data = 'place_pin -pin_name {dl_w[835]} -layer M5 -location {103.7880 164.1180} -pin_size {0.0240 0.0840}'
    clk = 'place_pin -pin_name {clk} -layer M5 -location {103.6440 163.9200} -pin_size {0.0240 0.4800}'
    io = f'# Generated\n{data}\n{clk}\n'
    child.check_shapes(io, pins)
    child.check_shapes(io.replace('0.0240 0.4800', '0.0480 0.4800'), pins)      # parent built before 2026-12-25
    for separator in ('\\\n', '\v', '\u2028', '\r', '\x1a\n'):
        with pytest.raises(ValueError, match='raw pin shapes'):
            child.check_shapes(io.replace('\n', separator, 1), pins)
    for bad in (io + 'odb::dbBox_create $ot_mp_bp ...', io.replace('0.0240 0.4800', '0.0320 0.4800'), io + data,
                io.replace('0.0840', '0.0850'), io.replace(data, 'set bt [findBTerm {dl_w[835]}]')):
        with pytest.raises(ValueError, match='raw pin shapes'):
            child.check_shapes(bad, pins)


def test_build_checks_reservations_against_original_parent(monkeypatch, tmp_path):
    parent, out = tmp_path / 'parent.json', tmp_path / 'kit'
    module = child.xrt.MODULES[0]
    parent.write_text(json.dumps(fixture(tmp_path, module)))
    digest = hashlib.sha256(parent.read_bytes()).hexdigest()
    kit = out / f'{module}_rf1'
    calls = []

    def generate(argv, **kwargs):
        if '--module' in argv:
            kit.mkdir()
            (kit / 'io.tcl').write_text('example')
            assert Path(argv[argv.index('--plan') + 1]) == out / 'child_plan.json'
        else:
            result = dict(verdict='PASS', contract_binding=True, checks=dict(layer_reservation=dict(verdict='PASS')))
            (out / 'preflight.json').write_text(json.dumps(result))

    def verify(k, p, sha, root):
        calls.append((k, p, sha, root))
        raise ValueError('parent reservation mismatch')

    monkeypatch.setattr(child.subprocess, 'run', generate)
    monkeypatch.setattr(child, 'check_shapes', lambda *args: None)
    monkeypatch.setattr(child.xrt, 'verify', lambda *args: None)
    monkeypatch.setattr(child.rf1_parent_budget, 'attach', verify)
    with pytest.raises(ValueError, match='reservation mismatch'):
        child.build(parent, tmp_path, digest, module, out)
    assert calls == [(kit, parent, digest, tmp_path)]
    assert (kit / 'DO_NOT_COUNT').exists()
    assert not (kit / 'budget.json').exists()
