"""COORD 12-22 (reworked after PR-REVIEW-3 on #744): ot-delete --db-copy FILE.odb... and ot-delete --approved FOLDER (approved_delete.py).  Each refusal has a test that goes red without it."""
import hashlib, importlib.machinery, importlib.util, os, time
from pathlib import Path

import pytest

import ot_delete_guard as G
import approved_delete as A

P = str(Path(__file__).with_name("ot-delete"))
_l = importlib.machinery.SourceFileLoader("ot_delete_ad", P)
D = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_delete_ad", _l))
_l.exec_module(D)


class Txt(str):
    blind = None
    hidden = 0


class Guard:
    def __init__(self, **kw):
        self.kw = kw
        self.names_path, self.canon_text, self.canon = G.names_path, G.canon_text, G.canon
        self.refused = []

    def refuse(self, p, *a, **k):
        self.refused.append(p)
        return self.kw.get("refuse")

    def live_text(self, skip=(), ttl=20):
        t = Txt(self.kw.get("procs", ""))
        t.blind, t.hidden = self.kw.get("blind"), 2
        return t

    def container_mount_text(self, timeout=None):
        return self.kw.get("mounts", "")

    def keep_tree_up(self, p):
        return self.kw.get("keeptree")

    def keep_tree_below(self, p):
        return self.kw.get("keeptree_below")

    def keep_refusal(self, p):
        return self.kw.get("keep")

    def lease_refusal(self, p):
        return self.kw.get("lease")

    def live_usage_refusal(self, p, *, fresh=False):
        return self.kw.get("live")

    def _index_db_shas(self, paths=None):
        return self.kw.get("index", set())

    def load_archived(self, path=None, now=None):
        return self.kw.get("archived", set()), None

    def archived_paths(self, sha):
        return self.kw.get("agi_paths", [])


def lane(tmp_path):
    return Path(os.path.realpath(tmp_path)) / "srv" / "opentallas-scratch2" / "claude"


def mkdb(tmp_path, name="a.odb", data=b"database bytes"):
    p = lane(tmp_path) / "LANE" / "run" / name
    p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data)
    return p, hashlib.sha256(data).hexdigest()


@pytest.fixture(autouse=True)
def roots(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "ROOTS", (str(lane(tmp_path).parent) + "/",))
    monkeypatch.setenv("OT_DELETE_MANIFEST_DIR", str(tmp_path / "mf"))
    monkeypatch.setattr(A.socket, "gethostname", lambda: "hostA")


def other_ok(sha, size, st, g, locals_):
    return "/other/copy.odb", None


def other_none(sha, size, st, g, locals_):
    return None, "no other copy"


def db(tmp_path, g=None, execute=True, other=other_ok, **gk):
    p, sha = mkdb(tmp_path)
    g = g or Guard(index={sha}, **gk)
    out = []
    rc = A.db_copy_delete([str(p)], execute, g, other_hash=other, out=out.append)
    return p, rc, out, g


def run1(p, g, **kw):
    out = []
    rc = A.db_copy_delete([str(p)], True, g, other_hash=kw.pop("other_hash", other_ok), out=out.append, **kw)
    return rc, out


def test_db_copy_with_proof_and_other_copy_is_deleted_by_name(tmp_path):
    p, rc, out, g = db(tmp_path)
    assert rc == 0 and not p.exists() and "DELETED" in out[-1] and str(p) in g.refused


def test_dry_run_keeps_it(tmp_path):
    p, rc, out, g = db(tmp_path, execute=False)
    assert rc == 0 and p.exists() and "WOULD-DELETE" in out[-1]


def test_guard_refuse_is_called_in_full_and_its_refusal_stands(tmp_path):
    p, rc, out, g = db(tmp_path, refuse="counted-db guard: sha not verified")
    assert rc == 1 and p.exists() and "counted-db guard" in out[-1]


def test_no_other_copy_hashed_now_refuses_even_when_sha_is_in_the_index(tmp_path):
    p, rc, out, g = db(tmp_path, other=other_none)
    assert rc == 1 and p.exists() and "no other copy could be opened and hashed now" in out[-1]


def test_sha_in_neither_list_refuses(tmp_path):
    p, sha = mkdb(tmp_path)
    rc, out = run1(p, Guard(index=set()))
    assert rc == 1 and p.exists() and "neither" in out[0]


