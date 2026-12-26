"""COORD 12-25: no deletion tool lets a database of COUNT's keep list go.  Real files, the real list builder, the real guard and the real ot-delete."""
import bz2
import gzip
import hashlib
import importlib.machinery
import importlib.util
import io
import lzma
import os
import shutil
import subprocess
import sys
import tarfile
import time

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import keep_dbs as K  # noqa: E402
import ot_delete_guard as G  # noqa: E402

DB = os.urandom(1500000)                        # does not compress: a packed copy has nearly the same size, but not the same
OTHER = os.urandom(1500000)                     # same size, other bytes
SHA = hashlib.sha256(DB).hexdigest()
FILL = [hashlib.sha256(b"%d" % i).hexdigest() for i in range(5)]


class World:
    def __init__(self, tmp, mp):
        self.tmp = tmp
        for n in ("LOCAL", "SEEN", "CACHE", "KEEP", "RELEASES", "STOP"):
            mp.setattr(K, n, str(tmp / ("l_" + n.lower())))
        mp.setattr(K, "MAX_AGE_S", 3600)
        self.kit = tmp / "srv" / "claude" / "LANE" / "arm" / "kit"
        self.kit.mkdir(parents=True)

    def lists(self, size=len(DB), shas=(SHA,), written=None, rows=None, releases="", stop=False, header_rows=None):
        t = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() if written is None else written))
        body = ["%s\tCOUNTED\tQC/unit_a\tTALLY\t/archive/x\t%s" % (s, size) for s in shas] + ["%s\tCOUNTED\tQC/fill\tTALLY\t/archive/y\t-" % s for s in FILL[:rows]]
        open(K.KEEP, "w").write("# written %s rows %d counted 9\n# text\nodb_sha256\tclass\tunit\tsource\tindex_paths\tsize_bytes\n%s\n"
                                % (t, header_rows or len(body), "\n".join(body)))
        open(K.RELEASES, "w").write("# only COUNT writes here\n" + releases)
        if stop:
            open(K.STOP, "w").write("x")
            os.utime(K.STOP, (time.time() + 5,) * 2)
        open(K.LOCAL, "w").write(K.build())

    def put(self, rel, data=DB):
        f = self.kit / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(data)
        return f


@pytest.fixture
def w(tmp_path, monkeypatch):
    x = World(tmp_path, monkeypatch)
    x.lists()
    return x


def tar_of(data, name="base/6_final.odb", mode="w"):
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode=mode) as t:
        i = tarfile.TarInfo(name)
        i.size = len(data)
        t.addfile(i, io.BytesIO(data))
    return b.getvalue()


def zst(data):
    return subprocess.run(["zstd", "-cq"], input=data, capture_output=True, check=True).stdout


HIDDEN = {
    "as it is": ("run/results/base/6_final.odb", lambda d: d),
    "renamed": ("notes.bin", lambda d: d),
    "deep": ("a/b/c/d/e/f/g/h/i/j/x.odb", lambda d: d),
    "zst": ("6_final.odb.zst", zst),
    "zst through a pipe, renamed": ("old.dat", zst),
    "gz": ("6_final.odb.gz", gzip.compress),
    "gz in two members": ("x", lambda d: gzip.compress(d[:700000]) + gzip.compress(d[700000:])),
    "xz": ("6_final.odb.xz", lambda d: lzma.compress(d, preset=0)),
    "bz2": ("6_final.odb.bz2", bz2.compress),
    "tar": ("kit.tar", tar_of),
    "tar, member renamed": ("kit.tar", lambda d: tar_of(d, "x")),
    "tar.gz": ("kit.tgz", lambda d: tar_of(d, mode="w:gz")),
    "tar.zst": ("kit.bak", lambda d: zst(tar_of(d))),
}


