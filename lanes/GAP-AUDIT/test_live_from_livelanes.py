"""LIVE-ROSTER 12-16: the live roster answers "is there an owner I must not duplicate?", so it must include every lane whose status says
it has running jobs -- `live-with-jobs` -- whether or not that lane has posted recently.

The old selector kept only `status == "live"` with a post under 3 h.  Measured on the hub 12-16: that dropped all 27 `live-with-jobs`
lanes and 6 more the producer had judged live, leaving 32 of 65; 8 BLOCKERS rows read fix_running=no while naming a `live-with-jobs`
owner, and replacement lanes were spawned against owners that were building at that moment.

    python3 -m pytest -q lanes/GAP-AUDIT/test_live_from_livelanes.py
"""
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import live_from_livelanes as L  # noqa: E402

COLS = ("lane", "die", "classes", "agent", "last_post", "status", "integrator", "evidence")
OLD = "2026-12-07 09:21"          # 9 days before the measurement: far outside any post window
NEW = "2026-12-16 06:45"


def row(lane, status, last_post=NEW, **kw):
    return dict(dict.fromkeys(COLS, ""), lane=lane, status=status, last_post=last_post, **kw)


def test_a_live_with_jobs_lane_with_no_recent_post_is_in_the_roster():
    """THE defect: the status exists to say "a unit of this lane is running and it has not stamped a post", which is precisely the owner
    a replacement lane must not be stood up against."""
    rows = [row("KV-OVF-hg", "live-with-jobs", OLD, evidence="automatic job lines only: no stamped post by the lane"),
            row("MERGED-DRC", "live-with-jobs", OLD, evidence="running unit or container, last post 2026-12-07 09:21")]
    assert L.select(rows) == ["KV-OVF-hg", "MERGED-DRC"]


def test_a_live_lane_is_in_the_roster_whatever_its_post_age():
    """`live` also arrives from the heartbeat and die-integrator paths, where the post is days old (QC-PUB, 12-16)."""
    assert L.select([row("QC-PUB", "live", "2026-12-09 04:40", evidence="post 2026-12-09 04:40")]) == ["QC-PUB"]
    assert L.select([row("KV-LANE", "live", NEW)]) == ["KV-LANE"]


def test_the_status_list_is_an_allow_list_not_a_prefix_match():
    """A future `live-*` status must be added deliberately; idle and dead never belong in the roster."""
    assert L.LIVE_STATUSES == ("live", "live-with-jobs")
    rows = [row("A", "live"), row("B", "live-with-jobs"), row("C", "idle"), row("D", "dead"),
            row("E", "live-but-stale"), row("F", "")]
    assert L.select(rows) == ["A", "B"]          # not C/D (not live) and NOT E (a prefix match would have let it in)


def test_whitespace_and_missing_lane_names_do_not_break_the_roster():
    assert L.select([row("A", " live "), row("B", "live-with-jobs\t".strip()), row("", "live")]) == ["A", "B"]


def test_the_roster_is_sorted_and_deduplicated():
    assert L.select([row("B", "live"), row("A", "live-with-jobs"), row("A", "live")]) == ["A", "B"]


# ----------------------------------------------------------------- the fail-safes, which must survive

def kit(tmp_path, rows, mtime_age_h=0.0, extra=None):
    (tmp_path / "GAP-AUDIT").mkdir(parents=True, exist_ok=True)
    src = tmp_path / "LIVE-LANES.tsv"
    src.write_text("\t".join(COLS) + "\n" + "\n".join("\t".join(r[c] for c in COLS) for r in rows) + "\n")
    if mtime_age_h:
        t = time.time() - mtime_age_h * 3600
        import os
        os.utime(src, (t, t))
    if extra is not None:
        (tmp_path / "GAP-AUDIT" / "live_lanes_extra.txt").write_text(extra)
    return tmp_path / "GAP-AUDIT"


def run(gapdir, monkeypatch):
    """main() with __file__ relocated into the fixture"""
    monkeypatch.setattr(L, "__file__", str(gapdir / "live_from_livelanes.py"))
    return L.main()


def test_an_empty_source_keeps_the_old_roster(tmp_path, monkeypatch):
    g = kit(tmp_path, [row("A", "idle"), row("B", "dead")])
    (g / "live_lanes.txt").write_text("# old\nKEEP-ME\n")
    with pytest.raises(SystemExit) as e:
        run(g, monkeypatch)
    assert "kept" in str(e.value) and "no live lane" in str(e.value)
    assert "KEEP-ME" in (g / "live_lanes.txt").read_text()      # never overwritten with an empty roster


def test_an_unreadable_source_keeps_the_old_roster(tmp_path, monkeypatch):
    g = tmp_path / "GAP-AUDIT"
    g.mkdir(parents=True)
    (g / "live_lanes.txt").write_text("# old\nKEEP-ME\n")
    with pytest.raises(SystemExit) as e:
        run(g, monkeypatch)                                     # no LIVE-LANES.tsv at all
    assert "kept" in str(e.value)
    assert "KEEP-ME" in (g / "live_lanes.txt").read_text()


def test_a_stale_table_keeps_the_old_roster_instead_of_rewriting_it(tmp_path, monkeypatch):
    """The source is regenerated hourly; a table far older than that means the refresher stopped.  This replaces the old per-row
    post window: staleness is a property of the TABLE, measured on the table, not of any lane's post."""
    # 6 h is pinned as a literal: the source is regenerated hourly by bin/live_lanes_refresh.sh, so the threshold is a property of that
    # schedule, not a tunable.  Deriving the fixture's age from the constant would let a widened threshold hide the guard.
    assert L.MAX_TABLE_AGE_H == 6.0
    g = kit(tmp_path, [row("A", "live")], mtime_age_h=7.0)
    (g / "live_lanes.txt").write_text("# old\nKEEP-ME\n")
    with pytest.raises(SystemExit) as e:
        run(g, monkeypatch)
    assert "kept" in str(e.value) and "refresh has stopped" in str(e.value)
    assert "KEEP-ME" in (g / "live_lanes.txt").read_text()


def test_a_fresh_table_is_written_and_extra_lanes_union_in(tmp_path, monkeypatch):
    g = kit(tmp_path, [row("A", "live"), row("B", "live-with-jobs", OLD)], extra="# hand-added\nZ-EXTRA\n")
    run(g, monkeypatch)
    got = [l for l in (g / "live_lanes.txt").read_text().splitlines() if l and not l.startswith("#")]
    assert got == ["A", "B", "Z-EXTRA"]
    assert "live or live-with-jobs" in (g / "live_lanes.txt").read_text().splitlines()[0]
