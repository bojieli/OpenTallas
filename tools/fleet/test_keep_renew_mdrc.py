"""keep_renew and the merged-DRC queue roots (FLEET 12-16): an entry marker on MERGED-DRC*/out or MERGED-DRC-2/mdrc was renewed for ever (a live run always
writes there) and, once it carried lane text, held every finished run's mgd/ below it.  Now: no marker on the root, run dirs marked one by one while live.
Also: a removed marker bumps its dir's own mtime and must not make an old entry look new."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_keep_renew import NOW, _at, _run  # noqa: E402


def _run_dir(root, lane, entry, run, verdict, record="ok"):
    d = root / lane / entry / run
    (d / "mgd").mkdir(parents=True)
    f = d / "mgd" / "big.gds"
    f.write_text("x")
    _at(f, 1)
    if record == "ok" and verdict:
        (d / "record.json").write_text(json.dumps({"verdict": verdict}))
    elif record == "garbage":
        (d / "record.json").write_text("{not json")
    return d


def test_queue_root_gets_no_entry_marker_and_a_finished_run_none(tmp_path):
    done = _run_dir(tmp_path, "MERGED-DRC-2", "mdrc", "done", "FAIL")
    live = _run_dir(tmp_path, "MERGED-DRC-2", "mdrc", "live", None)
    out = _run(tmp_path, "--apply")
    root = tmp_path / "MERGED-DRC-2" / "mdrc"
    assert not (root / ".ot-keep-until").exists()                    # main: a marker on the queue root
    assert not (done / ".ot-keep-until").exists()
    assert (live / ".ot-keep-until").exists()                        # the live run is marked individually
    assert out["added"] == 1


def test_queue_root_marker_not_renewed_and_unreadable_record_is_live(tmp_path):
    bad = _run_dir(tmp_path, "MERGED-DRC", "out", "bad", None, record="garbage")
    pend = _run_dir(tmp_path, "MERGED-DRC", "out", "pend", "PENDING")
    m = tmp_path / "MERGED-DRC" / "out" / ".ot-keep-until"
    m.write_text("%d lane hold\n" % (NOW + 2 * 3600))
    before = m.read_text()
    _run(tmp_path, "--apply")
    assert m.read_text() == before                                   # not renewed: it lapses by itself
    assert (bad / ".ot-keep-until").exists() and (pend / ".ot-keep-until").exists()      # fail closed


def test_removed_marker_does_not_make_an_old_entry_new_again(tmp_path):
    d = tmp_path / "LANE" / "old"
    d.mkdir(parents=True)
    f = d / "out.db"
    f.write_text("x")
    _at(f, 40)
    os.utime(d, (NOW, NOW))                                          # the dir's own mtime, as a marker removal leaves it
    out = _run(tmp_path, "--apply")
    assert out["added"] == 0 and not (d / ".ot-keep-until").exists()
    g = tmp_path / "LANE" / "fresh"
    g.mkdir()
    h = g / "o.db"
    h.write_text("x")
    _at(h, 2)
    assert _run(tmp_path, "--apply")["added"] == 1


def test_guard_fleet_marked_root_frees_finished_run_owner_marker_stays_absolute(monkeypatch, tmp_path):
    import time
    import test_ot_keep_marker_tree as T
    T._env(monkeypatch)
    lane = tmp_path / "srv" / "scratch2" / "claude" / "MERGED-DRC-2"
    run = lane / "mdrc" / "done" / "mgd"
    run.mkdir(parents=True)
    (run / "a.gds").write_text("x")
    root_mk = lane / "mdrc" / ".ot-keep-until"
    root_mk.write_text("%d [FLEET keep_renew: new lane-root entry < 24 h, auto marker] [renewed by FLEET keep_renew]\n" % (time.time() + 3600))
    assert T.refuse(run / "a.gds") is None                           # a fleet auto marker on the root holds only its own dir
    T.G._KEEP_CACHE.clear()
    root_mk.write_text("%d owner: keep for export\n" % (time.time() + 3600))
    assert "keep marker" in (T.refuse(run / "a.gds") or "")        # an owner / lane marker is absolute
