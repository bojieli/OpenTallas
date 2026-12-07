"""ROUTE-RELEASE 12-06 (OWNER rule 9): a visual verdict never holds a route or a count unless its line names a route-fatal condition; family_hold 'events'."""
from pathlib import Path

import pytest

import kit_wave as KW

KIT = "epyc7:/k/gen/leaf"
REC = {"die": "s81", "item": "leaf", "attempt": 2, "event": "E", "kind": "type", "kit": KIT}
CFG = {"visual_gate": "signoff", "dies": {"s81": {"event": "E", "review_before_route": {"event": "E", "all_items": True, "required": True}}}}


def verdict(monkeypatch, tmp_path, tail):
    monkeypatch.delenv("OT_SIGNOFF_PROFILE", raising=False)
    monkeypatch.delenv("AP_REQUIRE_VIEWED_WAVE_ROUTE", raising=False)
    monkeypatch.setenv("HOME", str(tmp_path))
    p = Path(tmp_path) / "coord" / "lanes"
    p.mkdir(parents=True, exist_ok=True)
    (p / "GEOM-REVIEW.md").write_text(f"- 2026-12-06 18:00 PST GEOM VERDICT [X viewed] s81/leaf attempt_2: {tail}\n")
    KW._VISUAL_CACHE["mtime"] = None


def test_bad_for_reach_is_advisory(monkeypatch, tmp_path):
    verdict(monkeypatch, tmp_path, f"BAD kit={KIT} . 219 legs over 580 um.")
    assert not KW.required_route_review(CFG, REC)
    assert KW._route_hold_reason(CFG, dict(REC)) is None
    assert not KW.visual_reject_holds(REC, "BAD")


def test_route_fatal_bad_still_holds(monkeypatch, tmp_path):
    verdict(monkeypatch, tmp_path, f"BAD kit={KIT} . ROUTE-FATAL(inaccessible-pin): u_x/A has no access point.")
    assert "inaccessible-pin: u_x/A" in KW._route_hold_reason(CFG, dict(REC))
    assert KW.visual_reject_holds(REC, "BAD")


def test_strict_env_keeps_the_review(monkeypatch, tmp_path):
    verdict(monkeypatch, tmp_path, f"BAD kit={KIT} . reach")
    monkeypatch.setenv("AP_REQUIRE_VIEWED_WAVE_ROUTE", "1")
    assert KW.required_route_review(CFG, REC)


@pytest.mark.parametrize("event,held", [("old", True), ("corrected", False)])
def test_family_hold_events(event, held):
    cfg = {"dies": {"s81": {"event": event}},
           "family_hold": {"col": {"die": "s81", "match": ["col_h*"], "events": ["old"], "since": 1}}}

    class AP:
        AP_DIR = "/nonexistent"

        @staticmethod
        def log(msg):
            pass

    orig = KW._family_signed
    KW._family_signed = lambda *a: ""
    try:
        assert KW.family_hold_refused(AP, cfg, {}, "s81", "col_h9") is held
    finally:
        KW._family_signed = orig
