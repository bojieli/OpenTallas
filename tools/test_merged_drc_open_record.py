"""GATE-HOLES 12-05 negative control on the hub counter copy."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_hourly as C  # noqa: E402
import merged_drc_gate as G  # noqa: E402

OLD = "2026-11-29T00:00:00+00:00"
REC = dict(generated=OLD, corners=dict(tt=dict(macro_libs=["/k/ot_nhb_zh_tt.lib"])), checks=dict(merged_gds_drc=dict(verdict="NOT RUN")))
ROW = ["s81", "wing", "t", "short-id", "", "", "1", "odbA", "", "meta", "RTX-FULL-AGI-META", "AUTO-EXPORT R-MINIMAL (record verdict NOT SIGNED)"]


def test_open_record_never_counts_without_a_pass():
    assert G.mgd_needed(REC)
    assert not G.mgd_needed(dict(REC, checks=dict(merged_gds_drc=dict(verdict="PASS"))))
    listing = dict(agidock_signoffs=dict(meta=REC))
    assert C.merged_drc_pending(listing, ROW, set())
    assert not C.merged_drc_pending(listing, ROW, {"odbA"})


def test_unread_not_signed_row_waits_for_its_record():
    assert C.merged_drc_pending({}, ROW, set())
    assert not C.merged_drc_pending({}, ROW[:11] + ["explorer"], set())
