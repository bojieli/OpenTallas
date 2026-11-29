"""SHARED-GATES 11-29: the v4 plan-visual key (geometry only), the type in the key (1.20) and the UNSURE verdict (1.19)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as K  # noqa: E402
import plan_visual_review as PVR  # noqa: E402

PLAN = {"partition_types": {"t1": {"outline": [10, 20]}, "t2": {"outline": [10, 20]}}}


@pytest.fixture
def spec(tmp_path):
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(PLAN))
    sidecar = tmp_path / "sidecar.json"
    sidecar.write_text('{"x": 1}')
    return {"die": "s81", "item": "t1", "kind": "type", "plan": str(plan), "gen_host": "localhost", "hub": "localhost",
            "work": str(tmp_path / "kit"), "launch_plan_review_required": True, "src": "/old/tree", "src_manifest_hash": "b" * 64,
            "gen_args": ["--clock-landing", str(sidecar)], "gen_env": {"OT_FLOW_TAG": "previous"}}


def row(req, key, verdict):
    return "\t".join(("2026-11-29", req["die"], req["item"], req[key], verdict, "/scratch/l.png", "a" * 64, "reviewer", "viewed")) + "\n"


def test_rendering_twice_gives_the_same_form(spec):
    a, b = PVR.request(spec), PVR.request(spec)
    assert a == b and a["form_v4_sha256"] and PVR.SHA.fullmatch(a["form_v4_sha256"])


def test_v4_ignores_rt_tools_manifest_attempt_and_host_but_not_geometry(spec, tmp_path, monkeypatch):
    monkeypatch.setattr(PVR, "v3_tool_digest", lambda: "a" * 64)
    base = PVR.request(spec)
    monkeypatch.setattr(PVR, "v3_tool_digest", lambda: "f" * 64)            # a later rt: renderer / checker sources differ
    later = PVR.request(dict(spec, src_manifest_hash="c" * 64, work="/other/attempt_9", gen_env={"OT_FLOW_TAG": "next"}))
    assert later["form_v4_sha256"] == base["form_v4_sha256"]                 # the receipt still matches the kit's own request
    assert later["form_v3_sha256"] != base["form_v3_sha256"]                 # while the v3 key moved with the rt (the reported hold)
    assert later["form_sha256"] != base["form_sha256"]                       # and the legacy key with the sealed manifest
    moved = dict(spec, gen_env={"OT_STAGEBAL": "move"})
    assert PVR.request(moved)["form_v4_sha256"] != base["form_v4_sha256"]    # a geometry input is a different form
    Path(spec["plan"]).write_text(json.dumps({"partition_types": {"t1": {"outline": [11, 20]}, "t2": {"outline": [10, 20]}}}))
    assert PVR.request(spec)["form_v4_sha256"] != base["form_v4_sha256"]


def test_receipt_survives_an_rt_move_through_the_v4_key(spec, tmp_path, monkeypatch):
    req = PVR.request(spec)
    ledger = row(req, "form_v4_sha256", "GOOD")
    monkeypatch.setattr(PVR, "v3_tool_digest", lambda: "e" * 64)
    retry = dict(spec, src_manifest_hash="d" * 64)
    assert K.plan_visual_refusal(retry, tmp_path, "localhost", ledger=ledger) == ""


def test_verdict_is_keyed_on_form_and_type(spec):
    """1.20: one form shared by two types: t1's BAD never holds t2 (the verdict row carries the type)."""
    t1 = PVR.request(spec)
    t2 = PVR.request(dict(spec, item="t2"))
    assert t1["form_sha256"] == t2["form_sha256"] or t1["form_v4_sha256"] != t2["form_v4_sha256"]
    bad = row(t1, "form_sha256", "BAD") + row(t1, "form_v4_sha256", "BAD")
    assert PVR.verdict(bad, t1) == "BAD"
    assert PVR.verdict(bad, t2) is None
    t2_forced = dict(t2, form_sha256=t1["form_sha256"], form_v4_sha256=t1["form_v4_sha256"])
    assert PVR.verdict(bad, t2_forced) is None                               # even with every key equal, the type column decides
    good = row(t2_forced, "form_sha256", "GOOD")
    assert PVR.verdict(bad + good, t1) == "BAD" and PVR.verdict(bad + good, t2) == "GOOD"


def test_unsure_admits_probe_through_only(spec, tmp_path):
    def unsure_for(sp):
        return row(PVR.request(sp), "form_v4_sha256", "UNSURE")
    req = PVR.request(spec)
    assert PVR.verdict(unsure_for(spec), req) == "UNSURE"
    assert "UNSURE fresh plan image" in K.plan_visual_refusal(spec, tmp_path, "localhost", ledger=unsure_for(spec))   # a sign-off / wave spec waits
    probe = dict(spec, gen_env=dict(spec["gen_env"], OT_PROBE_THROUGH="1"))
    assert K.plan_visual_refusal(probe, tmp_path, "localhost", ledger=unsure_for(probe)) == ""
    cts = dict(spec, private={"lane": "x"}, goal="cts")
    assert K.plan_visual_refusal(cts, tmp_path, "localhost", ledger=unsure_for(cts)) == ""
    route = dict(spec, private={"lane": "x"}, goal="route")
    assert "UNSURE" in K.plan_visual_refusal(route, tmp_path, "localhost", ledger=unsure_for(route))
    bad = unsure_for(probe) + row(PVR.request(probe), "form_v4_sha256", "BAD")
    assert "BAD fresh" in K.plan_visual_refusal(probe, tmp_path, "localhost", ledger=bad)      # a later BAD still holds a probe


def test_cli_accepts_unsure(spec, tmp_path, monkeypatch):
    img = tmp_path / "r.png"
    img.write_bytes(PVR.PNG + b"x" * 16)
    request = tmp_path / "req.json"
    request.write_text(json.dumps(PVR.request(spec)))
    coord = tmp_path / "coord"
    (coord / "lanes").mkdir(parents=True)
    monkeypatch.setattr(sys, "argv", ["pvr", str(request), "--image", str(img), "--verdict", "UNSURE", "--reviewer", "R",
                                      "--finding", "proxies only", "--coord", str(coord)])
    PVR.main()
    text = (coord / PVR.LEDGER).read_text()
    assert PVR.verdict(text, PVR.request(spec)) == "UNSURE" and "form_v4" not in text
    assert len([l for l in text.splitlines() if "UNSURE" in l]) >= 2         # one line per key, v4 among them
