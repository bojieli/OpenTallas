"""CORETAPMEAN (C-CORE-TAP-MEAN-STALE 11-29): the S81 c1x_C t8 case -- tap row u_c.u_xf.u_f.clk says 356.92 ps (view xfin_signed_1104) while the
core lib points to xfin_signed_1126sgn (signed TT mean 354.73, FF 288.83): the PRE class flags it, the ops re-base it, and the re-based plan passes."""
import json
import sys
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coretap_mean as CM  # noqa: E402
import apply_ops as AO  # noqa: E402

OLD_OWNER = "parent_budget pin_register_mean physical/die_plan/s81/cores/views/xfin_signed_1104/ot_s81dv_norm_finish/insertion.json"
LIB = "physical/die_plan/s81/cores/views/xfin_signed_1126sgn/ot_s81dv_norm_finish/ot_s81dv_norm_finish_tt.lib"


def raw_plan(tt=356.92, ff=291.63):
    row = {"budget_owner": OLD_OWNER, "insertion_ff_ps": ff, "insertion_ps": tt, "kind": "core", "name": "u_c.u_xf.u_f.clk", "xy": [1.0, 2.0]}
    return {"partition_types": {"dsdv_slice_c1x_C__t8": {"clock": {"taps": [{"kind": "grid", "name": "g0"}, row]},
                                                         "hard_cores": [{"inst": "u_c.u_xf.u_f", "lib": LIB, "module": "ot_s81dv_norm_finish"}]}}}


def fake_setup(raw, mean_contract=True, load_error=None):
    t = raw["partition_types"]["dsdv_slice_c1x_C__t8"]
    P = types.SimpleNamespace(types=raw["partition_types"])
    row = t["clock"]["taps"][1]

    def tap_rows(P_, tn, pending=None):
        return [("clk_c7", "u_c.u_xf.u_f", "clk", 106.92, row["insertion_ps"])]

    def load(core, root, require_signed, plan_type=None):
        if load_error:
            raise RuntimeError(load_error)
        return {"clk": {"corners": {"tt": {"mean_ps": 354.73}, "ff": {"mean_ps": 288.83}}}}
    G = types.SimpleNamespace(core_mean_contract_options=lambda P_, tn: {"mean_contract": mean_contract},
                              content_physical_identity=lambda c: (c["inst"],), core_tap_rows=tap_rows)
    CC = types.SimpleNamespace(load=load)
    return lambda plan, tree: (raw, P, G, CC, "/tree")


def test_stale_tap_is_flagged_with_the_view_mean(monkeypatch):
    raw = raw_plan()
    monkeypatch.setattr(CM, "_setup", fake_setup(raw))
    f = CM.findings("plan.json", "/tree")
    assert any(x.startswith("FAIL CORETAPMEAN dsdv_slice_c1x_C__t8") and "356.92" in x and "354.73" in x and "xfin_signed_1126sgn" in x for x in f), f
    assert any(x.startswith("WARN CORETAPMEAN") and "291.63" in x and "288.83" in x for x in f), f      # FF is a WARN: gen compares TT only


def test_matching_tap_and_legacy_types_pass(monkeypatch):
    monkeypatch.setattr(CM, "_setup", fake_setup(raw_plan(tt=354.73, ff=288.83)))
    assert CM.findings("plan.json", "/tree") == []
    monkeypatch.setattr(CM, "_setup", fake_setup(raw_plan(), mean_contract=False))                  # legacy path: the generator does not enforce it
    assert CM.findings("plan.json", "/tree") == []


def test_unmeasured_view_is_listed_not_passed(monkeypatch):
    monkeypatch.setattr(CM, "_setup", fake_setup(raw_plan(), load_error="multiple clock pins need measured per-pin means (ck_k)"))
    f = CM.findings("plan.json", "/tree")
    assert f and f[0].startswith("LIST CORETAPMEAN") and "ck_k" in f[0] and not any(x.startswith("FAIL") for x in f)


def test_ops_rebase_the_tap_and_the_rebased_plan_passes(monkeypatch, tmp_path):
    raw = raw_plan()
    monkeypatch.setattr(CM, "_setup", fake_setup(raw))
    out = tmp_path / "ops.json"
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    assert CM.ops(str(plan), "/tree", str(out)) == (1, 3)
    o = json.loads(out.read_text())["ops"]
    assert {x["path"].rsplit("/", 1)[1]: x["value"] for x in o} == {
        "insertion_ps": 354.73, "insertion_ff_ps": 288.83,
        "budget_owner": "parent_budget pin_register_mean physical/die_plan/s81/cores/views/xfin_signed_1126sgn/ot_s81dv_norm_finish/insertion.json"}
    applied, _skipped, _stale_n, stale = AO.apply(raw, o)
    assert applied == 3 and not stale
    monkeypatch.setattr(CM, "_setup", fake_setup(raw))
    assert CM.findings("plan.json", "/tree") == []


def test_registered_in_plan_gate_pre():
    src = (Path(__file__).resolve().parent / "plan_gate_pre.py").read_text()
    assert '"CORETAPMEAN"' in src and "coretap_mean" in src
