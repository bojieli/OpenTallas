"""serdes_arm: CODEX-R arm4 plan / insert-script generators reproduce the arm4 files, the driver order, and the eco_loop opt-in wiring."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ARM = HERE / "serdes_arm"
FX = ARM / "fixtures"
sys.path.insert(0, str(ARM))
sys.path.insert(0, str(HERE))
import arm_plan as AP  # noqa: E402
import eco_loop as EL  # noqa: E402


def rows(path):
    import gzip
    op = gzip.open if str(path).endswith(".gz") else open
    with op(path, "rt") as f:
        return [ln.rstrip("\n").split("\t") for ln in f if ln.strip()]


def test_arm1_plan_is_the_codex_r_arm1_rule():
    r = AP.arm1_plan(FX / "ep_tt.tsv.gz", FX / "ep_ff.tsv.gz")
    kinds = [x[0] for x in r]
    assert kinds.count("CK") == 4 and len(r) == 2101        # arm1/plan.tsv of CODEX-R: 4 clock rows + 2097 data rows (the guarded replan adds 2 clock rows)
    ck = {x[1]: x[3] for x in r if x[0] == "CK"}
    # deficit -28 - (-111.04) = 83.04 ps -> the 86 ps rung HB4 + BUFx4 (arm4 later added one BUFx4 from the preview)
    assert ck["u_bound.u_core.u_enc.p_d[25]$_DFF_P_"] == "%s,%s" % (AP.HB, AP.BUF)
    for x in r:
        if x[0] == "D":
            assert x[2] == "D" and set(x[3].split(",")) == {AP.HB}


def test_guarded_plan_reproduces_arm4_plan_exactly():
    a1 = AP.arm1_plan(FX / "ep_tt.tsv.gz", FX / "ep_ff.tsv.gz")
    g = AP.guarded_plan(a1, AP.min_slack(FX / "routed_tt.tsv.gz", "slack_ps"), AP.min_slack(FX / "routed_ff.tsv.gz", "slack_ps"),
                        AP.min_slack(FX / "pred_tt.tsv", "slack_ps"), AP.min_slack(FX / "pred_ff.tsv", "slack_ps"))
    exp = rows(FX / "arm4_plan.tsv.gz")
    assert len(exp) == 3171 and [r[0] for r in exp].count("CK") == 6
    assert g == exp
    assert sum(len(r[3].split(",")) for r in g) == 7531      # sites.tsv of arm4 had 7531 lines


def test_insert_script_equals_the_arm4_insert_tcl():
    base = (HERE / "post_route_drv" / "capskew_eco_insert.tcl").read_text()
    assert AP.patch_sites(AP.patch_insert(base)) == (FX / "arm4_insert.tcl").read_text()


def test_libs_tcl_equals_arm4_libs_tcl():
    assert AP.libs_text(FX / "libraries_tt.json") == (FX / "arm4_libs.tcl").read_text()


def test_patch_refuses_a_changed_base_script():
    with pytest.raises(AssertionError):
        AP.patch_insert("proc nothing {} {}\n")


def test_check_sites_counts(tmp_path):
    (tmp_path / "s.tsv").write_text("a\t1\t2\tR0\nb\t1\t2\tR0\n")
    AP.check_sites([["CK", "i", "CLK", "X,Y"]], tmp_path / "s.tsv")
    with pytest.raises(AssertionError):
        AP.check_sites([["CK", "i", "CLK", "X"]], tmp_path / "s.tsv")


def test_driver_step_order_and_paths(tmp_path):
    import run as R
    ns = type("A", (), dict(kit=str(tmp_path / "kit"), base=str(tmp_path / "base"), first_signoff=str(tmp_path / "so"), out=str(tmp_path / "out"),
                            image="img", threads=12, rt=str(HERE.parent.parent)))()
    names = [s[1] for s in R.build_steps(ns)]
    assert names == ["plan1", "seat1", "hooks1", "insert1", "retained_spef", "preview_tt", "seed_tt", "preview_ff", "seed_ff",
                     "plan2", "seat2", "hooks2", "insert2", "grt", "route", "finish"]
    steps = {s[1]: s[2] for s in R.build_steps(ns)}
    assert "/out/insert.tcl" in steps["insert2"] and "E_IN=/in/5_2_route.odb" in steps["insert2"]
    assert "/out/seat.py" in steps["seat2"] and "-python" in steps["seat2"]
    assert "/out/route_changed.tcl" in steps["grt"] and "/out/route.tcl" in steps["route"]
    assert "--predict" in steps["preview_tt"] and steps["finish"][-2].endswith("r2") and steps["finish"][-1] == ns.first_signoff


def test_stock_flow_untouched_when_the_key_is_off(monkeypatch):
    monkeypatch.delenv("OT_SERDES_ARM", raising=False)
    assert not EL.serdes_arm_enabled()
    assert EL.serdes_arm_enabled({"OT_SERDES_ARM": "1"})
    src = (HERE / "eco_loop.py").read_text()
    assert "serdes_arm_enabled() and serdes_arm_case(base_rec)" in src


def test_serdes_arm_case():
    rec = lambda tt, hold, drc: {"checks": {"setup_tt": {"verdict": tt}, "hold_ff": {"verdict": hold}, "drc": {"verdict": "PASS" if not drc else "FAIL", "count": drc}}}  # noqa: E731
    assert EL.serdes_arm_case(rec("FAIL", "FAIL", 0)) and EL.serdes_arm_case(rec("PASS", "FAIL", 0))
    assert not EL.serdes_arm_case(rec("FAIL", "FAIL", 4)) and not EL.serdes_arm_case(rec("PASS", "PASS", 0))


def test_capskew_fallback_runs_the_arm_driver_only_with_the_key(tmp_path, monkeypatch):
    seen = []
    base_rec = {"inputs": {"odb": str(tmp_path / "base/5_2_route.odb")}, "checks": {"setup_tt": {"verdict": "FAIL"}, "hold_ff": {"verdict": "FAIL"},
                                                                                   "drc": {"verdict": "PASS", "count": 0}}}
    monkeypatch.delenv("OT_SERDES_ARM", raising=False)
    EL.capskew_fallback({}, tmp_path / "kit", tmp_path / "so/signoff.json", base_rec, tmp_path / "root", run=lambda c: seen.append(c) or 0)
    assert seen[-1][2].endswith("capskew_eco_run.py")
    monkeypatch.setenv("OT_SERDES_ARM", "1")
    EL.capskew_fallback({}, tmp_path / "kit", tmp_path / "so/signoff.json", base_rec, tmp_path / "root", run=lambda c: seen.append(c) or 0)
    assert seen[-1][2].endswith("serdes_arm/run.py") and "--first-signoff" in seen[-1]


def test_finish_script_keeps_the_merged_drc_modules():
    t = (ARM / "finish.sh").read_text()
    assert "docker_user" in t and "extract.py" in t and "signoff.py" in t
    assert "seed_signoff" in t and "sudo" not in t


def test_write_round_stages_the_router_guard(tmp_path):
    import gzip
    from types import SimpleNamespace

    import run as driver

    signoff = tmp_path / "signoff"
    for corner in ("tt", "ff"):
        (signoff / corner).mkdir(parents=True)
        with gzip.open(FX / f"ep_{corner}.tsv.gz", "rb") as source:
            (signoff / corner / f"ep_{corner}.tsv").write_bytes(source.read())
    (signoff / "tt/libraries.json").write_bytes((FX / "libraries_tt.json").read_bytes())
    (tmp_path / "ot_clock_taps.json").write_text('{"sinks": {"clk": 1}}')
    args = SimpleNamespace(first_signoff=signoff, out=tmp_path, base=tmp_path)
    round_dir = tmp_path / "r1"

    driver.write_round(args, round_dir, None)

    assert (round_dir / "eco_drt_guard.tcl").read_bytes() == (
        HERE / "post_route_drv/eco_drt_guard.tcl"
    ).read_bytes()
    assert "eco_drt_guard.tcl" in (round_dir / "route.tcl").read_text()
