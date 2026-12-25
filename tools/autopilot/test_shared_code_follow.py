"""SHARED-CODE 11-28 (OWNER: no pinned versions, one shared code base): a die tools pin "current" follows rt/current."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import apply_reviewed_tree_marker as ARM   # noqa: E402
import kit_wave as KW                      # noqa: E402
import ot_build_hub as OBH                 # noqa: E402
import private_rt_default as PR            # noqa: E402
import publish_apply as PA                 # noqa: E402
import rt_current as RC                    # noqa: E402
import tools_lag as TL                     # noqa: E402

SHA = "cd" * 20


def _rt(tmp_path, monkeypatch):
    root = tmp_path / "rt"
    (root / SHA[:12] / "tools").mkdir(parents=True)
    (root / f"{SHA[:12]}.manifest.json").write_text(json.dumps({"sha": SHA}))
    os.symlink(SHA[:12], root / "current")
    monkeypatch.setattr(RC, "RT_ROOT", str(root))
    return root


def test_event_rt_current_resolves_to_rt_current(tmp_path, monkeypatch):
    _rt(tmp_path, monkeypatch)
    assert PR.event_rt({"dies": {"s81": {"tools_sha": "current"}}}, "s81") == SHA
    assert PR.event_rt({"dies": {"s81": {"tools_sha": "b521092f9e17"}}}, "s81") == "b521092f9e17"   # a hex pin is still read


def test_tools_lag_pin_of_current(tmp_path, monkeypatch):
    _rt(tmp_path, monkeypatch)
    assert TL.pin_of({"tools_sha": "current"}) == SHA
    assert TL.pin_of({"tools_sha": "0123456789ab"}) == "0123456789ab"


def test_marker_tools_pin_current_accepted(tmp_path):
    ARM.check_tools_pin({"tools_sha": "current"}, str(tmp_path / "rt"))
    ARM.check_tools_pin({"tools_sha": "rt/current"}, str(tmp_path))


def test_event_env_without_rt_pin_when_following_current(tmp_path):
    applied = {"applied": "qc", "event": "E1", "source": "/scratch/t"}
    cfg = {"event": "E1", "src": "/scratch/t", "tools_sha": "current", "kit_rtl": {"bind_out": "/scratch/t/bind"}}
    path = PA.write_published_event_env(tmp_path, applied, cfg)
    env = PA.EE.load(str(path))
    assert "OT_EVENT_RT" not in env and env["OT_EVENT"] == "E1" and env["OT_RUN_PREFLIGHT"] == "fail"


def test_postbind_pin_current_resolves_now(tmp_path, monkeypatch):
    root = _rt(tmp_path, monkeypatch)
    obj = {"marker": {"config": {"tools_sha": "current", "tools_rt_root": str(root)}}}
    monkeypatch.setattr(PA, "candidate_bind_args", lambda o: ({"src": "/t", "plan": "/t/p.json", "asbuilt": "", "scope": "", "bind_out": "/t/b"}, ["intel1"]))
    spec = PA.postbind_spec(obj, "s1")
    assert spec["tools_sha"] == SHA


def test_auto_rebind_rt_current(monkeypatch):
    assert OBH.die_rt({"dies": {"s81": {"tools_sha": "current"}}}, "s81") is None


def test_skew_moot_for_rt_tool_dies(monkeypatch):
    monkeypatch.setattr(KW, "scheduler_rt", lambda root=None: ("/rt/0123456789ab", "0123456789ab" + "0" * 28))
    cfg = {"dies": {"a": {}, "b": {"tools_from_rt": False}, "c": {"tool_skew_measure": True}}}
    assert KW.skew_moot(cfg, "a") is True
    assert KW.skew_moot(cfg, "b") is False
    assert KW.skew_moot(cfg, "c") is False
    monkeypatch.setattr(KW, "scheduler_rt", lambda root=None: (None, None))
    assert KW.skew_moot(cfg, "a") is False                  # a lane checkout (not an rt snapshot): measured as before
