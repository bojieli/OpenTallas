"""sdc_lint on an OpenROAD write_sdc file (the router's 6_final.sdc): a real trimmed SDC (dsdv_bksel_q, router-written) passes with its
sha256 and the database sha256 in the result; every mutant fails; an unknown command stays an error.
    python3 -m pytest -q tools/die_plan/test_sdc_lint_written.py"""
import json
import re
import sys

import pytest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sdc_lint  # noqa: E402

EX = HERE / "examples" / "written_sdc"
TEXT = (EX / "bksel_q_6_final_trim.sdc").read_text()
PORTS = json.loads((EX / "bksel_q_ports.json").read_text())
DB = "ac34039bf1b1d98894b9777d4a8a6c4368e9408136a96b880c572ccd59bb3993"
KW = dict(unc_setup_ps=0.0, unc_hold_ps=25.0, insertion_ps=790.1, design_name="dsdv_bksel_q")


def _run(tmp_path, text, **over):
    f = tmp_path / "6_final.sdc"
    f.write_text(text)
    return sdc_lint.lint_written_sdc(f, PORTS, db_sha256=DB, **dict(KW, **over))


def test_real_written_sdc_passes_and_carries_shas(tmp_path):
    r = _run(tmp_path, TEXT)
    assert r["verdict"] == "PASS" and r["n_errors"] == 0, r["errors"]
    import hashlib
    assert r["sdc_sha256"] == hashlib.sha256(TEXT.encode()).hexdigest()
    assert r["db_sha256"] == DB


def test_old_lint_rejects_the_written_form():
    # the generator-form lint (written_sdc off) cannot read this file: that is the gap this closes
    err = sdc_lint.lint(TEXT, period_ps=833.0, insertion_ps=790.1, insertion_tol_ps=40.0, clock_ports=PORTS["clock_ports"],
                        inputs=PORTS["inputs"], outputs=PORTS["outputs"], unc_setup_ps=0.0, unc_hold_ps=25.0)
    assert err


def _fails(tmp_path, text, needle=None, **over):
    r = _run(tmp_path, text, **over)
    assert r["verdict"] == "FAIL", "mutant passed"
    if needle:
        assert any(needle in e for e in r["errors"]), r["errors"][:5]


def test_mutant_wrong_period(tmp_path):
    _fails(tmp_path, TEXT.replace("-period 833.0000", "-period 770.0000"))


def test_mutant_missing_input_delay(tmp_path):
    # the lint judges a bus as one port (bits collapse to the bus name): drop every -max delay of the input bus f_c
    lines = [l for l in TEXT.splitlines(keepends=True)
             if not (l.startswith("set_input_delay") and "-max" in l and "{f_c[" in l)]
    assert len(lines) < len(TEXT.splitlines())
    _fails(tmp_path, "".join(lines), "input f_c has no max input delay")


def test_mutant_wrong_latency(tmp_path):
    _fails(tmp_path, TEXT.replace("set_clock_latency -source 790.1000", "set_clock_latency -source 690.1000"))


def test_mutant_uncertainty_removed(tmp_path):
    _fails(tmp_path, re.sub(r"set_clock_uncertainty -setup 0.0000 clk\n", "", TEXT))


def test_mutant_uncertainty_value(tmp_path):
    _fails(tmp_path, TEXT.replace("set_clock_uncertainty -hold 25.0000 clk", "set_clock_uncertainty -hold 5.0000 clk"))


def test_mutant_partial_edge_uncertainty(tmp_path):
    lines = [l for l in TEXT.splitlines(keepends=True)
             if not ("-fall_from [get_clocks {clk}] -fall_to [get_clocks {vclk}]" in l and "-setup" in l)]
    _fails(tmp_path, "".join(lines), "edge-specific")


def test_unknown_command_stays_an_error(tmp_path):
    _fails(tmp_path, TEXT + "set_frobnicate 1 [get_ports {ck}]\n", "forbidden / unknown")


def test_wrong_design_name(tmp_path):
    _fails(tmp_path, TEXT.replace("current_design dsdv_bksel_q", "current_design other_unit"), "current_design")


