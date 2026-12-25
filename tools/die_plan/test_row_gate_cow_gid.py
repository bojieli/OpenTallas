"""TOOLFIX 12-23 (COORD): the primary gid of the process must be the source tree's gid for bwrap --unshare-user (Errno 75 on every copy-up otherwise)."""
import os
import pwd
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import row_gate_cow as cow


def _src(tmp_path):
    src = tmp_path / "src"
    src.mkdir()
    return src


def test_same_gid_leaves_the_command_alone(tmp_path):
    src = _src(tmp_path)
    assert cow.gid_wrap(src, ["bwrap", "--x"], gid=os.stat(src).st_gid) == ["bwrap", "--x"]


def test_other_primary_gid_but_own_login_group_goes_through_sg(tmp_path, monkeypatch):
    src = _src(tmp_path)
    want = os.stat(src).st_gid
    me = pwd.getpwuid(os.getuid())
    monkeypatch.setattr(cow.pwd, "getpwuid", lambda u: type("P", (), {"pw_gid": want})())
    monkeypatch.setattr(cow.grp, "getgrgid", lambda g: type("G", (), {"gr_name": "ubuntu"})())
    got = cow.gid_wrap(src, ["bwrap", "--setenv", "A", "b c"], gid=want + 7, which=lambda n: "/usr/bin/sg")
    assert got == ["sg", "ubuntu", "-c", "bwrap --setenv A 'b c'"], got
    assert me                                                            # (real passwd entry exists; the lookup itself is stubbed)


def test_other_gid_that_is_not_the_login_group_stops_naming_both(tmp_path, monkeypatch):
    src = _src(tmp_path)
    want = os.stat(src).st_gid
    monkeypatch.setattr(cow.pwd, "getpwuid", lambda u: type("P", (), {"pw_gid": want + 1})())
    with pytest.raises(ValueError) as e:
        cow.gid_wrap(src, ["bwrap"], gid=109, which=lambda n: "/usr/bin/sg")
    assert "primary gid 109" in str(e.value) and f"gid {want}" in str(e.value) and "login gid" in str(e.value), str(e.value)


def test_no_sg_binary_also_stops(tmp_path, monkeypatch):
    src = _src(tmp_path)
    want = os.stat(src).st_gid
    monkeypatch.setattr(cow.pwd, "getpwuid", lambda u: type("P", (), {"pw_gid": want})())
    with pytest.raises(ValueError):
        cow.gid_wrap(src, ["bwrap"], gid=want + 1, which=lambda n: None)


def test_run_stops_before_creating_anything_under_out(tmp_path, monkeypatch):
    src, out = _src(tmp_path), tmp_path / "out"
    want = os.stat(src).st_gid
    monkeypatch.setattr(cow.os, "getgid", lambda: 109)
    monkeypatch.setattr(cow.pwd, "getpwuid", lambda u: type("P", (), {"pw_gid": want + 1})())
    monkeypatch.setattr(cow.shutil, "which", lambda n: "/usr/bin/" + n)
    with pytest.raises(ValueError, match="primary gid 109"):
        cow.run(["x"], src, out)
    assert not out.exists()


def test_run_launches_bwrap_through_sg_when_the_gid_differs(tmp_path, monkeypatch):
    src, out = _src(tmp_path), tmp_path / "out"
    want = os.stat(src).st_gid
    monkeypatch.setattr(cow.os, "getgid", lambda: want + 5)
    monkeypatch.setattr(cow.pwd, "getpwuid", lambda u: type("P", (), {"pw_gid": want})())
    monkeypatch.setattr(cow.grp, "getgrgid", lambda g: type("G", (), {"gr_name": "ubuntu"})())
    monkeypatch.setattr(cow.shutil, "which", lambda n: "/usr/bin/" + n)
    monkeypatch.setattr(cow, "SHARED_PRE_SLOTS", tmp_path / "slots")
    monkeypatch.setattr(cow, "SHARED_PRE_CACHE", tmp_path / "nocache")
    seen = []
    monkeypatch.setattr(cow.subprocess, "run", lambda argv, **k: seen.append(argv) or type("R", (), {"returncode": 0})())
    monkeypatch.setattr(cow, "publish_pre_baselines", lambda *a, **k: None)
    assert cow.run(["gate.py"], src, out) == 0
    assert seen[0][:3] == ["sg", "ubuntu", "-c"] and "/usr/bin/bwrap --unshare-user" in seen[0][3], seen[0]
