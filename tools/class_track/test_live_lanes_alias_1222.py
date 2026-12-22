"""COORD 12-22: `<LANE>-MMDD` is the same lane as <LANE> (S81-COLUMNS-1222); two really different lanes do not merge."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import live_lanes as L

NOW = "2026-12-22 06:00"
SINCE = "2026-12-22 00:00"
IDLE = "2026-12-21 06:00"


def _post(d, name, stamp):
    (d / (name + ".md")).write_text("- %s %s hello %s\n" % (stamp, name, name))


def _build(tmp_path, spec, running=()):
    return {r["lane"]: r for r in L.build(spec, [], str(tmp_path), active_since=SINCE, running=running, idle_since=IDLE)}


def test_dated_successor_makes_the_base_lane_live(tmp_path):
    _post(tmp_path, "S81-COLUMNS", "2026-12-07 16:01")
    _post(tmp_path, "S81-COLUMNS-1222", "2026-12-22 04:38")
    rows = _build(tmp_path, [{"lane": "S81-COLUMNS", "die": "S81", "classes": "", "agent": ""}])
    assert rows["S81-COLUMNS"]["status"] == "live"
    assert rows["S81-COLUMNS"]["last_post"] == "2026-12-22 04:38"
    assert rows["S81-COLUMNS-1222"]["status"] == "live"


def test_a_running_unit_of_the_successor_keeps_the_base_live_with_jobs(tmp_path):
    _post(tmp_path, "KV-HUBC", "2026-12-20 13:50")
    _post(tmp_path, "KV-HUBC-1222", "2026-12-21 01:11")
    rows = _build(tmp_path, [{"lane": "KV-HUBC", "die": "KV", "classes": "", "agent": ""}], running={"kv-hubc-1222"})
    assert rows["KV-HUBC"]["status"] == "live-with-jobs"


def test_really_different_lanes_do_not_merge(tmp_path):
    _post(tmp_path, "PLAN-GROWTH-1", "2026-12-10 10:00")
    _post(tmp_path, "PLAN-GROWTH-2", "2026-12-22 05:00")                       # sibling, not a successor
    _post(tmp_path, "S81-COLUMNS", "2026-12-07 16:01")
    _post(tmp_path, "S81-COLUMNS-EXTRA", "2026-12-22 05:00")                    # not a date suffix
    _post(tmp_path, "S81-COLUMNS-1399", "2026-12-22 05:00")                     # 13th month: not a date
    _post(tmp_path, "S81-COLUMNS-12", "2026-12-22 05:00")                       # not MMDD
    _post(tmp_path, "S81-COLUMNS2-1222", "2026-12-22 05:00")                    # another lane that only starts the same way
    spec = [{"lane": n, "die": "S81", "classes": "", "agent": ""} for n in ("PLAN-GROWTH-1", "S81-COLUMNS")]
    rows = _build(tmp_path, spec)
    assert rows["PLAN-GROWTH-1"]["status"] == "dead"
    assert rows["PLAN-GROWTH-1"]["last_post"] == "2026-12-10 10:00"
    assert rows["S81-COLUMNS"]["status"] == "dead"
    assert rows["S81-COLUMNS"]["last_post"] == "2026-12-07 16:01"


def test_successor_lanes_names(tmp_path):
    for n in ("A-1221", "A-1222", "A-X", "B-1222", "AB-1222"):
        _post(tmp_path, n, "2026-12-22 05:00")
    assert L.successor_lanes(str(tmp_path), "A") == ["A-1221", "A-1222"]
