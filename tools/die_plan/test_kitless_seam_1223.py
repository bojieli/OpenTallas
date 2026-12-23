"""SEAM-HOLD 12-23 (TOOLFIX, COORD): kitless writes seam_hold_ps (and says where it came from) when it writes the record's hold overlay, so the lint
no longer reports 'seam hold contract ... != seam None ps'.  The value is -out_min - in_min of the RECORD's overlay (lep_pair 44c8f27e422f and
dsdv_idx_tx_n32: in_min -40, out_min 0, tol 40 = 40 ps); it must equal the die plan's declared seam where a plan is given; a wrong SDC still goes red."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import kitless as K  # noqa: E402
import schema  # noqa: E402
import sdc_lint  # noqa: E402
from test_sdc_lint import TINY, _errs  # noqa: E402


def rec(in_min=-40.0, out_min=0.0):
    o = "applied vclk in_min %g out_min %g" % (in_min, out_min)
    return {"policy": {"period_ps": 833.0, "uncertainty_setup_ps": 0.0, "uncertainty_hold_ps": 25.0, "insertion_bound": {"tt": 250.0, "ff": 202.5, "tol": 40.0}},
            "corners": {"tt": {"clock_ports": ["ck"], "inputs": ["a"], "outputs": ["b"], "overlay": o}, "ff": {"overlay": o}}}


def plan_file(tmp_path, clock):
    p = tmp_path / "plan.json"
    p.write_text(json.dumps({"clock": clock}))
    return p


def test_record_value_without_a_plan_is_written_and_labelled():
    c = K.synth_sdc_lint(rec())
    assert c["seam_hold_ps"] == 40.0 and c["hold_in_min_ps"] == -40.0 and c["hold_out_min_ps"] == 0.0
    assert "NOT cross-checked" in c["seam_hold_source"]
    assert K.synth_sdc_lint(rec(-110.0, 0.0))["seam_hold_ps"] == 110.0                  # not a constant: it follows the record's two halves
    assert K.synth_sdc_lint(rec(-90.0, -20.0))["seam_hold_ps"] == 110.0


def test_plan_value_equal_is_accepted_and_named(tmp_path):
    c = K.synth_sdc_lint(rec(), plan=plan_file(tmp_path, {"insertion_tol_ps": 40.0}), unit="lep")          # legacy plan: seam = tol - 0
    assert c["seam_hold_ps"] == 40.0 and "equal to the plan seam 40 ps" in c["seam_hold_source"] and "legacy" in c["seam_hold_source"]
    sh = {"seam_hold": {"sender_ps": 0.0, "seam_ps": 110.0, "per_type_ps": {"lep": 40.0}}}
    c = K.synth_sdc_lint(rec(), plan=plan_file(tmp_path, sh), unit="lep")                             # declared per type
    assert c["seam_hold_ps"] == 40.0
    assert K.synth_sdc_lint(rec(-110.0, 0.0), plan=plan_file(tmp_path, sh), unit="other")["seam_hold_ps"] == 110.0


def test_plan_value_different_refuses(tmp_path):
    with pytest.raises(K.KitlessError, match="declares 110 ps"):
        K.synth_sdc_lint(rec(), plan=plan_file(tmp_path, {"seam_hold": {"sender_ps": 0.0, "seam_ps": 110.0}}), unit="lep")
    with pytest.raises(K.KitlessError, match="declares 40 ps"):
        K.synth_sdc_lint(rec(-110.0, 0.0), plan=plan_file(tmp_path, {"insertion_tol_ps": 40.0}), unit="lep")


def tiny_kit():
    P = schema.Plan(TINY)
    tn = next(t for t in P.types if not P.types[t].get("hard") and any(p["type"] == t for p in P.parts.values()))
    return gen_phys.sdc(P, tn, gen_phys.type_pins(P, tn)), sdc_lint.kit_context(P, tn)


def test_the_lint_with_the_written_context_passes_and_a_35_ps_sdc_goes_red():
    txt, ctx = tiny_kit()
    c = K.synth_sdc_lint(rec())
    kit = dict(ctx, hold_in_min_ps=c["hold_in_min_ps"], hold_out_min_ps=c["hold_out_min_ps"], seam_hold_ps=c["seam_hold_ps"], seam_hold_source=c["seam_hold_source"])
    assert _errs(txt, kit) == []
    assert any("seam" in e for e in _errs(txt, dict(kit, seam_hold_ps=None)))                       # the reported failure, without the key
    bad = txt.replace("-min -40.0000", "-min -35.0000")
    assert bad != txt and any("min input delay -35" in e for e in _errs(bad, kit))               # the SDC's own value is still compared with the record's
    assert any("seam" in e for e in _errs(txt, dict(kit, seam_hold_ps=30.0)))                    # a wrong contract value still goes red


def build(tmp_path, plan=None, overlay="applied vclk in_min -40 out_min 0"):
    import test_kitless as TK
    tmp_path.mkdir(parents=True, exist_ok=True)
    odb, sha, exp, don, mac = TK.world(tmp_path)
    sj = exp / "qwen_compute" / ("%s__ax_%s" % (TK.UNIT, sha[:10])) / "signoff.json"
    r = json.loads(sj.read_text())
    for c in ("tt", "ff"):
        r["corners"][c]["overlay"] = overlay
    sj.write_text(json.dumps(r))
    res = K.build_kit(TK.UNIT, odb, sha, tmp_path / "kit", [exp / "qwen_compute"], [don.parent], [mac], plan=plan)
    return res, json.loads((Path(res["kit"]) / "sdc_lint.json").read_text())


def test_build_kit_passes_the_plan_and_the_unit_through(tmp_path):
    """the plan cross-check reaches synth_sdc_lint through build_kit (a dropped plan / unit would leave this red)"""
    plan = plan_file(tmp_path, {"seam_hold": {"sender_ps": 0.0, "seam_ps": 110.0}})
    with pytest.raises(K.KitlessError, match="declares 110 ps"):
        build(tmp_path / "a", plan)
    eq = plan_file(tmp_path, {"seam_hold": {"sender_ps": 0.0, "seam_ps": 110.0, "per_type_ps": {"sle_su_x__cl0": 40.0}}})        # the unit is the per-type key
    res, lint = build(tmp_path / "b", eq)
    assert lint["seam_hold_ps"] == 40.0 and "equal to the plan seam 40 ps" in lint["seam_hold_source"]
    assert res["sources"]["seam_hold_ps"] == lint["seam_hold_source"]                       # the run's record says where the value came from


def test_build_kit_without_a_plan_says_not_cross_checked_in_its_record(tmp_path):
    res, lint = build(tmp_path)
    assert lint["seam_hold_ps"] == 40.0 and "NOT cross-checked" in lint["seam_hold_source"]
    assert "NOT cross-checked" in res["sources"]["seam_hold_ps"]
    kj = json.loads((Path(res["kit"]) / "KITLESS.json").read_text())
    assert "NOT cross-checked" in kj["sources"]["seam_hold_ps"]
