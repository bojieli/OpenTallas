"""COORD 12-25: ot-delete for /dev/shm/<LANE>/<entry>, the name of the caller, and lists COORD approved.  The real tool, the real guard, real folders of this test"""
import hashlib
import importlib.machinery
import importlib.util
import json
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
import approved_list as A  # noqa: E402
import fleet_live_sync as FS  # noqa: E402
import ot_delete_guard as G  # noqa: E402

ME = "TFXSHM-%d" % os.getpid()


@pytest.fixture
def d():
    p = "/dev/shm/" + ME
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
    monkeypatch.setattr(m, "NO_CALLER_LOG", str(tmp_path / "no-caller.log"))
    monkeypatch.setenv("OT_LIVENESS_LOG", str(tmp_path / "shm.log"))
    monkeypatch.delenv("OT_DELETE_CALLER", raising=False)
    monkeypatch.setenv("OT_HOST_ALIAS", "epyc8")
    monkeypatch.setattr(A, "DIR", str(tmp_path / "approved"))
    monkeypatch.setattr(m, "load_approved", lambda: A)
    monkeypatch.setattr(m, "manifest", lambda t: None)
    monkeypatch.setattr(m, "predelete", lambda t: None)
    monkeypatch.setattr(m, "load_guard", lambda: G)
    monkeypatch.setattr(G, "SHM_OK", False)
    monkeypatch.setitem(G._CACHE, "t", float("-inf"))           # the process list of the test before
    monkeypatch.delenv("OT_GUARD_LEGACY", raising=False)        # conftest.py sets the old rules, and these have no depth rule

    def go(*a):
        rc = m.main(list(a))
        c = capsys.readouterr()
        return rc, c.out + c.err
    go.m = m
    return go


def test_named_lane_deletes_and_is_logged(d, run):
    rc, out = run("--caller", ME, d)
    assert rc == 0 and "DELETED" in out and not os.path.exists(d)
    a = json.loads(open(os.environ["OT_LIVENESS_LOG"]).readlines()[-1])
    assert (a["path"], a["who"], a["verdict"]) == (d, ME, "delete") and a["caller"]


def test_entry_folder_and_file(d, run):
    f = shutil.copy2(d + "/sub/f.bin", d + "/one.bin")
    os.utime(f, (1, 1))
    st = os.stat(f).st_ctime
    G_min, G.RECENT_MIN = G.RECENT_MIN, 0                         # the copy was made just now
    try:
        run("--caller", ME, d + "/sub", f)
    finally:
        G.RECENT_MIN = G_min
    assert st and os.path.isdir(d) and not os.path.exists(d + "/sub") and not os.path.exists(f)


@pytest.mark.parametrize("name", [None, "env"])
def test_no_name_no_deletion_and_the_asker_is_kept(d, run, monkeypatch, name):
    if name:
        monkeypatch.setenv("OT_DELETE_CALLER", ME)          # what the tools use
        assert "DELETED" in run(d)[1] and not os.path.exists(d)
        return
    rc, out = run(d)
    assert rc == 0 and "no name" in out and os.path.isdir(d)
    a = open(run.m.NO_CALLER_LOG).read().split("\t")
    assert a[1] == d and a[2].strip()


def test_the_asker_is_a_command_line_or_a_pid(run, monkeypatch):
    p = subprocess.Popen(["sleep", "61"])
    try:
        monkeypatch.setattr(run.m.os, "getppid", lambda: p.pid)
        for _ in range(100):                                       # until the child runs its own program
            if run.m._caller() == "sleep 61":
                break
            time.sleep(0.05)
        assert run.m._caller() == "sleep 61"
    finally:
        p.kill(); p.wait()
    assert run.m._caller() == "unknown (pid %d)" % p.pid           # gone, or in a process list that is not visible here
    monkeypatch.setattr(run.m.os, "getppid", lambda: 0)
    assert run.m._caller() == "unknown (pid 0)"


@pytest.mark.parametrize("opt", [["--approved", "--execute"], ["--db-copy", "--execute"], ["--sealed-receipt", "/r", "--execute"], ["--temp-copy-of", "/x"]])
def test_no_other_way_without_a_name(d, run, opt):
    assert "no name" in run(*opt, d)[1] and os.path.isdir(d)


