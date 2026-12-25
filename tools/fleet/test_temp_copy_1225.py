"""TEMP-COPY 12-25: a job may remove its own temporary copy of a listed database, and nothing else, through ot-delete --temp-copy-of"""
import hashlib, importlib.machinery, importlib.util, json, mmap, os, re, shutil, subprocess, sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import temp_copy as T                                                             # noqa: E402

DB = b"EHTABDAN" + os.urandom(200000)
SHA = hashlib.sha256(DB).hexdigest()


class Guard:
    HOST_ALIAS = {"a": "epyc8", "b": "epyc9"}
    MARKERS_CHECKED = False
    used = None

    def self_alias(self):
        return "epyc8"

    def live_usage_refusal(self, t, fresh=False):
        return self.used


if os.getsid(0) == 0:                    # the merge gate's `unshare -rpf`: the session leader is outside the namespace; begin a session of our own, as a job would
    os.setsid()


@pytest.fixture
def w(tmp_path, monkeypatch):
    monkeypatch.setattr(T, "LOG", str(tmp_path / "state/log"))
    loader = importlib.machinery.SourceFileLoader("ot_delete_temp", os.path.join(HERE, "ot-delete"))
    otd = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_delete_temp", loader))
    loader.exec_module(otd)
    monkeypatch.setattr(otd, "load_temp_copy", lambda: T)

    class W:
        guard, tmp = Guard(), tmp_path
        src = tmp_path / "kit/6_final.odb"

        def rm(self, source=None, target=None, *more):
            return otd.main(["--temp-copy-of", str(source or self.src), str(target or self.copy), *more], guard=self.guard)
    x = W()
    x.otd = otd
    x.src.parent.mkdir()
    x.src.write_bytes(DB)
    x.dir = T.make_folder(str(tmp_path))
    x.copy = os.path.join(x.dir, "c.odb")
    shutil.copyfile(x.src, x.copy)
    return x


def kept(w, capsys, word, *a):
    assert w.rm(*a) == 1
    out = capsys.readouterr().out
    assert out.startswith("SKIP ") and word in out, out
    assert os.path.lexists(w.copy) and not os.path.exists(T.LOG)


def test_the_own_copy_goes_both_shas_are_logged_and_the_folder_goes_with_it(w, capsys):
    assert w.rm(None, None, "--dry") == 0 and os.path.exists(w.copy) and not os.path.exists(T.LOG)
    assert w.rm() == 0 and "DELETED" in capsys.readouterr().out
    assert not os.path.exists(w.dir) and w.src.read_bytes() == DB
    r = json.loads(open(T.LOG).read())
    assert r["copy_sha256"] == r["source_sha256"] == SHA and r["copy"] == w.copy and r["source"] == str(w.src) and r["job"] == T.job_id()


def test_the_folder_stays_while_something_else_is_in_it(w):
    open(w.dir + "/log", "w").close()
    assert w.rm() == 0 and sorted(os.listdir(w.dir)) == [T.MARK, "log"]


def test_source_missing(w, capsys):
    w.src.unlink()
    kept(w, capsys, "FileNotFoundError")


def test_source_different(w, capsys):
    w.src.write_bytes(DB[:-1] + bytes([DB[-1] ^ 1]))
    kept(w, capsys, "SOURCE is different")


@pytest.mark.parametrize("how", ("hard link", "itself", "symlink to it"))
def test_source_is_the_copy(w, capsys, how):
    s = w.tmp / "kit/other.odb"
    if how == "hard link":
        os.link(w.copy, s)
        kept(w, capsys, "hard link", s)
    elif how == "itself":
        kept(w, capsys, "same file", w.copy)
    else:
        os.symlink(w.copy, s)
        kept(w, capsys, "same file", s)


def test_the_same_inode_is_refused_also_when_the_link_count_hides_it(w, capsys, monkeypatch):
    s = w.tmp / "kit/other.odb"
    os.link(w.copy, s)
    st = os.lstat(w.copy)
    monkeypatch.setattr(T, "target_refusal", lambda t: (None, st))
    kept(w, capsys, "same file", s)


def test_a_source_in_a_temporary_folder_is_no_source(w, capsys):
    d = T.make_folder(str(w.tmp))
    shutil.copyfile(w.src, d + "/x")
    kept(w, capsys, "temporary folder itself", d + "/x")


def test_only_a_folder_of_the_same_job(w, capsys, monkeypatch):
    job = T.job_id()
    monkeypatch.setattr(T, "job_id", lambda: job + "x")
    kept(w, capsys, "another job")


def test_a_job_whose_session_cannot_be_named_gets_no_folder_and_removes_nothing(w, capsys, monkeypatch):
    monkeypatch.setattr(T, "UNIT", re.compile("(?!)"))
    monkeypatch.setattr(T.os, "getsid", lambda pid: 0)
    before = sorted(os.listdir(w.tmp))
    assert w.otd.main(["--temp-folder", str(w.tmp)], guard=w.guard) == 2 and "can't be identified" in capsys.readouterr().err
    assert sorted(os.listdir(w.tmp)) == before
    kept(w, capsys, "can't be identified")


