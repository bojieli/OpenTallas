"""EXPORT-GATE 12-12 (proposal, not pushed): an UNREAD database (no pin-sweep size, no DB-OUTLINE row) no longer passes the outline gate unseen when the
cited record's own short-scan die size is on the tally row."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import routed_tier as RT
import tally_marks as TM

OUT = ({("S81", "u1"): (100.0, 200.0)}, {"a" * 64: (100.0, 200.0), "b" * 64: (150.0, 200.0)}, [])


def row(sha, scan="", unit="u1"):
    return dict(die="S81", unit=unit, odb_sha256=sha, scan_die_um=scan, stage1="yes")


def test_a_known_database_size_decides_as_before():
    assert TM.outline_said(RT, OUT, row("a" * 64)) == ""
    assert TM.outline_said(RT, OUT, row("b" * 64)).startswith("MISMATCH")


def test_unread_database_with_own_scan_size_is_judged_by_it():
    assert TM.outline_said(RT, OUT, row("c" * 64, "100x200")) == ""                       # own size equals the plan: fits
    assert TM.outline_said(RT, OUT, row("c" * 64, "1546.56x1373.76")).startswith("MISMATCH")


def test_no_size_anywhere_stays_unread_not_a_mismatch():
    assert TM.outline_said(RT, OUT, row("c" * 64)) == "UNREAD"
    assert TM.outline_said(RT, OUT, row("c" * 64, "garbage")) == "UNREAD"


def test_unit_without_a_plan_slot_is_never_judged():
    assert TM.outline_said(RT, OUT, row("c" * 64, "1x1", unit="no_slot")) == ""


def test_classify_record_carries_the_scan_size():
    assert RT._scan_size_text({"checks": {"short_scan": {"die_um": [1546.56, 1373.76]}}}) == "1546.56x1373.76"
    assert RT._scan_size_text({"short_scan": {"die_um": [10, 20]}}) == "10x20"
    assert RT._scan_size_text({}) == "" and RT._scan_size_text(None) == ""


def _minimal_outline(**changes):
    scan = dict(odb_sha256="c" * 64, verdict="PASS", shorts=0, short_pairs=0)
    return dict(checks=dict(short_scan=scan), short_scan={**scan, "die_um": [100, 200], **changes})


def _gate(rec):
    result = dict(die="s81", element="u1", odb_sha256="c" * 64, routed=True)
    RT.drop_wrong_outline(result, rec, OUT)
    return result


def test_minimal_record_recovers_same_database_outline_in_both_readers():
    rec = _minimal_outline()
    assert _gate(rec)["routed"]
    assert RT._scan_size_text(rec, "c" * 64) == "100x200"
    mismatch = _gate(_minimal_outline(die_um=[150, 200]))
    assert mismatch["routed"] and mismatch["outline_owed"].startswith("MISMATCH")


def test_minimal_record_rejects_unbound_conflicting_or_malformed_detail():
    for changes in (dict(odb_sha256="b" * 64), dict(odb_sha256=None), dict(verdict="FAIL"),
                    dict(shorts=1), dict(short_pairs=1), dict(die_um=[100]), dict(die_um=[100, float("nan")]),
                    dict(die_um="12"), dict(die_um=[-1, 200])):
        rec = _minimal_outline(**changes)
        assert not _gate(rec)["routed"]
        assert RT._scan_size_text(rec, "c" * 64) == ""
    for changes in (dict(odb_sha256="a" * 64), dict(odb_sha256=None), dict(verdict="FAIL"), dict(shorts=1)):
        rec = _minimal_outline()
        rec["checks"]["short_scan"].update(changes)
        assert not _gate(rec)["routed"]
    assert RT._scan_size_text(_minimal_outline(), "") == ""


def test_explicit_checks_geometry_stays_authoritative():
    rec = _minimal_outline()
    rec["checks"]["short_scan"]["die_um"] = [150, 200]
    assert _gate(rec)["outline_owed"].startswith("MISMATCH")
    assert RT._scan_size_text(rec, "c" * 64) == "150x200"
