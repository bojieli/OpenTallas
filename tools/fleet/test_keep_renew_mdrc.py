"""keep_renew and the merged-DRC queue roots (PR #67).  An entry marker on a queue root was renewed for ever and held every finished run's bulk.  Now the root
gets no marker; rec/, PASS runs and runs without a final verdict get EXPLICIT markers (the guard propagates those below the dir); a FAIL / ERROR run gets
none, so its mgd/ is reclaimable.  Layouts: epyc7 MERGED-DRC-2/mdrc/out/drc/<run>, intel3 MERGED-DRC/out/drc/<run>, epyc9 MERGED-DRC/mdrc9/drc/<run>.
Also: a removed marker bumps its dir's own mtime and must not make an old entry look new."""
import json, os, sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_keep_renew import NOW, _at, _run  # noqa: E402
import test_ot_keep_marker_tree as T  # noqa: E402

LAYOUTS = {
    "epyc7": ("MERGED-DRC-2", "mdrc", "out/drc", "out/rec"),
    "intel3": ("MERGED-DRC", "out", "drc", "rec"),
    "mdrc9": ("MERGED-DRC", "mdrc9", "drc", "rec"),
}
MK = ".ot-keep-until"
FRESH = ("live", "bad", "pend")                                    # undecided runs written 1 h ago; the others 30 h ago


def _tree(root, layout, verdicts):
    lane, entry, drc, rec = LAYOUTS[layout]
    base = root / lane / entry
    runs = {}
    for name, v in verdicts.items():
        d = base / drc / name
        (d / "mgd").mkdir(parents=True)
        f = d / "mgd" / "big.gds"
        f.write_text("x")
        _at(f, 1 if name in FRESH else 30)
        if v == "garbage":
            (d / "record.json").write_text("{not json")
        elif v:
            (d / "record.json").write_text(json.dumps({"verdict": v}))
        runs[name] = d
    (base / rec).mkdir(parents=True)
    (base / rec / "x.json").write_text("x")
    for d in (base / "core", base / "tool"):
        d.mkdir()
        (d / "f").write_text("x")
    return base, base / rec, runs


def _guard(monkeypatch, tmp_path):
    T._env(monkeypatch)
    monkeypatch.setenv("OT_GUARD_KEEP_FLOOR_GB", "0")
    monkeypatch.setattr(T.G, "KEEP_DISK_FLOOR_GB", 0.0)
    T.G._KEEP_CACHE.clear()


@pytest.mark.parametrize("layout", sorted(LAYOUTS))
def test_markers_land_on_evidence_only(tmp_path, layout):
    base, rec, runs = _tree(tmp_path, layout, {"p": "PASS", "f": "FAIL", "e": "ERROR", "live": None, "bad": "garbage", "pend": "PENDING"})
    _run(tmp_path, "--apply")
    assert not (base / MK).exists()                                  # main: an entry marker on the queue root
    for n in ("core", "tool"):
        assert not (base / n / MK).exists()                          # not runs
    for n in ("p", "live", "bad", "pend"):                           # PASS, live, unreadable and other records: protected
        assert (runs[n] / MK).exists(), n
    assert (rec / MK).exists()
    assert not (runs["f"] / MK).exists() and not (runs["e"] / MK).exists()


@pytest.mark.parametrize("layout", sorted(LAYOUTS))
def test_guard_fail_error_bulk_reclaimable_evidence_protected(monkeypatch, tmp_path, layout):
    claude = tmp_path / "srv" / "scratch2" / "claude"
    base, rec, runs = _tree(claude, layout, {"p": "PASS", "f": "FAIL", "e": "ERROR", "live": None, "bad": "garbage"})
    _run(claude, "--apply")
    _guard(monkeypatch, tmp_path)
    assert T.refuse(runs["f"] / "mgd" / "big.gds") is None and T.refuse(runs["f"] / "mgd") is None
    assert T.refuse(runs["e"] / "mgd" / "big.gds") is None
    for n in ("p", "live", "bad"):                                   # evidence: the whole run, below the run dir
        assert "keep marker" in (T.refuse(runs[n] / "mgd" / "big.gds") or ""), n
    assert "keep marker" in (T.refuse(rec / "x.json") or "")


def test_evidence_marker_is_renewed_and_root_marker_not(tmp_path):
    base, rec, runs = _tree(tmp_path, "epyc7", {"p": "PASS"})
    root_m = base / MK
    root_m.write_text("%d merged-DRC evidence, running/finished runs\n" % (NOW + 2 * 3600))
    before = root_m.read_text()
    _run(tmp_path, "--apply")
    pm = runs["p"] / MK
    assert int(pm.read_text().split()[0]) > NOW + 46 * 3600
    assert root_m.read_text() == before                              # the root marker lapses by itself
    pm.write_text("%d merged-DRC evidence (keep_renew, PASS run)\n" % (NOW - 3600))      # lapsed: renewed even though nothing was written for 30 h
    _run(tmp_path, "--apply")
    assert int(pm.read_text().split()[0]) > NOW + 46 * 3600