def test_another_lanes_folder_needs_a_list(d, run):
    for who in ("TFX", "TFXSHM", "COUNT", ME[:-1], ME + "-1225", ME[:-1] + "."):   # the lane name must be equal: a shorter or longer number is another lane
        out = run("--caller", who, d)[1]
        assert "not a folder of %s" % who in out and "send the list to COORD" in out and os.path.isdir(d)


@pytest.mark.parametrize("a", [["--caller"], ["--caller", ""], ["--caller", "-n"], ["--caller", "/a/b"], ["--caller", "a b"], ["--caller", "A", "--caller", "B"]])
def test_incomplete_option(d, run, a):
    assert run(d, *a)[0] == 2 and os.path.isdir(d)


def approve(d, tmp_path, *, host="epyc8", start=-60, end=3600, n=None, paths=None, written=None, edit=None):
    lst = tmp_path / "list.tsv"
    rows = paths or [(d, *map(str, A.state(d) if os.path.lexists(d) else ("tree", 5000, "0" * 64)))]
    lst.write_text("path\ttype\tbytes\tsha256\n" + "".join("\t".join(r) + "\n" for r in rows))
    sha = hashlib.sha256(lst.read_bytes()).hexdigest()
    utc = lambda s: time.strftime("%FT%TZ", time.gmtime(time.time() + s))
    hub = tmp_path / "hub.tsv"
    hub.write_text("\t".join([sha, str(lst), host, str(n if n is not None else len(rows)), "5000", utc(start), utc(end), "COORD", "test"]) + "\n")
    if edit:
        lst.write_text(lst.read_text() + edit)
    os.makedirs(A.DIR, exist_ok=True)
    for name, text in A.build(str(hub), written and time.time() + written):
        with open(A.DIR + "/" + name, "w") as f:
            f.write(text)
    return sha


def test_approved_list_of_another_lane(d, run, tmp_path):
    sha = approve(d, tmp_path)
    assert "DELETED" in run("--caller", "FLEET-DISK2", d)[1] and not os.path.exists(d)
    a = json.loads(open(os.environ["OT_LIVENESS_LOG"]).readlines()[-1])
    assert a["who"] == "FLEET-DISK2" and a["approved"] == "COORD, list " + sha[:12]


@pytest.mark.parametrize("k, text", [
    (dict(host="epyc9"), "no approved list"), (dict(end=-5), "no approved list"), (dict(start=7200, end=9000), "no approved list"), (dict(end=90000), "no approved list"),
    (dict(n=2), "has 1 paths, approved are 2"), (dict(written=-4000), "hub was not reached"), (dict(edit="/srv/x\ttree\t1\t" + "0" * 64 + "\n"), "no approved list"),
    (dict(paths=[("/dev/shm/TFXSHM-other", "tree", "1", "0" * 64)]), "no approved list"), (dict(paths=[("PATH", "file", "5000", "0" * 64)]), "the list says file")])
def test_a_list_that_does_not_fit(d, run, tmp_path, k, text):
    if k.get("paths"):
        k = dict(k, paths=[tuple(d if x == "PATH" else x for x in r) for r in k["paths"]])
    approve(d, tmp_path, **k)
    out = run("--caller", "FLEET-DISK2", d)[1]
    assert text in out and "send the list to COORD" in out and os.path.isdir(d)


def test_a_folder_that_changed_after_the_approval_stays(d, run, tmp_path, monkeypatch):
    """PR-REVIEW 12-25: 5,000 bytes were approved, 9,000 came on top and went with them"""
    monkeypatch.setattr(G, "RECENT_MIN", 0)
    for change in ("open(d + '/sub/new.bin', 'w').write('n' * 9000)", "open(d + '/sub/empty', 'w').close()",
                   "open(d + '/sub/f.bin', 'w').write('y' * 5000)", "os.rename(d + '/sub/f.bin', d + '/sub/g.bin')", "os.makedirs(d + '/sub/dir')",
                   "os.symlink('/x', d + '/sub/l')"):
        shutil.rmtree(d); os.makedirs(d + "/sub")
        with open(d + "/sub/f.bin", "w") as f:
            f.write("x" * 5000)
        approve(d, tmp_path)
        exec(change, {"open": open, "os": os, "d": d})
        out = run("--caller", "FLEET-DISK2", d)[1]
        assert "not the one that was approved" in out and "send the list to COORD" in out and os.path.isdir(d + "/sub"), change


