"""DISK-EPYC10 12-16: in the default (running-only) guard a valid .ot-keep-until holds its dir as a TREE: a file or subdir below it, and any dir above it
(up to the lane dir), is refused.  Expired markers, the 48 h cap and the free-disk floor behave exactly as for the exact-target marker; .keep stays ignored."""
import pytest
import pytest
import os, sys, time, types
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as G


def _env(monkeypatch):
    monkeypatch.setattr(G, "RECENT_MIN", 0)
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=8: "")
    monkeypatch.setattr(G, "fleet_refusal", lambda t: None)
    monkeypatch.setattr(G, "counted_db_refusal", lambda t: None)
    monkeypatch.setattr(G, "spool_refusal", lambda t: None)
    monkeypatch.setattr(G, "_KEEP_CACHE", {}, raising=False)


def _tree(tmp_path):
    lane = tmp_path / "srv" / "scratch2" / "claude" / "LANE"
    rec = lane / "rec" / "unit_a"
    rec.mkdir(parents=True)
    (rec / "6_final.odb").write_text("db")
    (rec / "sub").mkdir()
    (rec / "sub" / "log.txt").write_text("log")
    (lane / "rec" / "unit_b").mkdir()
    (lane / "rec" / "unit_b" / "x.odb").write_text("db")
    return lane, rec


def _mark(d, until, age=0):
    m = d / G.KEEP_MARK
    m.write_text("%d lane hold\n" % until)
    if age:
        os.utime(m, (time.time() - age, time.time() - age))
    return m


def refuse(p):
    return G.refuse(str(p), ptext="")


