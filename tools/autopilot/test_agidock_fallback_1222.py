"""TOOLFIX 12-22: when the full AGIdock lookup fails (too many searches at once), the last VERIFIED rows are re-checked stat-only against the AGIdock sha cache:
a file still there with the same (path, inode, ctime, size, mtime) and a cached sha is listed again; a changed, moved or never-hashed file is not.  No loosening:
nothing is hashed by the fallback, and a failing fallback leaves the list UNVERIFIED."""
import hashlib
import json
import os
import subprocess
import sys
import time

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE   # noqa: E402


def local_runner(cmd, input=None, timeout=None):
    return subprocess.run(["bash", "-c", cmd], input=input, capture_output=True, text=True, timeout=timeout)


@pytest.fixture
def arch(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "AGI_VERIFY_CACHE", str(tmp_path / "cache.json"))
    monkeypatch.setattr(AE, "agi", local_runner)
    monkeypatch.setattr(AE, "AGI_ROOT", str(tmp_path / "arch"))
    root = tmp_path / "arch"
    root.mkdir()
    f = root / "a.odb"
    f.write_bytes(b"x" * 1000)
    sha = hashlib.sha256(b"x" * 1000).hexdigest()
    # the full lookup hashes it once -> cache entry
    r = AE.archive_lookup([[sha, 1000, []]], str(root), str(tmp_path / "cache.json"), 60, AE.ARCHIVE_REVERIFY_S)
    assert r[0][1] == "ok"
    return dict(root=root, f=f, sha=sha, prev={sha: [(str(f), 1000)]}, S=[[sha, 1000, []]])


def test_unchanged_file_is_listed_again(arch):
    r = AE.agidock_recheck(arch["S"], arch["prev"])
    assert r[0][:3] == [arch["sha"], "ok", str(arch["f"])]


def test_changed_file_same_size_is_not_listed(arch):
    time.sleep(0.05)                            # kernel timestamps are coarse (ms): let them tick
    arch["f"].write_bytes(b"y" * 1000)          # same size, new mtime/ctime: cache key differs, nothing is hashed now
    assert AE.agidock_recheck(arch["S"], arch["prev"])[0][1] == "pending"


def test_touched_mtime_is_not_listed(arch):
    os.utime(arch["f"], (1, 1))
    assert AE.agidock_recheck(arch["S"], arch["prev"])[0][1] == "pending"


def test_missing_and_unknown_sha_not_listed(arch):
    os.unlink(arch["f"])
    assert AE.agidock_recheck(arch["S"], arch["prev"])[0][1] == "pending"
    assert AE.agidock_recheck([["b" * 64, 5, []]], arch["prev"])[0][1] == "pending"


def test_recheck_never_hashes(arch, tmp_path):
    os.unlink(tmp_path / "cache.json")           # no cache: every file would need a hash
    assert AE.agidock_recheck(arch["S"], arch["prev"])[0][1] == "pending"
    assert not os.path.exists(tmp_path / "cache.json") or json.load(open(tmp_path / "cache.json")) == {}


def boom(s):
    raise RuntimeError("AGIdock archive lookup failed twice (rc 255): timeout")


def test_build_falls_back_and_says_so(arch):
    t = AE.build_guard_archived([], lookup=boom, counted=set(), now=1000)
    assert t.startswith("# archived-bytes-UNVERIFIED")          # no prev, no rtx: as before
    rows = [["d", "e", "k", "r", str(arch["f"]), "", "1000", arch["sha"], "", "", "", ""]]
    rtx = os.path.join(os.path.dirname(str(arch["root"])), "rtx.txt")
    open(rtx, "w").write("%s %d root=/r files=0\n" % (AE.RTX_REPORT_HEADER, int(time.time())))
    now = int(time.time())
    t = AE.build_guard_archived(rows, lookup=boom, rtx_report=rtx, counted={arch["sha"]}, now=now, prev=arch["prev"], recheck=lambda s, p: AE.agidock_recheck(s, p))
    head = t.split("\n")[0]
    assert head.startswith(AE.ARCHIVED_HEADER + " ") and "FALLBACK-RECHECK" in head
    assert "%s\tagidock\t%s\t1000\t" % (arch["sha"], arch["f"]) in t


def test_fallback_failure_stays_unverified(arch):
    rows = [["d", "e", "k", "r", str(arch["f"]), "", "1000", arch["sha"], "", "", "", ""]]

    def bad(s, p):
        raise RuntimeError("ssh down")
    t = AE.build_guard_archived(rows, lookup=boom, counted={arch["sha"]}, now=1000, prev=arch["prev"], recheck=bad)
    assert t.startswith(AE.ARCHIVED_UNVERIFIED) and "ssh down" in t and "timeout" in t


def test_read_verified_rows_ignores_unverified_and_fallback_never_saved(tmp_path):
    p = tmp_path / "l.txt"
    p.write_text("# archived-bytes-UNVERIFIED 1 x\n")
    assert AE.read_verified_rows(str(p)) == {}
    p.write_text("# archived-bytes-verified 1 a\n%s\tagidock\t/a/b\t10\t5\n%s\trtx-pro\t/c\t10\t5\n" % ("a" * 64, "b" * 64))
    assert AE.read_verified_rows(str(p)) == {"a" * 64: [("/a/b", 10)]}


def test_timeout_is_longer_and_configurable():
    assert AE.AGI_EXTRA_S >= 1800
