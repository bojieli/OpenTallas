"""QC-PIPE rf/rb/rv rows (red_fault / red_busy / rd_v): the REAL path kit_istations -> bind gate -> plan_gate_pre, one reader
(qc_pipe.py).  Every refusal has a negative test run through all three consumers."""
import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind  # noqa: E402
import plan_gate_pre as PGP  # noqa: E402
import qc_pipe  # noqa: E402
import schema  # noqa: E402

TN = "sle_su_c"
MOD = "qfd_qc_sle_su_c"
PINS = dict(rf=("fault", "red_fault"), rb=("busy", "red_busy"), rv=("rd_v", "rd_v"))
SPAN = dict(rf=834.0, rb=780.0, rv=780.0)
LEG = dict(rf=311.0, rb=270.0, rv=270.0)


def row(c, depth=2):
    a, b = PINS[c]
    n = depth + 1
    xs = [round(SPAN[c] * (k + 1) / n, 3) for k in range(depth)]
    return dict(conn=f"core:u_red_u_core.{a}|core:u_suvm_u_su8.{b}", launch=f"core:u_red_u_core.{a}",
                capture=f"core:u_suvm_u_su8.{b}", bits=1, **{"class": c}, stations=depth, depth=depth, added_cycles=depth,
                clk_tap="clk", max_leg_um=LEG[c], regs_um=[[x, 0.0] for x in xs], from_um=[0.0, 0.0], to_um=[SPAN[c], 0.0],
                note="test")


def plan(depths=None):
    depths = depths or dict(rf=2, rb=2, rv=2)
    return dict(partition_types={TN: dict(internal_stations=[row(c, d) for c, d in depths.items()])})


def rtl(depths=None, clk="clk", extra=""):
    """what bind emits for budgets.intra_extra_stages rules with class rf|rb|rv: one ot_dp_dly per net, D = depth"""
    depths = depths or dict(rf=2, rb=2, rv=2)
    port = dict(rf="fault", rb="busy", rv="rd_v")
    inst = "\n".join(f"    ot_dp_dly #(.W(1), .D({d})) u_d{d}_u_u_red__{port[c]} (.clk({clk}), .d(w_{c}_i), .q(w_{c}_o));"
                     for c, d in depths.items())
    return f"module {MOD} (input wire clk, input wire rst_n);\n{inst}\n{extra}endmodule\n"


def run_all(tmp_path, pl, text):
    """one plan + one bound module through kit_istations (subprocess), the bind gate and plan_gate_pre -> (kit_rc, kit_err, tcl,
    bind_errors, pre_lines)"""
    kd = tmp_path / "kit"
    kd.mkdir()
    (kd / f"{MOD}.sv").write_text(text)
    (kd / "kit_rtl.json").write_text(json.dumps(dict(bound_module=MOD, files=[str(kd / f"{MOD}.sv")])))
    pf = tmp_path / "plan.json"
    pf.write_text(json.dumps(pl))
    r = subprocess.run([sys.executable, str(HERE / "kit_istations.py"), str(pf), TN, str(kd)], capture_output=True, text=True)
    tcl = (kd / "istations.tcl").read_text() if (kd / "istations.tcl").exists() else ""
    out = tmp_path / "bindout"
    (out / "rtl").mkdir(parents=True)
    (out / "rtl" / f"{MOD}.sv").write_text(text)
    (out / "bind_report.json").write_text(json.dumps(dict(errors=[])))

    class B:
        errors = []
        probe_only = None
    bind.qc_pipe_bind_gate(B, pl, out)
    pre = PGP.check_qcpipe(str(pf), str(out))
    return r.returncode, r.stderr, tcl, list(B.errors), pre


def everywhere(res, needle):
    rc, err, _, berr, pre = res
    assert rc != 0 and needle in err, err
    assert any(needle in e for e in berr), berr
    assert any(needle in e for e in pre), pre


