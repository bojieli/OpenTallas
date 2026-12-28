"""SLICELAT-1227: unequal dn+up per hub fails; the padded plan passes."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as G  # noqa: E402
import schema  # noqa: E402


def _run(monkeypatch, tmp_path, cyc, ids=None):
    class Fake:
        def __init__(self, raw):
            self.min = {l["id"]: l.get("min_cycles", 0) for l in raw["lanes"]}

        def lane_latency(self, lid):
            return {"cycles": max(cyc[lid], self.min[lid])}

    monkeypatch.setattr(schema, "Plan", Fake)
    p = tmp_path / "p.json"
    p.write_text(json.dumps({"lanes": ids or [{"id": i} for i in cyc]}))
    return G.check_slicelat(str(p))


CYC = {"dn_s_a_L0": 5, "up_s_a_L0": 5, "dn_s_a_L1": 9, "up_s_a_L1": 5}


def test_unequal_round_trip_fails(monkeypatch, tmp_path):
    out = _run(monkeypatch, tmp_path, CYC)
    assert [l for l in out if l.startswith("FAIL SLICELAT s_a")]
    assert out[-1] == "LIST SLICELAT hubs 1 unequal 1"


def test_padded_up_lane_passes(monkeypatch, tmp_path):
    ids = [{"id": i} for i in CYC]
    ids[1]["min_cycles"] = 9
    out = _run(monkeypatch, tmp_path, CYC, ids)
    assert out == ["LIST SLICELAT hubs 1 unequal 0"]


def test_missing_partner_fails_and_unrelated_lanes_are_silent(monkeypatch, tmp_path):
    out = _run(monkeypatch, tmp_path, {**CYC, "dn_s_a_L1": 5, "up_s_a_L2": 5})
    assert "without a dn/up partner [2]" in out[0]
    assert _run(monkeypatch, tmp_path, {"L1": 3, "L2": 7}) == []
