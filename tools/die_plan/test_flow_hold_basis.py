"""FLOW 2026-10-25: per-corner insertion binding (METHODOLOGY ruling 9.7 / BRIEFING decision 5e), the RCX-calibrated RC
basis and the F4 leaf-affinity CTS default as kit-generation defaults; sign-off rebind + per-corner contract check.
    python3 -m pytest -q tools/die_plan/test_flow_hold_basis.py"""
import copy
import json
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import schema  # noqa: E402
import sdc_lint  # noqa: E402
import signoff  # noqa: E402
from test_signoff import record  # noqa: E402

TINY = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


def _plan(die_ff=None, type_clock=None):
    raw = copy.deepcopy(TINY)
    if die_ff is not None:
        raw["clock"]["insertion_ff_ps"] = die_ff
    if type_clock:
        raw["partition_types"]["src"]["clock"].update(type_clock)
    schema.validate(raw) if hasattr(schema, "validate") else None
    return schema.Plan(raw)


def test_binding_defaults_die_budget_and_ratio():
    b = gen_phys.insertion_binding(_plan(), "src")
    assert b["tt"] == 250.0 and b["ff"] == round(gen_phys.FF_TT_INSERTION_RATIO * 250.0, 1)
    assert "RATIO" in b["basis"]["ff"] and b["early_tap_ps"] == 0.0 and b["tol"] == 40.0


def test_binding_die_ff_and_type_measured_view():
    assert gen_phys.insertion_binding(_plan(die_ff=205.0), "src")["ff"] == 205.0
    b = gen_phys.insertion_binding(_plan(die_ff=205.0, type_clock=dict(
        insertion_ps=270.3, insertion_ff_ps=219.5, insertion_basis="signed view routed RCX (ve_s m0)")), "src")
    assert (b["tt"], b["ff"]) == (270.3, 219.5) and b["basis"]["tt"].startswith("signed view")
    assert abs(b["early_tap_ps"] - 20.3) < 1e-9          # 9.7: parent delivers the type's tap I - 250 early
    # a type TT override without an FF value takes the ratio of ITS TT, never the die FF budget
    b = gen_phys.insertion_binding(_plan(die_ff=205.0, type_clock=dict(insertion_ps=300.0)), "src")
    assert b["ff"] == round(gen_phys.FF_TT_INSERTION_RATIO * 300.0, 1)


def test_binding_rejects_ff_above_tt():
    with pytest.raises(ValueError):
        gen_phys.insertion_binding(_plan(type_clock=dict(insertion_ps=200.0, insertion_ff_ps=230.0)), "src")


def test_kit_carries_the_binding_rc_basis_and_hooks():
    P = _plan(type_clock=dict(insertion_ps=270.3, insertion_ff_ps=219.5, insertion_basis="measured"))
    with tempfile.TemporaryDirectory() as d:
        kd = gen_phys.write_type_kit(P, "src", d, [], hold_ff_margin=gen_phys.HOLD_FF_MARGIN_DEFAULT)
        sdc = (kd / "constraint.sdc").read_text()
        assert "set_clock_latency -source 270.3000 [get_clocks vclk]" in sdc
        cfg = (kd / "config.mk").read_text()
        for line in ("export OT_VCLK_TT = 270.3000", "export OT_VCLK_FF = 219.5000", "export OT_TAP_TARGET_PS = 270.3",
                     "export LAYER_PARASITICS_FILE = /work/setRC_rcx.tcl", "export SET_RC_TCL = /work/setRC_rcx.tcl",
                     "export PRE_GLOBAL_ROUTE_TCL = /work/hold_repair_pre.tcl", "export OT_MAX_BUFFER_PERCENT = 100",
                     "export POST_GLOBAL_ROUTE_TCL = /work/grt_post.tcl", "export POST_CTS_TCL = /work/cts_post.tcl",
                     "export OT_HOLD_FF_MARGIN = 10"):
            assert line in cfg, line
        for f in ("vclk_corner.tcl", "grt_pre.tcl", "grt_post.tcl", "cts_post.tcl", "leaf_affinity.tcl",
                  "setRC_rcx.tcl", "tap_balance.tcl", "hold_gate.tcl", "hold_repair_pre.tcl", "hold_pad_hb4.tcl"):
            assert (kd / f).is_file(), f
        cb = json.loads((kd / "clock_binding.json").read_text())
        assert cb["insertion_ps"] == dict(tt=270.3, ff=219.5) and cb["insertion_tol_ps"] == 40.0
        bud = json.loads((kd / "budget.json").read_text())["clock"]
        assert bud["insertion_ps"] == 270.3 and bud["insertion_ff_ps"] == 219.5
        ctx = json.loads((kd / "sdc_lint.json").read_text())
        assert ctx["insertion_ps"] == 270.3 and ctx["insertion_ff_ps"] == 219.5
        assert sdc_lint.lint_kit_files(kd) == []


