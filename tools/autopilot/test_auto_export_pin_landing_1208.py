"""R24 12-08: ingest refuses a macro database whose record has no macro pin landing census (an older kit sign-off copy)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import auto_export as AE  # noqa: E402

H = "a" * 64


def rec(macros, landing):
    ss = dict(verdict="PASS", shorts=0, odb_sha256=H)
    if landing is not None:
        ss["macro_pin_landing"] = landing
    return dict(checks=dict(drc=dict(count=0, source="5_2_route.json"), short_scan=ss), inputs=dict(odb_sha256=H),
                pg_connectivity=dict(verdict="PASS", macros=macros))


def test_macro_database_needs_the_landing_census():
    assert not AE.routed_tier_pass(rec(84, None))
    assert AE.routed_tier_pass(rec(84, dict(checked=1, open_on_suspect=0, first=[])))


def test_a_database_without_macros_is_unchanged():
    assert AE.routed_tier_pass(rec(0, None))
