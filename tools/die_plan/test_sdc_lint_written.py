"""sdc_lint on an OpenROAD write_sdc file (the router's 6_final.sdc): a real trimmed SDC (dsdv_bksel_q, router-written) passes with its
sha256 and the database sha256 in the result; every mutant fails; an unknown command stays an error.
    python3 -m pytest -q tools/die_plan/test_sdc_lint_written.py"""
import json
import re
import sys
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
    rc = sdc_lint.main(["written", "--sdc", str(f), "--ports", str(EX / "bksel_q_ports.json"), "--db-sha256", DB,
                        "--design", "dsdv_bksel_q", "--unc-setup", "0", "--unc-hold", "25", "--insertion-ps", "790.1",
                        "--out", str(out)])
    d = json.loads(out.read_text())
    assert rc == 0 and d["verdict"] == "PASS" and d["db_sha256"] == DB and len(d["sdc_sha256"]) == 64


def test_flow_design_rules_exact_forms_only(tmp_path):
    ok = TEXT + "set_max_fanout 24.0000 [current_design]\nset_max_transition 1000000.0000 [current_design]\n"
    assert _run(tmp_path, ok)["verdict"] == "PASS"
    _fails(tmp_path, TEXT + "set_max_transition 120.0000 [current_design]\n", "real limit")
    _fails(tmp_path, TEXT + "set_max_fanout 200 [current_design]\n", "1..64")
    _fails(tmp_path, TEXT + "set_max_fanout 8 [get_ports {rst}]\n", "[current_design]")
