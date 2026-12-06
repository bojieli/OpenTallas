"""FABLE-FLOW-0247 2.2: an exact-kit AUTO-VISUAL-REVIEW ISSUES-ACCEPT counts as viewed in the advisory-only case; a takeover's strict
viewed-route review and the route / signoff gate modes still need a human view"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402

REC = {"die": "s81", "item": "col_a", "attempt": 3, "kit": "epyc8:/k/col_a", "started": 1000.0}
KEY = ("s81", "col_a", 3, "epyc8:/k/col_a")


def _cache(monkeypatch, auto=None, auto_ts=1200, viewed=None):
    monkeypatch.setattr(KW, "visual_verdicts", lambda: {})
    monkeypatch.setitem(KW._VISUAL_CACHE, "auto", {KEY: auto} if auto else {})
    monkeypatch.setitem(KW._VISUAL_CACHE, "auto_ts", {KEY: auto_ts})
    monkeypatch.setitem(KW._VISUAL_CACHE, "viewed", {KEY: viewed} if viewed else {})
    monkeypatch.setitem(KW._VISUAL_CACHE, "viewed_ts", {KEY: 1200})


def _mode(monkeypatch, mode, stops_off=False):
    monkeypatch.setattr(KW, "visual_gate_mode", lambda cfg: mode)
    monkeypatch.setattr(KW.FG, "stops_off_die", lambda cfg, die: stops_off)
    monkeypatch.delenv("AP_REQUIRE_VIEWED_WAVE_ROUTE", raising=False)


def test_auto_accept_counts_when_advisory(monkeypatch):
    _cache(monkeypatch, "ISSUES-ACCEPT")
    _mode(monkeypatch, "advisory")
    assert KW.auto_review_counts_as_viewed({}, REC) is True
    _mode(monkeypatch, "route", stops_off=True)
    assert KW.auto_review_counts_as_viewed({}, REC) is True


def test_not_counted_in_route_or_signoff_or_strict(monkeypatch):
    _cache(monkeypatch, "ISSUES-ACCEPT")
    for mode in ("route", "signoff"):
        _mode(monkeypatch, mode)
        assert KW.auto_review_counts_as_viewed({}, REC) is False
    _mode(monkeypatch, "advisory")
    monkeypatch.setenv("AP_REQUIRE_VIEWED_WAVE_ROUTE", "1")
    assert KW.auto_review_counts_as_viewed({}, REC) is False


def test_older_auto_line_or_other_verdict_not_counted(monkeypatch):
    _mode(monkeypatch, "advisory")
    _cache(monkeypatch, "ISSUES-ACCEPT", auto_ts=900)          # reviewed before this build started (a reused kit path)
    assert KW.auto_review_counts_as_viewed({}, REC) is False
    _cache(monkeypatch, None)
    assert KW.auto_review_counts_as_viewed({}, REC) is False


def test_viewed_index_unchanged(monkeypatch):
    _cache(monkeypatch, "ISSUES-ACCEPT", viewed="GOOD")
    assert KW.exact_kit_visual_verdict(REC, viewed_only=True) == "GOOD"


def test_punctuated_exact_bad_holds_after_later_automatic_acceptance(monkeypatch, tmp_path):
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    ledger = tmp_path / "coord" / "lanes" / "GEOM-REVIEW.md"
    ledger.parent.mkdir(parents=True)
    ledger.write_text(
        "- 2026-12-06 14:17 PST GEOM VERDICT [QC-OWNER viewed exact native 3_place] "
        "s81/col_a attempt_3 current: BAD. kit=epyc8:/k/col_a. Cross corridor is over capacity.\n"
        "- 2026-12-06 14:19 PST GEOM VERDICT [AUTO-VISUAL-REVIEW viewed summary] "
        "s81/col_a attempt_3: ISSUES-ACCEPT kit=epyc8:/k/col_a . placement legal.\n"
    )
    monkeypatch.setattr(KW, "required_route_review", lambda *a: True)
    _mode(monkeypatch, "advisory")
    assert KW.exact_kit_visual_verdict(REC, viewed_only=True) == "BAD"
    assert KW.exact_kit_visual_verdict(REC) == "BAD"
    assert KW.required_route_hold({}, REC).startswith("WAIT-FORM")
    import auto_visual_review as review
    assert review.lane_verdict(ledger.read_text(), REC["kit"], REC["started"])[0] == "BAD"
