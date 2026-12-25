"""OPS-LANE 12-14 (COORD B1) / DISK-EPYC10 12-16: the two ot_sweep protections that until this change existed only in the out-of-repo
~/tools-patched/fleet-sweepguard-1214 fork every host's ot-sweep.service drop-in points at -- marker_below (a live EXPLICIT .ot-keep-until at or
up to 4 levels below an entry, read with NO free-disk floor) and lane_post_recent (hub only).

COORD 12-16 restricted the port to EXPLICIT markers (G.marker_is_explicit): the fork held a tree for ANY marker with a first-line epoch, and on
this fleet 204 of 400 sampled epyc10 markers are AUTO keep_renew markers and only 11 bare epochs, so the fork's form would re-enable exactly the
tree-wide AUTO holds PR #37 decided against.  That distinction is the heart of this change and has its own cases below.

Both refusal counter strings are asserted verbatim: COORD quotes production counts against "keep marker (no floor)" and "lane post < 24 h"."""
import json, os, signal, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pytest
import ot_sweep as S
import ot_delete_guard as G
import pre_delete_export as PX

HOUR = 3600
LANE_TEXT = "COORD B1 hold: S81-T9-BIND inputs not exported yet"     # what a lane / COORD writes: an explicit marker
AUTO_TEXT = "[FLEET keep_renew: new lane-root entry < 24 h, auto marker]"    # keep_renew's own marker: NOT explicit (PR #37)


def mark(d, until_in=6 * HOUR, mtime_ago=0, text=LANE_TEXT):
    """an .ot-keep-until in dir d; text="" is a bare epoch and AUTO_TEXT a keep_renew marker, neither of which may hold a tree"""
    os.makedirs(d, exist_ok=True)
    mp = os.path.join(d, ".ot-keep-until")
    open(mp, "w").write("%d %s\n" % (int(time.time()) + until_in, text))
    if mtime_ago:
        os.utime(mp, (time.time() - mtime_ago, time.time() - mtime_ago))
    return mp


def sweep_env(monkeypatch, tmp_path, floor_gb):
    """the usual ot_sweep test harness (see test_ot_sweep.py) plus a simulated free-disk floor and a private HOME (no real lane posts)"""
    monkeypatch.setenv("OT_SWEEP_MIN_MB", "0")
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setattr(G, "RECENT_MIN", 0)
    monkeypatch.setattr(G, "KEEP_DISK_FLOOR_GB", floor_gb)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=8: "")
    monkeypatch.setattr(G, "live_text", lambda *a, **k: "")
    monkeypatch.setattr(PX, "record", lambda p: None)
    root = str(tmp_path / "srv" / "x" / "y" / "claude")
    os.makedirs(root)
    return root


def sweep(root, capsys):
    S.main(["--roots", root, "--apply"])
    return json.loads(capsys.readouterr().out.strip().splitlines()[-1])


# ---- unit: _marker_live reads the marker as written, capped at mtime + 48 h, with no floor ----

def test_marker_live_expiry_and_48h_cap(tmp_path):
    now = time.time()
    assert S._marker_live(mark(str(tmp_path / "live")), now)
    assert not S._marker_live(mark(str(tmp_path / "expired"), until_in=-10), now)      # expired: first-line epoch in the past
    assert not S._marker_live(mark(str(tmp_path / "stale"), until_in=30 * 86400, mtime_ago=3 * 86400), now)   # mtime + 48 h < now
    assert S._marker_live(mark(str(tmp_path / "young"), until_in=30 * 86400, mtime_ago=HOUR), now)            # same text, mtime 1 h ago
    assert not S._marker_live(str(tmp_path / "live" / "nope"), now)                    # absent
    open(str(tmp_path / "live" / ".ot-keep-until"), "w").write("not-an-epoch but wordy\n")
    assert not S._marker_live(str(tmp_path / "live" / ".ot-keep-until"), now)          # garbage first line


