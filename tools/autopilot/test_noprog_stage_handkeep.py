"""FLEET-HEALTH 12-05: the stage push must not replace a newer hand-installed action watchdog with the older runtime copy."""
import importlib.util
import os
import time
from pathlib import Path

# a private copy: test_noprog_stage.py assigns stubs onto the shared module without restoring them
_S = importlib.util.spec_from_file_location("noprog_stage_handkeep_copy", str(Path(__file__).with_name("noprog_stage.py")))
ns = importlib.util.module_from_spec(_S)
_S.loader.exec_module(ns)


def _setup(tmp_path, monkeypatch):
    home, rt = tmp_path / "home", tmp_path / "rt"
    (home / ".local/bin").mkdir(parents=True)
    rt.mkdir()
    (rt / "noprog_watchdog.py").write_text("v1\n")
    (rt / "noprog_stage.py").write_text("print('[]')\n")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setattr(ns, "RT_CURRENT", str(rt))
    monkeypatch.setattr(ns, "LIB", str(home / ".local/lib/noprog"))
    monkeypatch.setattr(ns, "promotion_time", lambda path=None: int(time.time()) - 3600)
    act = home / ".local/bin/action-copy"          # not the real tool name: the test fleet guard stubs those
    monkeypatch.setattr(ns, "ACTION_WATCHDOG", "~/.local/bin/action-copy")
    act.write_text("old\n")
    act.chmod(0o755)
    os.utime(act, (0, 0))
    return rt, act


def test_runtime_replaces_older_copy_then_keeps_hand_install_until_promotion(tmp_path, monkeypatch):
    rt, act = _setup(tmp_path, monkeypatch)
    ns.push_and_scan(ns.HUB)
    assert act.read_text() == "v1\n"
    act.write_text("hand fix\n")                    # newer than the promotion
    ns.push_and_scan(ns.HUB)
    assert act.read_text() == "hand fix\n"
    monkeypatch.setattr(ns, "promotion_time", lambda path=None: int(time.time()) + 60)
    (rt / "noprog_watchdog.py").write_text("v2\n")
    ns.push_and_scan(ns.HUB)
    assert act.read_text() == "v2\n"


def test_runtime_update_flows_to_an_untouched_copy(tmp_path, monkeypatch):
    rt, act = _setup(tmp_path, monkeypatch)
    ns.push_and_scan(ns.HUB)
    (rt / "noprog_watchdog.py").write_text("v2\n")
    ns.push_and_scan(ns.HUB)
    assert act.read_text() == "v2\n"
