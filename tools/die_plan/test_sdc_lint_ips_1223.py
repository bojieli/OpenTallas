"""TOOLFIX 12-23 (SIGN-QC-REST coll_n ks897, COORD order 2): the sdc_lint check of a record names the source of the TT insertion in every kit that
brings an sdc_lint.json, not only when kitless synthesised it (#897 wrote the field only in synth_sdc_lint; a donor's sdc_lint.json has none)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import signoff  # noqa: E402

CTX = dict(period_ps=833.0, insertion_ps=250.0, insertion_ff_ps=202.5, insertion_tol_ps=40.0, clock_ports=["clk"], inputs=[], outputs=[],
           unc_setup_ps=0.0, unc_hold_ps=25.0, time_unit_ps=1.0)


def run(tmp_path, **extra):
    sdc = tmp_path / "constraint.sdc"
    sdc.write_text("create_clock -name clk -period 833.0000 [get_ports clk]\n")
    c = tmp_path / "sdc_lint.json"
    c.write_text(json.dumps(dict(CTX, **extra)))
    return signoff.run_sdc_lint(dict(sdc=str(sdc), sdc_source="kit", sdc_lint_ctx=str(c)), dict(clock_ports=["clk"], inputs=[], outputs=[]))


def test_donor_lint_without_the_field_is_labelled(tmp_path):
    r = run(tmp_path)
    assert r["insertion_ps_source"].startswith("kit sdc_lint.json") and "donor" not in r["insertion_ps_source"]     # LINT-OWN 12-24: "donor" only when a foreign file is used
    assert "NOT INDEPENDENT" not in r["mode"]          # a label only: the mode text of a donor kit is unchanged
    assert "insertion_ps_source" not in json.loads((tmp_path / "sdc_lint.json").read_text())      # the donor file itself is not edited


def test_synthesised_values_are_passed_through(tmp_path):
    assert run(tmp_path, insertion_ps_source="record")["insertion_ps_source"] == "record"
    r = run(tmp_path, insertion_ps_source="post-route SDC")
    assert r["insertion_ps_source"] == "post-route SDC" and "NOT INDEPENDENT" in r["mode"]


def test_derived_lint_without_a_kit_context_has_no_field(tmp_path):
    sdc = tmp_path / "constraint.sdc"
    sdc.write_text("create_clock -name clk -period 833.0000 [get_ports clk]\n")
    r = signoff.run_sdc_lint(dict(sdc=str(sdc), sdc_source="x"), dict(clock_ports=["clk"], inputs=[], outputs=[]))
    assert "insertion_ps_source" not in r