def test_marker_live_requires_an_explicit_marker(tmp_path):
    """COORD 12-16: a bare epoch and an AUTO keep_renew marker hold only their own dir (PR #37), so they never hold a tree here"""
    now = time.time()
    assert not S._marker_live(mark(str(tmp_path / "bare"), text=""), now)
    assert not S._marker_live(mark(str(tmp_path / "auto"), text=AUTO_TEXT), now)
    assert not S._marker_live(mark(str(tmp_path / "renewed"), text="[renewed by FLEET keep_renew]"), now)
    assert S._marker_live(mark(str(tmp_path / "lane")), now)
    for name, text in (("bare", ""), ("auto", AUTO_TEXT), ("renewed", "[renewed by FLEET keep_renew]"), ("lane", LANE_TEXT)):
        line = open(str(tmp_path / name / ".ot-keep-until")).readline()
        assert G.marker_is_explicit(line) is S._marker_live(str(tmp_path / name / ".ot-keep-until"), now)   # same verdict as the guard's


def test_marker_live_has_no_free_disk_floor(tmp_path, monkeypatch):
    """the part of the fork worth keeping: G.keep_marker_refusal voids the same explicit marker under the floor, _marker_live does not"""
    d = str(tmp_path / "e")
    mark(d)
    monkeypatch.setattr(G, "KEEP_DISK_FLOOR_GB", 1e9)
    assert G.keep_marker_refusal(d) is None
    assert S._marker_live(os.path.join(d, ".ot-keep-until"), time.time())
    assert S.marker_below(d, time.time())


# ---- unit: marker_below walks at most 4 levels down ----

def test_marker_below_depth_boundary(tmp_path):
    now = time.time()
    for n, deep in enumerate(("", "a", "a/b", "a/b/c", "a/b/c/d", "a/b/c/d/e")):
        cp = str(tmp_path / ("d%d" % n))
        os.makedirs(cp)
        mark(os.path.join(cp, deep) if deep else cp)
        assert bool(S.marker_below(cp, now)) is (n <= 4), "depth %d" % n   # on the entry .. 4 below refuse; 5 below does not


def test_marker_below_ignores_dead_markers(tmp_path):
    now = time.time()
    cp = str(tmp_path / "x")
    os.makedirs(cp)
    mark(os.path.join(cp, "sub"), until_in=-10)
    assert not S.marker_below(cp, now)
    mark(os.path.join(cp, "sub2"), until_in=30 * 86400, mtime_ago=3 * 86400)
    assert not S.marker_below(cp, now)
    mark(os.path.join(cp, "sub3"))
    assert S.marker_below(cp, now)


def test_marker_below_ignores_auto_and_bare_markers(tmp_path):
    """COORD 12-16, the heart of this change: an AUTO keep_renew marker holds nothing at any depth, an explicit one at the same place holds"""
    now = time.time()
    for n, deep in enumerate(("", "a", "a/b", "a/b/c", "a/b/c/d")):
        cp = str(tmp_path / ("auto%d" % n))
        os.makedirs(cp)
        at = os.path.join(cp, deep) if deep else cp
        mark(at, text=AUTO_TEXT)
        assert not S.marker_below(cp, now), "AUTO marker at depth %d must not hold" % n
        mark(at)                                                     # same dir, same epoch, lane text instead
        assert S.marker_below(cp, now), "explicit marker at depth %d must hold" % n
    cp = str(tmp_path / "bare")
    os.makedirs(cp)
    mark(os.path.join(cp, "rows"), text="")
    assert not S.marker_below(cp, now)


# ---- unit: a walk that cannot read a path REFUSES, it does not read as "no marker" (R-90 12-16 blocker) ----

def test_marker_below_refuses_what_it_cannot_read(tmp_path):
    """os.walk's default onerror=None swallows every OSError: all three of these held a live marker and returned False before the fix"""
    now = time.time()
    cases = {}
    cp = str(tmp_path / "blind-top")                       # the entry dir itself at mode 000: os.walk yields NOTHING, only onerror fires
    mark(cp)
    os.chmod(cp, 0o000)
    cases["top"] = cp
    cp = str(tmp_path / "blind-sub")                       # an unreadable sub-dir that holds the marker
    mark(os.path.join(cp, "rows"))
    os.chmod(os.path.join(cp, "rows"), 0o000)
    cases["sub"] = cp
    cp = str(tmp_path / "blind-marker")                    # the marker file itself unreadable
    os.chmod(mark(os.path.join(cp, "rows")), 0o000)
    cases["marker"] = cp
    try:
        for name, cp in cases.items():
            why = S.marker_below(cp, now)
            assert why, "%s: an unreadable path must refuse, not read as 'no marker'" % name
            assert "cannot tell" in why, why
            assert S._cls(why) == "scan-unfinished", "%s classed as %s" % (name, S._cls(why))
    finally:
        for cp in cases.values():
            for d, dirs, files in os.walk(cp):
                for x in dirs + files:
                    os.chmod(os.path.join(d, x), 0o700)
            os.chmod(cp, 0o700)