def test_hard_link_refuses(tmp_path):
    p, sha = mkdb(tmp_path)
    os.link(p, p.with_name("b.odb"))
    rc, out = run1(p, Guard(index={sha}))
    assert rc == 1 and p.exists() and "st_nlink 2" in out[0]


def test_symlink_and_non_odb_refuse(tmp_path):
    p, sha = mkdb(tmp_path)
    ln = p.with_name("l.odb"); ln.symlink_to(p)
    t = p.with_name("c.txt"); t.write_text("x")
    out = []
    assert A.db_copy_delete([str(ln), str(t)], True, Guard(index={sha}), other_hash=other_ok, out=out.append) == 1
    assert p.exists() and ln.is_symlink() and t.exists()


def test_open_handle_or_command_line_refuses(tmp_path):
    p, sha = mkdb(tmp_path)
    rc, out = run1(p, Guard(index={sha}, procs=f"cmd {p}"))
    assert rc == 1 and p.exists()


def test_unreadable_process_list_refuses(tmp_path):
    p, sha = mkdb(tmp_path)
    rc, out = run1(p, Guard(index={sha}, blind="EACCES"))
    assert rc == 1 and p.exists() and "fail closed" in out[0]


def test_inode_swapped_after_the_hash_is_refused_and_kept(tmp_path):
    p, sha = mkdb(tmp_path)

    def swap(path):                       # runs between the hash and the unlink (the manifest step): the name now is another file
        os.unlink(path); Path(path).write_bytes(b"another file")
        return "m"
    rc, out = run1(p, Guard(index={sha}), manifest=swap)
    assert rc == 1 and p.read_bytes() == b"another file" and "no longer is the file" in out[0]


def test_hard_link_made_after_the_hash_is_refused(tmp_path):
    p, sha = mkdb(tmp_path)

    def link(path):
        os.link(path, path + ".x"); return "m"
    rc, out = run1(p, Guard(index={sha}), manifest=link)
    assert rc == 1 and p.exists()


def test_file_that_became_busy_after_the_manifest_is_kept(tmp_path):
    p, sha = mkdb(tmp_path)
    g = Guard(index={sha})

    def busy(path):
        g.kw["procs"] = f"cmd {path}"; return "m"
    rc, out = run1(p, g, manifest=busy)
    assert rc == 1 and p.exists()


def test_no_manifest_no_delete(tmp_path):
    p, sha = mkdb(tmp_path)
    rc, out = run1(p, Guard(index={sha}), manifest=lambda x: None)
    assert rc == 1 and p.exists()


def test_local_other_copy_is_opened_and_hashed(tmp_path):
    p, sha = mkdb(tmp_path)
    n = p.stat().st_size
    q = tmp_path / "copy.odb"; q.write_bytes(p.read_bytes())
    assert A.local_other_copy(sha, n, os.stat(p), [str(q)]) == (str(q), None)
    q.write_bytes(b"X" * n)                                      # same size, other bytes
    assert A.local_other_copy(sha, n, os.stat(p), [str(q)])[0] is None
    assert A.local_other_copy(sha, n, os.stat(p), [str(p)])[0] is None      # itself is no other copy


def test_agidock_other_copy_must_match_size_and_sha():
    class R:
        def __init__(s, rc, out): s.returncode, s.stdout = rc, out
    good = lambda c: R(0, "14\nabc  -\n")
    assert A.agidock_other_copy("abc", 14, ["/archive/x/6_final.odb"], runner=good)[0] == "/archive/x/6_final.odb"
    assert A.agidock_other_copy("abd", 14, ["/archive/x/6_final.odb"], runner=good)[0] is None
    assert A.agidock_other_copy("abc", 15, ["/archive/x/6_final.odb"], runner=good)[0] is None
    assert A.agidock_other_copy("abc", 14, ["/etc/passwd", "/archive/../etc/x"], runner=good)[0] is None

    def down(c):
        raise OSError("ssh down")
    assert A.agidock_other_copy("abc", 14, ["/archive/x"], runner=down)[0] is None


