import json
import sys
from argparse import Namespace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_align_bind as B  # noqa: E402
import die_trial as DT  # noqa: E402

PLAN = {"clock": {"landing_network": {"data_cycles_per_crossing": "count_aligned", "count_aligned_cycles": {"p": 3}}}}
SIDE = {"count_aligned": {"ports": {"p": {"sched_lat": 3}}}}
TOP = {"count_straps": {"instances": {"a": {"values": {"strap_ca_k_x": 7}}}}}


def _args(tmp_path, side=SIDE, top=TOP, **kw):
    f = {}
    for n, v in (("plan", PLAN), ("side", side), ("top", top)):
        f[n] = tmp_path / (n + ".json")
        f[n].write_text(json.dumps(v))
    d = dict(plan=str(f["plan"]), die_cells="cells.json", solve_sidecar=str(f["side"]), top_straps=str(f["top"]),
             strap_check_waive=None)
    d.update(kw)
    return Namespace(**d)


def test_kit1_without_die_cells_is_not_gated(tmp_path):
    assert DT.strap_sidecar_gate(_args(tmp_path, die_cells=None)) == {}


def test_agree_passes_and_records(tmp_path, monkeypatch):
    monkeypatch.setattr(B, "strap_ties", lambda ca, plan: {"instances": {"a": {"values": {"strap_ca_k_x": 7}}}})
    g = DT.strap_sidecar_gate(_args(tmp_path))
    assert "stop" not in g and g["record"]["status"] == "PASS" and g["record"]["instances"] == 1


def test_disagree_stops_kit(tmp_path, monkeypatch):
    monkeypatch.setattr(B, "strap_ties", lambda ca, plan: {"instances": {"a": {"values": {"strap_ca_k_x": 8}}}})
    g = DT.strap_sidecar_gate(_args(tmp_path))
    assert "stop" in g and g["record"]["status"] == "FAIL"


def test_missing_inputs_stop_and_waiver_is_recorded(tmp_path):
    assert "stop" in DT.strap_sidecar_gate(_args(tmp_path, solve_sidecar=None))
    g = DT.strap_sidecar_gate(_args(tmp_path, solve_sidecar=None, strap_check_waive="S81 has no HEAD top"))
    assert g == {"record": {"status": "WAIVED", "reason": "S81 has no HEAD top"}}


def test_not_count_aligned_is_not_gated(tmp_path):
    a = _args(tmp_path)
    p = json.loads(Path(a.plan).read_text())
    p["clock"]["landing_network"]["data_cycles_per_crossing"] = "ring"
    Path(a.plan).write_text(json.dumps(p))
    assert DT.strap_sidecar_gate(a) == {}


# ---- cycle-only / plan-only differences, tool rc, and the kit's main() path (PR-REVIEW 12-22) ----
import strap_sidecar_agree as G  # noqa: E402


def _same_straps(monkeypatch):
    monkeypatch.setattr(B, "strap_ties", lambda ca, plan: {"instances": {"a": {"values": {"strap_ca_k_x": 7}}}})


def test_cycle_only_difference_stops_gate_and_tool(tmp_path, monkeypatch):
    _same_straps(monkeypatch)
    side = {"count_aligned": {"ports": {"p": {"sched_lat": 4}}}}          # straps equal, cycles 4 vs plan 3
    g = DT.strap_sidecar_gate(_args(tmp_path, side=side))
    assert "stop" in g and g["record"]["status"] == "FAIL" and g["record"]["cycle_diffs"] == 1 and g["record"]["instance_diffs"] == 0
    f = {k: tmp_path / (k + ".json") for k in ("s", "p", "t")}
    for k, v in (("s", side), ("p", PLAN), ("t", TOP)):
        f[k].write_text(json.dumps(v))
    assert G.main(["--sidecar", str(f["s"]), "--plan", str(f["p"]), "--top", str(f["t"])]) == 1


def test_plan_only_port_is_a_difference(tmp_path, monkeypatch):
    _same_straps(monkeypatch)
    plan = json.loads(json.dumps(PLAN))
    plan["clock"]["landing_network"]["count_aligned_cycles"]["q"] = 2     # port in the plan, not in the sidecar
    r = G.check(SIDE, plan, TOP)
    assert r["cycle_diffs"] == [dict(port="q", plan=2, sidecar=None)]


def _main_kit(tmp_path, monkeypatch, side=SIDE, waive=None, extra=()):
    import die_owned
    calls = []
    monkeypatch.setattr(die_owned, "load_die_cells", lambda p: [])
    meta = {k: {} for k in ("die", "parts", "types", "closed_views", "hard_cores", "clock_tree", "grt", "psm", "sta")}

    def fake_write_kit(plan, out, *a, **k):
        calls.append(out)
        Path(out).mkdir(parents=True, exist_ok=True)
        (Path(out) / "kit.json").write_text(json.dumps(meta))
        return dict(meta)
    monkeypatch.setattr(DT, "write_kit", fake_write_kit)
    a = _args(tmp_path, side=side)
    out = tmp_path / "kit"
    argv = ["kit", a.plan, "--out", str(out), "--die-cells", "cells.json", "--solve-sidecar", a.solve_sidecar,
            "--top-straps", a.top_straps, *extra]
    if waive:
        argv = ["kit", a.plan, "--out", str(out), "--die-cells", "cells.json", "--strap-check-waive", waive]
    return DT.main(argv), calls, out


def test_main_stops_kit_on_difference_and_writes_nothing(tmp_path, monkeypatch):
    _same_straps(monkeypatch)
    rc, calls, out = _main_kit(tmp_path, monkeypatch, side={"count_aligned": {"ports": {"p": {"sched_lat": 4}}}})
    assert rc == 2 and calls == [] and not (out / "kit.json").exists()


def test_main_pass_writes_record_into_kit_json(tmp_path, monkeypatch):
    _same_straps(monkeypatch)
    rc, calls, out = _main_kit(tmp_path, monkeypatch)
    assert rc in (None, 0) and len(calls) == 1
    rec = json.loads((out / "kit.json").read_text())["strap_sidecar_check"]
    assert rec["status"] == "PASS" and rec["instances"] == 1 and rec["ports"] == 1


def test_main_waiver_reason_is_recorded(tmp_path, monkeypatch):
    rc, calls, out = _main_kit(tmp_path, monkeypatch, waive="no HEAD top for this die")
    assert rc in (None, 0) and len(calls) == 1
    assert json.loads((out / "kit.json").read_text())["strap_sidecar_check"] == dict(status="WAIVED", reason="no HEAD top for this die")
