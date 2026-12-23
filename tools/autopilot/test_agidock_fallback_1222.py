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

WGA = AE.write_guard_archived       # conftest replaces the module attribute by a stub for every test; the real one is bound at import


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
    p.write_text("# archived-bytes-UNVERIFIED 1 x\n%s\tagidock\t/a/b\t10\t5\n" % ("a" * 64))
    assert AE.read_verified_rows(str(p)) == {}
    p.write_text("# archived-bytes-verified 1 a\n%s\tagidock\t/a/b\t10\t5\n%s\trtx-pro\t/c\t10\t5\n" % ("a" * 64, "b" * 64))
    assert AE.read_verified_rows(str(p)) == {"a" * 64: [("/a/b", 10)]}


def test_timeout_is_longer_and_configurable():
    assert AE.AGI_EXTRA_S >= 1800


def test_write_guard_archived_keeps_last_full_list_only(arch, tmp_path, monkeypatch):
    home = tmp_path / "home"
    state = tmp_path / "state"
    gd = home / ".local/state/ot-delete-guard"
    gd.mkdir(parents=True)
    state.mkdir()
    monkeypatch.setattr(AE, "HOME", str(home))
    monkeypatch.setattr(AE, "STATE", str(state))
    (gd / "counted_dbs.txt").write_text(arch["sha"] + "\tx\n")
    now = int(time.time())
    (state / "rtx_verified_dbs.txt").write_text("%s %d root=/r files=0\n" % (AE.RTX_REPORT_HEADER, now))
    rows = [["d", "e", "k", "r", str(arch["f"]), "", "1000", arch["sha"], "", "", "", ""]]
    full = lambda s: AE.archive_lookup(s, str(arch["root"]), AE.AGI_VERIFY_CACHE, 60, AE.ARCHIVE_REVERIFY_S)
    h = WGA(rows, [], push=False, lookup=full, now=now)
    assert "FALLBACK" not in h
    last = gd / "archived_dbs.last_verified.txt"
    assert last.read_text() == (gd / "archived_dbs.txt").read_text()
    before = last.read_text()
    h = WGA(rows, [], push=False, lookup=boom, now=now + 5)
    assert "FALLBACK-RECHECK" in h and (gd / "archived_dbs.txt").read_text().count("\tagidock\t") == 1
    assert last.read_text() == before          # the fallback list is not the base of the next recheck
    os.unlink(arch["f"])
    h = WGA(rows, [], push=False, lookup=boom, now=now + 9)
    assert (gd / "archived_dbs.txt").read_text().count("\tagidock\t") == 0


def test_search_size_that_differs_from_the_listed_row_is_not_listed(arch):
    """PR-REVIEW 12-22: the size filter of agidock_recheck (`sz == s[1]`): the wanted record is 999 bytes, the last VERIFIED row says 1000: another object"""
    assert AE.agidock_recheck([[arch["sha"], 999, []]], arch["prev"])[0][1] == "pending"
    assert AE.agidock_recheck(arch["S"], arch["prev"])[0][1] == "ok"       # the same file with the right size is listed (the test is not vacuous)


def test_only_the_row_of_the_wanted_size_is_looked_at(arch, tmp_path):
    other = tmp_path / "arch" / "b.odb"
    other.write_bytes(b"x" * 1000)                                           # unchanged file under another path, never hashed: no cache entry
    prev = {arch["sha"]: [(str(other), 5), (str(arch["f"]), 1000)]}          # a 5-byte row of the same sha must not be used for the 1000-byte search
    r = AE.agidock_recheck(arch["S"], prev)[0]
    assert r[1] == "ok" and r[2] == str(arch["f"])
    assert AE.agidock_recheck([[arch["sha"], 5, []]], prev)[0][1] == "pending"   # the 5-byte row names a 1000-byte file: size differs on disk too


def test_file_that_grew_after_the_listed_size_is_not_listed(arch):
    time.sleep(0.05)
    with open(arch["f"], "ab") as fh:
        fh.write(b"z")
    assert AE.agidock_recheck(arch["S"], arch["prev"])[0][1] == "pending"


