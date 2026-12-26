"""PULSE-CHECK 12-25: clock_pulse.py and its place in die_clock.py report"""
import argparse
import gzip
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clock_pulse as CP  # noqa: E402
import die_clock as DC  # noqa: E402

LIB = """library (x) {{
  cell (DFFHQNx1) {{
    pin (CLK) {{
      timing () {{ timing_type : "setup_rising"; rise_constraint (t) {{ index_1 ("0, 100"); values ("800, 800"); }} }}
      timing () {{ timing_type : "min_pulse_width"; rise_constraint (t) {{ index_1 ("0, 100"); values ("{a}, {b}"); }} fall_constraint (t) {{ index_1 ("0, 100"); values ("10, 20"); }} }}
    }}
  }}
}}
"""


def rows(high=0.0, low=0.0, n=3, slew=100.0, gap=0.0):
    """n taps at 1000 ps; the last one's falling edge is `high` ps early / `low` ps late against its rising edge"""
    out = ["# OT_EDGES v1"]
    for i in range(n):
        d = (low - high) if i == n - 1 else 0.0
        out += [f"T t{i} 1000 {1000 - gap} {slew}", f"F t{i} {1000 + d} {1000 + d - gap} {slew}"]
    return "\n".join(out) + "\n"


@pytest.fixture
def run(tmp_path):
    """library minimum 100 ps at a slew of 100 ps; T/2 = 416.5: a tap may lose 416.5 - 100 - 50 = 266.5 ps"""
    (tmp_path / "lib").mkdir()
    for c in CP.CORNERS:
        (tmp_path / "lib" / CP.SEQ_LIB.format(c=c)).write_text(LIB.format(a=40, b=100))
        (tmp_path / f"arr_{c}.txt").write_text(rows())
    return tmp_path


def go(d, **kw):
    return CP.check(d, d / "lib", **kw)


def test_a_clean_tree_passes_at_the_taps_and_fully_only_with_everything_given(run):
    r = go(run)
    x = r["corners"]["FF"]
    assert r["verdict"] == "TAPS-ONLY" and r["not_given"] == ["--block-ps", "--noise-ps", "--sram"]
    assert x["high_min_ps"] == x["low_min_ps"] == 416.5 and x["library_ps"] == 100 and x["limit_ps"] == 150 and x["limit_from"].startswith("DFFHQNx1 rise")
    (run / "m_tt.lib").write_text('cell (M) { min_pulse_width_high : 120; min_pulse_width_low : "90"; }')
    (run / "m_ff.lib").write_text("cell (M) { min_pulse_width_high : 80; }")
    r = go(run, block_ps=20.0, noise_ps=10.0, sram=(str(run / "m_tt.lib"), str(run / "m_ff.lib")))
    assert r["verdict"] == "PASS" and r["corners"]["TT"]["limit_ps"] == 200 and r["corners"]["FF"]["limit_ps"] == 180
    assert r["corners"]["TT"]["macros_ps"] == 120 and r["corners"]["TT"]["macro_libs"] == 1


@pytest.mark.parametrize("phase", ["high", "low"])
def test_a_tap_just_above_and_just_below_the_limit(run, phase):
    for loss, ok in ((266.4, True), (266.6, False)):
        (run / "arr_FF.txt").write_text(rows(**{phase: loss}))
        r = go(run)
        assert (r["verdict"] != "FAIL") is ok and r["corners"]["FF"]["below"] == (0 if ok else 1)
        assert r["corners"]["FF"][f"{phase}_min_tap"] == "t2" and r["corners"]["TT"]["ok"]


def test_the_late_early_gap_is_no_pulse_loss_but_a_falling_edge_late_on_both_sides_is(run):
    (run / "arr_FF.txt").write_text(rows(gap=400.0))
    assert go(run)["verdict"] == "TAPS-ONLY"
    (run / "arr_FF.txt").write_text(rows(low=300.0, gap=400.0))
    assert go(run)["verdict"] == "FAIL"


def test_one_side_alone_is_enough_to_fail(run):
    (run / "arr_FF.txt").write_text("T a 1000 1000 100\nF a 1000 700 100\n")
    x = go(run)["corners"]["FF"]
    assert not x["ok"] and x["high_min_ps"] == 116.5 and x["low_min_ps"] == 416.5


def test_missing_or_broken_input_fails_with_the_reason(run):
    good = rows()
    for text, why in ((None, "missing"), ("", "0 rise rows"), (good.replace("F t1", "F t9"), "2 without a partner"), ("T t0 1 1 5\n", "0 fall rows"),
                      (good.replace("F t1 1000.0", "F t1 INF"), "no arrival"), (good + "F t1 1 1 1\n", "two F rows")):
        f = run / "arr_FF.txt"
        f.write_text(text) if text is not None else f.unlink()
        r = go(run)
        assert r["verdict"] == "FAIL" and why in r["corners"]["FF"]["why"] and r["corners"]["TT"]["ok"], (why, r)


def test_a_library_without_a_minimum_fails(run):
    p = run / "lib" / CP.SEQ_LIB.format(c="TT")
    p.write_text(LIB.format(a=40, b=100).replace("min_pulse_width", "removal_rising"))
    r = go(run)
    assert r["verdict"] == "FAIL" and "no library minimum" in r["corners"]["TT"]["why"]
    p.unlink()
    assert "no library minimum" in go(run)["corners"]["TT"]["why"]
    gzip.open(f"{p}.gz", "wt").write(LIB.format(a=40, b=100))
    assert go(run)["corners"]["TT"]["library_ps"] == 100
    assert CP.check(run, None)["verdict"] == "FAIL"


