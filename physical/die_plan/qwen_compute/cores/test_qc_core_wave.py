"""DIE-QC-57b: qc_core_wave.py views / su_lane_repin.py on a synthetic plan (no kit generation)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import qc_core_wave as W  # noqa: E402
import su_lane_repin as R  # noqa: E402


def _table(n_out=300):
    pins = [dict(name=f"c_i[{i}]", layer="M4", x=0.096, y=round(60.024 + 0.144 * i, 4)) for i in range(760)]
    pins += [dict(name=f"c_o[{j}]", layer="M5", x=round(100.008 + 0.144 * j, 4), y=0.096) for j in range(n_out)]
    return dict(schema="opentallas.core_pins.v1", core=R.BASE, pins=pins)


def _plan(tmp, tbl):
    (tmp / "cores").mkdir()
    (tmp / "cores" / "t1.json").write_text(json.dumps(tbl))
    (tmp / "cores" / "t2.json").write_text(json.dumps(dict(pins=[])))
    plan = dict(partition_types=dict(
        slw_su_l0=dict(hard_cores=[dict(inst="u_lane1", module=R.BASE, outline_um=[414.72, 267.84],
                                        pins_file="cores/t1.json")]),
        other=dict(hard_cores=[dict(inst="u_x", module="qfd_other", outline_um=[10, 10], pins_file="cores/t2.json"),
                               dict(inst="u_y", module="qfd_signed", outline_um=[10, 10], pins_file="cores/t2.json",
                                    lef="x.lef")])))
    (tmp / "plan.json").write_text(json.dumps(plan) + "\n")
    return tmp / "plan.json"


def test_repin_and_views(tmp_path):
    p = _plan(tmp_path, _table())
    rtl = tmp_path / "rtl/physical"
    rtl.mkdir(parents=True)
    (rtl / f"{R.BASE}_l1.sv").write_text(f"module {R.BASE}_l1 (input wire clk, input wire rst_n,\n"
                                         "    input wire [759:0] c_i, output wire [247:0] c_o);\nendmodule\n")
    assert R.main(["--plan", str(p), "--rtl-dir", str(rtl), "--write"]) == 0
    plan = json.loads(p.read_text())
    assert plan["partition_types"]["slw_su_l0"]["hard_cores"][0]["module"] == f"{R.BASE}_l1"
    pins = json.loads((tmp_path / "cores/t1.json").read_text())["pins"]
    names = [q["name"] for q in pins]
    assert len(pins) == 760 + 248 + 2 and names[-2:] == ["clk", "rst_n"]
    assert all(q["dir"] in ("in", "out") for q in pins)
    for q in pins:   # every pin on the kit track phase (0.012 + 0.048 k)
        c = q["y"] if q["layer"] == "M4" else q["x"]
        assert abs((c - 0.012) / 0.048 - round((c - 0.012) / 0.048)) < 1e-6, q
    s = [q["x"] for q in pins if q["layer"] == "M5"]
    assert len(set(s)) == len(s)
    v = W.plan_views(str(p), repo=tmp_path)
    assert [x["module"] for x in v["view_list"]] == [f"{R.BASE}_l1"]
    assert v["view_list"][0]["family"] == "su_lane"
    assert [x["module"] for x in v["no_recipe"]] == ["qfd_other"]


def test_repin_refuses_short_table(tmp_path):
    p = _plan(tmp_path, _table(n_out=100))
    rtl = tmp_path / "rtl/physical"
    rtl.mkdir(parents=True)
    (rtl / f"{R.BASE}_l1.sv").write_text(f"module {R.BASE}_l1 (input wire clk, input wire rst_n,\n"
                                         "    input wire [759:0] c_i, output wire [247:0] c_o);\nendmodule\n")
    try:
        R.main(["--plan", str(p), "--rtl-dir", str(rtl)])
    except SystemExit as e:
        assert "output slots 100" in str(e)
    else:
        raise AssertionError("short table accepted")


def test_su_lane_lec_hints_name_the_lane_rsq_instance():
    h = W.su_lane_lec_hints("qfd_qc_su_lane_w_l1")
    assert len(h) == 5 and all(x[0] == "gold" and "u_u_rsq1.u_rsq.g_nr[" in x[1] for x in h)
    assert h[0][2] == ["const", 0] and h[3][2][0] == "eq"
    assert W.su_lane_lec_hints("qfd_qc_su_lane_w") == []


def test_su_lane_recipe_follows_plan_early_tap(tmp_path):
    """ETAP-1101: the kit IO frame (recipe insertion_ps / insertion_ff_ps) = the plan early core tap; none -> plan 250."""
    m = "qfd_qc_su_lane_w_l1"
    e = dict(module=m, view=f"{m}@0123456789ab", rtl=f"rtl/physical/{m}.sv", pins_file="x")
    tap = dict(name="u_lane1.clk", kind="core", xy=[1, 1], insertion_ps=392.5, insertion_ff_ps=321.0, budget_owner="probe")
    t = dict(hard_cores=[dict(inst="u_lane1", module=m)], clock=dict(core_taps="early", taps=[tap]))
    plan = dict(partition_types=dict(a=t, b=json.loads(json.dumps(t))))
    rec = W.su_lane_recipe(e, tmp_path, plan)
    assert (rec["insertion_ps"], rec["insertion_ff_ps"]) == (392.5, 321.0)
    plan["partition_types"]["b"]["clock"]["taps"][0]["insertion_ff_ps"] = 300.0
    try:
        W.su_lane_recipe(e, tmp_path, plan)
        raise AssertionError("differing instance insertion must fail")
    except SystemExit as x:
        assert "differs" in str(x)
    del plan["partition_types"]["b"]
    plan["partition_types"]["a"]["clock"]["core_taps"] = None
    assert "insertion_ps" not in W.su_lane_recipe(e, tmp_path, plan)


def test_su_lane_recipe_hold_repair_margin_10(tmp_path):
    """SU-HM10: su_lane kits repair FF hold to +10 ps (repair target); the shared default is now also 10 (HOLD-FLOW-R)."""
    sys.path.insert(0, str(HERE.parents[3] / "tools" / "die_plan"))
    import core_flow  # noqa: E402
    m = "qfd_qc_su_lane_w_l0"
    e = dict(module=m, view=f"{m}@0123456789ab", rtl=f"rtl/physical/{m}.sv", pins_file="x")
    rec = W.su_lane_recipe(e, tmp_path, None)
    assert rec["hold_ff_margin"] == 10.0
    assert core_flow.HOLD_FF_MARGIN_DEFAULT == 10.0


def test_waitp_lane_is_opt_in(tmp_path, monkeypatch):
    repo = HERE.parents[3]
    m = f"{R.BASE}_l0"
    monkeypatch.delenv("OT_QC_SU_LANE_WAITP", raising=False)
    old = W.family(m, repo)
    monkeypatch.setenv("OT_QC_SU_LANE_WAITP", "1")
    new = W.family(m, repo)
    assert old == ("su_lane", f"rtl/physical/{m}.sv") and new == ("su_lane", f"rtl/physical/su_lane_waitp/{m}.sv")
    for lane, n in ((0, 8), (5, 7)):
        mod = f"{R.BASE}_l{lane}"
        a = W.su_lane_recipe(dict(module=mod, view="x@abcdef123456", pins_file="p", rtl=f"rtl/physical/{mod}.sv"), tmp_path / "a")
        b = W.su_lane_recipe(dict(module=mod, view="x@abcdef123456", pins_file="p", rtl=f"rtl/physical/su_lane_waitp/{mod}.sv"),
                             tmp_path / "b")
        sa, sb = (json.loads((tmp_path / d / "_spec" / mod / "spec.json").read_text()) for d in "ab")
        assert len(a["macro_sites"][Path(W.SRAM).name]) == 2 == sa["macros"][0]["count"]
        sites = b["macro_sites"][Path(W.SRAM).name]
        assert len(sites) == n == sb["macros"][0]["count"] and len({tuple(q[:2]) for q in sites}) == n
        assert "rtl/physical/qfd_dv_lane_h_su_mem9.sv" in sa["sources"] and "rtl/physical/qfd_dv_lane_h_su_waitp.sv" not in sa["sources"]
        assert "rtl/physical/qfd_dv_lane_h_su_waitp.sv" in sb["sources"] and "rtl/physical/qfd_dv_lane_h_su_mem9.sv" not in sb["sources"]


def test_waitp_wrappers_differ_only_in_the_head_binding():
    repo = HERE.parents[3]
    for k in range(8):
        a = (repo / f"rtl/physical/{R.BASE}_l{k}.sv").read_text().splitlines()
        b = (repo / f"rtl/physical/su_lane_waitp/{R.BASE}_l{k}.sv").read_text().splitlines()
        d = [(x, y) for x, y in zip(a, b) if x != y]
        assert len(a) == len(b) and len(d) == 1
        assert f"qfd_dv_lane_h_su_waitp #(.MEMORY_ALIGNMENT(3), .MEMORY_READ_EXTRA(1), .LANE_ID({k}), .KV_WR_PIPE(1)) u_u_head{k} (" in d[0][1]
