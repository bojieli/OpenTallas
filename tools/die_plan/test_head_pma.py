import copy
import hashlib
import json
from pathlib import Path
import re
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import head_pma as pma

PLAN = pma.REPO / 'physical/die_plan/s81_head/die_plan.json'


def test_generated_interface_and_source_clocks():
    doc = json.loads(PLAN.read_text())
    original = copy.deepcopy(doc)
    trial = pma.build(doc, PLAN)
    assert doc == original
    gen = pma.gen_phys
    plan = pma.schema.Plan(trial, str(PLAN))
    before = pma.schema.Plan(original, str(PLAN))
    pins = gen.type_pins(plan, pma.TYPE)
    assert pins == gen.type_pins(before, pma.TYPE)
    io = gen.io_tcl(plan, pma.TYPE, pins)
    assert io.startswith(gen.io_tcl(before, pma.TYPE, pins).rstrip())
    assert io.count('place_pin ') == 2130
    # Independent digest of all common DEF M7 rectangles after projecting the
    # two 1091-pin archive interfaces onto the 1090 native C147 PMA bits.
    boxes = {}
    for name, layer, x, y, w, h in re.findall(
            r'place_pin -pin_name [{](pma_\w+\[\d+\])[}] -layer (M\d+) '
            r'-location [{]([\d.]+) ([\d.]+)[}] -pin_size [{]([\d.]+) ([\d.]+)[}]', io):
        u, v = round(float(w) * 500), round(float(h) * 500)
        boxes[name] = [layer, -u, -v, u, v, round(float(x) * 1000), round(float(y) * 1000)]
    assert len(boxes) == 1090 and 'pma_lock[0]' not in boxes
    encoded = json.dumps(boxes, sort_keys=True, separators=(',', ':')).encode()
    assert hashlib.sha256(encoded).hexdigest() == '502912eec2aede9ce028ff1fe2c4d2d93890e9e1b4b259ebbed52349b4639165'
    assert sum(box[-1] > 150000 for box in boxes.values()) == 391
    with pytest.raises(ValueError, match='too close'):
        pma.validate_pg(plan, [(4128, 100000, 24, 240)])
    sdc = gen.sdc(plan, pma.TYPE, pins)
    assert 'create_clock -name pma_rck -period 833.0000' in sdc
    assert 'create_generated_clock -name pma_tck -master_clock clk -source [get_ports {clk}]' in sdc
    for port, kind, clock, low in [('pma_rx', 'input', 'pma_rck', -90), ('pma_tx', 'output', 'pma_tck', 0)]:
        for sense, delay in [('min', low), ('max', 166.6)]:
            line = f'set_{kind}_delay -{sense} {delay:.4f} -clock {clock} [get_ports {{{port}[*]}}]'
            assert sdc.count(line) == 1
    assert 'set_multicycle_path' not in sdc
    assert sdc.count('set_false_path') == sdc.count('set_false_path -hold') == 6
    for other in ('clk', 'vclk', 'pma_tck'):
        for src, dst in [('pma_rck', other), (other, 'pma_rck')]:
            pair = f'-from [get_clocks {src}] -to [get_clocks {dst}]'
            assert 'set_max_delay -ignore_clock_latency 833.0000 ' + pair in sdc
            assert 'set_false_path -hold ' + pair in sdc
    t = trial['partition_types'][pma.TYPE]
    del t['pg_die_phase'], t['die_spots_sha256']
    del t['clock']['pad_clock'], t['phy_pg_offmodel']
    for pin in t['pads']:
        if not pin.get('clock'):
            del pin['sites_um'], pin['layer']
    assert trial == original


def test_drift_and_lock_rejected():
    doc = json.loads(PLAN.read_text())
    t = doc['partition_types'][pma.TYPE]
    t['pads'].append(dict(name='pma_lock', dir='in', width=1))
    with pytest.raises(ValueError, match='lock interface'):
        pma.build(doc, PLAN)
    t['pads'].pop()
    t['contents'][0]['bind']['pma_rx'] = 'pad:pma_tx'
    with pytest.raises(ValueError, match='mapping'):
        pma.build(doc, PLAN)


def test_exclusive_write(tmp_path):
    plan = tmp_path / 'input.json'
    plan.write_bytes(PLAN.read_bytes())
    with pytest.raises(FileExistsError):
        pma.write(plan, plan)
    assert plan.read_bytes() == PLAN.read_bytes()


def test_core_phase_and_phy_separation(monkeypatch):
    monkeypatch.delenv('OT_PG_DIE_PHASE', raising=False)
    doc = json.loads(PLAN.read_text())
    trial = pma.build(doc, PLAN)
    gen = pma.gen_phys
    plan = pma.schema.Plan(trial, str(PLAN))
    t = plan.types[pma.TYPE]
    original = doc['partition_types'][pma.TYPE]
    assert gen.core_pg_tile_pdn(original)[0] == gen.PDN
    pdn, origin = gen.core_pg_tile_pdn(t)
    assert origin[0] == 4.32 and '-offset {8.448}' in pdn
    monkeypatch.setenv('OT_PG_DIE_PHASE', '1')
    assert gen.core_pg_tile_pdn(original)[0] == gen.core_pg_tile_pdn(t)[0] == pdn
    with pytest.raises(ValueError, match='too close'):
        pma.validate_pg(plan, [(8448, 151000, 24, 240)])
    with pytest.raises(ValueError, match='supply boundary'):
        pma.validate_pg(plan, [(1000, 150120, 24, 240)])
    monkeypatch.setattr(gen, 'kit_core_area', lambda _: (0, 0, 1000, 1000))
    with pytest.raises(ValueError, match='grid origin'):
        pma.validate_pg(plan, [])


def test_bound_reservations(tmp_path, monkeypatch):
    plan = tmp_path / 'input.json'
    plan.write_bytes(PLAN.read_bytes())
    output = tmp_path / 'output.json'
    monkeypatch.setenv('OT_GEN_DIE_BAYS', '0')
    with pytest.raises(ValueError, match='die spots'):
        pma.write(plan, output)
    assert not output.exists()
    monkeypatch.delenv('OT_GEN_DIE_BAYS')
    monkeypatch.setenv('OT_DIE_SPOTS_DIR', str(tmp_path))
    table = tmp_path / 's81_head' / 'hd_serdes.tsv'
    table.parent.mkdir()
    table.write_bytes(b'wrong\n')
    with pytest.raises(ValueError, match='die spots'):
        pma.write(plan, output)
    assert not output.exists()
    sample = {'die_spots_sha256': hashlib.sha256(table.read_bytes()).hexdigest()}
    pma.gen_phys.check_die_spots(sample, table)
    copy_path = tmp_path / 'die_spots.tsv'
    copy_path.write_bytes(table.read_bytes())
    pma.gen_phys.check_die_spots(sample, copy_path)
    copy_path.write_bytes(b'stale')
    with pytest.raises(ValueError, match='die spots'):
        pma.gen_phys.check_die_spots(sample, copy_path)
