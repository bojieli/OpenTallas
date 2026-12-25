"""BLK-S81-GRTOVF 11-29: stale congestion-N.rpt of GRT attempt 1 and residual overflow inside FLOW-GRT-RESID are not congestion failures."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import noprog_watchdog as nw


def rpt(d, n, ovf, mtime):
    p = d / f"congestion-{n}.rpt"
    p.write_text(f"violation type: Vertical congestion\n capacity:3 usage:4 congestion:{ovf}\n")
    os.utime(p, (mtime, mtime))


def test_earlier_attempt_reports_are_dropped(tmp_path):
    for n, v in ((5, 90000), (10, 5000), (25, 604), (50, 8)):     # attempt 1
        rpt(tmp_path, n, v, 1000 + n)
    rpt(tmp_path, 5, 103756, 5000)                                # attempt 2 rewrites rounds 5 and 10
    rpt(tmp_path, 10, 5398, 5600)
    assert nw.grt_rounds(str(tmp_path)) == [(5, 103756), (10, 5398)]


def test_one_attempt_is_unchanged(tmp_path):
    for n, v in ((5, 300), (10, 100), (15, 8)):
        rpt(tmp_path, n, v, 1000 + n)
    assert nw.grt_rounds(str(tmp_path)) == [(5, 300), (10, 100), (15, 8)]


def test_residual_range():
    assert nw.grt_resid_range([(45, 4), (50, 8)])
    assert nw.grt_resid_range([(50, 500)])
    assert not nw.grt_resid_range([(10, 5398)])
    assert not nw.grt_resid_range([])
