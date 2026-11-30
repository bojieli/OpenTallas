import json
from types import SimpleNamespace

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


def test_stale_exact_placement_is_retired_without_enqueue(tmp_path, monkeypatch):
    (tmp_path / "LATEST-ONLY").touch()
    (tmp_path / "spec.json").write_text(json.dumps(dict(SPEC, tools_sha=PREVIOUS)))
    monkeypatch.setattr(KW, "promoted_rt_sha", lambda: CURRENT)
    ap = SimpleNamespace(AP_DIR=tmp_path, log=lambda *_: None)
    row = {"status": "ROUTE-HELD", "die": DIE, "item": ITEM, "dir": str(tmp_path)}
    KW.enqueue_pass(ap, CONFIG, {}, row, {})
    assert row["status"] == "CANCELLED"
    assert row["class"] == "SUPERSEDED"
    assert "regenerate before routing" in row["reason"]


def test_worker_marker_only_gates_installed_runtime(tmp_path, monkeypatch):
    (tmp_path / "LATEST-ONLY").touch()
    spec = tmp_path / "spec.json"
    spec.write_text(json.dumps(dict(SPEC, tools_sha=PREVIOUS)))
    monkeypatch.setattr(KW, "AP_DIR", tmp_path)
    monkeypatch.setattr(KW, "scheduler_rt", lambda: (None, None))
    monkeypatch.setattr(KW, "pin_driver_refusal", lambda _: "existing refusal")
    monkeypatch.setattr(KW, "pin_refuse", lambda *_: 7)
    assert KW._run_item(spec) == 7

    monkeypatch.setattr(KW, "scheduler_rt", lambda: (f"/rt/{CURRENT}", CURRENT))
    monkeypatch.setattr(KW, "promoted_rt_sha", lambda: CURRENT)
    assert KW._run_item(spec) == 2
    spec.write_text(json.dumps(SPEC))
    assert KW._run_item(spec) == 7


def test_retiring_running_wave_targets_exact_units_and_keeps_signed(tmp_path, monkeypatch):
    (tmp_path / "LATEST-ONLY").touch()
    (tmp_path / "spec.json").write_text(json.dumps(dict(SPEC, tools_sha=PREVIOUS)))
    (tmp_path / "place_service.json").write_text(json.dumps({"unit": "exact-place.service"}))
    (tmp_path / "state.json").write_text(json.dumps({"jobs": {"queued": {"status": "RUNNING", "unit": "exact-route.service"}}}))
    monkeypatch.setattr(KW, "promoted_rt_sha", lambda: CURRENT)
    monkeypatch.setattr(KW, "attempt_root", lambda row: row["dir"])
    units, roots = [], []
    monkeypatch.setattr(KW, "stop_on_fleet_bg", lambda _, matches: roots.extend(matches))
    ap = SimpleNamespace(DRY=False, log=lambda *_: None, sh=lambda argv, **kwargs: units.append(argv[-1]))
    running = {"status": "RUNNING", "die": DIE, "item": ITEM, "dir": str(tmp_path), "unit": "exact-gen.service"}
    queued = dict(running, status="ENQUEUED", q_id="queued", unit=None)
    completed_root = tmp_path / "completed"
    completed_root.mkdir()
    (completed_root / "spec.json").write_text(json.dumps(dict(SPEC, tools_sha=PREVIOUS)))
    signed = dict(running, dir=str(completed_root), status="ENQUEUED", q_status="SIGNED", unit="completed")
    alias = dict(signed, q_status=None, unit="shared-completed-root")
    KW.retire_stale_versions(ap, CONFIG, {"items": {"running": running, "queued": queued, "signed": signed, "alias": alias}}, {}, tmp_path)
    assert set(units) == {"exact-gen.service", "exact-place.service", "exact-route.service"}
    assert set(roots) == {str(tmp_path)}
    assert running["status"] == queued["status"] == "CANCELLED"
    assert signed["q_status"] == "SIGNED" and signed["status"] == "ENQUEUED"


def test_autopilot_retries_cannot_submit_stale_placement(tmp_path, monkeypatch):
    (tmp_path / "LATEST-ONLY").touch()
    monkeypatch.setattr(AP, "AP_DIR", tmp_path)
    monkeypatch.setattr(KW, "promoted_rt_sha", lambda: CURRENT)
    monkeypatch.setattr(AP, "log", lambda *_: None)
    monkeypatch.setattr(AP, "set_status", lambda _, job, status, __: job.update(status=status))
    job = {"id": "exact", "kit_runtime": PREVIOUS}
    assert not AP.latest_submit_allowed({}, job)
    assert job["status"] == "CANCELLED"
    assert AP.latest_submit_allowed({}, {"id": "fresh", "kit_runtime": CURRENT})


def test_late_eco_checks_exact_plan_and_checkpoint_runtime(tmp_path, monkeypatch):
    (tmp_path / "spec.json").write_text(json.dumps(SPEC))
    kit = "/kit"
    location = "owner:" + kit
    rows = {(DIE, ITEM, SPEC["event"], location): {"dir": str(tmp_path)}}
    monkeypatch.setattr(KW, "promoted_rt_sha", lambda: CURRENT)
    monkeypatch.setattr(AP, "latest_wave_snapshot", lambda: (CONFIG, rows))
    candidate = {"die": DIE, "name": ITEM, "host": "route-host", "wave_kit": location}
    probe = {"kit_runtime": CURRENT}

    def read_stamp(host, script, args, timeout):
        assert (host, script, args) == ("route-host", AP.PROBE_KIT_RT, {"kit": kit})
        return probe
    monkeypatch.setattr(AP, "rpy", read_stamp)

    assert AP.latest_eco_runtime(candidate, kit) == (CURRENT, "")
    assert "selected ECO kit differs" in AP.latest_eco_runtime(candidate, "/other")[1]
    probe["kit_runtime"] = PREVIOUS
    assert "ECO kit runtime" in AP.latest_eco_runtime(candidate, kit)[1]
    (tmp_path / "spec.json").write_text(json.dumps(dict(SPEC, event="old", grt_arm={"candidate": True})))
    assert "event changed" in AP.latest_eco_runtime(candidate, kit)[1]



def test_running_standalone_job_is_stopped_on_promotion(tmp_path, monkeypatch):
    (tmp_path / "LATEST-ONLY").touch()
    monkeypatch.setattr(AP, "AP_DIR", tmp_path)
    monkeypatch.setattr(AP, "DRY", False)
    monkeypatch.setattr(KW, "promoted_rt_sha", lambda: CURRENT)
    monkeypatch.setattr(AP, "log", lambda *_: None)
    monkeypatch.setattr(AP, "set_status", lambda _, job, status, __: job.update(status=status))
    units, stopped = [], []
    monkeypatch.setattr(AP, "sh", lambda argv, **_: units.append(argv[-1]))
    monkeypatch.setattr(AP, "stop_cancelled", lambda job, _: stopped.append(job["id"]))
    stale = {"id": "old", "path": "/old", "unit": "exact-unit.service", "status": "RUNNING", "kit_runtime": PREVIOUS}
    fresh = dict(stale, id="new", path="/fresh", kit_runtime=CURRENT)
    alias = dict(stale, id="shared", path=fresh["path"])
    terminal = dict(stale, id="record", path="/record", status="SIGNED")
    AP.retire_stale_running({"jobs": {job["id"]: job for job in (stale, fresh, alias, terminal)}})
    assert units == ["exact-unit.service"] and stopped == ["old"]
    assert stale["status"] == "CANCELLED"
    assert fresh["status"] == alias["status"] == "RUNNING"
    assert terminal["status"] == "SIGNED"
