"""Pin-metal evidence for both stage-1 and stage-2 sign-off records."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import routed_tier as R  # noqa: E402

BASE = dict(generated="2026-12-08T17:52:06+00:00", pg_connectivity=dict(macros=4))
MPL = dict(macro_pin_landing=dict(checked=4, open_on_suspect=0))


def test_both_record_shapes_are_read():
    assert R.pin_metal_missing(dict(BASE, checks=dict(short_scan=MPL))) is None
    assert R.pin_metal_missing(dict(BASE, short_scan=MPL)) is None


def test_missing_result_is_still_refused():
    assert R.pin_metal_missing(dict(BASE, checks=dict(short_scan=dict(shorts=0))))
    assert R.pin_metal_missing(dict(BASE))



def test_stage2_uses_detailed_pin_metal_for_the_exported_database():
    odb = "a" * 64
    summary = dict(verdict="PASS", odb_sha256=odb, shorts=0)
    detail = dict(summary, **MPL)
    record = dict(BASE, checks=dict(short_scan=summary), short_scan=detail)

    assert R.pin_metal_missing(record, odb) is None
    assert R.pin_metal_missing(record, "b" * 64)
    assert R.pin_metal_missing(dict(record, short_scan=dict(detail, verdict="FAIL")), odb)