def test_the_list_tool_prints_what_the_check_wants(d, run, tmp_path):
    out = subprocess.run([sys.executable, os.path.join(HERE, "approved_list.py"), d, d + "/sub/f.bin"], capture_output=True, text=True).stdout
    assert list(A.entries(out)) == [d, d + "/sub/f.bin"] and A.entries(out)[d][:2] == ("tree", 5000)
    approve(d, tmp_path, paths=[tuple(out.splitlines()[0].split("\t"))])
    assert "DELETED" in run("--caller", "FLEET-DISK2", d)[1]


def test_a_tree_without_its_sha_is_no_entry():
    with pytest.raises(ValueError):
        A.entries("/dev/shm/x\ttree\t1\t-\n")

def test_a_list_file_changed_on_the_host(d, run, tmp_path):
    sha = approve(d, tmp_path)
    with open("%s/%s.tsv" % (A.DIR, sha), "a") as f:
        f.write("/dev/shm/x\ttree\t1\t" + "0" * 64 + "\n")
    assert "is damaged" in run("--caller", "FLEET-DISK2", d)[1] and os.path.isdir(d)
    t = open(A.DIR + "/table.tsv").read()
    open(A.DIR + "/table.tsv", "w").write(t.replace("# end\n", ""))
    assert "table of approved lists is damaged" in run("--caller", "FLEET-DISK2", d)[1] and os.path.isdir(d)


def test_approved_file_must_still_be_the_same(d, run, tmp_path, monkeypatch):
    f = d + "/sub/f.bin"
    sha = hashlib.sha256(b"x" * 5000).hexdigest()
    approve(d, tmp_path, paths=[(f, "file", "5000", sha)])
    with open(f, "r+b") as h:
        h.write(b"y")
    os.utime(f, (1, 1))
    assert "not the one that was approved" in run("--caller", "FLEET-DISK2", f)[1] and os.path.exists(f)
    with open(f, "r+b") as h:
        h.write(b"x")
    os.utime(f, (1, 1))
    monkeypatch.setattr(G, "RECENT_MIN", 0)
    assert "DELETED" in run("--caller", "FLEET-DISK2", f)[1] and not os.path.exists(f)


def test_the_hub_sends_table_and_lists(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "DIR", str(tmp_path / "approved"))
    monkeypatch.setattr(FS, "LIVENESS_DST", str(tmp_path / "liveness"))
    approve("/dev/shm/x", tmp_path)
    monkeypatch.setattr(A, "HUB", str(tmp_path / "hub.tsv"))
    sent = {}
    monkeypatch.setattr(FS, "collect", lambda hosts, state: None)
    monkeypatch.setattr(FS, "pull_liveness", lambda h: True)
    monkeypatch.setattr(FS, "push", lambda h, files: sent.update({dst: open(src).read() for src, dst in files}) or True)
    FS.main(["--hosts", "epyc8", "--state", str(tmp_path / "state"), "--kit-wave", str(tmp_path / "none")])
    names = [n for n in sent if "/approved/" in n]
    assert len(names) == 2 and names[-1].endswith("/table.tsv") and "rows 1" in sent[names[-1]]     # the lists before the table that names them


@pytest.mark.parametrize("p", ["/dev/shm", "/dev/shm/", "/dev", "/", "/srv/opentallas-scratch2/claude", "/dev/shm/../shm", os.path.expanduser("~")])
def test_other_places_stay_too_shallow(run, p):
    G.SHM_OK = True
    assert G.shm_refusal(os.path.abspath(p)) and G.refuse(os.path.abspath(p))


def test_other_callers_of_the_guard_are_not_opened(d, run):
    assert "too shallow" in G.refuse(d)                           # ot-sweep, ot-autoclean: they name no lane


def test_link(d, run):
    os.symlink(d, d + "l")
    try:
        run("--caller", ME, d + "l")
        assert os.path.islink(d + "l") and os.path.isdir(d)
    finally:
        os.unlink(d + "l")


