"""the tier report never changes the SIGN-RATE row or the headline (TIER-ROUTED 12-06)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_hourly as CH


def test_rate_row_and_headline_carry_no_tier_figures():
    cache = {"generated": 0, "plans": {"a": {"die": "s81", "signed_designs": {"x": 1}, "signed_types": {}}}}
    row = CH.rate_row(cache, "2026-12-06 10:00")
    assert row == "2026-12-06 10:00 1 s81=1 head=0 qc=0 kv=0 hbm=0 any=1 auto"
    assert "routed" not in row and "routed" not in CH.headline(row)


def test_tier_report_failure_is_silent_and_writes_nothing(tmp_path):
    (tmp_path / "lanes").mkdir()
    assert CH.tier_report(tmp_path / "missing.json", "2026-12-06 10:00", coord=tmp_path) is None
