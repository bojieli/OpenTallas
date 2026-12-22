"""COORD 12-22: ot-delete --db-copy FILE.odb... and ot-delete --approved-list LIST FOLDER (approved_delete.py).  Each refusal has a test that goes red without it."""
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


def lane(tmp_path):
    return Path(os.path.realpath(tmp_path)) / "srv" / "opentallas-scratch2" / "claude"


def mkdb(tmp_path, name="a.odb", data=b"database bytes"):
    p = lane(tmp_path) / "LANE" / "run" / name
    p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data)
    return p, hashlib.sha256(data).hexdigest()


@pytest.fixture(autouse=True)
def roots(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "ROOTS", (str(lane(tmp_path).parent) + "/",))
    monkeypatch.setenv("OT_APPROVED_TEST_ROOTS", str(lane(tmp_path).parent) + "/")
    monkeypatch.setenv("OT_DELETE_MANIFEST_DIR", str(tmp_path / "mf"))


def run_db(files, execute=False, g=None, **kw):
    out = []
    rc = A.db_copy_delete([str(f) for f in files], execute, g or Guard(), out=out.append, **kw)
    return rc, "\n".join(out)


def test_db_copy_in_index_is_deleted_by_name_only(tmp_path):
    p, sha = mkdb(tmp_path)
    other = tmp_path / "other_link"; os.link(p, other)
    rc, out = run_db([p], True, Guard(index={sha}))
    assert rc == 0 and "DELETED" in out and not p.exists() and other.read_bytes() == b"database bytes"


def test_dry_run_is_the_default(tmp_path):
    p, sha = mkdb(tmp_path)
    rc, out = run_db([p], False, Guard(index={sha}))
    assert rc == 0 and "WOULD-DELETE" in out and p.exists()


def test_archived_list_also_proves_it(tmp_path):
    p, sha = mkdb(tmp_path)
    assert run_db([p], True, Guard(archived={sha}))[0] == 0 and not p.exists()


def test_sha_in_neither_list_refuses(tmp_path):
    p, sha = mkdb(tmp_path)
    rc, out = run_db([p], True, Guard(index={"0" * 64}))
    assert rc == 1 and "neither the signed INDEX" in out and p.exists()


def test_no_lists_at_all_refuses_fail_closed(tmp_path):
    p, sha = mkdb(tmp_path)
    rc, out = run_db([p], True, Guard())
    assert rc == 1 and "fail closed" in out and p.exists()


def test_symlink_directory_and_non_odb_refuse(tmp_path):
    p, sha = mkdb(tmp_path); ln = p.parent / "ln.odb"; ln.symlink_to(p); txt, _ = mkdb(tmp_path, "a.txt", b"x")
    for f in (ln, p.parent, txt):
        rc, out = run_db([f], True, Guard(index={sha, hashlib.sha256(b"x").hexdigest()}))
        assert rc == 1 and "SKIP" in out and f.exists()


def test_open_handle_or_command_line_refuses(tmp_path):
    p, sha = mkdb(tmp_path)
    rc, out = run_db([p], True, Guard(index={sha}, procs=f"openroad {p}\n"))
    assert rc == 1 and "holds it open or names its path" in out and p.exists()
    rc, out = run_db([p], True, Guard(index={sha}, mounts=f"-v {p}:/in/x.odb"))
    assert rc == 1 and p.exists()


def test_directory_in_use_does_not_block_a_file_nobody_holds(tmp_path):
    p, sha = mkdb(tmp_path)
    rc, out = run_db([p], True, Guard(index={sha}, procs=f"bash cwd {p.parent}\n"))
    assert rc == 0 and not p.exists()


def test_unreadable_process_list_refuses(tmp_path):
    p, sha = mkdb(tmp_path)
    rc, out = run_db([p], True, Guard(index={sha}, blind="permission denied"))
    assert rc == 1 and "fail closed" in out and p.exists()


@pytest.mark.parametrize("flag", ["keeptree", "keep", "lease"])
def test_keep_markers_and_leases_stay(tmp_path, flag):
    p, sha = mkdb(tmp_path)
    rc, out = run_db([p], True, Guard(index={sha}, **{flag: "held"}))
    assert rc == 1 and "held" in out and p.exists()


def test_hash_bound_counts_only_uncached_bytes(tmp_path):
    p, sha = mkdb(tmp_path)
    rc, out = run_db([p], False, Guard(index={sha}), hash_max=3)
    assert rc == 1 and "hash bound" in out
    st = os.lstat(p)
    cache = {"%s|%d|%d" % (p, st.st_size, st.st_mtime_ns): sha}
    assert run_db([p], False, Guard(index={sha}), cache=cache, hash_max=3)[0] == 0


def test_no_manifest_no_delete(tmp_path):
    p, sha = mkdb(tmp_path)
    rc, out = run_db([p], True, Guard(index={sha}), manifest=lambda f: None)
    assert rc == 1 and "manifest could not be written" in out and p.exists()