# ---- approved folders: the line lives on origin/main
def mkgit(tmp_path, lines):
    import subprocess
    gd = tmp_path / "main.git"
    subprocess.run(["git", "init", "-q", "--bare", str(gd)], check=True)
    wt = tmp_path / "wt"; wt.mkdir()
    env = dict(os.environ, GIT_DIR=str(gd), GIT_WORK_TREE=str(wt), GIT_AUTHOR_NAME="x", GIT_AUTHOR_EMAIL="x@x", GIT_COMMITTER_NAME="x", GIT_COMMITTER_EMAIL="x@x")
    (wt / "tools" / "fleet").mkdir(parents=True)
    (wt / A.APPROVAL_REL).write_text("# approved deletes (COORD)\n" + "".join(l + "\n" for l in lines))
    subprocess.run(["git", "add", A.APPROVAL_REL], env=env, check=True)
    subprocess.run(["git", "commit", "-qm", "a"], env=env, check=True)
    subprocess.run(["git", "update-ref", "refs/remotes/origin/main", "HEAD"], env=env, check=True)
    return str(gd)


def folder(tmp_path):
    d = lane(tmp_path) / "LANE" / "OLD"; (d / "sub").mkdir(parents=True); (d / "sub" / "f").write_text("x")
    return d


def line(d, host="hostA", approver="COORD", date=None, dev=None, ino=None, kind="tree"):
    st = os.lstat(d)
    date = date or time.strftime("%Y-%m-%d")
    return "\t".join((kind, str(d), host, "1", "test reason", date, approver, str(st.st_dev if dev is None else dev), str(st.st_ino if ino is None else ino)))


def run_ad(tmp_path, d, lines, g=None, execute=True, **kw):
    gd = mkgit(tmp_path, lines)
    out = []
    ap = A.read_approvals(gitdirs=[gd])
    rc = A.approved_delete(str(d), execute, g or Guard(), out=out.append, approvals=ap, **kw)
    return rc, out


def test_approved_folder_dry_then_deleted(tmp_path):
    d = folder(tmp_path)
    rc, out = run_ad(tmp_path, d, [line(d)], execute=False)
    assert rc == 0 and d.exists() and "WOULD-DELETE" in out[-1] and "sha256" in out[0] and "origin/main" in out[0]
    import shutil; shutil.rmtree(tmp_path / "main.git"); shutil.rmtree(tmp_path / "wt")
    rc, out = run_ad(tmp_path, d, [line(d)])
    assert rc == 0 and not d.exists()


@pytest.mark.parametrize("kw,word", [(dict(host="hostB"), "host"), (dict(approver="lane"), "approver"), (dict(ino=1), "another object"),
                                      (dict(dev=1), "another object"), (dict(date="2020-01-01"), "older than 7 days"), (dict(kind="file"), "no line")])
def test_line_must_match_everything(tmp_path, kw, word):
    d = folder(tmp_path)
    rc, out = run_ad(tmp_path, d, [line(d, **kw)])
    assert rc == 1 and d.exists() and word in out[-1]


def test_no_origin_main_no_approval(tmp_path):
    d = folder(tmp_path)
    out = []
    assert A.approved_delete(str(d), True, Guard(), out=out.append, approvals=A.read_approvals(gitdirs=[str(tmp_path / "nogit")])) == 1
    assert d.exists() and "cannot check" in out[0]


def test_an_edited_working_copy_is_not_the_source(tmp_path):
    d = folder(tmp_path)
    gd = mkgit(tmp_path, [line(d, host="hostB")])
    (tmp_path / "wt" / A.APPROVAL_REL).write_text(line(d) + "\n")       # a lane edits a checkout: origin/main is what counts
    ent, info, err = A.read_approvals(gitdirs=[gd])
    assert A.line_for(ent, str(d), os.lstat(d), host="hostA")[0] is None


def test_guard_refuse_stands_for_folders(tmp_path):
    d = folder(tmp_path)
    g = Guard(refuse="kit around it is live")
    rc, out = run_ad(tmp_path, d, [line(d)], g=g)
    assert rc == 1 and d.exists() and "kit around it is live" in out[-1] and str(d) in g.refused


def test_symlink_below_and_top_level_remove_only_the_link(tmp_path):
    d = folder(tmp_path)
    tgt = tmp_path / "target"; tgt.mkdir(); (tgt / "keep").write_text("k")
    (d / "ln").symlink_to(tgt)
    rc, out = run_ad(tmp_path, d, [line(d)])
    assert rc == 0 and not d.exists() and (tgt / "keep").exists()
    import shutil; shutil.rmtree(tmp_path / "main.git"); shutil.rmtree(tmp_path / "wt")
    ln = lane(tmp_path) / "LANE" / "LNK"; ln.symlink_to(tgt)
    rc, out = run_ad(tmp_path, ln, [line(ln)])
    assert rc == 0 and not ln.is_symlink() and (tgt / "keep").exists()