def test_add_delay_second_clock_is_an_error(tmp_path):
    extra = "set_input_delay 10.0000 -clock [get_clocks {clk}] -max -add_delay [get_ports {rst}]\n"
    _fails(tmp_path, TEXT + extra)


def test_cli_writes_json_with_both_shas(tmp_path):
    f = tmp_path / "6_final.sdc"
    f.write_text(TEXT)
    out = tmp_path / "o.json"
    db = tmp_path / "base.odb"
    db.write_bytes(b"x")
    DBX = __import__("hashlib").sha256(b"x").hexdigest()
    rc = sdc_lint.main(["written", "--sdc", str(f), "--ports", str(EX / "bksel_q_ports.json"), "--db-sha256", DBX,
                        "--design", "dsdv_bksel_q", "--unc-setup", "0", "--unc-hold", "25", "--insertion-ps", "790.1",
                        "--db", str(db), "--out", str(out)])
    d = json.loads(out.read_text())
    assert rc == 0 and d["verdict"] == "PASS" and d["db_sha256"] == DBX and d["db_check"].startswith("hashed") and len(d["sdc_sha256"]) == 64


def test_flow_design_rules_exact_forms_only(tmp_path):
    ok = TEXT + "set_max_fanout 24.0000 [current_design]\nset_max_transition 1000000.0000 [current_design]\n"
    assert _run(tmp_path, ok)["verdict"] == "PASS"
    _fails(tmp_path, TEXT + "set_max_transition 120.0000 [current_design]\n", "real limit")
    _fails(tmp_path, TEXT + "set_max_fanout 200 [current_design]\n", "1..64")
    _fails(tmp_path, TEXT + "set_max_fanout 8 [get_ports {rst}]\n", "[current_design]")


def _plain(text, **over):
    kw = dict(period_ps=833.0, insertion_ps=790.1, insertion_tol_ps=40.0, clock_ports=PORTS["clock_ports"], inputs=PORTS["inputs"],
              outputs=PORTS["outputs"], unc_setup_ps=0.0, unc_hold_ps=25.0)
    return sdc_lint.lint(text, **dict(kw, **over))


def test_written_forms_stay_errors_without_written_sdc():
    # the opt-in gate: each written-only form is an error in the generator-form lint (guards the written_sdc switch itself)
    base = "".join(l for l in TEXT.splitlines(keepends=True) if "current_design" not in l)
    for extra, needle in (("current_design x\n", "forbidden / unknown SDC command (fail-closed): current_design x"),
                          ("set_propagated_clock [get_clocks {clk}]\n", "forbidden / unknown SDC command (fail-closed): set_propagated_clock"),
                          ("set_max_transition 1000000.0000 [current_design]\n", "forbidden / unknown SDC command (fail-closed): set_max_transition"),
                          ("set_max_fanout 8 [current_design]\n", "ring_fanout")):
        assert any(needle in e for e in _plain(base + extra)), extra
    assert any("unsupported delay option" in e for e in _plain(TEXT)), "-add_delay must stay unsupported without written_sdc"
    assert any("edge-specific" in e for e in _plain(TEXT))


def test_list_must_not_mix_kinds():
    ctx = sdc_lint.Ctx(["a"], ["o"], ["ck"])
    ctx.clocks = {"clk": ["ck"]}
    assert sdc_lint._eval_obj(ctx, "[list [get_ports {a}] [get_ports {ck}]]")[0] == "ports"
    with pytest.raises(sdc_lint.SdcLintError, match="mixes"):
        sdc_lint._eval_obj(ctx, "[list [get_ports {a}] [get_clocks {clk}]]")


def test_edge_values_must_be_equal(tmp_path):
    lines = TEXT.replace("-fall_from [get_clocks {clk}] -fall_to [get_clocks {vclk}]  -setup 0.0000",
                         "-fall_from [get_clocks {clk}] -fall_to [get_clocks {vclk}]  -setup 7.0000")
    assert lines != TEXT
    _fails(tmp_path, lines, "edge-specific")


def test_fanout_must_be_an_integer(tmp_path):
    _fails(tmp_path, TEXT + "set_max_fanout 2.5 [current_design]\n", "1..64")


