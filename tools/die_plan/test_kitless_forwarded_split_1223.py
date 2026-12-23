"""TOOLFIX 12-23 (HEAD-REBUILD hd_host_n, 37 false landing errors): a forwarded clock output the plan names and the SDC generates a clock on leaves the
record's clock / output port lists; a plan-named port without that generated clock stays listed (the lint still refuses it)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kitless as KL  # noqa: E402

SDC = """create_clock -name clk -period 833 [get_ports clk]
create_generated_clock -name fclk_out_ad_o -master_clock clk -source [get_ports clk_t4] -divide_by 1 [get_ports fclk_out_ad_o]
create_generated_clock -name fclk_out_au_o -master_clock clk -source [get_ports clk_t8] -divide_by 1 [get_ports {fclk_out_au_o}]
set_output_delay 100 -clock clk [get_ports dout_o]
"""


def ctx():
    return {"forwarded_clock_outputs": ["fclk_out_ad_o", "fclk_out_au_o", "fclk_out_bd_o"],
            "clock_ports": ["clk", "clk_t4", "fclk_out_ad_o", "fclk_out_au_o", "fclk_out_bd_o"],
            "inputs": ["din_i"], "outputs": ["dout_o", "fclk_out_ad_o", "fclk_out_au_o", "fclk_out_bd_o"]}


def clash(o):
    return set(o["forwarded_clock_outputs"]) & set(o["inputs"] + o["outputs"] + o["clock_ports"])


def test_generated_and_named_ports_leave_the_port_lists():
    o = ctx()
    assert KL.split_forwarded_ports(o, SDC) == ["fclk_out_ad_o", "fclk_out_au_o"]
    assert o["clock_ports"] == ["clk", "clk_t4", "fclk_out_bd_o"] and o["outputs"] == ["dout_o", "fclk_out_bd_o"]
    assert o["inputs"] == ["din_i"]


def test_a_named_port_without_a_generated_clock_stays_listed_so_the_lint_refuses_it():
    o = ctx()
    KL.split_forwarded_ports(o, SDC)
    assert clash(o) == {"fclk_out_bd_o"}


def test_a_generated_clock_on_a_port_the_plan_does_not_name_is_not_moved():
    o = ctx()
    o["forwarded_clock_outputs"] = ["fclk_out_ad_o"]
    assert KL.split_forwarded_ports(o, SDC) == ["fclk_out_ad_o"]
    assert "fclk_out_au_o" in o["outputs"]


def test_no_sdc_text_or_no_forwarded_ports_moves_nothing():
    o = ctx()
    assert KL.split_forwarded_ports(o, None) == [] and o == ctx()
    o = ctx(); o["forwarded_clock_outputs"] = []
    assert KL.split_forwarded_ports(o, SDC) == [] and o["outputs"] == ctx()["outputs"]


def test_finish_plan_context_applies_the_split_and_says_so(monkeypatch):
    plan_ctx = {"forwarded_clock_outputs": ["fclk_out_ad_o", "fclk_out_au_o"], "_plan_hold": {}}
    monkeypatch.setattr(KL, "plan_kit_context", lambda plan, unit: dict(plan_ctx, _plan_hold={}))
    o = ctx()
    o.pop("forwarded_clock_outputs")
    out = KL.finish_plan_context(o, "plan.json", "u", None, SDC)
    assert out["forwarded_clock_split"] == ["fclk_out_ad_o", "fclk_out_au_o"]
    assert not clash(out)
