"""COORD 12-25: ot-delete --user-approved MANIFEST TREE.  A sealed tree without an archive goes only on the user's own written yes, and only while it is the tree in the manifest"""
import hashlib
import json
import os
import subprocess
import sys
import time

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import approved_list as A  # noqa: E402
import keep_dbs as K  # noqa: E402
import ot_delete_guard as OG  # noqa: E402
import sealed_delete as S  # noqa: E402
import tree_manifest as TM  # noqa: E402
from test_sealed_delete import D, Guard, age  # noqa: E402

WORDS = 'user 2026-12-25 15:00 PST: "yes, delete these trees"'
DBB = b"EHTABDAN" + b"counted" * 700


class G(Guard):
    """the guard contract, with the real keep list check on the parts that would go"""
    def refuse(self, t, protected=None, sealed_ok=False, parts=None):
        self.parts = parts
        return self.kw.get("refuse") or next(filter(None, (K.refusal(p) for p in ([t] if parts is None else parts))), None)


@pytest.fixture
def t(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_SEALED_DELETE_DIR", str(tmp_path / "records"))
    monkeypatch.setenv("OT_DELETE_MANIFEST_DIR", str(tmp_path / "mf"))
    monkeypatch.setattr(A, "DIR", str(tmp_path / "approved"))
    for n in ("LOCAL", "SEEN", "CACHE"):
        monkeypatch.setattr(K, n, str(tmp_path / ("keep_" + n)))
    (tmp_path / "keep_LOCAL").write_text(K.HEAD % (time.time(), 1) + "\nkeep\t%s\t%d\tQC/u\n# end\n" % (hashlib.sha256(DBB).hexdigest(), len(DBB)))
    tree = tmp_path / "srv" / "area" / "tree"
    (tree / "physical" / "a").mkdir(parents=True)
    (tree / ".fork.json").write_text('{"sealed": 1}')
    (tree / "physical/a/one.v").write_text("module a;")
    (tree / "physical/a/link").symlink_to("one.v")
    (tree / "physical/top.txt").write_text("top")
    age(tree)
    return tree


def manifest(t, tmp_path):
    m = tmp_path / ("m%d.tsv" % len(list(tmp_path.glob("m*.tsv"))))
    return (str(m), *TM.write(str(t), str(m)))


def approve(tmp_path, path, size, sha, by="USER", why=WORDS, end=3600):
    lst = tmp_path / "list.tsv"
    lst.write_text("path\ttype\tbytes\tsha256\n%s\ttree\t%d\t%s\n" % (path, size, sha))
    utc = lambda s: time.strftime("%FT%TZ", time.gmtime(time.time() + s))
    hub = tmp_path / "hub.tsv"
    hub.write_text("\t".join([hashlib.sha256(lst.read_bytes()).hexdigest(), str(lst), "epyc8", "1", str(size), utc(-60), utc(end), by, why]) + "\n")
    os.makedirs(A.DIR, exist_ok=True)
    for name, text in A.build(str(hub)):
        with open(A.DIR + "/" + name, "w") as f:
            f.write(text)


def go(t, m, execute=True, g=None, protected=None, **kw):
    lines = []
    rc = S.user_approved_delete(str(t), m, execute, g or G(), A, {"epyc8"}, protected, out=lines.append, **kw)
    return rc, "\n".join(lines)


def ready(t, tmp_path, **kw):
    m, size, sha = manifest(t, tmp_path)
    approve(tmp_path, t, size, sha, **kw)
    return m


def refused(t, m, why, **kw):
    before = sorted(TM.scan(str(t)))
    rc, out = go(t, m, **kw)
    assert rc == 1 and why in out and "DELETED" not in out and sorted(TM.scan(str(t))) == before, out


def test_dry_run_then_delete(t, tmp_path):
    m = ready(t, tmp_path)
    rc, out = go(t, m, execute=False)
    assert rc == 0 and "WOULD-DELETE" in out and WORDS in out and "NOT archived" in out and t.is_dir()
    rc, out = go(t, m)
    assert rc == 0 and "DELETED" in out and os.listdir(t.parent) == []
    r = [json.loads(p.read_text()) for p in (tmp_path / "records").glob("*delete-*")]
    assert len(r) == 1 and WORDS in r[0]["approved"] and not r[0]["dry_run"]


def test_command_line_is_dry_without_execute(t, tmp_path, monkeypatch, capsys):
    m = ready(t, tmp_path)
    monkeypatch.setattr(D, "load_approved", lambda: A)
    g = G()
    g.self_alias = lambda: "epyc8"
    assert D.main(["--caller", "FLEET", "--user-approved", m, "--execute", str(t)], guard=g) == 1 and "keep marker" in capsys.readouterr().out and t.is_dir()
    log = tmp_path / "release.log"
    monkeypatch.setenv("OT_LIVENESS_LOG", str(log))
    for a in ([], ["--execute", "--dry"], ["--execute"]):
        a += ["--release", str(t), "COORD", "the user said yes to this tree"]
        assert t.is_dir()
        assert D.main(["--caller", "FLEET", "--user-approved", m, *a, str(t)], guard=g) == 0
        assert ("WOULD-DELETE" in capsys.readouterr().out) == (a[0] != "--execute" or a[1] == "--dry")
    assert not t.exists()


@pytest.mark.parametrize("a", [["--user-approved"], ["--user-approved", "--execute"], ["--user-approved", "m", "--user-approved", "m"], ["--user-approved", "m", "--sealed-receipt", "r"]])
def test_incomplete_option(t, a):
    assert D.main(["--caller", "FLEET", str(t), *a], guard=G(), rmtree=lambda p: pytest.fail("deleted")) == 2 and t.is_dir()


@pytest.mark.parametrize("kw,why", [(dict(by="COORD"), "the approver is COORD, not USER"), (dict(by="USERS"), "not USER"), (dict(why="the user said yes to it"), "words and their date"),
                                    (dict(why="2026-12-25"), "words and their date"), (dict(end=-1), "no approved list")])
def test_the_row_must_be_the_users(t, tmp_path, kw, why):
    refused(t, ready(t, tmp_path, **kw), why)


def test_not_on_a_list_or_another_tree_or_manifest(t, tmp_path):
    m, size, sha = manifest(t, tmp_path)
    refused(t, m, "approved lists can't be read")
    for path in (t.parent, t / "physical", str(t) + "2"):                                  # exact root only: not the folder above, not one below
        approve(tmp_path, path, size, sha)
        refused(t, m, "no approved list names it")
    approve(tmp_path, t, size, "0" * 64)
    refused(t, m, "the approval is for tree")
    approve(tmp_path, t, size + 1, sha)
    refused(t, m, "the approval is for tree")
    other = tmp_path / "srv" / "area" / "other"
    os.makedirs(other)
    refused(other, m, "the manifest is for")


@pytest.mark.parametrize("change,why", [
    (lambda t: (t / "physical/a/one.v").write_text("module a; // more"), "changed since"),
    (lambda t: (t / "physical/new.txt").write_text("n"), "1 path(s) came in (physical/new.txt)"),
    (lambda t: (t / "physical/top.txt").unlink(), "1 are gone (physical/top.txt)"),
    (lambda t: ((t / "physical/top.txt").write_text("tip")), "has other content"),                 # same size and date as before
    (lambda t: ((t / "physical/a/link").unlink(), (t / "physical/a/link").symlink_to("two.v")), "since the approval")])
def test_a_changed_tree_stays(t, tmp_path, change, why):
    m = ready(t, tmp_path)
    old = {p: os.lstat(p).st_mtime_ns for p in t.rglob("*")}
    change(t)
    for p in t.rglob("*"):
        os.utime(p, ns=(old.get(p, 1),) * 2, follow_symlinks=False)
    os.utime(t, (1, 1))
    refused(t, m, why)
    refused(t, m, why, execute=False)


def test_change_during_the_rename_is_seen(t, tmp_path, monkeypatch):
    m = ready(t, tmp_path)
    real = os.rename

    def late(a, b):
        if ".deleting-" in str(b):
            p = str(a) + "/physical/top.txt"
            st = os.stat(p)
            with open(p, "r+") as f:
                f.write("tip")
            os.utime(p, ns=(st.st_atime_ns, st.st_mtime_ns))
        real(a, b)
    monkeypatch.setattr(S.os, "rename", late)
    refused(t, m, "has other content than at the approval; renamed back")


def test_open_file_keep_marker_and_age(t, tmp_path):
    m = ready(t, tmp_path)
    refused(t, m, "in use", g=G(refuse="in use by pid 1"))
    refused(t, m, "opened now", g=G(live_now="opened now"))
    refused(t, m, ".keep", g=G(keep=".keep file"))
    refused(t, m, "h ago", min_age_s=10 * 86400)


def test_real_guard_sees_an_open_file(t, tmp_path):
    p = subprocess.Popen([sys.executable, "-c", "import time; f = open(%r); print(1, flush=True); time.sleep(60)" % str(t / "physical/top.txt")], stdout=subprocess.PIPE)
    try:
        p.stdout.readline()
        assert OG.live_usage_refusal(str(t), fresh=True)
    finally:
        p.kill(); p.wait(); p.stdout.close()


@pytest.mark.parametrize("packed", [False, True])
def test_counted_database_by_content(t, tmp_path, packed):
    f = t / "physical/any.bin"
    f.write_bytes(DBB)
    if packed:
        subprocess.run(["zstd", "-q", "--rm", str(f), "-o", str(f) + ".odb.zst"], check=True)
    age(t)
    refused(t, ready(t, tmp_path), "KEEP-DBS")


def test_hard_links(t, tmp_path):
    out = tmp_path / "outside.txt"
    os.link(t / "physical/top.txt", out)
    os.link(t / "physical/a/one.v", t / "physical/a/two.v")                                # both names in the tree: nothing outside
    age(t)
    m = ready(t, tmp_path)
    refused(t, m, "physical/top.txt is a hard link to %s, which is on the protected list" % out, protected=[str(out)])
    rc, text = go(t, m, protected=[str(tmp_path / "gone")])
    assert rc == 0 and "1 file(s) have another name outside the tree, which stays: physical/top.txt" in text and out.read_text() == "top" and not t.exists()


@pytest.mark.parametrize("listed, why", [(["{out}"], "which is on the protected list"), (None, "the protected list can't be read: protected list missing/unreadable"), ([], "")])
def test_the_command_line_asks_the_protected_list_itself(t, tmp_path, monkeypatch, capsys, listed, why):
    """PR-REVIEW #1514: without OT_GUARD_LIST the list was never read there"""
    out = tmp_path / "outside.txt"
    os.link(t / "physical/top.txt", out)
    age(t)
    m = ready(t, tmp_path)
    monkeypatch.setattr(D, "load_approved", lambda: A)
    monkeypatch.delenv("OT_GUARD_LIST", raising=False)
    monkeypatch.setenv("OT_LIVENESS_LOG", str(tmp_path / "release.log"))
    lst = tmp_path / "protected.txt"
    if listed is not None:
        lst.write_text("/srv/none\n")
    monkeypatch.setattr(OG, "DEFAULT_LIST", str(lst))
    g = G()
    g.self_alias, g.load_list = (lambda: "epyc8"), lambda: (lambda a: (a[0] and a[0] | {x.format(out=out) for x in listed}, a[1]))(OG.load_list())       # the list itself holds /srv paths only
    rc = D.main(["--caller", "FLEET", "--user-approved", m, "--execute", "--release", str(t), "COORD", "the user said yes to this tree", str(t)], guard=g)
    text = capsys.readouterr().out
    assert (rc, t.exists()) == ((1, True) if why else (0, False)) and why in text, text


@pytest.mark.parametrize("where", ["", "physical/a"])
def test_a_folder_of_another_user_stops_it_before_the_start(t, tmp_path, monkeypatch, where):
    m = ready(t, tmp_path)
    alien, real = os.path.join(str(t), where), os.lstat

    class St:
        def __init__(self, st): self.st = st
        def __getattr__(self, n): return self.st.st_uid + 1 if n == "st_uid" else getattr(self.st, n)
    monkeypatch.setattr(S.os, "lstat", lambda p, **k: St(real(p, **k)) if os.fspath(p) == alien else real(p, **k))
    monkeypatch.setattr(S.os, "rename", lambda *a: pytest.fail("the tree was moved"))
    refused(t, m, "the folder %s in it belongs to another user" % (where or "."))


@pytest.fixture
def u(t):
    if os.getuid() == 0:
        pytest.skip("root can list everything")
    w = t / "physical/.cow-work/work"
    w.mkdir(parents=True)
    (t / "physical/.cow-work/x").write_text("x")
    age(t)
    os.chmod(w, 0)
    yield w
    for p in t.parent.rglob("work"):
        os.chmod(p, 0o700)


def test_a_folder_nobody_can_list_stays(t, u, tmp_path):
    m = ready(t, tmp_path)
    g = G()
    rc, out = go(t, m, execute=False, g=g)
    assert rc == 0 and t.is_dir() and sorted(os.path.relpath(p, t) for p in g.parts) == [".fork.json", "physical/.cow-work/x", "physical/a", "physical/top.txt"]
    rc, out = go(t, m, g=g)
    assert rc == 0 and "LEFT" in out and "physical/.cow-work/work" in out, out
    assert sorted(os.path.relpath(p, t) for p in t.rglob("*")) == ["physical", "physical/.cow-work", "physical/.cow-work/work"]
    assert os.lstat(u).st_mode & 0o777 == 0 and os.listdir(t.parent) == ["tree"]


def test_a_counted_database_beside_it_and_a_touched_one(t, u, tmp_path):
    m = ready(t, tmp_path)
    os.utime(u, (5, 5))
    refused(t, m, "changed since the approval")
    (t / "physical/a/any.bin").write_bytes(DBB)
    os.utime(t / "physical/a/any.bin", (1, 1)); os.utime(t / "physical/a", (1, 1))
    refused(t, ready(t, tmp_path), "KEEP-DBS")


def test_the_real_guard_asks_the_keep_list_for_every_part(monkeypatch):
    asked = []
    monkeypatch.setattr(OG, "_refuse_rules", lambda *a: None)
    monkeypatch.setattr(OG, "keep_dbs_refusal", lambda p: asked.append(p) or ("KEEP-DBS" if p == "/b" else None))
    assert OG.refuse("/t", parts=["/a", "/b", "/c"]) == "KEEP-DBS" and asked == ["/a", "/b"]
    assert OG.refuse("/t") is None and asked[2:] == ["/t"]


class Real(G):
    """the real walk below the tree (seals, KEEP-TREE, tree_mat); the rest of the guard needs a host"""
    SEALED_BELOW_MARKERS = OG.SEALED_BELOW_MARKERS

    def refuse(self, t, protected=None, sealed_ok=False, parts=None, inner=()):
        self.inner = inner
        return OG.below_refusal(t, sealed_ok=sealed_ok, inner=inner) or super().refuse(t, protected, sealed_ok, parts)


@pytest.fixture
def gate(t):
    """a gate folder as on epyc10 / epyc13: no seal of its own, a sealed fork, its overlay, a link to the seal, a plan with a checksum list"""
    (t / ".fork.json").unlink()
    for d in ("tree/.cow-upper/rtl", "launch", "tree/plan/rtl"):
        (t / d).mkdir(parents=True)
    (t / "tree/.fork.json").write_text('{"sealed": 2}')
    (t / "tree/.cow-upper/.fork.json").write_text('{"sealed": 3}')
    (t / "launch/.fork.json").symlink_to(t / "tree/.fork.json")
    (t / "tree/plan/SHA256SUMS").write_text("0  x\n")
    age(t)
    return t


def test_seals_inside_go_only_as_the_manifest_lists_them(gate, tmp_path):
    m = ready(gate, tmp_path)
    assert "a sealed source tree lies below it" in OG.below_refusal(str(gate), sealed_ok=True)       # every other caller still refuses
    rc, out = go(gate, m, g=Real())
    assert rc == 0 and not gate.exists(), out
    line = next(x for x in out.split("\n") if x.startswith("INNER-SEALS"))
    assert "4 marker(s)" in line and all(x in line for x in ("tree/.fork.json", "tree/.cow-upper/.fork.json", "launch/.fork.json", "tree/plan/SHA256SUMS"))


@pytest.mark.parametrize("change,why", [
    (lambda t: (t / "physical/.fork.json").write_text("{}"), "a sealed source tree lies below it"),              # a seal the manifest doesn't know
    (lambda t: (t / "tree/.fork.json").write_text('{"sealed": 9}'), "tree/.fork.json"),                          # same place and size, other content
    (lambda t: ((t / "launch/.fork.json").unlink(), (t / "launch/.fork.json").symlink_to("/srv/x")), "launch/.fork.json"),
])
def test_another_seal_inside_refuses(gate, tmp_path, change, why):
    m = ready(gate, tmp_path)
    change(gate); age(gate)
    rc, out = go(gate, m, g=Real())
    assert rc == 1 and why in out and "SKIP" in out and (gate / "tree/.fork.json").exists(), out


@pytest.mark.parametrize("add,why", [
    (lambda t: (t / "tree/KEEP-TREE").write_text("owner: COORD\nreason: never delete\n"), "a directory below keeps the tree"),
    (lambda t: (t / "tree/.keep_stage_odbs").write_text(""), "step databases below it are kept"),
    (lambda t: (t / "tree/tree_mat/source_ab").mkdir(parents=True), "a sealed source tree lies below it"),
])
def test_what_the_manifest_never_answers(gate, tmp_path, add, why):
    add(gate); age(gate)
    m = ready(gate, tmp_path)                                                       # listed and approved, and still refused
    rc, out = go(gate, m, g=Real())
    assert rc == 1 and why in out and gate.exists(), out


def test_the_whole_guard_hands_the_seals_down(gate, tmp_path, monkeypatch):
    seals = frozenset(str(gate / x) for x in ("tree/.fork.json", "tree/.cow-upper/.fork.json", "launch/.fork.json", "tree/plan/SHA256SUMS"))
    monkeypatch.setattr(OG, "_refuse_running_only", lambda *a: None)
    monkeypatch.setattr(OG, "refuse_legacy", lambda *a: None)
    monkeypatch.setattr(OG, "keep_dbs_refusal", lambda *a: None)
    monkeypatch.setattr(OG, "counted_db_refusal", lambda *a: None)
    for legacy in ("0", "1"):
        monkeypatch.setenv("OT_GUARD_LEGACY", legacy)
        assert "sealed source tree" in OG.refuse(str(gate), sealed_ok=True)
        assert "sealed source tree" in OG.refuse(str(gate), inner=seals)                       # only the approved way: sealed_ok
        assert OG.refuse(str(gate), sealed_ok=True, inner=seals) is None


def test_a_dead_link_to_a_seal_of_the_same_tree(gate, tmp_path):
    """epyc10 hgiland: launch folders link to the .fork.json of a fork that is gone.  Only with the user's yes and a release"""
    import keep_markers as KM
    p = gate / "launch/.fork.json"
    (gate / "tree/.fork.json").unlink()
    ask = lambda **kw: KM.check(str(gate), **kw)[0]
    assert ask(released=True, user_ok=True) is None
    assert "cannot be read" in ask(released=True) and "keep marker" in ask(user_ok=True)
    for to in (tmp_path / "elsewhere/.fork.json", gate.parent / (gate.name + "2") / ".fork.json"):          # what it named lay outside the tree: unknown
        p.unlink(); p.symlink_to(to)
        assert "cannot be read" in ask(released=True, user_ok=True)
    p.unlink(); os.mkfifo(p)                                                                                # there, but no file
    assert "cannot be read" in ask(released=True, user_ok=True)
    p.unlink(); (gate / "launch/KEEP-TREE").symlink_to(gate / "tree/gone")                                  # a real keep marker, not a seal
    assert "cannot be read" in ask(released=True, user_ok=True)


def test_the_command_line_says_whether_the_user_approved(gate, tmp_path, monkeypatch, capsys):
    (gate / "tree/.fork.json").unlink(); age(gate)
    m = ready(gate, tmp_path)
    monkeypatch.setattr(D, "load_approved", lambda: A)
    g = Real()
    g.self_alias = lambda: "epyc8"
    rel = ["--release", str(gate), "COORD", "the user said yes to this tree"]
    assert D.main(["--caller", "FLEET", "--user-approved", m, *rel, str(gate)], guard=g) == 0
    assert "WOULD-DELETE" in capsys.readouterr().out
    assert D.main(["--caller", "FLEET", "--dry", *rel, str(gate)], guard=G()) == 0
    out = capsys.readouterr().out
    assert "cannot be read" in out and "WOULD-DELETE" not in out


def test_a_dead_link_the_manifest_does_not_list(gate, tmp_path):
    """the release lets it past the marker check; the guard still refuses it as a seal the manifest does not know"""
    import keep_markers as KM
    (gate / "tree/.fork.json").unlink(); age(gate)
    m = ready(gate, tmp_path)
    (gate / "physical/.fork.json").symlink_to(gate / "tree/.fork.json"); age(gate)
    assert KM.check(str(gate), released=True, user_ok=True)[0] is None
    rc, out = go(gate, m, g=Real())
    assert rc == 1 and "SKIP" in out and "/physical holds .fork.json" in out and gate.exists(), out


def test_a_release_answers_the_keep_file_of_the_lane(t, tmp_path, monkeypatch, capsys):
    """COORD 12-25: the lane folder's .keep (22 Dec broadcast) stays where it is; a release that names the tree lets only this tree go"""
    m = ready(t, tmp_path)
    keep = t.parent / ".keep"
    keep.write_text("")
    monkeypatch.setattr(D, "load_approved", lambda: A)
    monkeypatch.setattr(D.load_markers(), "SCRATCH", __import__("re").compile(str(tmp_path / "srv")))
    g = G()
    g.self_alias, g.keep_refusal = (lambda: "epyc8"), OG.keep_refusal
    assert ".keep file keeps it" in go(t, m, g=g)[1]                                        # called without ot-delete: as before
    cmd = ["--caller", "FLEET", "--user-approved", m, "--execute", str(t)]
    assert D.main(cmd, guard=g) == 1 and "keep marker" in capsys.readouterr().out and t.is_dir()
    assert D.main(cmd + ["--release", str(t.parent), "FLEET", "the whole lane"], guard=g) != 0 and t.is_dir()          # must name the tree itself
    capsys.readouterr()
    assert D.main(cmd + ["--release", str(t), "FLEET", "this tree only"], guard=g) == 0, capsys.readouterr().out
    assert not t.exists() and keep.exists()


def test_a_release_does_not_replace_the_users_row(t, tmp_path, monkeypatch, capsys):
    """the same lane, the same .keep, a release and a true manifest, but the user was not asked about this tree"""
    ready(t, tmp_path)                                                                      # the row is for t
    other = t.parent / "tree2"
    subprocess.run(["cp", "-a", str(t), str(other)], check=True)
    (t.parent / ".keep").write_text(""); age(other)
    m, _size, _sha = manifest(other, tmp_path)
    monkeypatch.setattr(D, "load_approved", lambda: A)
    monkeypatch.setattr(D.load_markers(), "SCRATCH", __import__("re").compile(str(tmp_path / "srv")))
    g = G()
    g.self_alias, g.keep_refusal = (lambda: "epyc8"), OG.keep_refusal
    assert D.main(["--caller", "FLEET", "--user-approved", m, "--execute", "--release", str(other), "FLEET", "same broadcast", str(other)], guard=g) == 1
    assert "no approved list names it" in capsys.readouterr().out and other.is_dir() and t.is_dir()
