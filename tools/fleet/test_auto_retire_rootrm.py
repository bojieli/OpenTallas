"""auto_retire.remove_tree: root-owned leftovers are removed by the root fallback, only for a real path below a scratch claude root (DISK 12-01)."""
import os
import auto_retire as AR


def test_remove_tree_plain(tmp_path):
    d = tmp_path / "a" / "b"
    d.mkdir(parents=True)
    (d / "f").write_text("x")
    AR.remove_tree(str(tmp_path / "a"), rootrm=lambda q: (_ for _ in ()).throw(AssertionError("no fallback needed")))
    assert not (tmp_path / "a").exists()


def test_no_root_fallback_outside_scratch(tmp_path, monkeypatch):
    d = tmp_path / "keep"
    d.mkdir()
    monkeypatch.setattr(AR.shutil, "rmtree", lambda *a, **k: None)
    monkeypatch.setattr(AR.os.path, "realpath", lambda q: "/var/tmp/elsewhere/keep")   # pytest tmp may itself sit under a scratch root
    calls = []
    AR.remove_tree(str(d), rootrm=calls.append)
    assert calls == [] and d.exists()


def test_root_fallback_for_scratch_leftover(monkeypatch):
    p = "/srv/opentallas-scratch2/claude/lane/tree"
    monkeypatch.setattr(AR.subprocess, "run", lambda *a, **k: None)
    monkeypatch.setattr(AR.shutil, "rmtree", lambda *a, **k: None)
    for n, v in (("lexists", True), ("islink", False), ("isdir", True)):
        monkeypatch.setattr(AR.os.path, n, lambda q, v=v: v)
    monkeypatch.setattr(AR.os.path, "realpath", lambda q: q)
    calls = []
    AR.remove_tree(p, rootrm=calls.append)
    assert calls == [p]
    calls.clear()
    AR.remove_tree("/srv/opentallas-scratch2/claude/lane", rootrm=calls.append)
    assert calls == []
