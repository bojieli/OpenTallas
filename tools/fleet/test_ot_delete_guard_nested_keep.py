"""FLEET-R3 12-03: a tree with a .keep anywhere below is neither unsealed nor deleted whole"""
import importlib.util
import os
import stat
from pathlib import Path

import pytest

import ot_delete_guard as G

spec = importlib.util.spec_from_file_location("ot_autoclean_nested", Path(__file__).with_name("ot-autoclean.py"))
ac = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ac)


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores directory write bits")
def test_nested_keep_in_a_sealed_subfolder(tmp_path, monkeypatch):
    top = Path(os.path.realpath(tmp_path)) / "attempt_1"
    inner = top / "ff_exact_tool" / "ff_exact"
    inner.mkdir(parents=True)
    (inner / ".keep").write_text("")
    (inner / "view.lib").write_text("x")
    inner.chmod(0o555)
    monkeypatch.setattr(ac, "guard_refuse", lambda p, t=None: G.keep_refusal(p))
    job = ac.Job.__new__(ac.Job)
    job.a = type("A", (), {"rm_jobs": 1, "aggressive": False})()
    try:
        assert "below" in (G.keep_refusal(str(top)) or "")
        with pytest.raises(OSError, match="delete guard"):
            job.delete("a", [str(top)])
        assert (inner / "view.lib").exists() and stat.S_IMODE(inner.stat().st_mode) == 0o555
    finally:
        inner.chmod(0o755)


def test_tracked_repository_placeholder_and_symlinks_do_not_hold(tmp_path):
    top = Path(os.path.realpath(tmp_path)) / "src"
    held = tmp_path / "held"
    held.mkdir()
    (held / ".keep").write_text("")
    levers = Path(str(top) + os.path.dirname(G.TRACKED_KEEP))
    levers.mkdir(parents=True)
    (levers / ".keep").write_text("")
    (top / "link").symlink_to(held)
    assert G.nested_keep(str(top)) is None