def test_propagated_clock_form(tmp_path):
    _fails(tmp_path, TEXT + "set_propagated_clock [get_ports {ck}]\n", "set_propagated_clock")
    _fails(tmp_path, TEXT + "set_propagated_clock [get_clocks {clk}] extra\n", "set_propagated_clock")


def test_bare_clock_name_form(tmp_path):
    r = _run(tmp_path, TEXT + "set_clock_uncertainty -setup 0.0000 9bad\n")
    assert r["verdict"] == "FAIL"
    assert not any("clock not defined" in e and "9bad" in e for e in r["errors"]), "a non-identifier word was taken as a clock name"


def test_duplicate_add_delay_is_an_error(tmp_path):
    line = next(l for l in TEXT.splitlines(keepends=True) if l.startswith("set_input_delay") and "-max" in l)
    _fails(tmp_path, TEXT + line.replace(" 166.6000 ", " 1.0000 "), "given twice")
    _fails(tmp_path, TEXT + line, "given twice")


def test_design_and_insertion_are_required(tmp_path):
    f = tmp_path / "6_final.sdc"
    f.write_text(TEXT)
    import pytest as _p
    with _p.raises(TypeError):
        sdc_lint.lint_written_sdc(f, PORTS, db_sha256=DB)
    with _p.raises(ValueError):
        sdc_lint.lint_written_sdc(f, PORTS, db_sha256=DB, design_name=None, insertion_ps=790.1)


def test_db_sha_is_checked_when_the_db_is_given(tmp_path):
    db = tmp_path / "base.odb"
    db.write_bytes(b"abc")
    f = tmp_path / "6_final.sdc"
    f.write_text(TEXT)
    r = sdc_lint.lint_written_sdc(f, PORTS, db_sha256=DB, db_path=db, **{k: v for k, v in KW.items() if k != "margin"})
    assert r["verdict"] == "FAIL" and any(e.startswith("db:") for e in r["errors"])
    good = __import__("hashlib").sha256(b"abc").hexdigest()
    r = sdc_lint.lint_written_sdc(f, PORTS, db_sha256=good, db_path=db, **KW)
    assert r["verdict"] == "PASS" and r["db_check"].startswith("hashed")


def test_edge_uncertainty_needs_from_and_to(tmp_path):
    _fails(tmp_path, TEXT + "set_clock_uncertainty -rise_from [get_clocks {clk}] -setup 0.0000\n", "edge-specific uncertainty needs")
    _fails(tmp_path, TEXT + "set_clock_uncertainty -rise_to [get_clocks {vclk}] -setup 0.0000\n", "edge-specific uncertainty needs")


def _line_for(port_bit):
    return next(l for l in TEXT.splitlines() if l.startswith("set_input_delay") and "-max" in l and "{" + port_bit + "}" in l)


def test_duplicate_add_delay_keyed_on_resolved_ports(tmp_path):
    base = _line_for("f_c[1]")
    unbraced = base.replace("{f_c[1]}", "f_c[1]").replace(" 166.6000 ", " 1.0000 ")
    covered = base.replace("[get_ports {f_c[1]}]", "[list [get_ports {f_c[0]}] [get_ports {f_c[1]}]]").replace(" 166.6000 ", " 1.0000 ")
    braced_multi = base.replace("{f_c[1]}", "{f_c[0] f_c[1]}").replace(" 166.6000 ", " 1.0000 ")
    for dup in (unbraced, covered, braced_multi):
        assert dup != base
        _fails(tmp_path, TEXT + dup + "\n", "given twice")


def test_other_bits_are_not_duplicates(tmp_path):
    # a different bit of the same bus with another value is a normal per-bit line, not a duplicate
    base = _line_for("f_c[1]")
    other = base.replace("{f_c[1]}", "{f_c[7]}").replace(" 166.6000 ", " 100.0000 ")
    r = _run(tmp_path, TEXT + other + "\n")
    assert not any("given twice" in e for e in r["errors"]), r["errors"][:3]


def test_bare_clock_uncertainty_form_is_written_only():
    err = _plain(TEXT)
    assert any("set_clock_uncertainty:" in e and " clk" in e for e in err), "bare-clock form must stay an error without written_sdc"
