"""FLEET-FIX 12-19 (PR-REVIEW-355-R2): ot-autoclean's class-a delete() re-scans for holders FRESH, once per tree, right before rm_tree.
A stale cached 'no holder' answer plus a holder that starts after it must refuse the whole-tree delete.
    python3 -m pytest tools/fleet/test_ot_autoclean_fresh_holder.py"""
import importlib.util
import os
import subprocess
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ot_autoclean_fresh", HERE / "ot-autoclean.py")
ac = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ac)
G = ac._dg


def job():
    j = ac.Job.__new__(ac.Job)
    j.a = type("A", (), {"rm_jobs": 1, "aggressive": False, "state": "/nonexistent-state"})()
    return j


@pytest.fixture
def tree(tmp_path, monkeypatch):
    top = Path(os.path.realpath(tmp_path)) / "c5.replicating-77"
    (top / "sub").mkdir(parents=True)
    (top / "sub" / "f.odb").write_text("x")
    monkeypatch.setattr(ac, "guard_refuse", lambda p, t=None: None)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=None: "")
    monkeypatch.setattr(G, "fleet_refusal", lambda t, *a, **kw: None)
    return top


def test_no_holder_still_deletes(tree, monkeypatch):
    monkeypatch.setattr(G, "live_text", lambda *a, **kw: "")
    job().delete("a", [str(tree)])
    assert not tree.exists()


def test_stale_cache_then_a_real_holder_refuses(tree, monkeypatch):
    """the cached scan said 'nothing'; a holder starts afterwards: the fresh scan must see it"""
    cached = {"text": ""}

    def fake_live_text(skip=(), ttl=20):
        if ttl == 0:                                      # fresh=True: a real /proc read
            return G._live_text(skip)
        return cached["text"]                             # the stale cached answer
    monkeypatch.setattr(G, "live_text", fake_live_text)
    assert G.live_text() == ""                            # the cache answer is 'no holder'
    p = subprocess.Popen(["sleep", "60"], cwd=str(tree))  # the holder starts AFTER that answer
    try:
        time.sleep(0.3)
        with pytest.raises(OSError, match="live holder"):
            job().delete("a", [str(tree)])
        assert (tree / "sub" / "f.odb").exists()
    finally:
        p.kill()
        p.wait()


def test_the_scan_is_fresh_and_runs_once_per_tree(tree, monkeypatch):
    seen = []
    monkeypatch.setattr(G, "live_usage_refusal", lambda t, ptext=None, *, fresh=False: (seen.append((t, fresh)) or None))
    job().delete("a", [str(tree)])
    assert seen == [(str(tree), True)]


def test_class_b_files_are_not_scanned(tmp_path, monkeypatch):
    f = tmp_path / "x.log"
    f.write_text("x")
    monkeypatch.setattr(ac, "guard_refuse", lambda p, t=None: None)
    monkeypatch.setattr(G, "live_usage_refusal", lambda *a, **kw: pytest.fail("class b must not scan per file"))
    job().delete("b", [str(f)])
    assert not f.exists()