def test_positive_real_path(tmp_path):
    pl = plan()
    assert [e for e in schema.validate_structure(pl) if "QC-PIPE" in e or "internal_stations" in e] == []
    rc, err, tcl, berr, pre = run_all(tmp_path, pl, rtl())
    assert rc == 0, err
    assert berr == [] and pre == []
    for c in PINS:
        for k, (x, y) in enumerate(row(c)["regs_um"]):
            nm = f"u_d2_u_u_red__{ {'rf': 'fault', 'rb': 'busy', 'rv': 'rd_v'}[c] }"
            assert "is_place {*%s?r\\[%d\\][./]*} %s %s cst:%s" % (nm, k, x, y, c) in tcl


def test_depth_mismatch_is_refused_by_all_three(tmp_path):
    res = run_all(tmp_path, plan(dict(rf=3, rb=2, rv=2)), rtl())          # plan 3, RTL 2
    everywhere(res, "ISTATION-DEPTH-MISMATCH class=rf net=core:u_red_u_core.fault|core:u_suvm_u_su8.red_fault: plan depth 3 != "
                    f"RTL depth 2 (.D of the u_d<d>_..u_red..__fault instance in {MOD})")


def test_depth_mismatch_other_direction(tmp_path):
    res = run_all(tmp_path, plan(dict(rf=2, rb=2, rv=2)), rtl(dict(rf=2, rb=2, rv=3)))
    everywhere(res, "ISTATION-DEPTH-MISMATCH class=rv")


def test_rtl_chain_without_row_and_row_without_chain(tmp_path):
    pl = plan()
    pl["partition_types"][TN]["internal_stations"] = [e for e in pl["partition_types"][TN]["internal_stations"] if e["class"] != "rb"]
    # kit_istations only reads rows the plan declares; it sees the RTL chain through the shared reader as well
    everywhere(run_all(tmp_path / "a", pl, rtl()) if (tmp_path / "a").mkdir() is None else None, "ISTATION-CLASS-UNMATCHED class=rb net=(no plan row)")
    (tmp_path / "b").mkdir()
    everywhere(run_all(tmp_path / "b", plan(), rtl(dict(rf=2, rv=2))), "ISTATION-CLASS-UNMATCHED class=rb net=core:u_red_u_core.busy")


def test_rtl_instance_name_depth_and_D_disagree(tmp_path):
    txt = rtl().replace(".D(2)) u_d2_u_u_red__fault", ".D(3)) u_d2_u_u_red__fault")
    everywhere(run_all(tmp_path, plan(dict(rf=3, rb=2, rv=2)), txt), "ISTATION-RTL-INCONSISTENT class=rf")


def test_two_chains_of_a_class_with_different_depths_are_ambiguous(tmp_path):
    extra = "    ot_dp_dly #(.W(1), .D(3)) u_d3_u_u_red2__fault (.clk(clk), .d(a), .q(b));\n"
    everywhere(run_all(tmp_path, plan(), rtl(extra=extra)), f"ISTATION-CLASS-AMBIGUOUS class=rf type={TN}")


def mutate(pl, c, **kw):
    pl = copy.deepcopy(pl)
    for e in pl["partition_types"][TN]["internal_stations"]:
        if e["class"] == c:
            e.update(kw)
    return pl


@pytest.mark.parametrize("field,value,needle", [
    ("added_cycles", 3, "added_cycles 3 != depth 2"),
    ("stations", 3, "stations 3 != 2 regs_um"),
    ("depth", 3, "depth 3 != 2 regs_um"),
    ("clk_tap", "", "clk_tap"),
    ("max_leg_um", 0, "max_leg_um must be"),
    ("class", "rb", "class rb does not match the conn"),
])
def test_row_refusals(tmp_path, field, value, needle):
    pl = mutate(plan(), "rf", **{field: value})
    rc, err, _, berr, pre = run_all(tmp_path, pl, rtl())
    assert rc != 0 and needle in err
    assert any(needle in e for e in berr) and any(needle in e for e in pre)
    assert any(needle in e for e in schema.validate_structure(pl))