def test_report_stamped_during_the_lookup_is_not_future_dated(arch, tmp_path):
    """TOOLFIX 12-23 (COORD): `now` was read before a 25 min lookup, the rtx-pro report is stamped during it: 'dated in the future' -> UNVERIFIED for the fleet.
    With the clock read after the lookup (clock=) the same inputs verify; without it (an injected now) nothing moves"""
    rtx = tmp_path / "rtx.txt"
    rtx.write_text("%s %d root=/r files=0\n" % (AE.RTX_REPORT_HEADER, 2500))
    rows = [["d", "e", "k", "r", str(arch["f"]), "", "1000", arch["sha"], "", "", "", ""]]
    full = lambda s: AE.archive_lookup(s, str(arch["root"]), AE.AGI_VERIFY_CACHE, 60, AE.ARCHIVE_REVERIFY_S)
    t = AE.build_guard_archived(rows, lookup=full, rtx_report=str(rtx), counted={arch["sha"]}, now=1000)
    assert t.startswith(AE.ARCHIVED_UNVERIFIED) and "future" in t
    t = AE.build_guard_archived(rows, lookup=full, rtx_report=str(rtx), counted={arch["sha"]}, now=1000, clock=lambda: 2600)
    assert t.startswith(AE.ARCHIVED_HEADER + " 2600 ")


def test_an_unverified_rebuild_keeps_the_last_verified_list_while_it_is_young(arch, tmp_path, monkeypatch):
    home, state = tmp_path / "home", tmp_path / "state"
    gd = home / ".local/state/ot-delete-guard"
    gd.mkdir(parents=True)
    state.mkdir()
    monkeypatch.setattr(AE, "HOME", str(home))
    monkeypatch.setattr(AE, "STATE", str(state))
    alerts = []
    monkeypatch.setattr(AE, "alert", lambda msg, key=None: alerts.append(msg))
    (gd / "counted_dbs.txt").write_text(arch["sha"] + "\tx\n")
    now = int(time.time())
    rep = state / "rtx_verified_dbs.txt"
    rep.write_text("%s %d root=/r files=0\n" % (AE.RTX_REPORT_HEADER, now))
    rows = [["d", "e", "k", "r", str(arch["f"]), "", "1000", arch["sha"], "", "", "", ""]]
    full = lambda s: AE.archive_lookup(s, str(arch["root"]), AE.AGI_VERIFY_CACHE, 60, AE.ARCHIVE_REVERIFY_S)
    WGA(rows, [], push=False, lookup=full, now=now)
    good = (gd / "archived_dbs.txt").read_text()
    assert good.startswith(AE.ARCHIVED_HEADER) and "\tagidock\t" in good
    os.unlink(rep)                                             # the rtx-pro report is gone: the rebuild is UNVERIFIED
    h = WGA(rows, [], push=False, lookup=full, now=now + 60)
    assert (gd / "archived_dbs.txt").read_text() == good and h == good.split("\n", 1)[0]       # the verified list stays, with its own stamp
    assert alerts and "last verified list stays" in alerts[-1] and "unreadable" in alerts[-1]    # and the failure is still alerted
    h = WGA(rows, [], push=False, lookup=full, now=now + int(AE.ARCHIVED_KEEP_MAX_H * 3600) - 60)
    assert (gd / "archived_dbs.txt").read_text() == good                                      # just inside the keep window (2 h): still kept
    h = WGA(rows, [], push=False, lookup=full, now=now + int(AE.ARCHIVED_KEEP_MAX_H * 3600) + 60)
    assert (gd / "archived_dbs.txt").read_text().startswith(AE.ARCHIVED_UNVERIFIED)            # older than the keep window: nothing is kept (not 12 h)


def test_write_guard_archived_reads_the_clock_after_the_lookup(arch, tmp_path, monkeypatch):
    """the real path (no injected now): the lookup takes 25 min, the rtx-pro report is stamped while it runs -> the list is VERIFIED"""
    home, state = tmp_path / "home", tmp_path / "state"
    gd = home / ".local/state/ot-delete-guard"
    gd.mkdir(parents=True)
    state.mkdir()
    monkeypatch.setattr(AE, "HOME", str(home))
    monkeypatch.setattr(AE, "STATE", str(state))
    (gd / "counted_dbs.txt").write_text(arch["sha"] + "\tx\n")
    real, off = time.time, [0]
    monkeypatch.setattr(AE.time, "time", lambda: real() + off[0])
    (state / "rtx_verified_dbs.txt").write_text("%s %d root=/r files=0\n" % (AE.RTX_REPORT_HEADER, int(real()) + 1500))
    rows = [["d", "e", "k", "r", str(arch["f"]), "", "1000", arch["sha"], "", "", "", ""]]

    def slow(s):
        off[0] = 1500
        return AE.archive_lookup(s, str(arch["root"]), AE.AGI_VERIFY_CACHE, 60, AE.ARCHIVE_REVERIFY_S)
    h = WGA(rows, [], push=False, lookup=slow)
    assert h.startswith(AE.ARCHIVED_HEADER + " "), h


