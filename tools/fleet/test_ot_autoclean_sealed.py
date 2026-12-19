"""FLEET-R3 12-03: a class-a delete removes a guard-approved tree that holds the owner's own mode-555 dirs; a refused
tree keeps its modes; symlink targets are never touched"""
import importlib.util
import os
import stat
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("ot_autoclean_sealed", Path(__file__).with_name("ot-autoclean.py"))
ac = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ac)

pytestmark = pytest.mark.skipif(os.geteuid() == 0, reason="root ignores directory write bits")


def sealed(tmp_path, keep_logs):
    top = Path(os.path.realpath(tmp_path)) / "attempt_1"
    outside = top.parent / "outside"
    inner = top / "ff_exact_tool" / "ff_exact"
    inner.mkdir(parents=True)
    outside.mkdir()
    (inner / "view.lib").write_text("x")
    (top / "link").symlink_to(outside)
    if keep_logs:
        (top / "ff_exact_tool" / "logs").mkdir()
        (top / "ff_exact_tool" / "logs" / "a.log").write_text("log")
    for d in (inner, inner.parent, outside):
        d.chmod(0o555)
    return top, inner, outside


def job():
    j = ac.Job.__new__(ac.Job)
    j.a = type("A", (), {"rm_jobs": 1, "aggressive": False})()
    return j


@pytest.mark.parametrize("keep_logs", [False, True])
def test_sealed_dirs_are_deleted(tmp_path, monkeypatch, keep_logs):
    top, inner, outside = sealed(tmp_path, keep_logs)
    monkeypatch.setattr(ac, "guard_refuse", lambda p, t=None: None)
    monkeypatch.setattr(ac, "live_now_refuse", lambda p: None)
    try:
        job().delete("a", [str(top)])
        assert not inner.exists()
        assert (top / "ff_exact_tool" / "logs" / "a.log").exists() if keep_logs else not top.exists()
        assert stat.S_IMODE(outside.stat().st_mode) == 0o555
    finally:
        for d in (inner.parent, inner, outside):
            if d.exists():
                d.chmod(0o755)


def test_refused_tree_keeps_its_modes(tmp_path, monkeypatch):
    top, inner, outside = sealed(tmp_path, False)
    monkeypatch.setattr(ac, "guard_refuse", lambda p, t=None: "protected")
    try:
        with pytest.raises(OSError, match="delete guard"):
            job().delete("a", [str(top)])
        assert stat.S_IMODE(inner.stat().st_mode) == 0o555 and (inner / "view.lib").exists()
    finally:
        for d in (inner.parent, inner, outside):
            d.chmod(0o755)