def test_stock_rc_opt_out_and_mcmm_opt_out(low_stack_optin):
    with tempfile.TemporaryDirectory() as d:
        kd = gen_phys.write_type_kit(_plan(), "src", d, [], hold_ff_margin=None, rc_cal=False)
        cfg = (kd / "config.mk").read_text()
        assert "LAYER_PARASITICS_FILE" not in cfg and not (kd / "setRC_rcx.tcl").exists()
        assert "OT_HOLD_FF_MARGIN" not in cfg and "OT_VCLK_FF" in cfg


def test_gen_cli_defaults_are_the_flow_defaults():
    import gen
    src = Path(gen.__file__).read_text()
    assert '"--hold-ff-margin", type=float, default=10.0' in src and "--hold-mcmm" in src and "--stock-rc" in src
    assert gen_phys.write_phys.__defaults__ is not None


def test_run_kit_binds_ff_vclk_in_ff_only_steps():
    rk = gen_phys.RUN_KIT
    assert "OT_VCLK_CORNER=ff \\$MF grt CORNER=BC CORNERS=bc" in rk
    assert "OT_VCLK_FF=" in rk and "LAYER_PARASITICS_FILE=" in rk          # hold_gate.tcl env
    hg = (HERE / "hold_gate.tcl").read_text()
    assert "ot_vclk_bind ff" in hg and "LAYER_PARASITICS_FILE" in hg
    vc = (HERE / "vclk_corner.tcl").read_text()
    assert "set_clock_latency -source" in vc and "OT_VCLK_CORNER" in vc
    assert "ot_vclk_bind tt" in (HERE / "grt_post.tcl").read_text()        # 5_1_grt.sdc keeps the SDC (TT) value
    assert "vclk_corner.tcl" in (HERE / "grt_pre.tcl").read_text()
    assert "leaf_affinity.tcl" in (HERE / "cts_post.tcl").read_text()


def test_preroute_insertion_gate():
    # GEOM-REVIEW / GEOM-REVIEW-2 [FLOW] 05:00: pin-register I within +-20 of the bound value at TT and FF before route,
    # measured on 5_1_grt with the calibrated GRT RC (rr_h0_c original run: 269.3 / 217.2 vs routed RCX 263.7 / 212.1);
    # the placement estimate read the same registers ~75 ps early, so it is never the gate basis.
    rk = gen_phys.RUN_KIT
    i_grt, i_gate = rk.index("grt CORNER=BC CORNERS=bc"), rk.index("postcts_gate.tcl")
    assert i_grt < i_gate < rk.index("\\$M $GOAL")
    assert "OT_POSTCTS_GRT=1" in rk and "FAIL_POSTCTS pre-route insertion gate" in rk
    # ROOT-MERGE2 10-25: distinct exit codes (3 selrange, 4 FF hold gate, 5 LEC NOT EQUIVALENT, 6 pre-route insertion)
    seg = rk[i_gate:rk.index("\\$M $GOAL")]
    assert "rc=6" in seg and "rc=5" not in seg
    g = (HERE / "postcts_gate.tcl").read_text()
    for k in ("estimate_parasitics -global_routing", "OT_POSTCTS_TOL", "20.0", "OT_VCLK_FF", "pinreg_measure.tcl",
              "ot_pinreg_set", "ot_pinreg_arr", "LAYER_PARASITICS_FILE"):
        assert k in g, k
    m = (HERE / "pinreg_measure.tcl").read_text()   # the pin-register set + measure, shared with pinreg_pad.tcl
    for k in ("all_inputs -no_clocks", "ot_cf_wire"):
        assert k in m, k
    with tempfile.TemporaryDirectory() as d:
        kd = gen_phys.write_type_kit(_plan(), "src", d, [], hold_ff_margin=gen_phys.HOLD_FF_MARGIN_DEFAULT)
        assert (kd / "postcts_gate.tcl").is_file()


