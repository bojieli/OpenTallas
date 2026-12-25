"""a lane with an empty post file is not live because ot-run wrote automatic lines for it"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import live_lanes as L


def test_empty_post_file_is_jobs_only(tmp_path):
    posts = tmp_path / "posts"
    posts.mkdir()
    (posts / "EMPTY.md").write_text("")
    (posts / "REAL.md").write_text("- 2026-12-08 04:00 PST STATE did something\n")
    rows = [dict(lane="EMPTY", status="live", evidence=""), dict(lane="REAL", status="live", evidence=""), dict(lane="HB", status="live", evidence="")]
    L.mark_jobs_only(rows, str(posts), {"HB": "x"})
    assert [r["status"] for r in rows] == ["live-with-jobs", "live", "live"]