def test_tighter_row_bound_binds_below_the_general_rule(tmp_path):
    # rb legs are 260 um: fine under 390 and under the row's 270, refused once the row says 250 (tighter than the general rule)
    ok = run_all(tmp_path / "ok", plan(), rtl()) if (tmp_path / "ok").mkdir() is None else None
    assert ok[0] == 0
    (tmp_path / "bad").mkdir()
    everywhere(run_all(tmp_path / "bad", mutate(plan(), "rb", max_leg_um=250.0), rtl()), "> limit 250 um")


def test_general_390_rule_binds_when_the_row_would_loosen_it(tmp_path):
    # a single-station rf chain over 834 um has 417 um legs: the row claiming 500 um does not buy them
    pl = mutate(plan(dict(rf=1, rb=2, rv=2)), "rf", max_leg_um=500.0)
    everywhere(run_all(tmp_path, pl, rtl(dict(rf=1, rb=2, rv=2))), "loosens the general 390 um leg rule")
    (tmp_path / "x").mkdir()
    pl = mutate(plan(dict(rf=1, rb=2, rv=2)), "rf", max_leg_um=390.0)             # row at the general bound: 417 > 390
    everywhere(run_all(tmp_path / "x", pl, rtl(dict(rf=1, rb=2, rv=2))), "> limit 390 um")


def test_leg_at_the_row_value_passes_and_one_micron_over_fails(tmp_path):
    pl = mutate(plan(), "rf", regs_um=[[311.0, 0.0], [622.0, 0.0]])          # legs 311 / 311 / 212
    (tmp_path / "a").mkdir()
    r = run_all(tmp_path / "a", pl, rtl())
    assert r[0] == 0 and r[3] == [] and r[4] == []
    pl = mutate(plan(), "rf", regs_um=[[312.0, 0.0], [623.0, 0.0]])          # first leg 312
    (tmp_path / "b").mkdir()
    everywhere(run_all(tmp_path / "b", pl, rtl()), "leg 0 is 312.0 um > limit 311 um")


def test_clock_tap_must_be_the_station_clock(tmp_path):
    txt = rtl(clk="other_clk")
    everywhere(run_all(tmp_path, plan(), txt), "is not on clk_tap 'clk'")
    (tmp_path / "t").mkdir()
    everywhere(run_all(tmp_path / "t", mutate(plan(), "rf", clk_tap="ck2"), rtl()), "clk_tap 'ck2' is not an input port")


def test_plan_gate_pre_class_is_registered_and_blocking():
    import gate_policy as GP
    assert "QCPIPE" in PGP.CLASSES and "QCPIPE" not in GP.REPORT_ONLY
    assert PGP.check_qcpipe is not None


def test_plan_gate_pre_check_runs_qcpipe_with_the_bound_rtl(tmp_path):
    """the whole PRE entry point (not only check_qcpipe): plan depth 3 vs bound RTL depth 2 is a FAIL QCPIPE line"""
    skip = [c for c in PGP.CLASSES if c != "QCPIPE"]
    out = tmp_path / "bindout"
    (out / "rtl").mkdir(parents=True)
    (out / "rtl" / f"{MOD}.sv").write_text(rtl())
    (out / "bind_report.json").write_text(json.dumps(dict(errors=[])))
    pf = tmp_path / "plan.json"
    for depth, want in ((2, False), (3, True)):
        pf.write_text(json.dumps(plan(dict(rf=depth, rb=2, rv=2))))
        lines = PGP.check(str(tmp_path), str(pf), skip=skip, elab_dir=str(out))
        hit = [x for x in lines if x.startswith("FAIL QCPIPE") and "ISTATION-DEPTH-MISMATCH class=rf" in x]
        assert bool(hit) == want, lines


def test_cmd_bind_calls_the_gate_after_emit():
    """cmd_bind needs a full die to run; pin that it calls the gate and files its summary (source check, NOT an execution)"""
    import inspect
    src = inspect.getsource(bind.cmd_bind)
    assert 'rep["qc_pipe"] = qc_pipe_bind_gate(B, raw, out)' in src
