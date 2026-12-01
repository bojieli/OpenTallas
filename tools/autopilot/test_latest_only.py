import json
from types import SimpleNamespace

import pytest

import autopilot as AP
import kit_wave as KW


CURRENT = "1" * 12
PREVIOUS = "2" * 12
DIE = "s81"
ITEM = "one"
CONFIG = {"dies": {DIE: {"event": "live", "plan": "/current/plan.json", "src": "/current", "src_sha": "base"}}}
SPEC = {"die": DIE, "item": ITEM, "event": "live", "plan": "/current/plan.json", "src": "/current", "src_sha": "base",
        "tools_sha": CURRENT}


def test_wave_decision_keeps_exact_inputs_and_refuses_stale_versions():
    assert not KW.latest_spec_issue(CONFIG, SPEC, CURRENT)
    assert "runtime" in KW.latest_spec_issue(CONFIG, SPEC, PREVIOUS)
    assert "event" in KW.latest_spec_issue(CONFIG, dict(SPEC, event="old"), CURRENT)
    assert "src changed" in KW.latest_spec_issue(CONFIG, dict(SPEC, src="/old"), CURRENT)
    assert "generator overlay" in KW.latest_spec_issue(CONFIG, dict(SPEC, gen_pins=["older"]), CURRENT)
    same_runtime = {"sha": CURRENT, "rt": f"/rt/{CURRENT}", "files": {"relay_bay.py": "same"}}
    assert not KW.latest_spec_issue(CONFIG, dict(SPEC, gen_pins=same_runtime), CURRENT)
    assert not KW.latest_spec_issue(CONFIG, dict(SPEC, event="new-candidate"), CURRENT, candidate=True)


def test_latest_bind_recovery_excludes_cores_and_item_input_overrides(monkeypatch):
    rows = [{"item": "baseline"}, {"item": "override"}, {"item": "core", "kind": "core"}]
    cfg = {"dies": {DIE: {"kit_rtl": {"mode": "bind"}, "item_inputs": {"override": {"plan": "/other/plan"}}}}}
    previous = {"tools_rt": f"/rt/{CURRENT}", "tools_sha": CURRENT,
                "gen_pins": {"rt": f"/rt/{PREVIOUS}", "sha": PREVIOUS}}
    monkeypatch.setattr(KW, "rt_tools_fields", lambda *_: previous)
    assert set(KW.latest_bind_stale(cfg, DIE, rows, CURRENT)) == {"baseline"}
    previous.pop("gen_pins")
    assert KW.latest_bind_stale(cfg, DIE, rows, CURRENT) == {}


def _rows(tmp_path, **spec):
    (tmp_path / "LATEST-ONLY").touch()
    (tmp_path / "spec.json").write_text(json.dumps(dict(SPEC, **spec)))
    return SimpleNamespace(DRY=False, AP_DIR=tmp_path, log=lambda *_: None, sh=lambda *_a, **_k: pytest.fail("a unit was stopped"))


@pytest.mark.parametrize("status", ["LAUNCHING", "RUNNING", "ENQUEUED", "ROUTE-HELD"])
def test_runtime_promotion_alone_retires_nothing(tmp_path, monkeypatch, status):
    ap = _rows(tmp_path, tools_sha=PREVIOUS, gen_pins=["older"])
    monkeypatch.setattr(KW, "promoted_rt_sha", lambda: CURRENT)
    monkeypatch.setattr(KW, "stop_on_fleet_bg", lambda *_: pytest.fail("a container was stopped"))
    row = {"status": status, "die": DIE, "item": ITEM, "dir": str(tmp_path), "unit": "exact.service"}
    KW.retire_stale_versions(ap, CONFIG, {"items": {"one": row}}, {}, tmp_path)
    assert row["status"] == status


@pytest.mark.parametrize("status,queued,retired", [("LAUNCHING", None, False), ("RUNNING", None, False), ("ENQUEUED", "q", False),
                                                   ("ROUTE-HELD", "q", False), ("ROUTE-HELD", None, True)])
def test_changed_flow_inputs_retire_only_an_unrouted_held_row(tmp_path, monkeypatch, status, queued, retired):
    ap = _rows(tmp_path, src="/old")
    monkeypatch.setattr(KW, "stop_on_fleet_bg", lambda *_: pytest.fail("a container was stopped"))
    row = {"status": status, "die": DIE, "item": ITEM, "dir": str(tmp_path), "unit": "exact.service", "q_id": queued}
    KW.retire_stale_versions(ap, CONFIG, {"items": {"one": row}}, {}, tmp_path)
    assert (row["status"] == "CANCELLED") is retired


def test_flow_input_issue_ignores_the_runtime():
    assert not KW.flow_input_issue(CONFIG, dict(SPEC, tools_sha=PREVIOUS, gen_pins=["older"]))
    assert "plan changed" in KW.flow_input_issue(CONFIG, dict(SPEC, plan="/old"))


def test_autopilot_has_no_runtime_cancel():
    assert not hasattr(AP, "retire_stale_running") and not hasattr(AP, "latest_submit_allowed")


def test_late_eco_checks_exact_plan_and_checkpoint_runtime(tmp_path, monkeypatch):
    (tmp_path / "spec.json").write_text(json.dumps(SPEC))
    kit = "/kit"
    location = "owner:" + kit
    rows = {(DIE, ITEM, SPEC["event"], location): {"dir": str(tmp_path)}}
    monkeypatch.setattr(KW, "promoted_rt_sha", lambda: CURRENT)
    monkeypatch.setattr(AP, "latest_wave_snapshot", lambda: (CONFIG, rows))
    candidate = {"die": DIE, "name": ITEM, "host": "route-host", "wave_kit": location}

    assert AP.latest_eco_runtime(candidate, kit) == (CURRENT, "")
    assert "selected ECO kit differs" in AP.latest_eco_runtime(candidate, "/other")[1]
    (tmp_path / "spec.json").write_text(json.dumps(dict(SPEC, tools_sha=PREVIOUS)))
    assert AP.latest_eco_runtime(candidate, kit) == (CURRENT, "")
    (tmp_path / "spec.json").write_text(json.dumps(dict(SPEC, event="old", grt_arm={"candidate": True})))
    assert "event changed" in AP.latest_eco_runtime(candidate, kit)[1]
