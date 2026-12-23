"""TOOLFIX 12-23 (COORD): a failed sync leaves `.<sha12>.partial` on the host, possibly with read-only directories (0fd8cc81f503 on epyc7/epyc8 blocked the next try).
The next sync of the SAME sha makes its own partial writable again before the copy (chmod -R u+w on that one path; nothing is deleted)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_ot_tools_sync_host_data import load  # noqa: E402


def test_the_own_partial_is_made_writable_before_the_copy(tmp_path, monkeypatch):
    rt = tmp_path / "rt"
    rt.mkdir()
    m = load({"OT_RT_ROOT": str(rt), "OT_RT_HOST_PATHS": "tools"})
    name, prev = "a" * 12, "b" * 12
    (rt / f"{name}.manifest.json").write_text(json.dumps({"sha": "a" * 40, "made": "t", "files": {"tools/x.py": "0"}}))
    cmds = []

    class R:
        def __init__(self, out=""):
            self.returncode, self.stdout, self.stderr = 0, out, ""

    def fake_run(cmd, timeout=900, input=None, **k):
        c = " ".join(map(str, cmd))
        cmds.append(c)
        if "echo HAVE" in c:
            return R("500G\n")
        if "python3 -I -c" in c:
            return R("[]\n")
        if "readlink current" in c:
            return R(name + "\n")
        return R()
    monkeypatch.setattr(m, "run", fake_run)
    monkeypatch.setattr(m, "MANIFEST_PY", "")
    ok, note = m._host_sync_unlocked("h1", name, prev)
    assert ok and note == "ok", note
    mk = [i for i, c in enumerate(cmds) if "mkdir -p" in c and f".{name}.partial" in c][0]
    assert f"chmod -R u+w {rt}/.{name}.partial" in cmds[mk]
    assert "rm " not in cmds[mk] and cmds[mk].count("chmod") == 1                          # only that path, nothing removed
    assert mk < [i for i, c in enumerate(cmds) if c.startswith("rsync")][0]                 # before the copy
