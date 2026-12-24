"""EDGE-MIN-1224 (COORD, sta_cland_w515_s_s10): gen_core_kit_qc emits `set_max_delay -ignore_clock_latency W` + `set_min_delay ... 0` between a related
clock and clk (both directions); sdc_lint now reads set_min_delay >= 0 as the hold side of a declared edge clock (equal to or stricter than
`set_false_path -hold`), and the generator declares the edge clock in its context.  A missing max line or a negative min value stays an error."""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "physical/die_plan/qwen_compute/cores/legacy"))
import sdc_lint as SL  # noqa: E402

pytest.importorskip("gen_core_kit_qc", reason="needs physical/die_plan/qwen_compute/cores/legacy in the checkout")
import gen_core_kit_qc as G  # noqa: E402

PER = 833.0
W = PER / 2 - SL.landing_window_setup_ps()


def build(rel=("fclk",), drop=(), edit=None):
    text = G.sdc(PER, 100.0, 5.0, ["clk"], ["arst_n"], "m", None)
    i = text.index("set_load ")
    text = text[:i] + G.related_sdc(PER, {n: ["a"] for n in rel}, [], -5.0) + text[i:]
    j = text.index("\n", text.index("create_clock -name clk ")) + 1
    text = text[:j] + "".join("create_clock -name %s -period %.4f [get_ports {%s}]\n" % (n, PER, n) for n in rel) + text[j:]
    lines = [x for x in text.split("\n") if x not in drop]
    text = "\n".join(lines)
    return edit(text) if edit else text


def ctx(**kw):
    base = dict(period_ps=PER, insertion_ps=100, insertion_tol_ps=5.0, clock_ports=["clk", "fclk"], inputs=["a"], outputs=["z"],
                unc_setup_ps=SL.POLICY_SETUP_PS, unc_hold_ps=SL.POLICY_HOLD_PS, time_unit_ps=1.0, io_floor_ps={"a": 50, "z": 50},
                port_latency_ps={}, insertion_ff_ps=100)
    base.update(kw)
    return base


EDGE = dict(edge_clock_cdc={"fclk": W})
MAX1 = "set_max_delay -ignore_clock_latency %.4f -from [get_clocks fclk] -to [get_clocks clk]" % W
MIN1 = "set_min_delay -ignore_clock_latency 0 -from [get_clocks fclk] -to [get_clocks clk]"


def test_the_generators_own_text_is_clean_in_the_edge_context_the_landed_one_and_the_generators_declared_one():
    t = build()
    assert SL.lint(t, **ctx(**EDGE)) == []
    assert SL.lint(t, **ctx(landed_clock_inputs=["fclk"])) == []
    assert SL.lint(t, **ctx(**G.related_lint_ctx(PER, {"fclk": ["a"]}))) == []
    assert G.related_lint_ctx(PER, {}) == {} and G.related_lint_ctx(PER, {"fclk": []})["edge_clock_cdc"] == {"fclk": W}


def test_a_missing_max_line_stays_an_error():
    err = SL.lint(build(drop=(MAX1,)), **ctx(**EDGE))
    assert any("no set_max_delay" in e and "fclk->clk" in e for e in err), err
    err = SL.lint(build(drop=(MAX1,)), **ctx(**G.related_lint_ctx(PER, {"fclk": ["a"]})))
    assert err, "landed + edge context must still see the missing max line"


def test_a_missing_hold_side_stays_an_error():
    err = SL.lint(build(drop=(MIN1,)), **ctx(**EDGE))
    assert any("fclk->clk" in e and "hold" in e for e in err), err


def test_a_negative_min_value_is_an_error():
    t = build(edit=lambda x: x.replace(MIN1, MIN1.replace("-ignore_clock_latency 0", "-ignore_clock_latency -1")))
    err = SL.lint(t, **ctx(**EDGE))
    assert any("min delay" in e and "below 0" in e for e in err), err


def test_a_wrong_max_value_is_an_error():
    t = build(edit=lambda x: x.replace(MAX1, MAX1.replace("%.4f" % W, "%.4f" % (W + 5))))
    assert any("not the declared" in e for e in SL.lint(t, **ctx(**EDGE)))


def test_a_min_delay_without_a_declared_edge_clock_is_forbidden_as_before():
    assert any("forbidden" in e and "set_min_delay" in e for e in SL.lint(build(), **ctx()))


def test_the_false_path_form_still_satisfies_the_declaration():
    t = build(drop=(MIN1, "set_min_delay -ignore_clock_latency 0 -from [get_clocks clk] -to [get_clocks fclk]"),
              edit=lambda x: x + "\nset_false_path -hold -from [get_clocks fclk] -to [get_clocks clk]\nset_false_path -hold -from [get_clocks clk] -to [get_clocks fclk]\n")
    assert SL.lint(t, **ctx(**EDGE)) == []


def test_a_min_delay_between_other_clocks_is_not_taken_for_the_declaration():
    t = build(edit=lambda x: x.replace(MIN1, "set_min_delay -ignore_clock_latency 0 -from [get_clocks fclk] -to [get_clocks vclk]"))
    err = SL.lint(t, **ctx(**EDGE))
    assert err


def test_the_declared_value_follows_the_landing_window_policy(monkeypatch):
    monkeypatch.setenv("OT_MARGIN_POLICY", "legacy")                       # legacy keeps a 60 ps landing setup: window = T/2 - 60
    assert SL.landing_window_setup_ps() == 60.0
    w = PER / 2 - 60.0
    c = G.related_lint_ctx(PER, {"fclk": ["a"]})
    assert c["edge_clock_cdc"] == {"fclk": w}
    t = build()
    assert ("set_max_delay -ignore_clock_latency %.4f -from [get_clocks fclk] -to [get_clocks clk]" % w) in t
    assert SL.lint(t, **ctx(**c)) == [] and SL.lint(t, **ctx(**EDGE)) != []                     # the old default 416.5 no longer matches