def test_sdc_lint_rejects_ff_above_tt():
    P = _plan()
    txt = gen_phys.sdc(P, "src", gen_phys.type_pins(P, "src"))
    ctx = sdc_lint.kit_context(P, "src")
    assert sdc_lint.lint(txt, **ctx) == []
    assert any("bound FF insertion" in e for e in sdc_lint.lint(txt, **dict(ctx, insertion_ff_ps=300.0)))


def _rebind(rec, tt=None, ff=None, tol=40.0, applied=True):
    rec["policy"] = dict(ff_vclk="rebind", insertion_bound=dict(tt=tt, ff=ff, tol=tol))
    for c in ("tt", "ff"):
        rec["corners"][c]["ff_vclk_reference"] = ("applied mode pin_flop_mean clock vclk latency_ps 260 samples 2"
                                                  if applied else "unavailable mode pin_flop_mean")
    return rec


def test_signoff_rebind_contract_per_corner():
    # record(): TT pin-flop mean 270 (250 / 290), FF 265 (250 / 280)
    rec = signoff.evaluate(_rebind(record(), tt=270.0, ff=265.0))
    assert rec["checks"]["clock"]["verdict"] == "PASS" and rec["verdict"] == "SIGNED"
    # OWNER 11-03 19:12: out of the window = information for die STA, the core signs on its own sign-off
    rec = signoff.evaluate(_rebind(record(), tt=270.0, ff=219.0))          # FF routed I 46 ps off the bound value
    assert rec["checks"]["clock"]["verdict"] == "PASS" and rec["verdict"] == "SIGNED"
    assert any("FF pin-flop insertion" in p for p in rec["checks"]["clock"]["insertion_band_info"])
    assert not rec["checks"]["clock"]["problems"]
    rec = signoff.evaluate(_rebind(record(), tt=313.7, ff=265.0))
    assert rec["checks"]["clock"]["verdict"] == "PASS"
    assert any("TT pin-flop insertion" in p for p in rec["checks"]["clock"]["insertion_band_info"])


def test_signoff_rebind_setup_uses_rebound_tt_and_requires_it():
    rec = signoff.evaluate(_rebind(record(tt_setup=5.0), tt=270.0, ff=265.0))
    assert rec["checks"]["setup_tt"]["verdict"] == "PASS"
    rec = signoff.evaluate(_rebind(record(), tt=270.0, ff=265.0, applied=False))
    assert rec["checks"]["setup_tt"]["verdict"] == "NOT RUN" and rec["checks"]["hold_ff"]["verdict"] == "NOT RUN"
    assert rec["verdict"] == "NOT SIGNED"


def test_signoff_session_rebinds_tt_and_ff_only_in_rebind_mode():
    s_tt = signoff.session_tcl("tt", [], "x.spef", ff_vclk="rebind")
    s_ff = signoff.session_tcl("ff", [], "x.spef", ff_vclk="rebind")
    s_sdc = signoff.session_tcl("ff", [], "x.spef", ff_vclk="sdc")
    assert "FF_VCLK applied" in s_tt and "FF_VCLK applied" in s_ff and "FF_VCLK applied" not in s_sdc
    assert "FF_VCLK applied" not in signoff.session_tcl("ss", [], "x.spef", ff_vclk="rebind")


