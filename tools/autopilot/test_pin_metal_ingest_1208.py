"""a new record of a macro unit without the pin-metal result is not counted as routed"""
import routed_tier as R


def rec(macros, when, landing="absent"):
    ss = {"verdict": "PASS"}
    if landing != "absent":
        ss["macro_pin_landing"] = landing
    return {"generated": when, "pg_connectivity": {"macros": macros}, "short_scan": ss}


def test_new_macro_record_needs_the_result():
    assert R.pin_metal_missing(rec("5", "2026-12-08T15:00:00+00:00"))
    assert R.pin_metal_missing(rec("5", "2026-12-08T15:00:00+00:00", None))
    assert R.pin_metal_missing(rec("5", "2026-12-08T15:00:00+00:00", {"open_on_suspect": 0})) is None


def test_old_and_macro_free_records_are_untouched():
    assert R.pin_metal_missing(rec("5", "2026-12-08T04:01:31+00:00")) is None
    assert R.pin_metal_missing(rec("0", "2026-12-08T15:00:00+00:00")) is None
