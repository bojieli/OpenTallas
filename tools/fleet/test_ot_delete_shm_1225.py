"""FLEET 12-25: ot-delete --shm-owner PATH LANE PATH, for lanes' own folders below /dev/shm.  The real tool, the real guard, real folders of this test"""
import importlib.machinery
import importlib.util
import mmap
import os
import shutil
import subprocess
import sys
import time

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import keep_dbs as K  # noqa: E402
import ot_delete_guard as G  # noqa: E402


@pytest.fixture
def d():
    p = "/dev/shm/tfx-shmtest-%d" % os.getpid()
    os.makedirs(p + "/sub")
    with open(p + "/sub/f.bin", "wb") as f:
        f.write(b"x" * 5000)
    old = time.time() - 9 * 86400
    for q in (p + "/sub/f.bin", p + "/sub", p):
        os.utime(q, (old, old))
    yield p
    shutil.rmtree(p, ignore_errors=True)


@pytest.fixture
def run(tmp_path, monkeypatch, capsys):
    loader = importlib.machinery.SourceFileLoader("ot_delete_shm", os.path.join(HERE, "ot-delete"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_delete_shm", loader))
    loader.exec_module(m)
    monkeypatch.setattr(m, "SHM_LOG", str(tmp_path / "shm.log"))
    monkeypatch.setattr(m, "manifest", lambda t: None)
    monkeypatch.setattr(m, "predelete", lambda t: None)
    monkeypatch.setattr(m, "load_guard", lambda: G)
    monkeypatch.setattr(G, "SHM_OWNER", {})
    monkeypatch.setitem(G._CACHE, "t", float("-inf"))           # the process list of the test before
    monkeypatch.delenv("OT_GUARD_LEGACY", raising=False)        # conftest.py sets the old rules, and these have no depth rule

    def go(*a):
        rc = m.main(list(a))
        c = capsys.readouterr()
        return rc, c.out + c.err
    go.m = m
    return go


def test_named_lane_deletes_and_is_logged(d, run):
    rc, out = run("--shm-owner", d, "COUNT", d)
    assert rc == 0 and "DELETED" in out and not os.path.exists(d)
    a = open(run.m.SHM_LOG).read().split("\t")
    assert a[1:3] == [d, "COUNT"]


def test_subfolder(d, run):
    run("--shm-owner", d + "/sub", "COUNT", d + "/sub")
    assert os.path.isdir(d) and not os.path.exists(d + "/sub")


def test_without_a_lane_as_before(d, run):
    assert "too shallow" in run(d)[1] and os.path.isdir(d)


def test_the_lane_counts_for_its_own_path_only(d, run):
    e = d + "b"
    os.mkdir(e)
    try:
        out = run("--shm-owner", d, "COUNT", d, e)[1]
        assert os.path.isdir(e) and "SKIP %s: too shallow" % e in out and not os.path.exists(d)
        assert run("--shm-owner", d, "COUNT", e)[0] == 2 and os.path.isdir(e)
    finally:
        shutil.rmtree(e, ignore_errors=True)


@pytest.mark.parametrize("a", [["X"], [], ["X", ""], ["X", "-n"], ["X", "/a/b"]])
def test_incomplete_option(d, run, a):
    assert run("--shm-owner", *[d if x == "X" else x for x in a])[0] == 2 and os.path.isdir(d)


@pytest.mark.parametrize("p", ["/dev/shm", "/dev/shm/", "/dev", "/", "/srv/opentallas-scratch2/claude", "/dev/shm/../shm", os.path.expanduser("~")])
def test_other_places_stay_too_shallow(run, p):
    assert "too shallow" in (G.shm_refusal(os.path.abspath(p)) or "")
    G.SHM_OWNER = {os.path.abspath(p): "X"}
    assert G.refuse(os.path.abspath(p))


def test_link_and_single_file(d, run):
    os.symlink(d, d + "l")
    try:
        run("--shm-owner", d + "l", "X", d + "l")
        assert os.path.islink(d + "l") and os.path.isdir(d)
    finally:
        os.unlink(d + "l")
    f = shutil.copy(d + "/sub/f.bin", d + "/f.bin")
    assert "folder below" in run("--shm-owner", f, "X", f)[1] and os.path.exists(f)


def test_open_file(d, run):
    p = subprocess.Popen(["sleep", "60"], stdin=open(d + "/sub/f.bin"), cwd="/")
    try:
        run("--shm-owner", d, "X", d)
        assert os.path.exists(d + "/sub/f.bin")
    finally:
        p.kill(); p.wait()


def test_mapped_file_whose_descriptor_is_closed(d, run):
    code = "import mmap,sys,time;f=open(sys.stdin.readline().strip(),'rb');m=mmap.mmap(f.fileno(),0,prot=mmap.PROT_READ);f.close();print(1,flush=True);time.sleep(60)"
    p = subprocess.Popen([sys.executable, "-c", code], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, cwd="/")
    try:
        p.stdin.write(d + "/sub/f.bin\n"); p.stdin.flush(); p.stdout.readline()
        assert "mapped" in run("--shm-owner", d, "X", d)[1] and os.path.exists(d + "/sub/f.bin")
    finally:
        p.kill(); p.wait()


def test_mapped_by_another_users_process(d, monkeypatch):
    real = open

    def op(f, *a, **k):
        if str(f).startswith("/proc/") and str(f).endswith("/maps"):
            raise PermissionError(13, "no", f)
        return real(f, *a, **k)
    monkeypatch.setattr("builtins.open", op)
    ans = lambda rc, out, err: (lambda text, files: subprocess.CompletedProcess([], rc, out, err))
    monkeypatch.setattr(G, "_sudo_grep", ans(0, "/proc/7/maps\n", ""))
    assert "mapped" in G.shm_refusal(d)
    monkeypatch.setattr(G, "_sudo_grep", ans(1, "", "sudo: a password is required\n"))
    assert "can't be read" in G.shm_refusal(d)
    monkeypatch.setattr(G, "_sudo_grep", ans(2, "", "grep: /proc/9/maps: No such file or directory\n"))
    assert G.shm_refusal(d) is None


def test_foreign_file_and_other_file_system(d, monkeypatch):
    real = os.lstat

    class St:
        def __init__(self, st, **k):
            self.st_uid, self.st_dev, self.st_mode = k.get("uid", st.st_uid), k.get("dev", st.st_dev), st.st_mode
    for k, text in ((dict(uid=os.getuid() + 1), "another user"), (dict(dev=1), "another file system")):
        monkeypatch.setattr(os, "lstat", lambda p, k=k, **kw: St(real(p), **k) if str(p).endswith("f.bin") else real(p, **kw))
        assert text in G.shm_refusal(d)


def test_unreadable_folder(d, run):
    os.chmod(d + "/sub", 0)
    try:
        if os.access(d + "/sub", os.R_OK):
            pytest.skip("user 0 (also in a user namespace) can read every folder")
        run("--shm-owner", d, "X", d)
        assert os.path.isdir(d + "/sub")
    finally:
        os.chmod(d + "/sub", 0o755)


def test_marker_and_counted_database_still_stop(d, run, tmp_path, monkeypatch):
    open(d + "/.keep", "w").write("x")
    run("--shm-owner", d, "X", d)
    assert os.path.isdir(d)
    os.unlink(d + "/.keep")
    os.utime(d, (1, 1))                                          # else the rule for paths written just now answers first
    sha = __import__("hashlib").sha256(b"x" * 5000).hexdigest()
    monkeypatch.setattr(K, "LOCAL", str(tmp_path / "keep"))
    monkeypatch.setattr(K, "SEEN", str(tmp_path / "seen"))
    monkeypatch.setattr(K, "CACHE", str(tmp_path / "cache"))
    open(K.LOCAL, "w").write(K.HEAD % (time.time(), 1) + "\nkeep\t%s\t5000\tQC/u\n# end\n" % sha)
    assert "QC/u" in run("--shm-owner", d, "X", d)[1] and os.path.exists(d + "/sub/f.bin")


def test_no_log_no_deletion(d, run, tmp_path):
    run.m.SHM_LOG = str(tmp_path / "missing" / "x.log")
    assert "cannot be logged" in run("--shm-owner", d, "X", d)[1] and os.path.isdir(d)