@pytest.mark.skipif(not shutil.which("zstd"), reason="zstd")
@pytest.mark.parametrize("how", HIDDEN)
def test_a_listed_database_refuses_the_whole_target_and_an_unlisted_one_does_not(w, how):
    name, pack = HIDDEN[how]
    w.put("log.txt", b"text")
    f = w.put(name, pack(OTHER))
    assert K.refusal(w.kit) is None and K.refusal(f) is None
    f = w.put(name, pack(DB))
    for target in (f, f.parent, w.kit, w.kit.parent):
        why = K.refusal(target)
        assert why and "QC/unit_a" in why and SHA[:12] in why and str(f) in why
        assert K.refusal(target) == why                    # from the cache too


def test_a_hard_link_is_the_database(w):
    f = w.put("6_final.odb")
    g = w.tmp / "srv/claude/LANE/other.bin"
    os.link(f, g)
    assert K.refusal(g)


def test_a_symlink_is_not(w, tmp_path):
    f = tmp_path / "real.odb"
    f.write_bytes(DB)
    os.symlink(f, w.kit / "6_final.odb")
    assert K.refusal(w.kit) is None and K.refusal(w.kit / "6_final.odb") is None


def test_a_wrong_or_missing_size_in_the_list_does_not_hide_a_database(w):
    w.put("6_final.odb")
    for size in (12345, "-"):
        w.lists(size=size)
        assert SHA[:12] in K.refusal(w.kit)


def test_new_bytes_in_the_same_file_are_read_again(w):
    f = w.put("6_final.odb", OTHER)
    assert K.refusal(f) is None
    t = os.stat(f)
    f.write_bytes(DB)
    os.utime(f, ns=(t.st_atime_ns, t.st_mtime_ns))         # same name, size and mtime
    assert K.refusal(f)


def test_the_hash_of_a_file_changed_just_now_is_not_kept(w):
    f = w.put("6_final.odb", OTHER)
    assert K.refusal(f) is None and not K._load_cache()
    os.utime(f, (1, 1))
    t0 = time.time_ns
    try:
        time.time_ns = lambda: t0() + 10**10
        assert K.refusal(f) is None and len(K._load_cache()) == 1
    finally:
        time.time_ns = t0


BAD_LISTS = {
    "missing": lambda w: os.unlink(K.LOCAL),
    "too old": lambda w: w.lists(written=time.time() - 3700),
    "from the future": lambda w: w.lists(written=time.time() + 3700),
    "shorter than before": lambda w: w.lists(rows=2),
    "cut off": lambda w: open(K.LOCAL, "r+").truncate(os.path.getsize(K.LOCAL) - 40),
    "a row lost on the way": lambda w: open(K.LOCAL, "w").write(K.build().replace("keep\t%s\t-\tQC/fill\n" % FILL[0], "")) and os.unlink(K.SEEN),
    "empty": lambda w: open(K.LOCAL, "w").close(),
    "stopped by COUNT": lambda w: w.lists(stop=True),
}


@pytest.mark.parametrize("how", BAD_LISTS)
def test_without_a_good_list_nothing_that_may_be_a_database_goes(w, how):
    small, odb, big = w.put("a/log.txt", b"text"), w.put("b/x.odb", b"tiny"), w.put("c/any", OTHER)
    assert all(K.refusal(x) is None for x in (small, odb, big))
    BAD_LISTS[how](w)
    assert K.refusal(small) is None
    assert K.refusal(odb) and K.refusal(big) and K.refusal(w.kit)


def test_the_age_limit_is_an_hour():
    assert "\nMAX_AGE_S = 3600\n" in open(K.__file__).read()


def test_a_list_just_young_enough_is_used(w):
    f = w.put("c/any", OTHER)
    w.lists(written=time.time() - 3500)
    assert K.refusal(f) is None