def test_marker_below_refuses_a_fifo_marker_without_blocking(tmp_path):
    """PR #63 class, 3rd instance: a bare open() on a FIFO at .ot-keep-until blocks FOR EVER (the guard's epyc10 39-minute hang), and
    MARKER_SCAN_S cannot save the pass -- the cap is only checked between os.walk steps, not inside a blocked open()"""
    cp = str(tmp_path / "fifo-entry")
    os.makedirs(os.path.join(cp, "rows"))
    os.mkfifo(os.path.join(cp, "rows", ".ot-keep-until"))

    class Blocked(BaseException):                      # NOT an OSError, so _marker_live cannot swallow it and mask the hang
        pass

    signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(Blocked()))
    signal.setitimer(signal.ITIMER_REAL, 4)
    try:
        why = S.marker_below(cp, time.time())
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, signal.SIG_DFL)
    assert why and "cannot tell" in why                 # a non-regular marker is "cannot tell", never "no marker"
    assert S._cls(why) == "scan-unfinished"
    assert S._marker_live(os.path.join(cp, "rows", ".ot-keep-until"), time.time()) is None


def test_marker_below_refuses_a_non_utf8_marker(tmp_path):
    """PR #63 class, 4th instance: a bare open().readline() raised UnicodeDecodeError out of marker_below and out of run(), killing the pass --
    while G._read_marker reads the very same file as live and explicit, so the two disagreed about what a marker is"""
    cp = str(tmp_path / "bytes-entry")
    os.makedirs(os.path.join(cp, "rows"))
    mp = os.path.join(cp, "rows", ".ot-keep-until")
    open(mp, "wb").write(b"%d \xff\xfe COORD B1 hold\n" % (int(time.time()) + 6 * HOUR))
    assert G._read_marker(mp)[2] is True               # the guard reads it as an explicit marker
    assert S._marker_live(mp, time.time()) is True     # so must we, with errors="replace" -- and without raising
    assert S.marker_below(cp, time.time())


def test_marker_below_survives_a_percent_in_the_path(tmp_path):
    """an entry named 100%done made the pre-built refusal template raise TypeError, which would have killed the whole pass"""
    cp = str(tmp_path / "100%done")
    mark(os.path.join(cp, "rows"))
    os.chmod(os.path.join(cp, "rows"), 0o000)
    try:
        why = S.marker_below(cp, time.time())
        assert why and "cannot tell" in why and "100%done" in why
    finally:
        os.chmod(os.path.join(cp, "rows"), 0o700)
    assert S.marker_below(str(tmp_path / "100%done"), time.time())      # readable again: the live marker is found, still no crash


def test_marker_below_refuses_a_walk_past_its_cap(tmp_path):
    """the guard caps its own marker walk at 900 s and REFUSES when it does not finish; this one had no cap at all"""
    cp = str(tmp_path / "slow")
    os.makedirs(os.path.join(cp, "a", "b"))
    why = S.marker_below(cp, time.time(), cap_s=-1)
    assert why and "did not finish" in why and "cannot tell" in why
    assert S._cls(why) == "scan-unfinished"
    assert S.marker_below(cp, time.time(), cap_s=900) is None       # same tree, a sane cap: no marker, no refusal


def test_marker_below_reports_its_size(tmp_path):
    """R-90 12-16: a refusal with no size is indistinguishable from a walk that found nothing"""
    cp = str(tmp_path / "sized")
    os.makedirs(os.path.join(cp, "a", "b"))
    mark(os.path.join(cp, "a"))
    st = {}
    assert S.marker_below(cp, time.time(), stats=st)
    assert st["dirs"] >= 2 and st["markers"] == 1
    st2 = {}
    assert S.marker_below(str(tmp_path / "sized" / "a" / "b"), time.time(), stats=st2) is None
    assert st2 == {"dirs": 1, "markers": 0}