def test_a_clock_gate_that_needs_more_than_the_flops_sets_the_limit(run):
    """review of #1377: ICGx8DC needs 100.7 ps at TT and 80 ps of slew, the flops 80.6"""
    gate = """  cell (ICGx8DC_ASAP7_75t_R) {
    pin (CLK) { timing () { timing_type : "min_pulse_width"; rise_constraint (t) { index_1 ("0, 100"); values ("90, 130"); } } }
  }
"""
    p = run / "lib" / CP.SEQ_LIB.format(c="TT")
    p.write_text(LIB.format(a=40, b=100).replace("  cell (DFF", gate + "  cell (DFF"))
    (run / "arr_TT.txt").write_text(rows(high=250.0))                            # 166.5 ps left: enough for the flop (150), not for the gate (180)
    r = go(run)
    x = r["corners"]["TT"]
    assert x["library_ps"] == 130 and x["limit_from"].startswith("ICGx8DC") and r["verdict"] == "FAIL" and r["corners"]["FF"]["ok"]


@pytest.mark.parametrize("slews", [(20, 100, 60), (100, 60, 20), (20, 60, 100)])
def test_the_tap_with_the_worst_slew_sets_the_limit_wherever_it_stands(run, slews):
    (run / "arr_TT.txt").write_text("".join(f"T t{i} 1000 1000 {s}\nF t{i} 1000 1000 20\n" for i, s in enumerate(slews)))
    assert go(run)["corners"]["TT"]["library_ps"] == 100
    (run / "arr_TT.txt").write_text("".join(f"T t{i} 1000 1000 20\nF t{i} 1000 1000 {s}\n" for i, s in enumerate(slews)))      # the falling edges alone
    assert go(run)["corners"]["TT"]["library_ps"] == 100


def test_the_limit_is_read_at_the_worst_slew_and_past_the_table(run):
    for s, lim in ((50.0, 70.0), (0.0, 40.0), (200.0, 160.0)):
        (run / "arr_TT.txt").write_text(rows(slew=s))
        assert go(run)["corners"]["TT"]["library_ps"] == pytest.approx(lim)
    (run / "arr_TT.txt").write_text("T a 1 1\nF a 1 1\n")
    x = go(run)["corners"]["TT"]
    assert x["slew_ps"] == CP.SLEW_DEFAULT_PS and not x["slew_measured"]


def test_macros_only_those_of_the_plan_and_none_found_is_a_failure(run):
    for n, v in (("used", 200), ("other", 390)):
        for c in ("tt", "ff"):
            (run / f"{n}_{c}.lib").write_text(f"cell ({n}) {{ min_pulse_width_low : {v}; }}")
    plan = run / "plan.json"
    plan.write_text('{"macro": "used"}')
    pat = (str(run / "*_tt.lib"), str(run / "*_ff.lib"))
    assert go(run, sram=pat)["corners"]["TT"]["macros_ps"] == 390 and go(run, sram=pat)["verdict"] == "FAIL"
    assert go(run, sram=pat, plan=plan)["corners"]["TT"]["macros_ps"] == 200
    r = go(run, sram=(pat[0], str(run / "none*")))
    assert r["verdict"] == "FAIL" and "no macro minimum" in r["corners"]["FF"]["why"]
    with pytest.raises(ValueError):
        go(run, sram=(pat[0],))


def test_exit_codes(run, capsys):
    a = [str(run), "--libdir", str(run / "lib")]
    assert CP.main(a) == 2 and "no number may be released" in capsys.readouterr().out
    (run / "arr_FF.txt").unlink()
    assert CP.main(a + ["--json", str(run / "o.json")]) == 1 and json.loads((run / "o.json").read_text())["verdict"] == "FAIL"


@pytest.mark.parametrize("loss,rc", [(0.0, 0), (300.0, 1)])
def test_the_die_clock_report_fails_on_a_lost_pulse_and_still_writes_everything(run, monkeypatch, loss, rc):
    (run / "arr_FF.txt").write_text(rows(low=loss))
    taps = [dict(port=f"t{i}", part=f"p{i}", tap="clk", path=[], early_ps=0.0) for i in range(3)]
    (run / "tree.json").write_text(json.dumps(dict(meta={}, taps=taps)))
    monkeypatch.setattr(DC.S, "load", lambda p: {})
    monkeypatch.setattr(DC.S, "Plan", lambda *a: argparse.Namespace(budgets={}))
    monkeypatch.setattr(DC, "seam_pairs", lambda *a: {})
    monkeypatch.setattr(DC, "intra_pairs", lambda *a: [])
    monkeypatch.setattr(DC, "find_libdir", lambda arg=None: arg)
    (run / "plan.json").write_text("{}")
    assert DC.main(["report", str(run), "--plan", str(run / "plan.json"), "--libdir", str(run / "lib")]) == rc
    rep = json.loads((run / "clock_report.json").read_text())
    assert rep["pulse_check"]["verdict"] == ("FAIL" if rc else "TAPS-ONLY") and (run / "spine_FF.json").is_file()
