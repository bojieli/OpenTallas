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