def test_marker_below_passes_non_directory_entries_through(tmp_path):
    """a lane entry can be a plain file (laneB/.keep in test_ot_sweep.py) or a symlink: os.walk reports those through onerror as
    NotADirectoryError, which must NOT read as "cannot tell" -- G.refuse decides them, as before this port"""
    f = str(tmp_path / "a-file")
    open(f, "w").write("x")
    assert S.marker_below(f, time.time()) is None
    d = str(tmp_path / "real")
    mark(d)
    link = str(tmp_path / "a-link")
    os.symlink(d, link)
    assert S.marker_below(link, time.time()) is None            # even though the target carries a live marker
    assert S.marker_below(str(tmp_path / "gone"), time.time()) is None


def test_marker_below_uses_exists_not_a_file_listing(tmp_path, monkeypatch):
    """COORD 12-16 cost note: the 4-level walk runs before the cheap G.refuse, so it must not list every file of a big dir"""
    cp = str(tmp_path / "big")
    os.makedirs(cp)
    mark(os.path.join(cp, "rows"))
    seen = []
    real = os.path.exists
    monkeypatch.setattr(os.path, "exists", lambda p: seen.append(p) or real(p))
    assert S.marker_below(cp, time.time())
    assert seen and all(p.endswith(".ot-keep-until") for p in seen)


# ---- unit: lane_post_recent (hub only) ----