def test_a_future_dated_last_verified_list_is_not_kept(tmp_path):
    p = tmp_path / "last.txt"
    p.write_text("%s 5000 agidock=0/0 rtx-pro=0/0 counted_listed=0/0 (agidock )\n" % AE.ARCHIVED_HEADER)
    assert AE.last_verified_text(str(p), 5000 + 60) is not None            # young: kept
    assert AE.last_verified_text(str(p), 5000 - 60) is not None            # a minute of clock skew is tolerated
    assert AE.last_verified_text(str(p), 5000 - 3600) is None              # dated an hour ahead of now: refused
    assert AE.last_verified_text(str(p), 5000 + int(AE.ARCHIVED_KEEP_MAX_H * 3600) + 1) is None
    assert AE.last_verified_text(str(tmp_path / "missing"), 5000) is None


def test_the_keep_window_is_an_env_variable():
    import importlib
    import os as _os
    _os.environ["OT_ARCHIVE_KEEP_MAX_H"] = "0.5"
    try:
        m = importlib.reload(AE)
        assert m.ARCHIVED_KEEP_MAX_H == 0.5
    finally:
        del _os.environ["OT_ARCHIVE_KEEP_MAX_H"]
        importlib.reload(AE)


def test_default_keep_window_is_two_hours():
    """PR-REVIEW-2 #853 follow-up: the default is 2.0 h (OT_ARCHIVE_KEEP_MAX_H unset), not the guard's 12 h row age"""
    import importlib
    import os as _os
    _os.environ.pop("OT_ARCHIVE_KEEP_MAX_H", None)
    m = importlib.reload(AE)
    assert m.ARCHIVED_KEEP_MAX_H == 2.0 and m.ARCHIVED_KEEP_MAX_H < m.ARCHIVED_ROW_MAX_AGE_H


def test_the_guard_push_installs_when_the_lookup_outlasts_the_drain_start(arch, tmp_path, monkeypatch):
    """ARCHIVE-SPACE 12-23: the header epoch is stamped at the END of the lookup, `now` is the drain start; the host's install check must read the HEADER's epoch (it compared
    with `now`: every host kept a 9 h old list).  The remote command runs for real against a temp HOME."""
    home, state, host = tmp_path / "home", tmp_path / "state", tmp_path / "host"
    (home / ".local/state/ot-delete-guard").mkdir(parents=True)
    (host / ".local/state/ot-delete-guard").mkdir(parents=True)
    state.mkdir()
    monkeypatch.setattr(AE, "HOME", str(home))
    monkeypatch.setattr(AE, "STATE", str(state))
    (home / ".local/state/ot-delete-guard/counted_dbs.txt").write_text(arch["sha"] + "\tx\n")
    real, off = time.time, [0]
    monkeypatch.setattr(AE.time, "time", lambda: real() + off[0])
    (state / "rtx_verified_dbs.txt").write_text("%s %d root=/r files=0\n" % (AE.RTX_REPORT_HEADER, int(real()) + 200))
    rows = [["d", "e", "k", "r", str(arch["f"]), "", "1000", arch["sha"], "", "", "", ""]]

    def slow(s):
        off[0] = 160
        return AE.archive_lookup(s, str(arch["root"]), AE.AGI_VERIFY_CACHE, 60, AE.ARCHIVE_REVERIFY_S)

    def fake_run(argv, **kw):
        if argv[0] == AE.SCP[0]:
            dst = argv[-1].split(":", 1)[1]
            (host / dst).write_bytes(open(argv[-2], "rb").read())
            return subprocess.CompletedProcess(argv, 0)
        return subprocess.run(["bash", "-c", argv[-1]], env=dict(os.environ, HOME=str(host)), capture_output=True)
    monkeypatch.setattr(AE.subprocess, "run", fake_run) if False else None
    real_run = subprocess.run
    monkeypatch.setattr(AE.subprocess, "run", lambda argv, **kw: fake_run(argv, **kw) if argv[0] in (AE.SCP[0], AE.SSH[0]) else real_run(argv, **kw))
    start = int(real())
    head = WGA(rows, ["h1"], push=True, lookup=slow)
    stamp = int(head.split(" ")[2])
    assert stamp >= start + 150                                           # the header epoch is the later clock reading
    installed = host / ".local/state/ot-delete-guard/archived_dbs.txt"
    assert installed.is_file() and installed.read_text().split("\n", 1)[0] == head
    assert AE.header_epoch(head, 7) == stamp and AE.header_epoch("garbage", 7) == 7