def test_leaf_affinity_tcl_is_report_only_capable_and_bounded():
    t = (HERE / "leaf_affinity.tcl").read_text()
    for k in ("OT_LEAF_AFF_UM", "OT_LEAF_AFF_MAX_GROUP", "OT_LEAF_AFF_REPORT_ONLY", "getSigType", "OT_LEAF_AFF pairs"):
        assert k in t, k


def test_postcts_helpers_have_global_scope_inside_orfs_proc(tmp_path):
    import shutil
    import subprocess
    if not shutil.which("tclsh"):
        import pytest
        pytest.skip("tclsh unavailable")
    # Reproduce ORFS sourcing its POST_CTS hook from cts.tcl's procedure.
    # Real helpers expose state through global procedures (la_succ in F4).
    (tmp_path / "cts_post.tcl").write_text((HERE / "cts_post.tcl").read_text())
    for filename, var, value in (("subtree_balance.tcl", "stb_d", "padded"),   # DIE-CORETAP-1119 in-tap pass
                                 ("tap_balance.tcl", "tb_state", "balanced"),
                                 ("leaf_affinity.tcl", "la_d", "data")):
        (tmp_path / filename).write_text(
            f"set {var} {value}\nproc read_{var} {{}} {{ global {var}; return ${{{var}}} }}\n")
    # FLOW 10-26 PG: cts_post ends with the supply binding + hard check (pg_connect.tcl), stubbed here
    (tmp_path / "pg_connect.tcl").write_text("proc ot_pg_connect_all {w} { return 0 }\nproc ot_pg_require_bound {w} { return 1 }\n")
    script = f"proc orfs_postcts {{}} {{ source {{{tmp_path / 'cts_post.tcl'}}} }}\norfs_postcts\nputs [read_tb_state]\nputs [read_la_d]\n"
    result = subprocess.run(["tclsh"], input=script, text=True, capture_output=True)
    assert result.returncode == 0 and not result.stderr, result.stderr
    # VSN6-B 11-11: the cell census line (cell_census.tcl absent here -> its WARN) is not helper state
    assert [l for l in result.stdout.splitlines() if not l.startswith(("OT_CELL_CENSUS", "OT_CLOCK_INPUT WARN"))] == ["balanced", "data"]
    # The former bare-source hook must reproduce the reported missing variable.
    old = (tmp_path / "cts_post.tcl").read_text().replace("uplevel #0 [list source", "eval [list source")
    (tmp_path / "cts_post.tcl").write_text(old)
    mutant = subprocess.run(["tclsh"], input=script, text=True, capture_output=True)
    assert 'no such variable' in mutant.stderr


def test_leaf_affinity_state_is_global_when_sourced_from_a_proc():
    # ORFS cts.tcl sources POST_CTS_TCL inside a proc; la_d / la_ck / la_par are read by procs via `global`.
    t = (HERE / "leaf_affinity.tcl").read_text()
    first_set = t.index("set la_um")
    import re
    m = re.search(r"^global (la_\w+ ?)+$", t, re.M)
    assert m and set(m.group(0).split()[1:]) == {"la_ck", "la_d", "la_par", "la_clock"}
    decl = m.start()
    assert decl < first_set


def _code_lines(text):
    return [ln.split("#", 1)[0] for ln in text.splitlines() if not ln.lstrip().startswith("#")]


def test_postcts_gate_propagates_clocks_before_estimating_parasitics():
    # FLOW 10-25 (GEOM-REVIEW-2 09:41): rsz estimate_parasitics skips nets driven from an ideal clock, so estimating
    # before set_propagated_clock left the clock tree without wire RC (pin-reg CK ve_m 193 vs 316 ps TT).
    lines = _code_lines((HERE / "postcts_gate.tcl").read_text())
    i_prop = next(i for i, ln in enumerate(lines) if "set_propagated_clock" in ln)
    i_est = next(i for i, ln in enumerate(lines) if "estimate_parasitics" in ln)
    assert i_prop < i_est


