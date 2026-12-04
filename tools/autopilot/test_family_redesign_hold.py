"""OWNER 12-03: families under redesign get no new wave build; representatives are exempt; a signed representative lifts"""
import json
from types import SimpleNamespace

import kit_wave as KW

CFG = {"family_hold": {"s81-col": {"die": "s81", "match": ["col_h*"], "exempt": ["col_h9_rep*"], "since": 100.0, "why": "owner"}}}


def ap(tmp_path, jobs=None):
    (tmp_path / "state.json").write_text(json.dumps({"jobs": jobs or {}}))
    logs = []
    return SimpleNamespace(AP_DIR=tmp_path, log=logs.append, logs=logs)


def test_held_variant_exempt_representative_and_other_dies(tmp_path):
    a, st = ap(tmp_path), {"items": {}}
    assert KW.family_hold_refused(a, CFG, st, "s81", "col_h10_r1__t1__pv1")
    assert not KW.family_hold_refused(a, CFG, st, "s81", "col_h9_rep__t1")
    assert not KW.family_hold_refused(a, CFG, st, "s81", "slice_station__t1")
    assert not KW.family_hold_refused(a, CFG, st, "qwen_compute", "col_h10_r1")
    assert not KW.family_hold_refused(a, {}, st, "s81", "col_h10_r1")
    assert sum("FAMILY-REDESIGN-HOLD s81-col" in m for m in a.logs) == 1


def test_signed_representative_lifts(tmp_path):
    st = {"items": {"k": {"die": "s81", "item": "col_h9_rep__t1", "q_status": "SIGNED", "updated": 50.0}}}
    assert KW.family_hold_refused(ap(tmp_path), CFG, st, "s81", "col_h10_r1")                 # signed before the hold: no lift
    jobs = {"j": {"die": "s81", "status": "SIGNED", "updated": 200.0, "kit": "/x/private/col_h9_rep__t1_1203/gen/col_h9_rep__t1"}}
    a = ap(tmp_path, jobs)
    assert not KW.family_hold_refused(a, CFG, st, "s81", "col_h10_r1")
    assert any("FAMILY-REDESIGN-LIFT s81-col" in m for m in a.logs) and st["family_hold_lifted"] == {"s81-col": 100.0}


def test_launch_asks_the_family_hold(monkeypatch):
    monkeypatch.setattr(KW, "scheduler_current", lambda AP: True)
    monkeypatch.setattr(KW, "hub_launch_held", lambda *a: "")
    monkeypatch.setattr(KW, "event_pending_wait", lambda *a: False)
    monkeypatch.setattr(KW, "lbl_launch_refused", lambda *a: (_ for _ in ()).throw(AssertionError("launch went on")))
    st = {"items": {}}
    a = SimpleNamespace(AP_DIR="/nonexistent", log=lambda m: None)
    assert KW.launch(a, dict(CFG, dies={"s81": {}}), st, "s81", {"item": "col_h10_r1"}, "intel2") is None
    assert "family_hold_refused" in KW.LAUNCH_GATES