def test_only_folders_below_a_lane_folder(tmp_path):
    """the folder directly below claude/ (4 components) is the guard's 'too shallow' case: refused with the lane-folder message"""
    d = lane(tmp_path) / "TOP"; d.mkdir(parents=True)
    rc, out = run_ad(tmp_path, d, [line(d)])
    assert rc == 1 and d.exists() and "below a lane folder" in out[-1]


REAL = "/srv/opentallas-scratch2/claude"


def test_the_real_guard_refuses_depth_4_and_accepts_depth_5():
    """MIN_COMPONENTS is the REAL guard's rule, not a fake's: depth 4 'too shallow', depth 5 is not refused for depth"""
    assert "too shallow" in (G._refuse_running_only(REAL + "/NAME") or "")
    assert "too shallow" not in (G._refuse_running_only(REAL + "/LANE/NAME") or "")
    assert A.MIN_COMPONENTS == 5 and A._components(REAL + "/LANE/NAME") == 5 and A._components(REAL + "/NAME") == 4


def test_a_shallow_approval_line_is_refused_at_parse_time_with_the_reason(tmp_path):
    d = folder(tmp_path)
    shallow = "\t".join(("tree", REAL + "/TOP", "hostA", "1", "r", time.strftime("%Y-%m-%d"), "COORD", "1", "2"))
    deep = "\t".join(("tree", REAL + "/LANE/OLD", "hostA", "1", "r", time.strftime("%Y-%m-%d"), "COORD", "1", "2"))
    ent, info, err = A.read_approvals(gitdirs=[mkgit(tmp_path, [shallow, deep, line(d)])])
    assert err is None and [e["path"] for e in ent] == [REAL + "/LANE/OLD", str(d)]
    assert len(info["refused"]) == 1 and "TOP" in info["refused"][0] and "too shallow" in info["refused"][0] and "several lines" in info["refused"][0]


def test_a_shallow_folder_is_refused_before_anything_else_with_the_real_roots(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "ROOTS", ("/srv/opentallas-scratch2/",))
    out = []
    rc = A.approved_delete(REAL + "/TOP", True, Guard(), out=out.append, approvals=([], dict(commit="c", sha256="s", refused=[]), None))
    assert rc == 1 and "4 path components" in out[-1] and "lane folder" in out[-1]


def test_a_deep_folder_goes_through_the_real_guard_refuse(tmp_path):
    """the real guard (not the fake) is asked about a depth >= 5 folder and does not answer 'too shallow'"""
    d = folder(tmp_path)
    rc, out = run_ad(tmp_path, d, [line(d)], g=G, execute=False)
    assert "too shallow" not in out[-1]


class FakeRun:
    def __init__(self, fetch_rc=0, shows=None):
        self.calls, self.fetch_rc = [], fetch_rc

    def __call__(self, a, d):
        import subprocess
        self.calls.append(a)
        if a[0] == "fetch":
            return subprocess.CompletedProcess(a, self.fetch_rc, b"", b"network down")
        return subprocess.run(["git", "--git-dir", d] + a, capture_output=True)


def test_a_real_deletion_fetches_origin_main_first(tmp_path):
    d = folder(tmp_path)
    gd = mkgit(tmp_path, [line(d)])
    run = FakeRun()
    ent, info, err = A.read_approvals(gitdirs=[gd], runner=run, fetch=True)
    assert err is None and run.calls[0][0] == "fetch" and ent
    run2 = FakeRun()
    A.read_approvals(gitdirs=[gd], runner=run2)                          # a dry run does not fetch
    assert not any(c[0] == "fetch" for c in run2.calls)


def test_a_failed_fetch_with_an_old_last_fetch_refuses(tmp_path):
    d = folder(tmp_path)
    gd = mkgit(tmp_path, [line(d)])
    fh = Path(gd) / "FETCH_HEAD"
    ent, info, err = A.read_approvals(gitdirs=[gd], runner=FakeRun(fetch_rc=1), fetch=True)     # no FETCH_HEAD at all
    assert ent is None and "not fresh" in err and "no earlier fetch" in err
    fh.write_text("x")
    old = time.time() - 3600
    os.utime(fh, (old, old))
    assert "minutes old" in A.read_approvals(gitdirs=[gd], runner=FakeRun(fetch_rc=1), fetch=True)[2]
    os.utime(fh, None)                                                    # fetched a minute ago: the failed fetch is tolerated
    assert A.read_approvals(gitdirs=[gd], runner=FakeRun(fetch_rc=1), fetch=True)[2] is None