@pytest.mark.parametrize("name", ["postcts_gate.tcl", "hold_gate.tcl", "repair_ff.tcl", "rc_calib_probe.tcl"])
def test_top_level_gate_scripts_propagate_before_first_estimate(name):
    # every stand-alone measuring script (read_db, no ORFS session) must propagate clocks before its first estimate
    lines = _code_lines((HERE / name).read_text())
    est = [i for i, ln in enumerate(lines) if "estimate_parasitics" in ln]
    prop = [i for i, ln in enumerate(lines) if "set_propagated_clock" in ln]
    assert est and prop and min(prop) < min(est), name


def test_ff_grt_step_runs_cts_in_kit_corners_first():
    """CLOCK-RESET 10-25 (KV core canary TT -222.85): `make grt CORNERS=bc` builds every missing prerequisite, so the
    floorplan .. CTS repair must already exist (built in the kit's own tc+bc corners) before the FF-only GRT step."""
    import core_flow
    s = core_flow.FF_GRT_STEP
    assert s.index("\\$M cts;") < s.index("\\$M grt CORNER=BC CORNERS=bc")
    kv = (Path(__file__).resolve().parents[2] / "physical/die_plan/qwen_kvsys/cores/harden/run_kit_kv.sh").read_text()
    assert kv.index("\\$M cts;") < kv.index("\\$M grt \\$GC")
    # FLOW-CANARY 10-25: MCMM KV kits run the GRT step in the kit corners (TT setup repaired after GRT), else FF-only
    assert "GC='CORNER=BC CORNERS=bc'; if grep -q '^export CORNERS = tc bc' /work/config.mk; then GC=''; fi" in kv
    assert "OT_VCLK_CORNER=ff \\$M grt \\$GC HOLD_SLACK_MARGIN" in kv


def test_ff_grt_step_also_runs_for_goal_grt():
    """S81-CORE-LAT-R18: a GRT-only kit run (autopilot goal grt) repairs FF hold in the FF vclk frame too; without the
    step `make grt` timed FF hold against the TT vclk latency (l0 c16 RSZ-0060, 1781 IO endpoints)."""
    import core_flow
    s = core_flow.FF_GRT_STEP
    gates = [seg for seg in s.split("if [ ")[1:] if "GOAL" in seg]
    # SIGNOFF-MODES-2 (ROOT-MERGE-36): 4 goal gates = kit_modes cts check, kit-corner cts, two-mode GRT, FF-only GRT
    assert len(gates) == 4 and all("[ $GOAL = grt ]" in g and "[ $GOAL = finish ]" in g and "[ $GOAL = route ]" in g
                                   for g in gates)


def test_default_kit_is_the_m9_stack_and_a_low_stack_is_refused_without_the_optin(monkeypatch):
    """LAYER-DEFAULT 12-17: no low_stack_optin in this test: the kit this file generates is M1-M9 by default, and OT_GEN_STACK13=0 alone is refused."""
    from stack13 import StackCeilingRefused
    for k in ("OT_GEN_STACK13", "OT_ALLOW_LOW_STACK", "OT_ALLOW_LOW_STACK_REASON"):
        monkeypatch.delenv(k, raising=False)
    with tempfile.TemporaryDirectory() as d:
        kd = gen_phys.write_type_kit(_plan(), "src", d, [])
        assert "export MAX_ROUTING_LAYER = M9" in (kd / "config.mk").read_text()
    monkeypatch.setenv("OT_GEN_STACK13", "0")
    with tempfile.TemporaryDirectory() as d, pytest.raises(StackCeilingRefused, match="OT_ALLOW_LOW_STACK"):
        gen_phys.write_type_kit(_plan(), "src", d, [])