def test_another_session_is_another_job(w):
    code = "import sys; sys.path.insert(0, %r); import temp_copy as T; print(T.job_id())" % HERE
    same = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True).stdout.strip()
    other = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, start_new_session=True).stdout.strip()
    assert same == T.job_id()
    assert T.UNIT.search(T.job_id()) or "session" not in same or other != same


def test_an_unmarked_folder(w, capsys):
    os.unlink(os.path.join(w.dir, T.MARK))
    kept(w, capsys, "not made with")


def test_a_file_older_than_its_folder(w, capsys):
    p = os.path.join(w.dir, T.MARK)
    r = json.load(open(p))
    r["created_ns"] += 10**12
    json.dump(r, open(p, "w"))
    kept(w, capsys, "older than its folder")


def test_symlinks_and_folders_are_not_removed(w, capsys):
    os.symlink(w.src, w.dir + "/l")
    kept(w, capsys, "not a regular file", None, w.dir + "/l")
    kept(w, capsys, "not a regular file", None, w.dir)
    os.symlink(w.dir, str(w.tmp / "ln"))
    kept(w, capsys, "symlink", None, str(w.tmp / "ln/c.odb"))


def test_a_copy_in_use(w, capsys):
    w.guard.used = "a running process or container uses it"
    kept(w, capsys, "a running process")


@pytest.mark.parametrize("how", ("open", "mapped"))
def test_a_copy_the_calling_script_itself_has_open(w, capsys, how):
    """the guard's scan leaves out the caller's parents (seen on the hub: a shell held the copy open and it went)"""
    f = open(w.copy, "rb")
    m = mmap.mmap(f.fileno(), 0, prot=mmap.PROT_READ) if how == "mapped" else None
    if m:
        fd = os.open("/dev/null", os.O_RDONLY)              # mmap keeps a descriptor of its own: only the map may tell here
        for n in os.listdir("/proc/self/fd"):
            try:
                if os.path.samestat(os.fstat(int(n)), os.stat(w.copy)):
                    os.dup2(fd, int(n))
            except OSError:
                pass
    kept(w, capsys, "process %d has it open" % os.getpid())


def test_a_copy_opened_while_it_was_hashed(w, capsys, monkeypatch):
    real = T._sha
    monkeypatch.setattr(T, "_sha", lambda p: (setattr(w.guard, "used", "a running process uses it"), real(p))[1])
    kept(w, capsys, "a running process")


@pytest.mark.parametrize("who", ("copy", "source"))
def test_a_file_that_changes_while_it_is_read(w, capsys, monkeypatch, who):
    real, p = T._sha, w.copy if who == "copy" else str(w.src)

    def sha(q):
        x = real(q)
        if q == p:
            with open(p, "ab") as f:
                f.write(b"x")
        return x
    monkeypatch.setattr(T, "_sha", sha)
    kept(w, capsys, "changed while it was read")


def test_without_the_log_nothing_goes(w, capsys, monkeypatch):
    monkeypatch.setattr(T, "LOG", str(w.src) + "/log")
    kept(w, capsys, "can't be checked")


def test_a_keep_marker_holds_the_copy(w, capsys):
    open(w.dir + "/.keep", "w").write("mine\n")
    assert w.rm() == 1 and "SKIP" in capsys.readouterr().out and os.path.exists(w.copy)


def test_the_source_on_another_host(w, capsys, monkeypatch):
    calls = []

    def run(cmd, **k):
        calls.append(cmd)
        return subprocess.run(cmd[-1], shell=True, **k)
    monkeypatch.setitem(T.remove.__globals__, "remote_sha", None)
    real = T.remove
    monkeypatch.setattr(T, "remove", lambda *a: real(*a, remote=lambda h, p: REMOTE_SHA(h, p, run=run)))
    q = w.tmp / "kit/a b'c.odb"
    q.write_bytes(DB[:-1])
    kept(w, capsys, "SOURCE is different", "epyc9:%s" % q)
    kept(w, capsys, "missing or can't be read", "epyc9:/nowhere/x.odb")
    kept(w, capsys, "temporary folder itself", "epyc9:%s" % w.copy)
    kept(w, capsys, "no host of the fleet", "agidock:%s" % w.src)
    kept(w, capsys, "absolute path", "kit/6_final.odb")
    kept(w, capsys, "same file", "epyc8:%s" % w.copy)
    q.write_bytes(DB)
    assert w.rm("epyc9:%s" % q) == 0 and not os.path.exists(w.copy) and calls[0][-2] == "epyc9"


REMOTE_SHA = T.remote_sha


@pytest.mark.parametrize("args", (["--temp-copy-of", "/a"], ["--temp-copy-of", "/a", "/b", "/c"], ["--temp-copy-of", "/a", "--approved"], ["--approved", "--temp-copy-of", "/a", "/b"],
                                  ["--temp-folder"], ["--temp-folder", "/nowhere"]))
def test_wrong_calls(w, args):
    assert w.otd.main(args, guard=w.guard) == 2


def test_temp_folder_prints_a_new_folder(w, capsys):
    assert w.otd.main(["--temp-folder", str(w.tmp)], guard=w.guard) == 0
    d = capsys.readouterr().out.strip()
    assert os.path.dirname(d) == str(w.tmp) and os.listdir(d) == [T.MARK]
