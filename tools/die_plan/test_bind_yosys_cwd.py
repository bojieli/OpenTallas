"""The native bind Yosys runs in the script's directory whatever the caller's cwd: src attributes (and the $src_ digests that
plan relay_sites keys name) must not depend on where bind.py was started."""
import subprocess
from pathlib import Path

import bind_elab as E


def _run(tmp_path, monkeypatch, exe):
    out, other = tmp_path / "bind", tmp_path / "launch"
    out.mkdir(), other.mkdir()
    (out / "s.ys").write_text("# empty\n")
    seen = {}

    def fake(cmd, **kw):
        seen.update(cmd=cmd, cwd=kw.get("cwd"))
        return subprocess.CompletedProcess(cmd, 0, "", "")

    monkeypatch.delenv("OT_BIND_ELAB_CACHE", raising=False)
    monkeypatch.setattr(E, "bind_yosys", lambda: exe)
    monkeypatch.setattr(E.subprocess, "run", fake)
    monkeypatch.chdir(other)
    E.run_yosys(Path("../bind/s.ys"), Path("../bind/s.log"), [])
    return out.resolve(), seen


def test_native_runs_in_script_dir(tmp_path, monkeypatch):
    out, seen = _run(tmp_path, monkeypatch, "/usr/bin/yosys-x")
    assert seen["cwd"] == out
    assert seen["cmd"] == ["/usr/bin/yosys-x", "-q", "-l", str(out / "s.log"), "-s", str(out / "s.ys")]
