"""FLEET-HEALTH 12-05: the geometric repack runs in its own unit, never inside the tick with a 900 s kill."""
import importlib.machinery
import importlib.util
import subprocess
from pathlib import Path

L = importlib.machinery.SourceFileLoader("ot_merge_queue_repack", str(Path(__file__).with_name("ot-merge-queue")))
M = importlib.util.module_from_spec(importlib.util.spec_from_loader(L.name, L))
L.exec_module(M)


def test_start_repack_uses_detached_unit(tmp_path, monkeypatch):
    seen = []
    monkeypatch.setattr(M, "log", lambda *a: None)
    ok = M.start_repack(tmp_path, runner=lambda cmd, **k: seen.append(cmd) or subprocess.CompletedProcess(cmd, 0, "", ""))
    assert ok and seen[0][:3] == ["systemd-run", "--user", "--collect"] and "--geometric=2" in seen[0]
    assert seen[0][seen[0].index("git") + 1] == "repack"          # live_pack_processes defers on exactly this


def test_pack_guard_returns_after_starting_the_unit(tmp_path, monkeypatch):
    monkeypatch.setattr(M, "DRY", False)
    monkeypatch.setattr(M, "pack_count", lambda repo=None: 5000)
    monkeypatch.setattr(M, "live_pack_processes", lambda repo: [])
    started = []
    monkeypatch.setattr(M, "start_repack", lambda repo: started.append(repo) or True)
    monkeypatch.setattr(M, "git", lambda *a, **k: (_ for _ in ()).throw(AssertionError("midx write beside a running repack")))
    assert M.pack_guard(tmp_path) == 5000 and started == [tmp_path]
