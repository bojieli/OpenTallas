"""TOOLFIX 12-26 (KV-SIGN kv3_io_cor): a kitless context with one-bit vector forwarded clocks (database X[0], plan and SDC X) is evaluated by the
lint under the plan's names, and the context's two information keys do not stop it."""
import inspect

import kitless as KL
import sdc_lint

SDC = """create_clock -name clk -period 833 [get_ports clk]
create_clock -name fclk_in_a_i -period 833 [get_ports fclk_in_a_i]
create_generated_clock -name fclk_out_a_o -master_clock clk -source [get_ports clk] -divide_by 1 [get_ports fclk_out_a_o]
"""


def test_one_bit_clock_ports_take_the_plan_name_and_forwarded_ones_leave():
    out = dict(landed_clock_inputs=["fclk_in_a_i"], forwarded_clock_outputs=["fclk_out_a_o"],
               clock_ports=["clk", "fclk_in_a_i[0]", "fclk_out_a_o[0]"], inputs=["din_i"], outputs=["dout_o"])
    KL.scalarize_clock_bits(out)
    assert KL.split_forwarded_ports(out, SDC) == ["fclk_out_a_o"]
    assert out["clock_ports"] == ["clk", "fclk_in_a_i"] and out["inputs"] == ["din_i"]


def test_a_wider_bus_and_an_unnamed_port_stay_as_listed():
    out = dict(landed_clock_inputs=["b"], clock_ports=["b[0]", "b[1]", "c[0]"], inputs=[], outputs=[])
    KL.scalarize_clock_bits(out)
    assert out["clock_ports"] == ["b[0]", "b[1]", "c[0]"]


def test_finish_plan_context_applies_it(monkeypatch):
    plan = dict(forwarded_clock_outputs=["fclk_out_a_o"], landed_clock_inputs=["fclk_in_a_i"], kit_context_source="p",
                kit_context_not_copied=["inputs"], _plan_hold={})
    monkeypatch.setattr(KL, "plan_kit_context", lambda p, u: dict(plan))
    out = KL.finish_plan_context(dict(clock_ports=["clk", "fclk_in_a_i[0]", "fclk_out_a_o[0]"], inputs=[], outputs=[]), "p", "u", None, SDC)
    assert out["clock_ports"] == ["clk", "fclk_in_a_i"] and out["forwarded_clock_split"] == ["fclk_out_a_o"]
    have = inspect.signature(sdc_lint.lint).parameters
    assert {"forwarded_clock_split", "kit_context_not_copied"} <= set(have) and not set(out) - set(have) - {"period_ps"}
