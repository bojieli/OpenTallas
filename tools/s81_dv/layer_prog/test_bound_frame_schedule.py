"""a programme for a bound die takes only frame schedules made for the frame, its plan and every relay stage in it"""
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import dv_layer_compile as C  # noqa: E402
from layer_prog import lower_xs as X  # noqa: E402

M, F = 'col_h10_l4_lp_asb_x', 'u_f_0L01'


@pytest.fixture
def frame(tmp_path, monkeypatch):
    plan = tmp_path / 'plan.json'
    plan.write_text('{}')
    monkeypatch.setenv('OT_XS_ASB_SCHEDULE_DIR', str(tmp_path))
    for name in ('OT_S81_FRAME_PLAN', 'OT_XS_FRAME_COHORT_MAP', X.BOUND_PLAN_ENV):
        monkeypatch.setenv(name, '')                                       # so that the old value comes back after the test
        monkeypatch.delenv(name)
    monkeypatch.setattr(X, 'qualify_frame_source', lambda *a, **k: None)
    monkeypatch.setattr(X, 'frame_manifest', lambda: (None, None))

    def write(over=None, **top):
        bound = dict(plan_sha256=hashlib.sha256(b'{}').hexdigest(), frame_instance=F, relay_depth_rows=3,
                     relay_depth_scheduled=dict(u_r1=3))
        bound.update(over or {})
        s = tmp_path / 'frames' / F / (M + '_schedule.json')
        s.parent.mkdir(parents=True, exist_ok=True)
        s.write_text(json.dumps(dict(bound_plan={k: v for k, v in bound.items() if v is not None}, **top)))
        (s.parent / (M + '_check.json')).write_text(json.dumps(dict(
            verdict='PASS', fails=[], schedule_sha256=hashlib.sha256(s.read_bytes()).hexdigest())))
        return s
    return plan, write


def test_complete_schedule_is_taken(frame, monkeypatch):
    plan, write = frame
    s = write()
    C.bound_frame_plan(plan)
    assert X.source_frame_schedule(M, F) == s
    assert X.source_frame_schedule(M, F) == write(dict(relay_depth_rows=0, relay_depth_scheduled=None))   # a frame without relays


@pytest.mark.parametrize('over, top, why', [
    (dict(relay_depth_scheduled=None), {}, '3 relay rows of frame u_f_0L01 are not in its schedule'),
    (dict(relay_depth_rows=None, relay_depth_scheduled=None), {}, 'does not name its relay stages'),
    (dict(plan_sha256='0' * 64), {}, 'made from another plan'),
    ({}, dict(relay_depth_internal_skipped=['u_r1.u_e3_a.i']), 'inside an element'),
])
def test_incomplete_schedule_stops_only_the_bound_programme(frame, over, top, why):
    plan, write = frame
    s = write(over, **top)
    assert X.source_frame_schedule(M, F) == s                             # not bound: as before
    C.bound_frame_plan(plan)
    with pytest.raises(ValueError, match=why):
        X.source_frame_schedule(M, F)
    C.bound_frame_plan(None)
    assert X.source_frame_schedule(M, F) == s


def test_one_schedule_per_block_type_stops(frame, tmp_path):
    plan, write = frame
    s = write()
    for n in ('_schedule.json', '_check.json'):
        (tmp_path / (M + n)).write_text((s.parent / (M + n)).read_text())
    rec = json.loads((tmp_path / (M + '_schedule.json')).read_text())
    del rec['bound_plan']['frame_instance']
    p = tmp_path / (M + '_schedule.json')
    p.write_text(json.dumps(rec))
    (tmp_path / (M + '_check.json')).write_text(json.dumps(dict(verdict='PASS', schedule_sha256=hashlib.sha256(p.read_bytes()).hexdigest())))
    assert X.source_frame_schedule(M, 'u_f_0L02') == p
    C.bound_frame_plan(plan)
    for master, inst, why in ((M, 'u_f_0L02', 'needs its own schedule'), (M, None, 'without an extracted schedule'),
                              ('col_h10_l4_lp', F, 'without an extracted schedule'), ('col_h10', F, 'without an extracted schedule')):
        with pytest.raises(ValueError, match=why):
            X.source_frame_schedule(master, inst)


def test_two_plans_stop(frame, tmp_path, monkeypatch):
    plan, _ = frame
    other = tmp_path / 'other.json'
    other.write_text('{"a": 1}')
    monkeypatch.setenv('OT_S81_FRAME_PLAN', str(other))
    with pytest.raises(ValueError, match='another plan'):
        C.bound_frame_plan(plan)


def test_a_bound_programme_carries_the_mark(monkeypatch):
    assert C.programme_status(False) == {}
    assert C.programme_status(True)['programme_status'] == 'PROGRAMME NOT PROVEN' and C.programme_status(True)['programme_open']
    monkeypatch.setattr(C, 'PROGRAMME_OPEN', ())
    assert C.programme_status(True) == {}
