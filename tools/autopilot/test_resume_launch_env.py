"""RESUME-ENV-1129: a reviewed resume keeps the first launch's env and goal (OT_KPG_FULL=1 and the rest)."""
import json
import os
from pathlib import Path

import kit_wave as KW
import launch_gate as KPG
import placement_visual_agent as PVA

LAUNCH = {"OT_KPG_FULL": "1", "OT_LBL_GATE": "0", "KW_PROBE_INLINE": "1", "AP_ADMISSION_HUB": "h"}


def spec_at(tmp_path, private=True):
    p = tmp_path / "spec.json"
    p.write_text(json.dumps({"private": private, "die": "d", "item": "i"}))
    return p


def clear(monkeypatch):
    for k in list(os.environ):
        if k.startswith(("OT_", "KW_", "AP_")):
            monkeypatch.delenv(k)


def test_resume_restores_env_and_goal(tmp_path, monkeypatch):
    monkeypatch.setattr(os, "environ", dict(os.environ))
    clear(monkeypatch)
    os.environ.update(LAUNCH, KW_DRIVER_FROM="x", KW_RUNITEM_UNIT="u", OT_API_TOKEN="s", PATH=os.environ["PATH"])
    spec = spec_at(tmp_path)
    KW.save_launch_env(spec, "route")
    saved = json.loads((tmp_path / KW.LAUNCH_ENV).read_text())
    assert saved["env"] == LAUNCH and saved["goal"] == "route"
    clear(monkeypatch)                                       # the resume unit starts bare
    os.environ["OT_LBL_GATE"] = "1"                          # set by the resumer: wins
    assert KW.restore_launch_env(spec) == "route"
    assert os.environ["OT_KPG_FULL"] == "1" and os.environ["KW_PROBE_INLINE"] == "1" and os.environ["OT_LBL_GATE"] == "1"
    monkeypatch.setattr(KPG, "flags", lambda *a, **k: [{"rule": "R", "proven": True}])
    monkeypatch.setattr(KPG, "tables", lambda *a, **k: {})
    assert KPG.private_goal("d", "i", "route", log=lambda m: None) == "route"
    del os.environ["OT_KPG_FULL"]
    assert KPG.private_goal("d", "i", "route", log=lambda m: None) == "route"          # KPG-REPORT-1201: never lowered by default
    os.environ["OT_KPG_DEMOTE"] = "1"
    assert KPG.private_goal("d", "i", "route", log=lambda m: None) == "place"


def test_old_or_wave_spec_records_nothing(tmp_path):
    spec = spec_at(tmp_path, private=False)
    KW.save_launch_env(spec, None)
    assert not (tmp_path / KW.LAUNCH_ENV).exists()
    assert KW.restore_launch_env(spec) is None


def test_agent_resume_unit_carries_env():
    assert "*setenv" in PVA.RESUME and "launch_env.json" in PVA.RESUME
    compile(PVA.RESUME, "resume", "exec")
    assert KW.LAUNCH_ENV == "launch_env.json"
