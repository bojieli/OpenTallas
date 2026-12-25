"""FLEET-HEALTH 12-05: a mirror branch checked out in a worktree must not fail the whole fetch."""
import importlib.machinery
import importlib.util
import subprocess
from pathlib import Path

L = importlib.machinery.SourceFileLoader("ot_git_mirror_wt", str(Path(__file__).with_name("ot-git-mirror")))
M = importlib.util.module_from_spec(importlib.util.spec_from_loader(L.name, L))
L.exec_module(M)


def g(d, *a):
    subprocess.run(["git", "-C", str(d), "-c", "user.name=t", "-c", "user.email=t@t", *a], check=True, capture_output=True)


def test_fetch_skips_checked_out_branch(tmp_path, monkeypatch):
    up, mir = tmp_path / "up", tmp_path / "m.git"
    up.mkdir()
    g(up, "init", "-q", "-b", "main")
    g(up, "commit", "-q", "--allow-empty", "-m", "a")
    g(up, "branch", "claude/held")
    subprocess.run(["git", "clone", "-q", "--bare", str(up), str(mir)], check=True)
    g(mir, "config", "--add", "remote.origin.fetch", "+refs/heads/main:refs/heads/main")
    g(mir, "config", "--add", "remote.origin.fetch", "refs/heads/claude/*:refs/heads/claude/*")
    g(mir, "worktree", "add", "-q", str(tmp_path / "wt"), "claude/held")
    g(up, "commit", "-q", "--allow-empty", "-m", "b")
    g(up, "branch", "-f", "claude/held", "main")
    g(up, "branch", "claude/new")
    monkeypatch.setattr(M, "MIRROR", mir)
    assert M.checked_out_lanes() == ["refs/heads/claude/held"]
    r = M.fetch_origin()
    assert r.returncode == 0, r.stderr
    rev = lambda d, ref: subprocess.run(["git", "-C", str(d), "rev-parse", ref], capture_output=True, text=True).stdout
    assert rev(mir, "main") == rev(up, "main")
    assert rev(mir, "claude/new") == rev(up, "main")
    assert rev(mir, "claude/held") != rev(up, "main")
