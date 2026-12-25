"""RESTART-CTS-1129: private-spec --restart-at cts reuses an already-reviewed placed DB and carries its GOOD exact placement
review, so A/B arms that differ only after place share one placement (PILOT-TOOLPLACE C-PLACE-NONDETERMINISM)."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402
import private_place_review as PPV  # noqa: E402

FP, ODB = "a" * 64, "b" * 64


def _req(attempt, kit, odb_sha=ODB, fp=FP, hub=""):
    doc = {"schema": PPV.REQUEST_SCHEMA, "die": "s81_head", "item": "hd_lep0N_w", "attempt": attempt, "kit": kit,
           "stage_fingerprint": fp, "odb": "run/results/asap7/hd/base/3_place.odb", "odb_sha256": odb_sha, "review_hub": hub}
    doc["request_id"] = hashlib.sha256(json.dumps(doc, sort_keys=True).encode()).hexdigest()
    return doc


def _good(req):
    return {"schema": PPV.REVIEW_SCHEMA, "verdict": "GOOD", "image_sha256": {"place.png": "c" * 64},
            **{k: req[k] for k in PPV.IDENTITY}}


def _source(tmp, verdict="RUNNING", review=True):
    d = tmp / "src"
    d.mkdir()
    (d / "spec.json").write_text(json.dumps({"die": "s81_head", "item": "hd_lep0N_w", "kind": "type", "work": str(tmp / "w_src")}))
    (d / "result.json").write_text(json.dumps({"die": "s81_head", "item": "hd_lep0N_w", "verdict": verdict, "stage": "visual_review",
                                               "kit": "epyc7:/w_src/gen/hd_lep0N_w"}))
    req = _req("src", "epyc7:/w_src/gen/hd_lep0N_w")
    (d / PPV.REQUEST).write_text(json.dumps(req))
    if review:
        (d / PPV.REVIEW).write_text(json.dumps(_good(req) if review is True else review))
    return d, req


@pytest.fixture
def rs(monkeypatch):
    monkeypatch.setattr(KW, "resume_source", lambda AP, prev: {"allow_nochange": False, "attempt": Path(prev["dir"]).name,
                                                               "attempt_dir": prev["dir"], "candidates": []})


SP = {"die": "s81_head", "item": "hd_lep0N_w", "kind": "type"}


def test_cts_is_a_private_restart_stage():
    assert "cts" in KW.PRIVATE_RESTART_STAGES


def test_cts_accepts_a_non_terminal_source_with_a_good_review_and_carries_it(tmp_path, rs):
    d, req = _source(tmp_path)
    rf = KW.private_resume_request(None, dict(SP, work=str(tmp_path / "w_new")), d, "cts")
    assert rf["latest_start"] == "cts" and rf["allow_nochange"]
    assert rf["review_carry"]["request"]["request_id"] == req["request_id"] and rf["review_carry"]["dir"] == str(d.resolve())


@pytest.mark.parametrize("review", [None, "BAD"])
def test_cts_refuses_a_source_without_a_good_review(tmp_path, rs, review):
    d, req = _source(tmp_path, review=bool(review) and dict(_good(_req("src", "epyc7:/w_src/gen/hd_lep0N_w")), verdict="BAD"))
    with pytest.raises(ValueError, match="GOOD exact placement review"):
        KW.private_resume_request(None, dict(SP, work=str(tmp_path / "w_new")), d, "cts")


def test_place_restart_still_needs_a_terminal_source(tmp_path, rs):
    d, _ = _source(tmp_path)
    with pytest.raises(ValueError, match="no terminal verdict"):
        KW.private_resume_request(None, dict(SP, work=str(tmp_path / "w_new")), d, "place")


def test_carry_local_only_for_the_same_placement_bytes(tmp_path):
    d, sreq = _source(tmp_path)
    out = tmp_path / "new"
    out.mkdir()
    other = _req("new", "epyc8:/w_new/gen/hd_lep0N_w", odb_sha="d" * 64)
    assert PPV.carry(out, other, {"request": sreq, "dir": str(d)}) == "" and not (out / PPV.REVIEW).exists()
    same = _req("new", "epyc8:/w_new/gen/hd_lep0N_w")
    assert PPV.carry(out, same, {"request": sreq, "dir": str(d)}) == "GOOD"
    rec = json.loads((out / PPV.REVIEW).read_text())
    assert rec["attempt"] == "new" and rec["carried_from"]["request_id"] == sreq["request_id"]
    assert PPV.verdict(out, same) == "GOOD"


def test_carry_never_replaces_an_existing_review(tmp_path):
    d, sreq = _source(tmp_path)
    out = tmp_path / "new"
    out.mkdir()
    same = _req("new", "epyc8:/w_new/gen/hd_lep0N_w")
    (out / PPV.REVIEW).write_text(json.dumps(dict(_good(same), verdict="BAD")))
    assert PPV.carry(out, same, {"request": sreq, "dir": str(d)}) == "BAD"


def _index(home, *args):
    env = dict(os.environ, HOME=str(home))
    r = subprocess.run([sys.executable, "-I", "-c", PPV.INDEX, *args], capture_output=True, text=True, env=env, timeout=60)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


def test_hub_index_carry_matches_route_admission_fields(tmp_path):
    """the carried central review satisfies the same fields signoff_chain.current_review_allows checks at route admission"""
    sreq = _req("src", "epyc7:/w_src/gen/hd_lep0N_w", hub="intel2")
    nreq = _req("new", "epyc8:/w_new/gen/hd_lep0N_w", hub="intel2")
    _index(tmp_path, "write", sreq["request_id"], json.dumps(sreq))
    _index(tmp_path, "write", nreq["request_id"], json.dumps(nreq))
    (tmp_path / "coord/autopilot/private_visual_requests" / sreq["request_id"] / "visual_review.json").write_text(json.dumps(_good(sreq)))
    doc = _index(tmp_path, "carry", nreq["request_id"], json.dumps({"source": sreq["request_id"]}))
    assert doc["verdict"] == "GOOD" and doc["carried_from"]["request_id"] == sreq["request_id"]
    got = _index(tmp_path, "read", nreq["request_id"])
    assert all(got[k] == nreq[k] for k in ("die", "item", "attempt", "kit", "stage_fingerprint", "odb_sha256"))
    # a request whose placement differs gets nothing
    xreq = _req("x", "epyc9:/w_x/gen/hd_lep0N_w", odb_sha="e" * 64, hub="intel2")
    _index(tmp_path, "write", xreq["request_id"], json.dumps(xreq))
    assert _index(tmp_path, "carry", xreq["request_id"], json.dumps({"source": sreq["request_id"]})) == {}


def test_cts_restart_refuses_a_resume_that_would_place_again():
    sp = {"resume_from": {"latest_start": "cts", "attempt": "src"}}
    res = {"resume": {"why": "place input changed", "changed": ["place:PLACE_DENSITY"]}}
    assert KW.cts_restart_refusal(sp, "place", res) and res["verdict"] == "FAIL" and res["stage"] == "resume_cts_refused"
    assert "PLACE_DENSITY" in res["reason"]
    assert not KW.cts_restart_refusal(sp, "cts", {})
    assert not KW.cts_restart_refusal({"resume_from": {"latest_start": "place"}}, "", {})


def test_refusal_formats_structured_changed_entries():
    """RESTART-CTS-1129: the resume decision's `changed` entries are lists, not strings; the refusal must name them, not crash (t27 r27c 11-29)"""
    import kit_wave as KW
    res = dict(resume=dict(why="first changed step place", changed=[["place", "x.tcl"], "flow"]))
    assert KW.cts_restart_refusal(dict(resume_from=dict(latest_start="cts")), "place", res)
    assert res["verdict"] == "FAIL" and "x.tcl" in res["reason"] and "flow" in res["reason"]