@pytest.mark.skipif(os.getuid() == 0, reason="root reads everything")
def test_what_cannot_be_read_is_refused(w):
    f = w.put("d/6_final.odb", OTHER)
    os.chmod(f, 0)
    assert "can't be checked" in K.refusal(w.kit)
    os.chmod(f, 0o644)
    os.chmod(f.parent, 0)
    try:
        assert "can't be checked" in K.refusal(w.kit)
    finally:
        os.chmod(f.parent, 0o755)


@pytest.mark.parametrize("name,data", (("x.odb.zst", zst(OTHER)[:-90000] if shutil.which("zstd") else b""), ("x.odb.gz", gzip.compress(OTHER)[:-90000]), ("x.odb.lz4", OTHER),
                                       ("k.tar", tar_of(gzip.compress(OTHER)[:-90000], "x.odb.gz"))),
                         ids=("zst", "gz", "lz4", "tar"))       # without ids the bytes go into pytest's environment, and no program starts any more
def test_what_cannot_be_unpacked_is_refused(w, name, data):
    w.put(name, data)
    why = K.refusal(w.kit)
    assert "can't be checked" in why and str(w.kit / name) in why


def test_only_a_release_of_this_sha_for_this_path_lets_it_go(w):
    f, me = w.put("6_final.odb"), os.uname().nodename
    row = "%s\t%s\tCOUNT\tsecond copy\t2026-12-25\n"
    for where in ("*", "%s:/" % me, "elsewhere:%s" % f, "%s:%s" % (me, w.kit.parent / "ki"), str(f), ""):
        w.lists(releases=row % (SHA, where))
        assert K.refusal(f), where
    w.lists(releases=row % (FILL[0], "%s:%s" % (me, f)))
    assert K.refusal(f)
    w.lists(releases="%s\t%s:%s\t\t\n" % (SHA, me, f))              # nobody signed it
    assert K.refusal(f)
    for where in ("%s:%s" % (me, f), "%s:%s" % (me, w.kit)):
        w.lists(releases=row % (SHA, where))
        assert K.refusal(f) is None and K.refusal(w.kit) is None
    w.put("copy2/6_final.odb")
    w.lists(releases=row % (SHA, "%s:%s" % (me, f)))
    assert "copy2" in K.refusal(w.kit)                              # the released copy does not free another one
    w.lists(releases=row % (SHA, "hostalias:%s" % w.kit))
    assert K.refusal(f) and K.refusal(f, hosts=("hostalias",)) is None


def zip_of(data, name="x", method=8):
    import zipfile
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w", method) as z:
        z.writestr("log.txt", b"text")
        z.writestr(name, data)
    return b.getvalue()


REAL = K.DB + os.urandom(300000)                 # begins like a real database; its size is not in the list
FRAME = b"\x50\x2a\x4d\x18\x04\0\0\0abcd"       # the skippable frame pzstd writes first
NO_SIZE = {
    "renamed": lambda d: d,
    "tar member": lambda d: tar_of(d, "x"),
    "tar.gz member": lambda d: tar_of(d, "x", "w:gz"),
    "zst": zst,
    "pzstd": lambda d: FRAME + zst(d),
    "lzma": lambda d: lzma.compress(d, format=lzma.FORMAT_ALONE, preset=0),
    "zip": zip_of,
    "zip, stored": lambda d: zip_of(d, method=0),
}


@pytest.mark.skipif(not shutil.which("zstd"), reason="zstd")
@pytest.mark.parametrize("how", NO_SIZE)
def test_a_database_whose_size_the_list_does_not_know_is_found_by_its_first_bytes(w, how):
    w.lists(size="-", shas=(hashlib.sha256(REAL).hexdigest(),))
    f = w.put("notes.bin", NO_SIZE[how](K.DB + os.urandom(300000)))
    assert K.refusal(w.kit) is None
    f.write_bytes(NO_SIZE[how](REAL))
    assert "QC/unit_a" in K.refusal(w.kit)


def test_a_tiny_database_is_found_too(w):
    d = K.DB + b"x" * 40
    w.lists(size="-", shas=(hashlib.sha256(d).hexdigest(),))
    w.put("n", d)
    assert "QC/unit_a" in K.refusal(w.kit)