def test_file_that_became_busy_after_the_manifest_is_kept(tmp_path):
    p, sha = mkdb(tmp_path)
    g = Guard(index={sha})
    def late(f):
        g.kw["procs"] = f"openroad {f}\n"
        return "mf"
    rc, out = run_db([p], True, g, manifest=late)
    assert rc == 1 and "in use now" in out and p.exists()


# ---- (b) approved top-level folders
def approval(tmp_path, folder, header=None, mode=0o644, age_days=0):
    day = time.strftime("%Y-%m-%d", time.localtime(time.time() - age_days * 86400))
    f = tmp_path / "approved.txt"
    f.write_text((header or f"# approved-by COORD {day}") + f"\n{folder}\n"); os.chmod(f, mode)
    return f


def top(tmp_path, name="tmpt30-rm60"):
    d = lane(tmp_path) / name
    (d / "sub").mkdir(parents=True); (d / "sub" / "f").write_text("x")
    return d


def run_ap(folder, lst, execute=False, g=None, **kw):
    out = []
    rc = A.approved_delete(str(folder), str(lst), execute, g or Guard(), out=out.append, **kw)
    return rc, "\n".join(out)


def test_approved_folder_dry_then_deleted(tmp_path):
    d = top(tmp_path); lst = approval(tmp_path, d)
    rc, out = run_ap(d, lst)
    assert rc == 0 and "WOULD-DELETE" in out and d.exists()
    rc, out = run_ap(d, lst, True)
    assert rc == 0 and "DELETED" in out and not d.exists() and any((tmp_path / "mf").rglob("*.jsonl.gz"))


def test_symlink_inside_and_top_level_removes_only_the_link(tmp_path):
    outside = tmp_path / "keep"; outside.mkdir(); (outside / "f").write_text("keep")
    d = top(tmp_path); (d / "ln").symlink_to(outside)
    assert run_ap(d, approval(tmp_path, d), True)[0] == 0 and not d.exists() and (outside / "f").read_text() == "keep"
    lnk = lane(tmp_path) / "toplink"; lnk.symlink_to(outside)
    rc, out = run_ap(lnk, approval(tmp_path, lnk), True)
    assert rc == 0 and "link only" in out and not os.path.lexists(lnk) and (outside / "f").read_text() == "keep"


def test_folder_not_in_the_list_refuses(tmp_path):
    d = top(tmp_path); e = top(tmp_path, "other")
    rc, out = run_ap(e, approval(tmp_path, d), True)
    assert rc == 1 and "not named" in out and e.exists()


@pytest.mark.parametrize("header,mode,age", [("# approved-by lane7 2026-12-22", 0o644, 0), (None, 0o666, 0), (None, 0o644, 9), ("no header", 0o644, 0),
                                               ("# approved-by COORD 2999-01-01", 0o644, 0)])
def test_bad_lists_refuse(tmp_path, header, mode, age):
    d = top(tmp_path)
    rc, out = run_ap(d, approval(tmp_path, d, header, mode, age), True)
    assert rc == 1 and d.exists()


def test_only_top_level_folders(tmp_path):
    d = top(tmp_path); sub = d / "sub"
    rc, out = run_ap(sub, approval(tmp_path, sub), True)
    assert rc == 1 and "top-level" in out and sub.exists()


@pytest.mark.parametrize("flag", ["keeptree", "keep", "lease", "live"])
def test_in_use_and_keep_markers_stay(tmp_path, flag):
    d = top(tmp_path)
    rc, out = run_ap(d, approval(tmp_path, d), True, Guard(**{flag: "held"}))
    assert rc == 1 and "held" in out and d.exists()


def test_no_manifest_no_delete_and_busy_after_manifest(tmp_path):
    d = top(tmp_path); lst = approval(tmp_path, d)
    rc, out = run_ap(d, lst, True, manifest=lambda f: None)
    assert rc == 1 and "manifest" in out and d.exists()
    g = Guard()
    def late(f):
        g.kw["live"] = "opened after the manifest"
        return "mf"
    rc, out = run_ap(d, lst, True, g, manifest=late)
    assert rc == 1 and "opened after the manifest" in out and d.exists()


def test_cli_flags(tmp_path, monkeypatch):
    p, sha = mkdb(tmp_path); d = top(tmp_path); lst = approval(tmp_path, d)
    assert D.main(["--execute", str(p)], guard=Guard()) == 2
    assert D.main(["--db-copy", "--approved-list", str(lst), str(d)], guard=Guard()) == 2
    assert D.main(["--approved-list", str(lst), "a", "b"], guard=Guard()) == 2
    assert D.main(["--allow-all-reference", str(p)], guard=Guard()) == 2
    assert D.main(["--approved-list", str(lst), str(d)], guard=Guard()) == 0 and d.exists()          # dry
    assert D.main(["--approved-list=" + str(lst), "--execute", str(d)], guard=Guard()) == 0 and not d.exists()
