import pytest
import rows_kv_m9_grant as G


def plan():
    return {"die": {"layer_budget": {"partition_signal_max": "M7"}},
            "partitions": [{"type": t} for t in ("kv3_hg", "kv3_hg_v1", "kv3_hgi", "kv3_pv_v2")]}


def test_two_lanes_merge_into_one_list():
    p = plan()
    G.apply(p, [r"^kv3_hg(_|$)"], "clk.guide")
    r = G.apply(p, [r"^kv3_pv"], "clk.guide")
    assert r["added"] == ["kv3_pv_v2"]
    assert p["die"]["layer_budget"]["type_m9_grant"] == {"enable": True, "guide": "clk.guide",
                                                         "types": ["kv3_hg", "kv3_hg_v1", "kv3_pv_v2"]}


def test_refusals():
    with pytest.raises(SystemExit):
        G.apply(plan(), [r"^kv3_hg"], None)
    with pytest.raises(SystemExit):
        G.apply(plan(), [r"^nothing"], "clk.guide")
    p = plan()
    G.apply(p, [r"^kv3_hg"], "a.guide")
    with pytest.raises(SystemExit):
        G.apply(p, [r"^kv3_pv"], "b.guide")


def test_provisional_guide_row_records_the_die_reservation(tmp_path, monkeypatch):
    """OWNER 12-06 "1 yes": the row writes the provisional guide, grants the types and records PG / clock / reset"""
    import json
    from pathlib import Path
    import m9_provisional_guide as PG
    src = Path(G.__file__).parent / "examples/tiny_plan.json"
    raw = json.loads(src.read_text())
    tn = sorted(q["type"] for q in raw["partitions"])[0]
    raw.setdefault("die", {}).setdefault("layer_budget", {"partition_signal_max": "M7"})
    pin = tmp_path / "in.json"
    pin.write_text(json.dumps(raw))
    monkeypatch.setattr(PG, "tap_ports", lambda P, t: [("clk", 10.0, 20.0)])
    monkeypatch.setattr(PG, "reset_boxes", lambda P, rx, half=0.54, wires=None: ({}, 0))
    assert G.main([str(pin), str(tmp_path / "out.json"), str(tmp_path / "rep.json"), "--types", f"^{tn}$",
                   "--provisional-guide", "m9_PROVISIONAL.guide", "--plan-dir", str(tmp_path)]) == 0
    out = json.loads((tmp_path / "out.json").read_text())["die"]["layer_budget"]["type_m9_grant"]
    rep = json.loads((tmp_path / "rep.json").read_text())
    assert out["guide"] == "m9_PROVISIONAL.guide" and out["types"] == [tn] and "PROVISIONAL" in out["note"]
    assert (tmp_path / "m9_PROVISIONAL.guide").is_file() and rep["reservation"]["provisional"] is True
    assert rep["reservation"]["lock"]["state"].startswith("PENDING") and rep["reservation"]["reset"]["state"] == "PROVISIONAL"
    with pytest.raises(SystemExit):
        G.main([str(pin), str(tmp_path / "o2.json"), str(tmp_path / "r2.json"), "--types", f"^{tn}$", "--provisional-guide", "x.guide"])