AGAIN = {
    "zst in gz": lambda d: gzip.compress(zst(d)),
    "gz five times": lambda d: gzip.compress(gzip.compress(gzip.compress(gzip.compress(gzip.compress(d))))),
    "zst in tar": lambda d: tar_of(zst(d), "x"),
    "lz4 in zip": lambda d: zip_of(b"\x04\x22\x4d\x18" + d),
    "damaged gz in tar": lambda d: tar_of(gzip.compress(d)[:-90000], "x"),
    "tar in tar, five deep": lambda d: tar_of(tar_of(tar_of(tar_of(tar_of(d))))),
    "lz4": lambda d: b"\x04\x22\x4d\x18" + d,
    "7z": lambda d: b"7z\xbc\xaf\x27\x1c" + d,
    "lzip": lambda d: b"LZIP" + d,
    "damaged zip": lambda d: zip_of(d)[:-3000],
    "damaged lzma": lambda d: lzma.compress(d, format=lzma.FORMAT_ALONE, preset=0)[:-90000],
}


@pytest.mark.skipif(not shutil.which("zstd"), reason="zstd")
@pytest.mark.parametrize("how", AGAIN)
def test_what_is_packed_again_or_unknown_is_refused(w, how):
    w.put("notes.bin", AGAIN[how](OTHER))
    assert "can't be checked" in K.refusal(w.kit)


INSIDE = {
    "gz in gz": lambda d: gzip.compress(gzip.compress(d)),
    "zip in gz": lambda d: gzip.compress(zip_of(d)),
    "gz in tar": lambda d: tar_of(gzip.compress(d), "x"),
    "tar in tar": lambda d: tar_of(tar_of(d, "y"), "x"),
    "gz in zip": lambda d: zip_of(gzip.compress(d)),
    "npz in tar.gz": lambda d: tar_of(zip_of(d, "arr_0.npy"), "rank0/rtl.npz", "w:gz"),
    "npz in tar.xz": lambda d: tar_of(zip_of(d, "arr_0.npy", method=0), "ref/ctx.npz", "w:xz"),
    "tar.gz in tar in zip": lambda d: zip_of(tar_of(tar_of(d, "y", "w:gz"), "x")),
    "small, by its name": lambda d: tar_of(gzip.compress(d), "a.odb.gz"),
}


@pytest.mark.parametrize("how", INSIDE)
@pytest.mark.parametrize("size", ("-", None))
def test_an_archive_inside_an_archive_is_looked_into(w, how, size):
    """COORD 12-25, the approved gate trees: golden.tar.xz holds .npz files (zips); refusing them unseen held 20 trees"""
    small = K.DB + os.urandom(30000) if how.startswith("small") else REAL
    w.lists(size=size or len(small), shas=(hashlib.sha256(small).hexdigest(),))
    f = w.put("notes.bin", INSIDE[how](K.DB + os.urandom(len(small) - 8)))
    assert K.refusal(w.kit) is None
    f.write_bytes(INSIDE[how](small))
    assert "QC/unit_a" in K.refusal(w.kit)


@pytest.mark.parametrize("outer", (lambda d: tar_of(d, "x"), gzip.compress), ids=("tar", "gz"))
def test_a_listed_packed_file_inside_an_archive_is_found_by_its_own_sha(w, outer):
    """the list may hold the sha of the packed database: the packed bytes count too, not only what is in them"""
    packed = gzip.compress(REAL)
    w.lists(size=len(packed), shas=(hashlib.sha256(packed).hexdigest(),))
    w.put("notes.bin", outer(packed))
    assert "QC/unit_a" in K.refusal(w.kit)


