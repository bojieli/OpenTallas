"""GATE-HOLES 12-05 negative control on the hub counter copy."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_hourly as C  # noqa: E402
import merged_drc_gate as G  # noqa: E402

load = lambda name: C


def row_state(tmp_path, listing, row):
    """why the unified counter (index_row_states) does not count this one INDEX row, or None"""
    head = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"
    (tmp_path / "lanes").mkdir(exist_ok=True)
    idx = tmp_path / "i.json"
    idx.write_text(json.dumps(dict(listing, agidock_index_tsv=head + "\n" + "\t".join(row))))
    saved = dict(vars(C)), C.merged_drc_gate.load_passed
    C.COORD, C.STATE, C.HOME = tmp_path, tmp_path, tmp_path
    C.revoked_odb_shas = lambda coord: set()
    C.index_record_counts = lambda listing, row: True
    if (tmp_path / "pass").exists():
        C.merged_drc_gate.load_passed = lambda path: {"odsha", "odbA"}
    try:
        return [why for _, why in C.index_row_states(idx)][0]
    finally:
        C.merged_drc_gate.load_passed = saved[1]
        for k in ("COORD", "STATE", "HOME", "revoked_odb_shas", "index_record_counts"):
            setattr(C, k, saved[0][k])


MISSING = "merged-layout DRC pass missing (latest verdict of this database)"

OLD = "2026-11-29T00:00:00+00:00"
REC = dict(generated=OLD, corners=dict(tt=dict(macro_libs=["/k/ot_nhb_zh_tt.lib"])), checks=dict(merged_gds_drc=dict(verdict="NOT RUN")))
ROW = ["s81", "wing", "t", "short-id", "", "", "1", "odbA", "", "meta", "RTX-FULL-AGI-META", "AUTO-EXPORT R-MINIMAL (record verdict NOT SIGNED)"]


def test_open_record_never_counts_without_a_pass(tmp_path):
    assert G.mgd_needed(REC)
    assert not G.mgd_needed(dict(REC, checks=dict(merged_gds_drc=dict(verdict="PASS"))))
    listing = dict(agidock_signoffs=dict(meta=REC))
    assert row_state(tmp_path, listing, ROW) == MISSING
    (tmp_path / "pass").write_text("")
    assert row_state(tmp_path, listing, ROW) is None


def test_row_with_no_readable_record_is_not_counted(tmp_path):
    assert row_state(tmp_path, dict(agidock_record_blobs={"other": ""}), ROW) == "no readable sign-off record"
    assert row_state(tmp_path, {}, ROW[:11] + ["x TIER-ROUTED[a] NOT signed off"]) == "stage-1 routed export of a NOT SIGNED record"
