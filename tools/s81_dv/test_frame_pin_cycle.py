"""S81-CALVIEW 12-03: a --qb-pin-cycle frame kit is refused unless the frame schedule was extracted with its relays
(tools/s81_dv/frame_pin_cycle.py, wired into frame_return_plan.plan_phase)."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import frame_band_plan as BP  # noqa: E402
import frame_pin_cycle as PC  # noqa: E402
import frame_return_plan as RP  # noqa: E402
import frame_schedule_fresh as F  # noqa: E402

FLAT, QBPC = F.REQUIRED[0], F.REQUIRED[2]
KIT = PC.ROOT / (PC.KIT % 'col_h9')


def sched(rel):
    return json.loads((PC.ROOT / rel).read_text())


@pytest.fixture(scope='module')
def pc_kit():
    return BP.qb_pin_cycle(KIT.read_text(), 'col_h9', {'u_bs2', 'u_bs3'}, [])


@pytest.mark.parametrize('master', ['col_h9', 'col_h10'])
def test_committed_bound_kits_carry_no_pin_cycle(master):
    assert PC.relays_in((PC.ROOT / (PC.KIT % master)).read_text()) == set()
    PC.gate(master, sched(F.REQUIRED[master == 'col_h10']), PC.ROOT)


def test_pin_cycle_kit_needs_the_twin_calendar(pc_kit):
    r = PC.relays_in(pc_kit)
    assert len(r) == 8
    with pytest.raises(ValueError, match='unaccounted qbank pin cycle.*u_y_bs2_pc_go'):
        PC.require_accounted(r, sched(FLAT), PC.ROOT, 'kit')
    PC.require_accounted(r, sched(QBPC), PC.ROOT, 'kit')


def test_one_extra_relay_fails_even_on_the_twin_calendar(pc_kit):
    more = pc_kit + '\n    ot_s81_rly #(.W(1)) u_y_bs4_pc_go (.i(a), .o(b));\n'
    with pytest.raises(ValueError, match='u_y_bs4_pc_go'):
        PC.require_accounted(PC.relays_in(more), sched(QBPC), PC.ROOT, 'kit')


def test_map_emission_delta(tmp_path, pc_kit):
    log = []
    BP.qb_pin_cycle(KIT.read_text(), 'col_h9', {'u_bs2', 'u_bs3'}, log)
    m = dict(qb_pin_cycle=log, emission_delta=dict(col_h9=dict(pair_elements=[2, 3], off=1)))   # as main() writes it
    f = tmp_path / 'map.json'
    f.write_text(json.dumps(m))
    assert PC.main(['--schedule', str(PC.ROOT / FLAT), '--map', str(f)]) == 1
    assert PC.main(['--schedule', str(PC.ROOT / QBPC), '--map', str(f)]) == 0
    assert PC.map_relays(dict(emission_delta=dict(col_h9=dict(off=0)))) == set()
    assert PC.map_relays(dict(core_reset_wavefront=[])) == set()
    with pytest.raises(ValueError, match='without a recognised'):
        PC.map_relays(dict(emission_delta=dict(col_h9=dict(off=1))))


def test_plan_phase_refuses_a_bound_pin_cycle_kit(monkeypatch, tmp_path, pc_kit):
    """the committed flat calendar, with the master's bound kit replaced by the pin-cycle form: refused before pricing"""
    (tmp_path / 'kit').mkdir()
    (tmp_path / 'kit/col_h9.sv').write_text(pc_kit)
    monkeypatch.delenv('OT_S81_FRAME_SOURCE_ROOT', raising=False)
    monkeypatch.delenv('OT_S81_SELECTED_SOURCE_ROOT', raising=False)
    monkeypatch.setattr(PC, 'KIT', str(tmp_path / 'kit/%s.sv'))
    with pytest.raises(ValueError, match='unaccounted qbank pin cycle'):
        RP.plan_phase('col_h9', [], None, None, 4, land_e=2, frame_schedule=PC.ROOT / FLAT)
