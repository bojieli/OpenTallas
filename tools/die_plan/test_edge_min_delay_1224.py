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


def test_a_landed_edge_clock_declared_with_another_window_is_an_error():
    t = build()
    err = SL.lint(t, **ctx(landed_clock_inputs=["fclk"], edge_clock_cdc={"fclk": W + 50}))
    assert any("landed-crossing window" in e for e in err), err
    assert SL.lint(t, **ctx(landed_clock_inputs=["fclk"], edge_clock_cdc={"fclk": W})) == []


def test_main_wires_the_declaration_into_the_written_context(tmp_path, monkeypatch):
    """runs gen_core_kit_qc.main() on a real QC core recipe with a related clock added, up to the sdc_lint context it hands over"""
    import json
    rec = json.loads((Path(G.__file__).with_name("recipes.json")).read_text())
    mod = "qfd_dv_s5_su8_rst3"
    _o, lpins = G.lef_contract(G.REPO / rec[mod]["lef_contract"], mod)
    import re
    buses = sorted({re.sub(r"\[\d+\]$", "", q["name"]) for q in lpins})
    cands = [b for b in buses if b not in ("ck", "gb") and not b.startswith("rst")]
    assert cands
    rp = tmp_path / "recipes.json"
    seen = {}

    def stop(*a, **k):
        seen["ctx"] = G.related_lint_ctx(a[0], a[4])
        seen["args"] = a
        raise SystemExit("WIRED")
    monkeypatch.setattr(G, "kit_lint_ctx", stop)
    for fclk in cands:                                   # a related clock must be an INPUT bus of the core: try each until main() reaches the context
        rp.write_text(json.dumps(dict(rec, **{mod: dict(rec[mod], related_clocks={fclk: []})})))
        monkeypatch.setattr(sys, "argv", ["gen_core_kit_qc.py", "--module", mod, "--out", str(tmp_path / "kit"), "--recipes", str(rp)])
        try:
            G.main()
        except SystemExit as e:
            if str(e.args[0] if e.args else "") == "WIRED":
                break
        except AssertionError:
            continue
    else:
        pytest.fail("main() never reached the lint context with any candidate related clock")
    per, rel = seen["args"][0], seen["args"][4]
    assert list(rel) == [fclk] and seen["ctx"]["edge_clock_cdc"] == {fclk: per / 2 - SL.landing_window_setup_ps()}


def test_kit_lint_ctx_carries_the_declaration_and_the_generated_text_lints_clean():
    c = G.kit_lint_ctx(PER, 100.0, 5.0, ["clk"], {"fclk": ["a"]}, ["a"], ["z"], [], {"a": 50, "z": 50}, 100.0, None)
    assert c["landed_clock_inputs"] == ["fclk"] and c["edge_clock_cdc"] == {"fclk": W} and c["clock_ports"] == ["clk", "fclk"]
    assert SL.lint(build(), **c) == []


def test_a_landed_edge_clock_declared_below_the_window_is_an_error_too():
    err = SL.lint(build(), **ctx(landed_clock_inputs=["fclk"], edge_clock_cdc={"fclk": W - 50}))
    assert any("landed-crossing window" in e for e in err), err
