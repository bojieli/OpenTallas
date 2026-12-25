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
    assert f"find {rt}/.{name}.partial -type d -exec chmod u+w {{}} +" in cmds[mk]
    assert "rm " not in cmds[mk] and "chmod -R" not in cmds[mk] and cmds[mk].count("chmod") == 1     # only that path, directories only, nothing removed
    assert mk < [i for i, c in enumerate(cmds) if c.startswith("rsync")][0]                 # before the copy


def test_the_command_makes_directories_writable_and_leaves_hard_linked_files_alone(tmp_path, monkeypatch):
    """PR-REVIEW-2 on #855: since #829 the partial's files are hard links into finished sealed snapshots; chmod -R u+w changed THEIR mode (444 -> 644).  Run the real command"""
    import subprocess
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
        return R("500G\n") if "echo HAVE" in c else R()
    monkeypatch.setattr(m, "run", fake_run)
    m._host_sync_unlocked("h1", name, prev)
    frag = [c for c in cmds if "mkdir -p" in c and f".{name}.partial" in c and "find" in c][0]
    frag = frag[frag.index("mkdir -p"):]
    part = rt / f".{name}.partial"
    old = rt / "old_snapshot" / "tools"
    old.mkdir(parents=True)
    (old / "x.py").write_text("x")
    (part / "tools").mkdir(parents=True, exist_ok=True)
    os.link(old / "x.py", part / "tools" / "x.py")
    os.chmod(old / "x.py", 0o444)
    os.chmod(part / "tools", 0o555)
    os.chmod(part, 0o555)
    subprocess.run(["bash", "-c", frag], check=True)
    assert (part.stat().st_mode & 0o200) and ((part / "tools").stat().st_mode & 0o200)         # directories writable again
    assert (old / "x.py").stat().st_mode & 0o777 == 0o444                                        # the shared inode keeps its mode
    os.chmod(part, 0o755)