def test_lane_post_recent(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    assert not S.lane_post_recent("laneA")                      # no posts dir: not the hub
    posts = tmp_path / "coord" / "lanes" / "posts"
    posts.mkdir(parents=True)
    (posts / "laneA.md").write_text("working\n")
    assert S.lane_post_recent("laneA")
    old = time.time() - 30 * HOUR
    os.utime(str(posts / "laneA.md"), (old, old))
    assert not S.lane_post_recent("laneA")
    assert not S.lane_post_recent("laneB")


# ---- sweep: the entry survives and the counter is named exactly as production quotes it ----

def test_sweep_refuses_explicit_marker_below_entry_and_sweeps_auto(tmp_path, monkeypatch, capsys):
    """free disk WELL ABOVE the floor: an explicit marker one level down holds the entry, an AUTO keep_renew marker in the same place does not"""
    root = sweep_env(monkeypatch, tmp_path, 0)
    for e in ("S81-T9-BIND", "autokept", "plain"):
        os.makedirs(root + "/laneA/" + e + "/rows")
    mark(root + "/laneA/S81-T9-BIND/rows")
    mark(root + "/laneA/autokept/rows", text=AUTO_TEXT)
    s = sweep(root, capsys)
    assert os.path.isdir(root + "/laneA/S81-T9-BIND")
    assert not os.path.exists(root + "/laneA/autokept")        # PR #37: AUTO markers hold only their own dir
    assert not os.path.exists(root + "/laneA/plain")
    assert s["refused_why"].get("keep marker (no floor)") == 1


def test_sweep_refuses_marker_below_entry_under_the_floor(tmp_path, monkeypatch, capsys):
    """the reason this port is still needed after the restriction: under the free-disk floor the guard voids every marker and skips the marker
    walk entirely, which is exactly when the sweep runs hardest.  Simulated by raising the floor, not by filling a disk."""
    root = sweep_env(monkeypatch, tmp_path, 1e9)
    for e in ("own", "below", "deep", "toodeep", "auto"):
        os.makedirs(root + "/laneA/" + e)
    mark(root + "/laneA/own")
    mark(root + "/laneA/below/rows")
    mark(root + "/laneA/deep/a/b/c/d")
    mark(root + "/laneA/toodeep/a/b/c/d/e")
    mark(root + "/laneA/auto/rows", text=AUTO_TEXT)
    s = sweep(root, capsys)
    assert os.path.isdir(root + "/laneA/own") and os.path.isdir(root + "/laneA/below")
    assert os.path.isdir(root + "/laneA/deep")                 # 4 levels below
    assert not os.path.exists(root + "/laneA/toodeep")         # 5 levels below: not held
    assert not os.path.exists(root + "/laneA/auto")            # AUTO marker: not held, floor or no floor
    assert s["refused_why"].get("keep marker (no floor)") == 3


def test_sweep_refuses_recent_lane_post_only(tmp_path, monkeypatch, capsys):
    root = sweep_env(monkeypatch, tmp_path, 0)
    posts = tmp_path / "home" / "coord" / "lanes" / "posts"
    posts.mkdir(parents=True)
    (posts / "laneA.md").write_text("still working\n")
    os.makedirs(root + "/laneA/w1")
    os.makedirs(root + "/laneB/w1")
    S.main(["--roots", root])                                  # R-90 12-16: the DRY pass must report the same outcome as the real one
    dry = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert dry["refused_why"].get("lane post < 24 h") == 1, "a dry run counted a held lane's entries as deleted"
    assert dry["deleted"] == 1                                 # laneB/w1 only
    s = sweep(root, capsys)
    assert os.path.isdir(root + "/laneA/w1")                   # posted in the last 24 h
    assert not os.path.exists(root + "/laneB")                 # no post: swept as before
    assert s["refused_why"].get("lane post < 24 h") == 1
    assert s["deleted"] == dry["deleted"]
    old = time.time() - 30 * HOUR
    os.utime(str(posts / "laneA.md"), (old, old))
    s = sweep(root, capsys)
    assert not os.path.exists(root + "/laneA/w1")              # post older than 24 h holds nothing
    assert "lane post < 24 h" not in s["refused_why"]


def test_sweep_keeps_an_unreadable_entry_and_says_so(tmp_path, monkeypatch, capsys):
    """R-90 12-16: before the fix this entry was DELETED with a live marker inside it and nothing in refused_why to show for it"""
    root = sweep_env(monkeypatch, tmp_path, 1e9)
    blind = root + "/laneA/blind"
    mark(blind + "/rows")
    os.chmod(blind, 0o000)
    try:
        s = sweep(root, capsys)
        assert os.path.isdir(blind)
        assert s["refused_why"].get("scan-unfinished") == 1
        assert s["marker_scan"]["dirs"] >= 0 and "markers" in s["marker_scan"]
    finally:
        os.chmod(blind, 0o700)


def test_sweep_summary_reports_marker_scan_size(tmp_path, monkeypatch, capsys):
    root = sweep_env(monkeypatch, tmp_path, 1e9)
    os.makedirs(root + "/laneA/e1/a/b")
    mark(root + "/laneA/e1/a")
    s = sweep(root, capsys)
    assert s["marker_scan"]["markers"] == 1
    assert s["marker_scan"]["dirs"] >= 2 and s["marker_scan"]["max_dirs"] >= 2


def test_both_refusal_counters_reach_refused_why(tmp_path, monkeypatch, capsys):
    """COORD quotes production counts against these two strings; renaming either hides the protection in the summary"""
    root = sweep_env(monkeypatch, tmp_path, 1e9)
    posts = tmp_path / "home" / "coord" / "lanes" / "posts"
    posts.mkdir(parents=True)
    (posts / "laneA.md").write_text("still working\n")
    os.makedirs(root + "/laneA/w1")
    os.makedirs(root + "/laneB/kept/rows")
    mark(root + "/laneB/kept/rows")
    s = sweep(root, capsys)
    assert s["refused_why"].get("lane post < 24 h") == 1
    assert s["refused_why"].get("keep marker (no floor)") == 1
    assert s["refused"] >= 1 and os.path.isdir(root + "/laneB/kept")


# OWNER RULE 6 (COORD 12-18): the sweep's lane marker / lane post / marker-below / dead-unit holds are opt-in now (see ot_sweep.py); these tests exercise them as such.
@pytest.fixture(autouse=True)
def _rule6_opt_in(monkeypatch):
    monkeypatch.setattr(S, "LANE_MARKER", True)
    monkeypatch.setattr(S, "LANE_POST", True)
    monkeypatch.setattr(S, "MARKER_BELOW", True)
    monkeypatch.setattr(S, "DEAD_UNIT_HOLD_S", 4 * 3600)
