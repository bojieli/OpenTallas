"""OPS-LANE 12-14 (COORD B1) / DISK-EPYC10 12-16: the two ot_sweep protections that until this change existed only in the out-of-repo
~/tools-patched/fleet-sweepguard-1214 fork every host's ot-sweep.service drop-in points at -- marker_below (a live .ot-keep-until at or up to 4
levels below an entry, read with NO free-disk floor) and lane_post_recent (hub only).  Both refusal counter strings are asserted verbatim: the
12-16 12:03:03-12:12:35 applied pass on epyc10 is quoted against "keep marker (no floor)" (503 entries) and "lane post < 24 h"."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_sweep as S
import ot_delete_guard as G
import pre_delete_export as PX

HOUR = 3600


def mark(d, until_in=6 * HOUR, mtime_ago=0, text=""):
    """a bare-epoch .ot-keep-until (what keep_renew writes) in dir d; mtime_ago backdates the file itself"""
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
    open(str(tmp_path / "live" / ".ot-keep-until"), "w").write("not-an-epoch\n")
    assert not S._marker_live(str(tmp_path / "live" / ".ot-keep-until"), now)          # garbage first line


def test_marker_live_has_no_free_disk_floor(tmp_path, monkeypatch):
    """the point of the fork: G.keep_marker_refusal voids the same marker under the floor, _marker_live does not"""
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
        assert S.marker_below(cp, now) is (n <= 4), "depth %d" % n       # on the entry .. 4 below refuse; 5 below does not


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

def test_sweep_refuses_marker_below_entry(tmp_path, monkeypatch, capsys):
    """bare-epoch marker one level down, free disk WELL ABOVE the floor: the guard's own descendant rule reads explicit markers only, so without
    this port the entry is deleted"""
    root = sweep_env(monkeypatch, tmp_path, 0)
    os.makedirs(root + "/laneA/S81-T9-BIND/rows")
    os.makedirs(root + "/laneA/plain/rows")
    mark(root + "/laneA/S81-T9-BIND/rows")
    s = sweep(root, capsys)
    assert os.path.isdir(root + "/laneA/S81-T9-BIND")
    assert not os.path.exists(root + "/laneA/plain")
    assert s["refused_why"].get("keep marker (no floor)") == 1


def test_sweep_refuses_marker_below_entry_under_the_floor(tmp_path, monkeypatch, capsys):
    """the fork's reason to exist: under the free-disk floor the guard voids every marker (and skips the marker walk entirely), which is exactly
    when the sweep runs hardest.  Simulated by raising the floor, not by filling a disk."""
    root = sweep_env(monkeypatch, tmp_path, 1e9)
    for e in ("own", "below", "deep", "toodeep"):
        os.makedirs(root + "/laneA/" + e)
    mark(root + "/laneA/own")
    mark(root + "/laneA/below/rows")
    mark(root + "/laneA/deep/a/b/c/d")
    mark(root + "/laneA/toodeep/a/b/c/d/e")
    s = sweep(root, capsys)
    assert os.path.isdir(root + "/laneA/own") and os.path.isdir(root + "/laneA/below")
    assert os.path.isdir(root + "/laneA/deep")                 # 4 levels below
    assert not os.path.exists(root + "/laneA/toodeep")         # 5 levels below: not held
    assert s["refused_why"].get("keep marker (no floor)") == 3


def test_sweep_refuses_recent_lane_post_only(tmp_path, monkeypatch, capsys):
    root = sweep_env(monkeypatch, tmp_path, 0)
    posts = tmp_path / "home" / "coord" / "lanes" / "posts"
    posts.mkdir(parents=True)
    (posts / "laneA.md").write_text("still working\n")
    os.makedirs(root + "/laneA/w1")
    os.makedirs(root + "/laneB/w1")
    s = sweep(root, capsys)
    assert os.path.isdir(root + "/laneA/w1")                   # posted in the last 24 h
    assert not os.path.exists(root + "/laneB")                 # no post: swept as before
    assert s["refused_why"].get("lane post < 24 h") == 1
    old = time.time() - 30 * HOUR
    os.utime(str(posts / "laneA.md"), (old, old))
    s = sweep(root, capsys)
    assert not os.path.exists(root + "/laneA/w1")              # post older than 24 h holds nothing
    assert "lane post < 24 h" not in s["refused_why"]


def test_both_refusal_counters_reach_refused_why(tmp_path, monkeypatch, capsys):
    """COORD quotes production counts against these two strings; renaming either hides the protection in the summary"""
    root = sweep_env(monkeypatch, tmp_path, 0)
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