def test_owner_marker_on_a_fail_run_stays_absolute(monkeypatch, tmp_path):
    claude = tmp_path / "srv" / "scratch2" / "claude"
    base, rec, runs = _tree(claude, "intel3", {"f": "FAIL"})
    (runs["f"] / MK).write_text("%d owner: keep for the report\n" % (NOW + 3600))
    _run(claude, "--apply")                                          # keep_renew neither removes nor weakens it
    _guard(monkeypatch, tmp_path)
    assert "keep marker" in (T.refuse(runs["f"] / "mgd" / "big.gds") or "")


def test_removed_marker_does_not_make_an_old_entry_new_again(tmp_path):
    # Test marker age on a healthy disk. The disk alarm has its own autoscope tests.
    d = tmp_path / "LANE" / "old"
    d.mkdir(parents=True)
    f = d / "out.db"
    f.write_text("x")
    _at(f, 40)
    os.utime(d, (NOW, NOW))                                          # the dir's own mtime, as a marker removal leaves it
    out = _run(tmp_path, "--apply", KEEP_RENEW_DISK_ALARM_GB="0")
    assert out["added"] == 0 and not (d / MK).exists()
    g = tmp_path / "LANE" / "fresh"
    g.mkdir()
    h = g / "o.db"
    h.write_text("x")
    _at(h, 2)
    assert _run(tmp_path, "--apply", KEEP_RENEW_DISK_ALARM_GB="0")["added"] == 1


def _stale_marker(path, text="merged-DRC evidence (keep_renew, live or undecided run)"):
    path.write_text("%d %s\n" % (NOW - 3600, text))


def test_undecided_run_renewed_only_while_live(tmp_path):
    base, rec, runs = _tree(tmp_path, "epyc7", {"stale": None, "fresh": None})
    # "stale" is not in FRESH: its file is 30 h old, no record.json
    runs["fresh"] = runs["fresh"]
    for n in ("stale", "fresh"):
        _stale_marker(runs[n] / MK)
    f = runs["fresh"] / "mgd" / "big.gds"
    _at(f, 1)
    before = (runs["stale"] / MK).read_text()
    _run(tmp_path, "--apply")
    assert int((runs["fresh"] / MK).read_text().split()[0]) > NOW + 46 * 3600     # written 1 h ago: renewed
    assert (runs["stale"] / MK).read_text() == before                              # idle 30 h, no holder: left to lapse


def test_stale_undecided_run_is_not_given_a_new_marker(tmp_path):
    base, rec, runs = _tree(tmp_path, "intel3", {"stale": None, "garb": "garbage"})
    _run(tmp_path, "--apply")
    assert not (runs["stale"] / MK).exists() and not (runs["garb"] / MK).exists()


def test_undeterminable_undecided_run_is_renewed(tmp_path):
    base, rec, runs = _tree(tmp_path, "intel3", {"stale": "garbage"})
    _stale_marker(runs["stale"] / MK)
    _run(tmp_path, "--apply", KEEP_RENEW_WALK_BUDGET_S="0")                          # the scan cannot finish: cannot tell = live
    assert int((runs["stale"] / MK).read_text().split()[0]) > NOW + 46 * 3600


def test_rec_dirs_at_any_depth_are_protected(monkeypatch, tmp_path):
    claude = tmp_path / "srv" / "scratch2" / "claude"
    base, rec, runs = _tree(claude, "epyc7", {"f": "FAIL"})
    deep = base / "from9" / "rec"
    deep.mkdir(parents=True)
    (deep / "r.json").write_text("x")
    _run(claude, "--apply")
    assert (deep / MK).exists() and (rec / MK).exists()
    _guard(monkeypatch, tmp_path)
    assert "keep marker" in (T.refuse(deep / "r.json") or "")
    assert T.refuse(runs["f"] / "mgd" / "big.gds") is None


# OWNER RULE 6 (COORD 12-18): the default delete guard no longer applies the marker / 48 h kit recency / copied-data ctime holds.  These tests exercise those rules as
# the opt-in rules they now are (G.KEEP_MARKERS, G.KIT_SCOPE_RECENT_H, G.RECENT_CTIME; OT_GUARD_KEEP_MARKERS=1 etc. in the environment).
@pytest.fixture(autouse=True)
def _rule6_opt_in(monkeypatch):
    monkeypatch.setattr(T.G, "KEEP_MARKERS", True)
    monkeypatch.setattr(T.G, "KIT_SCOPE_RECENT_H", 48.0)
    monkeypatch.setattr(T.G, "RECENT_CTIME", True)