def test_a_cut_off_text_file_holds_no_database(w):
    """12-25: results/uarch/.../assignments.jsonl.gz of the repository is cut off, and every source tree has it"""
    text = b"".join(b'{"id": %d, "owner": "%s"}\n' % (i, os.urandom(8).hex().encode()) for i in range(20000))
    f = w.put("a.jsonl.gz", gzip.compress(text)[:-90000])
    assert K.refusal(w.kit) is None
    for data in (text[:100] + os.urandom(300000), K.DB + text, b"\0" + text):          # not text in the first 512 bytes, or a database
        f.write_bytes(gzip.compress(data)[:-90000])
        assert "can't be checked" in K.refusal(w.kit)
    f.unlink()
    w.put("a.odb.gz", gzip.compress(DB)[:-90000])
    assert "can't be checked" in K.refusal(w.kit)


def test_a_huge_archive_inside_an_archive_is_refused(w, monkeypatch):
    monkeypatch.setattr(K, "NEST_MAX", 200000)
    f = w.put("notes.bin", tar_of(gzip.compress(REAL), "x"))
    assert "is not looked into: x" in K.refusal(w.kit)
    f.write_bytes(gzip.compress(gzip.compress(REAL)))
    assert "packed again" in K.refusal(w.kit)


def test_a_file_that_vanishes_during_the_check_refuses(w, monkeypatch):
    f = w.put("a/6_final.odb", OTHER)
    real = K.files_of

    def gone(t):
        for p, st in real(t):
            os.unlink(p)
            yield p, st
    monkeypatch.setattr(K, "files_of", gone)
    assert "changed while" in K.refusal(w.kit) and not f.exists()


def test_the_callers_that_vouch_for_a_sealed_tree_are_asked_too(w, monkeypatch):
    f = w.put("6_final.odb")
    monkeypatch.setattr(G, "_refuse_rules", lambda *a, **k: None)
    assert "KEEP-DBS" in G.refuse(str(f), sealed_ok=True)


@pytest.mark.parametrize("bad", ("header count", "a broken row", "no header"))
def test_the_hub_does_not_push_a_broken_list(w, bad):
    if bad == "header count":
        with pytest.raises(ValueError):
            w.lists(header_rows=99)
        return
    text = open(K.KEEP).read()
    open(K.KEEP, "w").write(text + "abc\tCOUNTED\n" if bad == "a broken row" else text.split("\n", 1)[1])
    with pytest.raises(ValueError):
        K.build()


def test_no_environment_variable_changes_the_answer(w, monkeypatch):
    f = w.put("6_final.odb")
    monkeypatch.setattr(G, "_refuse_running_only", lambda *a, **k: None)
    monkeypatch.setattr(G, "below_refusal", lambda *a, **k: None)
    monkeypatch.setattr(G, "refuse_legacy", lambda *a, **k: None)
    monkeypatch.setattr(G, "counted_db_refusal", lambda *a, **k: None)
    assert "KEEP-DBS" in G.refuse(str(f)) and "KEEP-DBS" in G.EVID["why"]
    monkeypatch.setenv("OT_GUARD_LEGACY", "1")
    monkeypatch.setenv("HOME", str(w.tmp / "nowhere"))
    assert "KEEP-DBS" in G.refuse(str(f))
    src = open(K.__file__).read()
    assert "os.environ" not in src and "getenv" not in src and "expanduser" not in src


def test_a_fault_in_the_check_or_its_absence_refuses(w, monkeypatch):
    f = w.put("x.txt", b"text")
    monkeypatch.setattr(K, "refusal", lambda *a, **k: 1 / 0)
    assert "nothing is deleted" in G.keep_dbs_refusal(str(f))
    monkeypatch.setitem(sys.modules, "keep_dbs", None)
    assert "nothing is deleted" in G.keep_dbs_refusal(str(f))


