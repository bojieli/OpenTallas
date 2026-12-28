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
            # lane xx_<hub>_L<k> runs between a part of type T_<hub> and the leaf type LEAF_<hub>
            self.lanes = {i: {"ports": [i]} for i in self.min}
            hub = {i: i.split("_", 1)[-1].rsplit("_L", 1)[0] for i in self.min}
            self.ports = {i: {"src": {"part": "h_" + hub[i]}, "dst": {"part": "leaf_" + hub[i]}} for i in self.min}
            self.parts = {p: {"type": ("HUB_" if p.startswith("h_") else "LEAF_") + p.split("_", 1)[1]}
                          for d in self.ports.values() for p in (d["src"]["part"], d["dst"]["part"])}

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


def test_types_scope_keeps_only_the_hubs_of_the_judged_types(monkeypatch, tmp_path):
    cyc = {}
    for h in "abcdefghij":          # ten unequal hubs: two beyond the listing cap
        cyc.update({f"dn_{h}_L0": 5, f"up_{h}_L0": 5, f"dn_{h}_L1": 9, f"up_{h}_L1": 5})
    out = _run(monkeypatch, tmp_path, cyc)
    names = {p + h for p in ("HUB_", "LEAF_") for h in "abcdefghij"} | {"SVC"}

    def fails(scope):
        return [x for x in G.scope_lines(out, scope, names) if x.startswith("FAIL")]

    assert fails({"SVC"}) == []
    assert len(fails({"LEAF_b"})) == 1 and " b:" in fails({"LEAF_b"})[0]
    assert len(fails({"HUB_j"})) == 1 and "more unequal hubs (j" in fails({"HUB_j"})[0]
    assert len(fails(names)) == 10
