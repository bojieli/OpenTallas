"""FLEET-OPS-R5 11-29: ot-tree-cow runs CMD on a copy-on-write view of a sealed tree; writes land only in the upper; SRC unchanged."""
import json
import os
import shutil
import stat
import subprocess
import sys
from importlib.machinery import SourceFileLoader
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
COW = HERE / "ot-tree-cow"
CW = SourceFileLoader("ot_tree_cow", str(COW)).load_module()
sys.path.insert(0, str(HERE.parent / "autopilot"))
import src_manifest as SM  # noqa: E402


def mk(p, text="x"):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p


def sealed(root):
    mk(root / "tools/a.py", "A=1\n")
    mk(root / "plan/plan_c.json", "{}\n")
    FORK = SourceFileLoader("ot_tree_fork_cow", str(HERE / "ot-tree-fork")).load_module()
    files = {"plan/plan_c.json": FORK.file_hash(str(root / "plan/plan_c.json")), "tools/a.py": FORK.file_hash(str(root / "tools/a.py"))}
    m = {"main_sha": "abc", "scope": "t", "overlay": {}, "files": files}
    m["manifest_hash"] = FORK.manifest_core_hash(m)
    mk(root / SM.MANIFEST, json.dumps(m))
    mk(root / SM.HASHFILE, m["manifest_hash"] + "\n")
    SM.make_ro(str(root))
    return root


def snap(root):
    return sorted((str(p.relative_to(root)), p.lstat().st_size, p.lstat().st_mtime_ns, p.lstat().st_nlink, p.lstat().st_mode)
                  for p in [root, *root.rglob("*")])


@pytest.fixture
def src(tmp_path):
    return sealed(tmp_path / "ev/src")


def run(*a):
    return subprocess.run([sys.executable, str(COW), *map(str, a)], capture_output=True, text=True)


def test_usage_and_overlap(tmp_path, src):
    assert run().returncode == 2
    assert run(src, tmp_path / "o").returncode == 2                  # no --
    assert run(src, src / "inside", "--", "true").returncode == 2
    (tmp_path / "full").mkdir()
    (tmp_path / "full/f").write_text("1")
    assert run(src, tmp_path / "full", "--", "true").returncode == 2


def test_unsealed_src_refused(tmp_path):
    plain = tmp_path / "plain"
    mk(plain / "a")
    r = run(plain, tmp_path / "o", "--", "true")
    assert r.returncode == 3 and "ot-tree-fork" in r.stderr and not (tmp_path / "o").exists()
    fk = sealed(tmp_path / "ev2/s")
    os.chmod(fk, 0o755)
    mk(fk / ".fork.json", "{}")
    assert run(fk, tmp_path / "o2", "--", "true").returncode == 3


def test_symlink_into_event_tree_refused(tmp_path, monkeypatch):
    s = tmp_path / "s"
    mk(s / "a")
    ev = tmp_path / "claude/kw45/evt"
    mk(ev / "f")
    os.symlink(str(ev), s / "lnk")
    fleet = CW.load_fork()
    assert "guarded" in CW.check_src(s, fleet) or "sealed" in CW.check_src(s, fleet)


@pytest.mark.skipif(not shutil.which("bwrap"), reason="no bwrap")
def test_writes_land_in_upper_only(tmp_path, src):
    probe = subprocess.run(["bwrap", "--unshare-user", "--ro-bind", "/", "/", "--overlay-src", str(src), "--tmp-overlay", "/mnt", "true"],
                           capture_output=True)
    if probe.returncode:
        pytest.skip("bwrap overlay unsupported here")
    before = snap(src)
    out = tmp_path / "o"
    code = ("import os,sys; t=os.environ['OT_COW_TREE']; assert open(t+'/tools/a.py').read()=='A=1\\n'; "
            "os.chmod(t, 0o755); os.chmod(t+'/plan', 0o755); open(t+'/plan/new.txt','w').write('hello'); "
            "os.chmod(t+'/plan/plan_c.json', 0o644); open(t+'/plan/plan_c.json','w').write('{\"x\":1}'); sys.exit(7)")
    r = run(src, out, "--", sys.executable, "-c", code)
    assert r.returncode == 7, r.stderr
    assert "TREE-COW FAIL rc 7" in r.stdout and "2 file(s)" in r.stdout
    assert snap(src) == before
    assert (out / ".cow-upper/plan/new.txt").read_text() == "hello"
    assert (out / ".cow-upper/plan/plan_c.json").read_text() == '{"x":1}'
    assert not (out / "tree").exists()
    assert (src / "plan/plan_c.json").read_text() == "{}\n"
    for p in src.rglob("*"):
        if p.is_file():
            assert p.lstat().st_nlink == 1
