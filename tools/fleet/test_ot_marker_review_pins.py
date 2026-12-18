"""PR #123 review: three guards in the MARKER-READ-1216 change that no test could turn red.

  1. ot_delete_guard._read_marker: a marker that read_marker_line cannot read (state != OK) is PRESENT-unreadable, never absent.
  2. delete_manifest._open_regular: the manifest reader must not block on a FIFO (it was a sixth hand-written copy of the primitive).
  3. keep_renew.classify: the 48 h cap from the marker's own mtime (eff = min(until, mtime + KEEP_MAX_S)).
"""
import json
import os
import pathlib
import subprocess
import sys
import time

import pytest

H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import ot_marker as M
import ot_delete_guard as G


# ---- 1. the guard's unreadable-marker branch ----

def _marker(tmp_path, text="COORD hold"):
    p = tmp_path / M.KEEP_MARK
    p.write_text("%d %s\n" % (int(time.time()) + 3600, text))
    return str(p)


def test_guard_read_marker_unreadable_state_is_present_not_absent(tmp_path, monkeypatch):
    mk = _marker(tmp_path)
    st = os.lstat(mk)
    monkeypatch.setattr(G, "read_marker_line", lambda p: (None, None, M.UNREADABLE))       # mode-000 / swapped-in-after-lstat race
    got = G._read_marker(mk)
    assert got is not None, "an unreadable marker was read as ABSENT: the fail-open this change exists to prevent"
    assert got == (None, st.st_mtime, False)                                                # present, no epoch, not explicit


def test_guard_read_marker_absent_state_after_the_lstat_is_absent(tmp_path, monkeypatch):
    mk = _marker(tmp_path)
    monkeypatch.setattr(G, "read_marker_line", lambda p: (None, None, M.ABSENT))            # removed between the lstat and the read
    assert G._read_marker(mk) is None


def test_guard_read_marker_ok_state_parses(tmp_path):
    mk = _marker(tmp_path)
    until, mtime, explicit = G._read_marker(mk)
    assert until > time.time() and mtime == os.lstat(mk).st_mtime


def test_guard_read_marker_mode_000_is_present(tmp_path):
    if os.geteuid() == 0:
        pytest.skip("root reads mode-000 files")
    mk = _marker(tmp_path)
    os.chmod(mk, 0)
    try:
        got = G._read_marker(mk)
    finally:
        os.chmod(mk, 0o644)
    assert got is not None and got[0] is None and got[2] is False


# ---- 2. delete_manifest._open_regular ----

def _child(code, *args, timeout=20):
    try:
        return subprocess.run([sys.executable, "-c", "import sys, os; sys.path.insert(0, %r); import delete_manifest as D\n%s" % (str(H), code), *map(str, args)],
                              capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        pytest.fail("delete_manifest._open_regular BLOCKED on a FIFO: the non-blocking open is not applied")


def test_manifest_open_regular_refuses_a_fifo_without_blocking(tmp_path):
    os.mkfifo(tmp_path / "f")
    r = _child("try:\n    D._open_regular(sys.argv[1])\nexcept OSError as e:\n    print('OSError', type(e).__name__)\n", tmp_path / "f")
    assert r.stdout.split()[:1] == ["OSError"], r.stdout + r.stderr


def test_manifest_open_regular_reads_a_regular_file_and_follows_a_symlink(tmp_path):
    (tmp_path / "real").write_bytes(b"abc")
    os.symlink(tmp_path / "real", tmp_path / "link")
    r = _child("print(D._open_regular(sys.argv[1]).read())", tmp_path / "link")
    assert r.stdout.strip() == "b'abc'", r.stdout + r.stderr


def test_manifest_open_regular_refuses_a_directory(tmp_path):
    r = _child("try:\n    D._open_regular(sys.argv[1])\nexcept OSError:\n    print('refused')\n", tmp_path)
    assert r.stdout.strip() == "refused", r.stdout + r.stderr


# ---- 3. keep_renew.classify's cap ----

SHIFT = 30 * 3600
NOW = time.time() + SHIFT


def _classify(tmp_path, until_in_h, mtime_ago_h):
    d = tmp_path / "LANE" / "entry"
    d.mkdir(parents=True)
    (d / "out.db").write_text("x")
    m = d / ".ot-keep-until"
    m.write_text("%d hold\n" % (NOW + until_in_h * 3600))
    t = NOW - mtime_ago_h * 3600
    os.utime(m, (t, t))
    env = dict(os.environ, KEEP_RENEW_ROOT=str(tmp_path), KEEP_RENEW_NOW=str(NOW), KEEP_RENEW_STATE=str(tmp_path / ".state" / "idle.json"))
    r = subprocess.run([sys.executable, "-I", str(H / "keep_renew.py")], capture_output=True, text=True, env=env, check=True)
    return [row[2] for row in json.loads(r.stdout)["rows"] if row[1].endswith("entry/.ot-keep-until")]


def test_keep_renew_caps_a_far_future_marker_at_48h_from_its_own_mtime(tmp_path):
    # until is 100 h away but the marker is 60 h old: the cap says it lapsed 12 h ago.  Uncapped it would read "ahead".
    assert _classify(tmp_path, until_in_h=100, mtime_ago_h=60) == ["expired"]


def test_keep_renew_cap_leaves_3h_on_a_45h_old_marker(tmp_path):
    assert _classify(tmp_path, until_in_h=100, mtime_ago_h=45) == ["expiring<6h"]


def test_keep_renew_a_fresh_far_future_marker_is_reported_ahead_and_capped(tmp_path):
    assert _classify(tmp_path, until_in_h=100, mtime_ago_h=1) == ["ahead>48h(capped by mtime)"]


def test_keep_renew_an_in_window_marker_is_ok_and_silent(tmp_path):
    assert _classify(tmp_path, until_in_h=20, mtime_ago_h=1) == []
