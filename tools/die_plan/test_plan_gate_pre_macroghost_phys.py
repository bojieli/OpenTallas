"""C-PLAN-PHYS-INST-STALE 11-29 (S81 c085, 14 svc_hi types): MACROGHOST-PHYS flags explicit physical identities (hard_cores[].physical_inst,
collector_tree core_resets[].physical_inst) whose first u_bound component is no instance of the bound type RTL."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as PG  # noqa: E402

BOUND = """module svc_hi_dsdv_svc_rs__t3_rs_part #(parameter [3:0] S_u_rsv_u_u_sx_sid = 4'b0111) (input wire clk);
    // as-built u_rsv_07.u.u_sx
    dsdv_svc_sx #(.H(8)) u_u_rsv_u_u_sx (
        .clk(clk));
    // as-built u_rsv_07.u.u_att.u_a.u_eng.g_t[0].g_ts.u_t.u_hc.g_h[0].u_c
    ot_s81c_attn_hcore u_u_rsv_u_att_u_a_u_eng_g_t_0_g_ts_u_t_u_hc_g_h_0_u_c (
        .clk(clk));
endmodule
"""


def _plan(tmp_path, sx, att, cr):
    t = {"module": "svc_hi_dsdv_svc_rs__t3_rs_part",
         "hard_cores": [{"inst": "u_rsv.u_sx.g_r[0].g_h[0].u_hrow", "lef": "x.lef", "module": "dsdv_svc_sx_hrow",
                         "physical_inst": f"u_bound.{sx}.g_r[0].g_h[0].u_hrow", "physical_master": "dsdv_svc_sx_hrow"},
                        {"inst": "u_rsv.u_att.u_a.u_eng.g_t[0].g_ts.u_t.u_hc.g_h[0].u_c", "lef": "y.lef", "module": "ot_s81c_attn_hcore",
                         "physical_inst": f"u_bound.{att}", "physical_master": "ot_s81c_attn_hcore"},
                        {"inst": "u_plain", "lef": "z.lef", "module": "m"}],
         "clock": {"landing_contract": {"collector_tree": {"core_resets": [{"physical_inst": f"u_bound.{cr}", "pin": "rst_n"}]}}}}
    p = tmp_path / "plan.json"
    p.write_text(json.dumps({"partition_types": {"svc_hi_dsdv_svc_rs__t3_rs": t}}))
    (tmp_path / "bind" / "rtl").mkdir(parents=True, exist_ok=True)
    (tmp_path / "bind" / "rtl" / "svc_hi_dsdv_svc_rs__t3_rs_part.sv").write_text(BOUND)
    return str(p), str(tmp_path / "bind")


def test_stale_copy_names_fail(tmp_path):
    # the c085 plan: as-built copy names u_u_rsv_07_... (the bound has the type-canonical u_u_rsv_u_...)
    plan, bind = _plan(tmp_path, "u_u_rsv_07_u_u_sx", "u_u_rsv_07_u_u_att_u_a_u_eng_g_t_0_g_ts_u_t_u_hc_g_h_0_u_c",
                       "u_u_rsv_07_u_u_att_u_a_u_eng_g_t_0_g_ts_u_t_u_hc_g_h_0_u_c")
    out = PG.check_macroghost(plan, bind)
    assert len(out) == 1 and out[0].startswith("FAIL MACROGHOST-PHYS svc_hi_dsdv_svc_rs__t3_rs: "), out
    assert "1 core_resets.physical_inst" in out[0] and "2 hard_cores.physical_inst" in out[0], out
    assert "u_bound.u_u_rsv_07_u_u_sx.g_r[0].g_h[0].u_hrow" in out[0]


def test_bound_names_pass(tmp_path):
    # after the C-PLAN-PHYS-INST-STALE row (plan_ops_physinst_1129): the bound names, nothing flagged
    plan, bind = _plan(tmp_path, "u_u_rsv_u_u_sx", "u_u_rsv_u_att_u_a_u_eng_g_t_0_g_ts_u_t_u_hc_g_h_0_u_c",
                       "u_u_rsv_u_att_u_a_u_eng_g_t_0_g_ts_u_t_u_hc_g_h_0_u_c")
    assert PG.check_macroghost(plan, bind) == []


def test_no_bind_rtl_not_run(tmp_path):
    plan, _ = _plan(tmp_path, "u_u_rsv_07_u_u_sx", "a", "b")
    assert PG.check_macroghost(plan, None) == [] and PG.check_macroghost(plan, str(tmp_path / "none")) == []