@pytest.fixture
def otd():
    loader = importlib.machinery.SourceFileLoader("ot_delete_keep", os.path.join(HERE, "ot-delete"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_delete_keep", loader))
    loader.exec_module(m)
    return m


@pytest.mark.parametrize("args", (["--sealed-receipt", "/dev/null", "--execute"], ["--approved", "--execute"], ["--db-copy", "--execute"]))
def test_ot_deletes_other_ways_ask_too(w, otd, capsys, args):
    f = w.put("6_final.odb")
    assert otd.main(args + [str(f)], guard=G) == 1
    assert "KEEP-DBS" in capsys.readouterr().out and f.exists()


def test_ot_delete_itself(w, otd, capsys, monkeypatch):
    f, ok = w.put("a/6_final.odb"), w.put("b/6_final.odb", OTHER)
    monkeypatch.setattr(G, "_refuse_running_only", lambda *a, **k: None)
    monkeypatch.setattr(G, "below_refusal", lambda *a, **k: None)
    for n in ("live_usage_refusal", "kit_consumer_refusal", "kit_live_refusal"):
        monkeypatch.setattr(G, n, lambda *a, **k: None)
    monkeypatch.setattr(otd, "manifest", lambda t: None)
    monkeypatch.setattr(otd, "predelete", lambda t: None)
    monkeypatch.setattr(G, "log_liveness", lambda *a, **k: None)
    otd.main([str(f.parent), str(ok.parent)], guard=G)
    out = capsys.readouterr().out
    assert "SKIP %s: KEEP-DBS" % f.parent in out and f.exists() and not ok.exists()


def test_a_database_that_comes_in_after_the_guard_was_asked(w, otd, capsys, monkeypatch):
    kit = w.put("a/log", b"text").parent
    monkeypatch.setattr(G, "_refuse_rules", lambda *a, **k: None)
    for n in ("live_usage_refusal", "kit_consumer_refusal", "kit_live_refusal"):
        monkeypatch.setattr(G, n, lambda *a, **k: None)
    monkeypatch.setattr(otd, "manifest", lambda t: w.put("a/6_final.odb") and None)
    monkeypatch.setattr(otd, "predelete", lambda t: None)
    otd.main([str(kit)], guard=G)
    assert "SKIP %s: KEEP-DBS" % kit in capsys.readouterr().out and (kit / "6_final.odb").exists()


def test_the_sweep_asks_the_guard():
    """ot_sweep deletes nothing the guard has not let go: every rmtree / unlink sits in _rm, and _rm is only called after G.refuse"""
    src = open(os.path.join(HERE, "ot_sweep.py")).read()
    assert src.count("G.refuse(cp)") == 1 and src.index("G.refuse(cp)") < src.index("G.log_liveness(G.liveness_row(cp, \"ot-sweep\", \"delete\"")


def test_the_hub_pushes_the_list_and_keeps_the_old_one_when_it_is_broken(w, monkeypatch, tmp_path, capsys):
    import fleet_live_sync as S
    sent = []
    monkeypatch.setattr(S, "collect", lambda *a: None)
    monkeypatch.setattr(S, "answered", lambda *a: True)
    monkeypatch.setattr(S, "pull_liveness", lambda h: True)
    monkeypatch.setattr(S, "push", lambda h, files: sent.append([(open(a).read(), b) for a, b in files]) or True)
    args = ["--hosts", "h1", "--state", str(tmp_path / "st"), "--kit-wave", "/nonexistent"]
    S.main(args)
    mine = [t for t, dst in sent[0] if dst == ".local/state/ot-delete-guard/keep_dbs.tsv"]
    assert len(mine) == 1 and SHA in mine[0] and K.LOCAL.endswith("l_local")
    open(K.KEEP, "w").write("# written 2026-12-25T00:00:00Z rows 5 x\n")
    S.main(args)
    assert not [1 for _t, dst in sent[1] if "keep_dbs" in dst] and "keep list not rebuilt" in capsys.readouterr().err


def test_the_two_names_of_the_list_agree():
    src = open(K.__file__).read()
    assert '"/.local/state/ot-delete-guard/keep_dbs.tsv"' in src