def test_file_and_subdir_under_marked_dir_refused(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    _mark(rec, time.time() + 3600)
    assert "keep marker" in (refuse(rec / "6_final.odb") or "")
    assert "keep marker" in (refuse(rec / "sub") or "")
    assert "keep marker" in (refuse(rec / "sub" / "log.txt") or "")
    assert "keep marker" in (refuse(rec) or "")                      # the exact target, as before


def test_dir_containing_marked_subdir_refused(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    _mark(rec / "sub", time.time() + 3600)
    assert "keep marker" in (refuse(rec) or "")
    assert "keep marker" in (refuse(lane / "rec") or "")
    assert refuse(lane / "rec" / "unit_b") is None                  # a sibling tree is not held
    assert refuse(rec / "6_final.odb") is None                      # a file beside (not below) the marked subdir


def test_lane_root_marker_does_not_propagate(monkeypatch, tmp_path):
    """COORD 12-16: keep_renew renews lane markers; propagating them would freeze a whole lane for every cleaner.  Only ot_sweep reads them."""
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    _mark(lane, time.time() + 3600)
    assert G.is_lane_root(str(lane))
    for p in (lane / "rec" / "unit_b" / "x.odb", rec / "6_final.odb", rec / "sub", rec, lane / "rec"):
        assert refuse(p) is None, p
    _mark(lane / "rec", time.time() + 3600)                         # an entry-level marker (one below the lane dir) does propagate
    G._KEEP_CACHE.clear()                                           # (a marker written mid-pass is seen within KEEP_CACHE_S)
    assert "keep marker" in (refuse(lane / "rec" / "unit_b" / "x.odb") or "")


def test_nested_claude_dir_is_not_a_lane_root(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    inner = rec / "claude" / "run1"
    inner.mkdir(parents=True)
    (inner / "x.odb").write_text("db")
    assert not G.is_lane_root(str(inner))
    _mark(inner, time.time() + 3600)
    assert "keep marker" in (refuse(inner / "x.odb") or "")


def test_mdrc_rec_and_core_dirs_stay_held(monkeypatch, tmp_path):
    """DISK-EPYC10 layout: MERGED-DRC-2/<work>/{rec/<name>,core/<x>} each carry a 48 h marker; <work> carries a keep_renew entry marker.
    Every DB file, the rec/ and core/ parents and <work> are refused; the lane dir's marker alone holds nothing."""
    _env(monkeypatch)
    claude = tmp_path / "srv" / "opentallas-scratch2" / "claude"
    lane = claude / "MERGED-DRC-2"
    work = lane / "mdrc10"
    recs = [work / "rec" / ("db%02d" % i) for i in range(7)]
    cores = [work / "core" / ("c%02d" % i) for i in range(17)]
    for d in recs + cores:
        d.mkdir(parents=True)
        (d / "6_final.odb").write_text("db")
        _mark(d, time.time() + 40 * 3600)
    (work / "mgd").mkdir()
    (work / "mgd" / "witness_parent.odb").write_text("gds")
    for d in recs + cores:
        assert "keep marker" in (refuse(d / "6_final.odb") or ""), d
        assert "keep marker" in (refuse(d) or ""), d
    assert "keep marker" in (refuse(work / "rec") or "")
    assert "keep marker" in (refuse(work / "core") or "")
    assert "keep marker" in (refuse(work) or "")                    # contains held dirs
    assert refuse(work / "mgd" / "witness_parent.odb") is None       # mgd/ is free to clear
    _mark(work, time.time() + 40 * 3600)                            # keep_renew entry marker: now mgd/ is held too
    G._KEEP_CACHE.clear()
    assert "keep marker" in (refuse(work / "mgd" / "witness_parent.odb") or "")


def test_valid_marker_file_is_held_by_its_own_dir(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    m = _mark(rec, time.time() + 3600)
    assert "keep marker" in (refuse(m) or "")                       # a per-file bulk pass cannot drop the marker and then the tree
    m.write_text("%d\n" % (time.time() - 5))
    assert refuse(m) is None                                        # expired: deletable


def test_expired_marker_above_or_below_does_not_refuse(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    _mark(rec, time.time() - 5)
    _mark(rec / "sub", time.time() - 5)
    assert refuse(rec / "6_final.odb") is None
    assert refuse(rec / "sub" / "log.txt") is None
    assert refuse(lane / "rec") is None


def test_cap_still_applies_above_and_below(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    _mark(rec, time.time() + 99 * 86400, age=49 * 3600)            # asks for 99 days, written 49 h ago: past the 48 h cap
    _mark(rec / "sub", time.time() + 99 * 86400, age=49 * 3600)
    assert refuse(rec / "6_final.odb") is None
    assert refuse(lane / "rec") is None


def test_floor_still_applies_above_and_below(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    _mark(rec, time.time() + 3600)
    _mark(rec / "sub", time.time() + 3600)
    monkeypatch.setattr(G.os, "statvfs", lambda p: types.SimpleNamespace(f_bavail=10 * 2**30 // 4096, f_frsize=4096))   # 10 GB < 20 GB floor
    assert refuse(rec / "6_final.odb") is None
    assert refuse(lane / "rec") is None


def test_unmarked_paths_unchanged_and_keep_still_ignored(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    (rec / ".keep").write_text("")                                  # OWNER 12-06: .keep holds nothing in the default path
    for p in (rec / "6_final.odb", rec / "sub", rec, lane / "rec"):
        assert refuse(p) is None


def test_recent_write_rule_unchanged(monkeypatch, tmp_path):
    _env(monkeypatch)
    monkeypatch.setattr(G, "RECENT_MIN", 15)
    lane, rec = _tree(tmp_path)
    assert "written in the last" in (refuse(rec) or "")
    assert "written in the last" in (refuse(rec / "6_final.odb") or "")


def test_ancestor_lookup_cached_per_directory(monkeypatch, tmp_path):
    """bulk per-file deletes: one marker read per directory, not per file (and no tree walk for a file target)"""
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    deep = rec / "d1" / "d2" / "d3" / "d4" / "d5" / "d6" / "d7" / "d8"
    deep.mkdir(parents=True)
    files = []
    for i in range(200):
        f = deep / ("f%03d" % i)
        f.write_text("x")
        files.append(f)
    monkeypatch.setattr(G, "KEEP_CACHE_S", 3600)                    # a loaded host may take > 15 s for 200 calls
    reads, walks = [], []
    real_read = G._read_marker
    monkeypatch.setattr(G, "_read_marker", lambda mk: reads.append(mk) or real_read(mk))
    real_run = G.subprocess.run
    monkeypatch.setattr(G.subprocess, "run", lambda cmd, *a, **k: walks.append(cmd) or real_run(cmd, *a, **k))
    for f in files:
        assert refuse(f) is None
    fileset = {str(f) for f in files}
    anc = [r for r in reads if os.path.dirname(r) not in fileset]  # the per-file exact-target read is the pre-existing check
    parent = [r for r in anc if os.path.dirname(r) == str(deep)]   # the file's own dir: read fresh every call
    higher = [r for r in anc if os.path.dirname(r) != str(deep)]
    ndirs = len(str(deep).split("/")) - len(str(lane).split("/")) - 1   # dirs above deep, strictly below the lane dir
    assert len(parent) == len(files)
    assert len(higher) == ndirs                                     # each higher dir read once for 200 files
    assert not [c for c in walks if c and c[0] == "find"]           # RECENT_MIN 0 and file targets: no find at all


def test_nan_marker_is_garbage_not_a_crash(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    (rec / "sub" / G.KEEP_MARK).write_text("nan hold\n")
    (rec / G.KEEP_MARK).write_text("nan hold\n")
    assert refuse(rec / "sub" / "log.txt") is None
    assert refuse(lane / "rec") is None
    assert refuse(rec) is None


def test_lane_marker_has_the_48h_cap_here_and_empty_marker_stays_48h(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    _mark(lane, time.time() + 5 * 86400, age=3 * 86400)             # 3 days old: past the guard's 48 h cap (ot_sweep's own 7-day lane skip is separate)
    assert refuse(rec / "6_final.odb") is None
    m = lane / G.KEEP_MARK
    m.write_text("")                                                # no epoch: 48 h from mtime, also under a longer caller cap
    os.utime(m, (time.time() - 3 * 86400, time.time() - 3 * 86400))
    assert G.keep_marker_refusal(str(lane), max_s=7 * 86400) is None
    os.utime(m, (time.time() - 3600, time.time() - 3600))
    assert G.keep_marker_refusal(str(lane), max_s=7 * 86400)


def test_dir_named_like_a_marker_is_still_held(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    _mark(rec, time.time() + 3600)
    (rec / "sub" / G.KEEP_MARK).mkdir()
    (rec / "sub" / G.KEEP_MARK / "data").write_text("x")
    assert "keep marker" in (refuse(rec / "sub" / G.KEEP_MARK) or "")


def test_marker_scan_skipped_below_the_floor(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    monkeypatch.setattr(G.os, "statvfs", lambda p: types.SimpleNamespace(f_bavail=10 * 2**30 // 4096, f_frsize=4096))
    walks = []
    monkeypatch.setattr(G.subprocess, "run", lambda cmd, *a, **k: walks.append(cmd) or types.SimpleNamespace(returncode=0, stdout="", stderr=""))
    assert refuse(rec) is None
    # KEEP-TREE 12-22 (PR #640, deliberate): RECENT_MIN 0 and every .ot-keep-until marker void still mean no recent-write and no keep-marker walk, but a DIRECTORY target gets ONE bounded
    # `find -P <dir> -name KEEP-TREE` (cap OT_GUARD_KEEPTREE_SCAN_S, after every cheap rule, skipped when any of them refuses): a marked tree must hold on a nearly full disk too,
    # which is when the sweep runs hardest.  That find is the only walk.
    assert len(walks) == 1 and "KEEP-TREE" in walks[0] and "-newermt" not in " ".join(map(str, walks[0])) and ".ot-keep-until" not in " ".join(map(str, walks[0]))


def test_inf_marker_holds_for_the_cap(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    (rec / G.KEEP_MARK).write_text("inf keep\n")
    assert "keep marker" in (refuse(rec / "6_final.odb") or "")


def test_scan_timeout_with_recent_rule_off_names_the_marker_scan(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)

    def slow(*a, **k):
        raise G.subprocess.TimeoutExpired(a[0], 1)
    monkeypatch.setattr(G.subprocess, "run", slow)
    why = refuse(rec) or ""
    assert "keep-marker scan did not finish" in why and "recent-write" not in why


AUTO_NEW = "[FLEET keep_renew: new lane-root entry < 24 h, auto marker]"
AUTO_CRIT = "[FLEET keep_renew: critical lane entry written < 24 h, no marker]"
RENEWED = "[renewed by FLEET keep_renew]"


def _mark_text(d, text):
    (d / G.KEEP_MARK).write_text("%d %s\n" % (time.time() + 3600, text))


def test_auto_and_bare_markers_hold_only_their_own_dir(monkeypatch, tmp_path):
    """COORD 12-16 (KEEP-MARKER-AUDIT): keep_renew auto markers sit on every new entry; they must not hold trees against every cleaner"""
    _env(monkeypatch)
    texts = (AUTO_NEW, AUTO_NEW + " " + RENEWED, AUTO_CRIT + " " + RENEWED, "", RENEWED + " " + RENEWED,
             "[FLEET R41 renewed expired marker] " + RENEWED)
    for i, text in enumerate(texts):
        G._KEEP_CACHE.clear()
        lane, rec = _tree(tmp_path / ("t%d" % i))
        _mark_text(rec, text)
        _mark_text(rec / "sub", text)
        assert "keep marker" in (refuse(rec) or ""), text                  # the exact target: as before this PR
        assert refuse(rec / "6_final.odb") is None, text                    # not below it
        assert refuse(rec / "sub" / "log.txt") is None, text
        assert refuse(lane / "rec") is None, text                           # not above it


def test_lane_written_marker_still_propagates_after_renewal(monkeypatch, tmp_path):
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    _mark_text(rec, "COORD 12-16: landing re-check after PR #31 " + RENEWED + " " + RENEWED)
    assert "keep marker" in (refuse(rec / "6_final.odb") or "")
    assert "keep marker" in (refuse(lane / "rec") or "")


def test_marker_tags_match_keep_renew():
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "keep_renew.py")).read()
    for tag in ("[renewed by FLEET keep_renew]", "[FLEET keep_renew: new lane-root entry", "[FLEET keep_renew: critical lane entry"):
        assert tag in src, tag
    assert not G.marker_is_explicit("1797000000 " + AUTO_NEW + " " + RENEWED)
    assert G.marker_is_explicit("1797000000 keep core11 " + RENEWED)


def test_cut_off_renew_tag_and_number_like_words_are_not_lane_text(monkeypatch, tmp_path):
    """PR #37 review (probe p2.py): keep_renew cut the text at 200 chars after piling up tags, and kept a non-integer first word as text"""
    cut = "1797000000 " + " ".join([RENEWED] * 7) + " [renewed by FLEET keep_"
    for line in (cut, "1797000000 [renewed by FL", "1797000000 1797000000.5 " + RENEWED, "1797000000 1.797e9 " + RENEWED,
                 "1797000000 1797000000.5", "1797000000 2026-12-26T03:05:25Z " + RENEWED, "1797000000 17970000005x7 " + RENEWED):
        assert not G.marker_is_explicit(line), line
    assert G.marker_is_explicit("1797000000 1797000000.5 COORD 12-16: landing re-check " + RENEWED)   # number first, text after: explicit
    assert G.marker_is_explicit("1797000000 keep core11 " + RENEWED + " [renewed by FLEET keep_")
    _env(monkeypatch)
    lane, rec = _tree(tmp_path)
    (rec / G.KEEP_MARK).write_text("%d %s\n" % (time.time() + 3600, cut.split(None, 1)[1]))
    assert "keep marker" in (refuse(rec) or "")                       # own dir: held as on main
    assert refuse(rec / "6_final.odb") is None                         # not propagated


# OWNER RULE 6 (COORD 12-18): the default delete guard no longer applies the marker / 48 h kit recency / copied-data ctime holds.  These tests exercise those rules as
# the opt-in rules they now are (G.KEEP_MARKERS, G.KIT_SCOPE_RECENT_H, G.RECENT_CTIME; OT_GUARD_KEEP_MARKERS=1 etc. in the environment).
@pytest.fixture(autouse=True)
def _rule6_opt_in(monkeypatch):
    monkeypatch.setattr(G, "KEEP_MARKERS", True)
    monkeypatch.setattr(G, "KIT_SCOPE_RECENT_H", 48.0)
    monkeypatch.setattr(G, "RECENT_CTIME", True)
