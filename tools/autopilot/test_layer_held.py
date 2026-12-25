"""LAYER-DEFAULT round 5: autopilot.layer_held judges a job for its REAL goal, and the cached verdict goes stale with the kit.
    python3 -m pytest -q tools/autopilot/test_layer_held.py"""
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fleet"))
import autopilot as AP  # noqa: E402
import ot_m12_hold as H  # noqa: E402

M8 = "export MAX_ROUTING_LAYER = M8\n"
M9 = "export MAX_ROUTING_LAYER = M9\n"


@pytest.fixture(autouse=True)
def _env(monkeypatch):
    for k in ("OT_ALLOW_LOW_STACK", "OT_ALLOW_LOW_STACK_REASON", "OT_LAYER_PROBE"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setattr(H, "EXCEPTIONS", "/nonexistent")
    lines = []
    monkeypatch.setattr(AP, "log", lines.append)
    return lines


def job(tmp_path, cfg, goal):
    k = tmp_path / "unit"
    k.mkdir(exist_ok=True)
    (k / "config.mk").write_text(cfg)
    return {"id": "j1", "die": "d", "type": "t", "path": str(k), "goal": goal}


@pytest.mark.parametrize("goal,held", [("route", True), ("finish", True), ("grt", True), ("auto", True), ("", True), (None, True),
                                       ("cts", False), ("place", False), ("floorplan", False), ("synth", False)])
def test_the_job_is_judged_for_its_own_goal(tmp_path, goal, held):
    j = job(tmp_path, M8, goal)
    assert AP.layer_held(j) is held, goal


def test_an_m9_kit_is_never_held(tmp_path):
    assert AP.layer_held(job(tmp_path, M9, "route")) is False


def test_a_recorded_reason_releases_the_job(tmp_path, monkeypatch):
    j = job(tmp_path, M8, "route")
    monkeypatch.setenv("OT_ALLOW_LOW_STACK", "1")
    monkeypatch.setenv("OT_ALLOW_LOW_STACK_REASON", "owner-accepted: fixture")
    assert AP.layer_held(j) is False


def test_a_converted_kit_is_released_on_the_stale_job_dict(tmp_path, _env):
    j = job(tmp_path, M8, "route")
    assert AP.layer_held(j) is True and j["layer_hold"]["why"]
    cfg = Path(j["path"]) / "config.mk"
    cfg.write_text(M9)                                                          # same size as the M8 text: only the mtime tells
    os.utime(cfg, (os.stat(cfg).st_atime, os.stat(cfg).st_mtime + 10))
    assert AP.layer_held(j) is False and j["layer_hold"]["why"] == ""


def test_an_unchanged_kit_is_read_once_and_logged_once(tmp_path, _env, monkeypatch):
    calls = []
    real = H.refusal
    monkeypatch.setattr(H, "refusal", lambda *a, **k: calls.append(1) or real(*a, **k))
    j = job(tmp_path, M8, "route")
    for _ in range(5):
        assert AP.layer_held(j) is True
    assert len(calls) == 1 and len([x for x in _env if x.startswith("SUBMIT-HELD j1")]) == 1
    t = [AP.time.time() + 301]                                                  # the 5-minute re-read: same verdict, not logged again
    monkeypatch.setattr(AP.time, "time", lambda: t[0])
    assert AP.layer_held(j) is True
    assert len(calls) == 2 and len([x for x in _env if x.startswith("SUBMIT-HELD j1")]) == 1


def test_a_goal_change_on_the_same_job_dict_is_rejudged(tmp_path):
    j = job(tmp_path, M8, "cts")
    assert AP.layer_held(j) is False
    j["goal"] = "route"
    assert AP.layer_held(j) is True


def test_the_hold_bucket_expires_a_cached_verdict(tmp_path, monkeypatch):
    j = job(tmp_path, M8, "route")
    t = [1000.0]
    monkeypatch.setattr(AP.time, "time", lambda: t[0])
    assert AP.layer_held(j) is True
    key1 = j["layer_hold"]["from"]
    t[0] += 301
    AP.layer_held(j)
    assert j["layer_hold"]["from"] != key1                                      # a kit on another host (no stat) is re-read at least every 5 minutes