@pytest.mark.parametrize("flag", ["keeptree", "keep", "lease", "live"])
def test_in_use_and_keep_markers_stay(tmp_path, flag):
    d = folder(tmp_path)
    rc, out = run_ad(tmp_path, d, [line(d)], g=Guard(**{flag: "x"}))
    assert rc == 1 and d.exists()


def test_no_manifest_no_delete_and_busy_after_manifest(tmp_path):
    d = folder(tmp_path)
    rc, out = run_ad(tmp_path, d, [line(d)], manifest=lambda x: None)
    assert rc == 1 and d.exists()
    import shutil; shutil.rmtree(tmp_path / "main.git"); shutil.rmtree(tmp_path / "wt")
    g = Guard()

    def busy(x):
        g.kw["live"] = "now busy"; return "m"
    rc, out = run_ad(tmp_path, d, [line(d)], g=g, manifest=busy)
    assert rc == 1 and d.exists() and "now busy" in out[-1]


def test_cli_flags(tmp_path):
    p, sha = mkdb(tmp_path); d = folder(tmp_path)
    assert D.main(["--execute", str(p)], guard=Guard()) == 2
    assert D.main(["--db-copy", "--approved", str(d)], guard=Guard()) == 2
    assert D.main(["--approved", "a", "b"], guard=Guard()) == 2
    assert D.main(["--allow-all-reference", str(p)], guard=Guard()) == 2


def test_no_environment_override_in_the_module():
    src = Path(A.__file__).read_text()
    code = src.split('"""', 2)[2]
    assert "os.environ" not in code and "getenv" not in code


def test_guard_archived_paths_only_from_a_trusted_list(tmp_path):
    sha = "a" * 64
    now = int(time.time())
    f = tmp_path / "l.txt"
    f.write_text("# archived-bytes-verified %d x\n%s\tagidock\t/archive/x/6.odb\t5\t%d\n%s\trtx-pro\t/r\t5\t%d\n" % (now, sha, now, sha, now))
    assert G.archived_paths(sha, str(f), now) == ["/archive/x/6.odb"]
    f.write_text("# archived-bytes-UNVERIFIED %d x\n%s\tagidock\t/archive/x/6.odb\t5\t%d\n" % (now, sha, now))
    assert G.archived_paths(sha, str(f), now) == []


def test_a_local_branch_ahead_of_origin_main_is_not_the_source(tmp_path):
    import subprocess
    d = folder(tmp_path)
    gd = mkgit(tmp_path, [line(d, host="hostB")])                    # origin/main: a line for another host
    env = dict(os.environ, GIT_DIR=gd, GIT_WORK_TREE=str(tmp_path / "wt"), GIT_AUTHOR_NAME="x", GIT_AUTHOR_EMAIL="x@x", GIT_COMMITTER_NAME="x", GIT_COMMITTER_EMAIL="x@x")
    (tmp_path / "wt" / A.APPROVAL_REL).write_text(line(d) + "\n")
    subprocess.run(["git", "commit", "-qam", "b", "--allow-empty"], env=env, check=True)
    subprocess.run(["git", "update-ref", "HEAD", "HEAD"], env=env)
    subprocess.run(["git", "symbolic-ref", "HEAD", "refs/heads/master"], env=env)
    r = subprocess.run(["git", "--git-dir", gd, "show", "HEAD:" + A.APPROVAL_REL], capture_output=True, text=True)
    ent, info, err = A.read_approvals(gitdirs=[gd])
    assert A.line_for(ent, str(d), os.lstat(d), host="hostA")[0] is None


def test_folder_replaced_after_the_checks_is_not_deleted(tmp_path):
    d = folder(tmp_path)

    def swap(x):
        os.rename(d, str(d) + ".old"); d.mkdir(); (d / "new").write_text("n")      # the old one stays: its inode number cannot be reused
        return "m"
    rc, out = run_ad(tmp_path, d, [line(d)], manifest=swap)
    assert rc == 1 and (d / "new").exists() and "changed identity" in out[-1]


def test_approved_delete_fetches_only_for_a_real_deletion(tmp_path, monkeypatch):
    d = folder(tmp_path)
    seen = []
    monkeypatch.setattr(A, "read_approvals", lambda now=None, **kw: (seen.append(kw.get("fetch")), (None, None, "stop"))[1])
    for ex in (False, True):
        A.approved_delete(str(d), ex, Guard(), out=lambda m: None)
    assert seen == [False, True]
