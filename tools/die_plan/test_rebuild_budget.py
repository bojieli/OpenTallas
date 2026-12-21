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
    p = SimpleNamespace(name="chip", raw={"id": 1}, types={"part": t}, layer_budget={"partition_signal_max": "M7"}, die={"period_ps": 833},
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
    (k / "config.mk").write_text("export DIE_AREA = 0 0 130 85\nexport IO_CONSTRAINTS = /work/io.tcl\n")
    t["clock"]["landing_contract"] = json.loads((k / "landing_contract.json").read_text())
    ctx = {"hold_in_min_ports_ps": {"bus": 30, "rx": 80}, "ring_clock_ports": ["fclk_in"]}
    (k / "sdc_lint.json").write_text(json.dumps(ctx))
    monkeypatch.setattr(R.sdc_lint, "_io_hold_ctx", lambda *a: ctx)
    monkeypatch.setattr(R.G, "ring_writer_clocks", lambda *a: ["fclk_in"])
    monkeypatch.setattr(R.G, "core_tap_ff_sdc", lambda *a: "")
    monkeypatch.setattr(R.G, "edge_clock_latency_tcl", lambda *a: "")
    (k / "io_hold.tcl").write_text("held")
    (k / "io.tcl").write_text("place_pin -pin_name clk -layer M7 -location {2 4} -pin_size {0.032 0.768}\n"
                              "place_pin -pin_name fclk_in -layer M7 -location {80 1} -pin_size {0.032 0.768}\n")
    (k / "constraint.sdc").write_text("create_clock -period 833 [get_ports {clk fclk_in}]\n")
    golden = (k / "constraint.sdc").read_text() + "set_input_delay -min 80 -clock fclk_in [get_ports rx]\n"
    (k / "constraint.sdc").write_text(golden)
    monkeypatch.setattr(R.G, "sdc", lambda *a: golden)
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
    ("constraint.sdc", "-min 80", "-min 70"),
    ("sdc_lint.json", "bus", "stale"), ("sdc_lint.json", "80", "1"),
    ("config.mk", "io.tcl", "backup.tcl"), ("budget.json", "a" * 64, "bad"),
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


@pytest.mark.parametrize("case", ["missing", "wrong_layer", "inactive", "duplicate", "alias",
                                  "landing", "stale_access", "conflict", "extra_ff"])
def test_fail_closed(translated, monkeypatch, case):
    k = translated
    p = R.S.Plan()
    io = k / "io.tcl"
    txt = io.read_text()
    if case == "missing":
        (k / "sdc_lint.json").unlink()
    elif case == "wrong_layer":
        p.layer_budget["partition_signal_max"] = "M8"
    elif case == "inactive":
        (k / "backup.tcl").write_text(txt)
        io.write_text("")
    elif case == "duplicate":
        (k / "backup.tcl").write_text(txt)
    elif case == "alias":
        io.write_text(txt.replace("-pin_name clk ", "-pin_name clk[0] "))
    elif case == "landing":
        p.types["part"]["clock"]["landing_contract"]["pins"][0]["xy_um"] = [70, 1]
    elif case == "stale_access":
        p.types["part"]["hard_cores"] = [dict(inst="i", clock_entry_access=dict(pin="CK", xy_um=[2, 4]))]
        b = json.loads((k / "budget.json").read_text())
        b["clock"]["core_taps"] = [dict(port="clk", inst="i", pin="CK", early_ps=1, insertion_ps=2,
                                        early_ff_ps=1, insertion_ff_ps=2, clock_entry_access=dict(pin="CK", xy_um=[1, 4]))]
        (k / "budget.json").write_text(json.dumps(b))
        monkeypatch.setattr(R.G, "core_tap_rows", lambda *a: [("clk", "i", "CK", 1, 2)])
    elif case == "conflict":
        with (k / "config.mk").open("a") as f:
            f.write("override IO_CONSTRAINTS := /work/old.tcl\n")
    elif case == "extra_ff":
        (k / "core_taps_ff.sdc").write_text("set_clock_latency 1 clk\n")
    before = (k / "budget.json").read_bytes()
    with pytest.raises(ValueError):
        R.refresh(k, k / "kit_plan.json", "part")
    assert before == (k / "budget.json").read_bytes()


def test_copy_drops_only_partition_receipts(translated, tmp_path):
    import dsdv_rebuild_kit as D
    k = translated
    receipts = ["io_hold_parent.json", "signoff.json", "kit_signoff_bind_q.json", "pg_macro_reach_place.json.2",
                "route_done", "stage1.early", "pg_rail_check.json", "pg_pin_check.tsv", "face_guard_odb.json", "pin_audit.json", "preflight.json"]
    for file in receipts:
        (k / file).write_text("stale")
    for dirname in ("stage1_20261221_110709_4242", "signoff_20261221_110808_4900"):
        (k / dirname).mkdir()
        (k / dirname / "signoff.json").write_text("stale")
        receipts.append(dirname)
    (k / "macros").mkdir()
    (k / "macros/signoff.json").write_text("input")
    out = tmp_path / "refresh"
    stripped = []
    D.copy_kit(k, out, stripped=stripped, refresh_budget_geometry=True)
    assert set(receipts) <= set(stripped)
    assert all(not (out / f).exists() for f in receipts)
    assert (out / "macros/signoff.json").read_text() == "input"
    report = R.refresh(out, out / "kit_plan.json", "part")
    policy = R.IO.kit_policy(dict(kit=out, sdc_lint_ctx=out / "sdc_lint.json"))
    assert policy["input_ports"] == ["bus", "rx"]
    assert policy["plan_sha256"] == report["parent_hold"]["required"]


def test_integer_digest_refused(translated):
    k = translated
    b = json.loads((k / "budget.json").read_text())
    b["io_hold"]["plan_sha256"] = int("2" * 64)
    (k / "budget.json").write_text(json.dumps(b))
    with pytest.raises(ValueError, match="proof inputs"):
        R.refresh(k, k / "kit_plan.json", "part")


def test_nominal_landing_uses_generated_snap(translated):
    k = translated
    p = R.S.Plan()
    c = p.types["part"]["clock"]
    c["landing_contract"]["pins"][0]["xy_um"] = [79.99, 1]
    c["edge_clocks"] = [dict(port="fclk_in", tap_um=[79.99, 1])]
    assert R.G.landing_contract_metadata(p, "part") == json.loads((k / "landing_contract.json").read_text())
    assert R.refresh(k, k / "kit_plan.json", "part")["clocks"] == 2