def test_open_file(d, run):
    p = subprocess.Popen(["sleep", "60"], stdin=open(d + "/sub/f.bin"), cwd="/")
    try:
        run("--caller", ME, d)
        assert os.path.exists(d + "/sub/f.bin")
    finally:
        p.kill(); p.wait()


def test_mapped_file_whose_descriptor_is_closed(d, run):
    code = "import mmap,sys,time;f=open(sys.stdin.readline().strip(),'rb');m=mmap.mmap(f.fileno(),0,prot=mmap.PROT_READ);f.close();print(1,flush=True);time.sleep(60)"
    p = subprocess.Popen([sys.executable, "-c", code], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, cwd="/")
    try:
        p.stdin.write(d + "/sub/f.bin\n"); p.stdin.flush(); p.stdout.readline()
        assert "mapped" in run("--caller", ME, d)[1] and os.path.exists(d + "/sub/f.bin")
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
        run("--caller", ME, d)
        assert os.path.isdir(d + "/sub")
    finally:
        os.chmod(d + "/sub", 0o755)


def test_marker_and_counted_database_still_stop(d, run, tmp_path, monkeypatch):
    open(d + "/.keep", "w").write("x")
    run("--caller", ME, d)
    assert os.path.isdir(d)
    os.unlink(d + "/.keep")
    os.utime(d, (1, 1))                                          # else the rule for paths written just now answers first
    sha = __import__("hashlib").sha256(b"x" * 5000).hexdigest()
    monkeypatch.setattr(K, "LOCAL", str(tmp_path / "keep"))
    monkeypatch.setattr(K, "SEEN", str(tmp_path / "seen"))
    monkeypatch.setattr(K, "CACHE", str(tmp_path / "cache"))
    open(K.LOCAL, "w").write(K.HEAD % (time.time(), 1) + "\nkeep\t%s\t5000\tQC/u\n# end\n" % sha)
    assert "QC/u" in run("--caller", ME, d)[1] and os.path.exists(d + "/sub/f.bin")


@pytest.mark.parametrize("where, name", [("", ".fork.json"), ("/sub", "sealed.json"), ("", "KEEP"), ("/sub", ".keep_stage_odbs"), ("", ".ot-keep-until")])
def test_seal_and_keep_marker_stop(d, run, monkeypatch, where, name):
    with open(d + where + "/" + name, "w") as f:
        f.write(time.strftime("%FT%TZ\n", time.gmtime(time.time() + 7200)))
    for q in (d + where + "/" + name, d + "/sub", d):
        os.utime(q, (1, 1))
    monkeypatch.setattr(G, "RECENT_MIN", 0)
    assert "SKIP" in run("--caller", ME, d)[1] and os.path.exists(d + "/sub/f.bin")


@pytest.mark.parametrize("old, new, args", [
    ("            if not own_shm(t, who):\n", "            if False:\n", ["--caller", "OTHER"]),
    ("a[3] == who", "a[3].startswith(who)", ["--caller", "TFX"]),
    ("    if not who and not dry and not ((receipt or approved or db_copy) and not execute):\n", "    if False:\n", []),
    ("            if not who:\n                no_caller([t]); continue\n", "            who = who or t.split('/')[3]\n", [])])
def test_each_stop_is_needed(d, run, monkeypatch, old, new, args):
    """with the line broken the folder goes (the two stops for a missing name back each other up: both are broken together)"""
    src = open(os.path.join(HERE, "ot-delete")).read()
    assert src.count(old) == 1
    src = src.replace(old, new)
    if not args:
        src = src.replace("    if not who and not dry and not ((receipt or approved or db_copy) and not execute):\n", "    if False:\n").replace(
            "            if not who:\n                no_caller([t]); continue\n", "            who = who or t.split('/')[3]\n")
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_delete_mut", None))
    m.__file__ = os.path.join(HERE, "ot-delete")
    exec(compile(src, "ot-delete", "exec"), m.__dict__)
    m.manifest = m.predelete = lambda t: None
    m.load_guard = lambda: G
    m.main([*args, d])
    assert not os.path.exists(d)


def test_no_log_no_deletion(d, run, tmp_path):
    open(str(tmp_path / "file"), "w").close(); os.environ["OT_LIVENESS_LOG"] = str(tmp_path / "file" / "x.log")
    assert "cannot be logged" in run("--caller", ME, d)[1] and os.path.isdir(d)
