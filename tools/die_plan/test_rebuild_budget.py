"""Checks for an existing partition whose explicit taps were translated."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import master_slice as MS
import rebuild_budget as R


@pytest.fixture
def translated(tmp_path, monkeypatch):
    k = tmp_path / "part"
    k.mkdir()
    t = dict(module="mod", outline_um=[130, 85], clock=dict(tap_um=[2, 4], tap_mode="explicit"))
    p = SimpleNamespace(name="chip", raw={"id": 1}, types={"part": t}, die={"period_ps": 833},
                        clock={"insertion_ps": 250, "insertion_tol_ps": 40})
    b = dict(schema="opentallas.die_plan.partition_budget.v1", type="part", module="mod", die="chip",
             period_ps=833, pins=0, signal_max="M7", outline_um=[100, 85],
             io_hold=dict(mode="sender_min", requires_parent=True, plan_sha256="a" * 64),
             clock=dict(sink_taps=[], taps=[dict(name="clk", xy=[1, 4])],
                        taps_snapped=[dict(name="clk", xy=[1, 4])], core_taps=[],
                        insertion_ps=450, insertion_ff_ps=364.5, parent_early_tap_ps=200,
                        common_latency_ps=250, insertion_tol_ps=40,
                        edge_clocks=[dict(name="fclk_in", xy=[50, 1], period_mult=1)]))
    for n, data in {"pins": [], "budget": b, "kit_plan": p.raw, "landing_contract": {
            "pins": [dict(kind="clock", dir="in", layer="M7", name="fclk_in", xy_um=[80, 1])]}}.items():
        (k / (n + ".json")).write_text(json.dumps(data))
    (k / "config.mk").write_text("export DIE_AREA = 0 0 130 85\n")
    (k / "io_hold.tcl").write_text("held")
    (k / "io.tcl").write_text("place_pin -pin_name clk -layer M7 -location {2 4} -pin_size {0.032 0.768}\n"
                              "place_pin -pin_name fclk_in -layer M7 -location {80 1} -pin_size {0.032 0.768}\n")
    (k / "constraint.sdc").write_text("create_clock -period 833 [get_ports {clk fclk_in}]\n")
    monkeypatch.setattr(MS, "on_track", lambda *a: True)
    monkeypatch.setattr(R.S, "Plan", lambda *a: p)
    monkeypatch.setattr(R.S, "load", lambda *a: p.raw)
    monkeypatch.setattr(R.G.T, "report", lambda *a: {"taps": [dict(name="clk", xy=[2, 4])]})
    monkeypatch.setattr(R.S, "tap_pitch", lambda *a: 20)
    monkeypatch.setattr(R.G, "insertion_binding", lambda *a: dict(tt=450, ff=364.5, early_tap_ps=200))
    monkeypatch.setattr(R.G, "core_tap_rows", lambda *a: [])
    monkeypatch.setattr(R.G, "budget_tap_rows", lambda *a: (1, [dict(name="clk", xy=[2, 4])]))
    monkeypatch.setattr(R.G, "clock_tap_pin_metadata", lambda *a: [dict(name="clk", xy=[2, 4])])
    monkeypatch.setattr(R.G, "edge_clock_pins", lambda *a: [("fclk_in", 80, 1, 1)])
    monkeypatch.setattr(R.G, "io_hold_mode", lambda *a: "sender_min")
    monkeypatch.setattr(R.G, "io_hold_tcl", lambda *a: "held")
    return k


def test_translated(translated):
    k = translated
    b = k / "budget.json"
    assert R.KC._partition_clock_pin_geometry(k, json.loads(b.read_text()))[0]
    report = R.refresh(k, k / "kit_plan.json", "part")
    assert report["clocks"] == 2
    assert not R.KC._partition_clock_pin_geometry(k, json.loads(b.read_text()))[0]
    result = json.loads(b.read_text())
    assert result["outline_um"] == [130, 85]
    assert result["io_hold"]["requires_parent"]
    assert result["io_hold"]["plan_sha256"] == R.IO.plan_digest({"id": 1})
    assert R.refresh(k, k / "kit_plan.json", "part")["after"] == report["after"]


@pytest.mark.parametrize("file,old,new", [
    ("config.mk", "130", "100"), ("io.tcl", "80", "50"), ("io.tcl", "M7", "M6"),
    ("landing_contract.json", "80", "50"), ("io_hold.tcl", "held", "mismatch"),
    ("budget.json", "sender_min", "plan_demand"), ("budget.json", '"period_mult": 1', '"period_mult": 2'),
    ("budget.json", "fclk_in", "other"), ("budget.json", "450", "440"), ("budget.json", "833", "999"),
])
def test_refuses_without_modifying_budget(translated, file, old, new):
    k = translated
    f = k / file
    assert old in f.read_text()
    f.write_text(f.read_text().replace(old, new))
    b = k / "budget.json"
    before = b.read_bytes()
    with pytest.raises(ValueError):
        R.refresh(k, k / "kit_plan.json", "part")
    assert b.read_bytes() == before


def test_changed_parent_plan(translated, tmp_path):
    other = tmp_path / "parent.json"
    other.write_text('{"id":2}')
    with pytest.raises(ValueError, match="staged plan"):
        R.refresh(translated, other, "part")


def test_reuse_refused(translated, tmp_path, monkeypatch):
    import dsdv_rebuild_kit as D
    monkeypatch.setattr(D, "pick_driver", lambda *a: (None, None))
    with pytest.raises(ValueError, match="fresh physical run"):
        D.rebuild(translated, tmp_path / "new", translated / "kit_plan.json", keep_run=True,
                  refresh_budget_geometry=True)
    assert not (tmp_path / "new").exists()
