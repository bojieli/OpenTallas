"""P-PRIVATE-CONT-VISUAL-REGATE: a private probe_only spec at or below grt skips the exact placement review with an automatic receipt;
route / finish / auto stay gated (also on a probe_only spec)"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import private_place_review as PPV  # noqa: E402

import pytest as _pytest


@_pytest.fixture(autouse=True)
def _strict_review_gate(monkeypatch):
    """these tests prove the review gate itself: it applies in stage 2/3 and under OT_STAGE1_STRICT (stage 1 is advisory, COORD 12-07)"""
    monkeypatch.setenv("OT_STAGE1_STRICT", "1")


SPEC = {"private": {"lane": "X"}, "kind": "type", "die": "qwen_compute", "item": "slw_fe_v1"}


@pytest.mark.parametrize("goal,probe,gated", [("grt", True, False), ("cts", True, False), ("grt", False, True), ("route", True, True),
                                              ("finish", True, True), ("auto", True, True), ("route", False, True), ("cts", False, False)])
def test_gate_matrix(goal, probe, gated):
    sp = dict(SPEC, **({"probe_only": True} if probe else {}))
    assert PPV.gated(sp, goal) is gated


def test_non_private_or_inactive_die_never_gated():
    assert PPV.gated(dict(SPEC, private=None), "route") is False
    assert PPV.gated(dict(SPEC, die="hbm"), "route") is False


def test_probe_receipt_bound_to_attempt_and_idempotent(tmp_path, capsys):
    out = tmp_path / "qwen_compute_slw_fe_v1_1129"
    out.mkdir()
    res = {"die": "qwen_compute", "item": "slw_fe_v1", "kit": "epyc8:/k", "stage_fp": {"place": "f" * 64},
           "visual_request": {"request_id": "r" * 64, "odb_sha256": "o" * 64}}
    assert PPV.gated(dict(SPEC, probe_only=True), "grt", out, res) is False
    doc = json.loads((out / PPV.PROBE_RECEIPT).read_text())
    assert doc["verdict"] == "PROBE-ONLY" and doc["attempt"] == out.name and doc["request_id"] == "r" * 64 and doc["stage_fingerprint"] == "f" * 64
    assert res["visual_review"].startswith("PROBE-ONLY")
    at = doc["at"]
    PPV.gated(dict(SPEC, probe_only=True), "grt", out, dict(res))
    assert json.loads((out / PPV.PROBE_RECEIPT).read_text())["at"] == at          # unchanged identity: not rewritten
    assert capsys.readouterr().out.count("KW_PRIVATE_VISUAL PROBE-ONLY") == 1


def test_probe_only_must_be_true_not_truthy():
    assert PPV.gated(dict(SPEC, probe_only="yes"), "grt") is True


def test_held_placement_ok_strict_condition():
    import kit_wave as KW
    req = {"spec_sha256": "s", "kit": "k"}
    good = {"stage": "visual_review", "verdict": "WAIT-VISUAL", "visual_request": req, "kit": "k", "goal": "route"}
    assert KW.held_placement_ok(good, req, "s")
    assert not KW.held_placement_ok(dict(good, stage="chain_probe"), req, "s")
    assert not KW.held_placement_ok(good, req, "other")


def test_resume_after_stage_rewrite_is_advisory_not_refused():
    import kit_wave as KW
    req = {"spec_sha256": "s", "kit": "k"}
    rec = {"stage": "chain_probe", "verdict": "WAIT-VISUAL", "visual_request": req, "kit": "k", "goal": "route"}
    refuse, note = KW.private_resume_gate(rec, req, "s", strict=False)
    assert not refuse and "advisory" in note
    assert KW.private_resume_gate(rec, req, "s", strict=True)[0]
    assert KW.private_resume_gate(dict(rec, kit=""), req, "s", strict=False)[0]
    assert KW.private_resume_gate(dict(rec, goal="place"), req, "s", strict=False)[0]
    assert KW.private_resume_gate(dict(rec, stage="visual_review"), req, "s", strict=True) == (False, "")


def test_takeover_requires_viewed_exact_receipt_and_allows_place_probe(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_STAGE1_STRICT", raising=False)
    monkeypatch.setenv(PPV.VIEWED_ROUTE_ENV, "1")
    assert PPV.gated(SPEC, "route")
    result = dict(die=SPEC["die"], item=SPEC["item"])
    assert PPV.gated(dict(SPEC, probe_only=True), "grt", tmp_path, result)
    assert not (tmp_path / PPV.PROBE_RECEIPT).exists()
    assert not PPV.gated(SPEC, "place")
    req = dict.fromkeys(PPV.IDENTITY, "exact")
    req.update(schema=PPV.REQUEST_SCHEMA, die=SPEC["die"])
    good = dict(req, schema=PPV.REVIEW_SCHEMA, verdict="GOOD", image_sha256={"layout.png": "0" * 64})
    for reviewer, result in (("AUTO-VISUAL-REVIEW measured placement", ""),
                             ("CODEX-PLACEMENT-AGENT exact images viewed", ""),
                             ("OWNER-X viewed layout and density", "GOOD")):
        PPV.write(tmp_path / PPV.REVIEW, dict(good, reviewer=reviewer))
        assert PPV.verdict(tmp_path, req) == result
