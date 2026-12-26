"""TOOLFIX 12-24 (COORD, rt 1841a0b61abd, cl89 records): an sdc_lint that did not evaluate the SDC (a stale sdc_lint.py without a newer kit-context argument, or any
tool exception) is NOT RUN with a TOOL ERROR reason, never FAIL; a parser limit of the lint (SdcLintError) and real lint errors stay FAIL; a clean lint is PASS."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sdc_lint  # noqa: E402
import signoff  # noqa: E402

CTX = dict(period_ps=833.0, insertion_ps=250.0, insertion_tol_ps=40.0, clock_ports=["ck"], inputs=[], outputs=[])


def run(tmp_path, monkeypatch, lint, **extra):
    monkeypatch.setattr(sdc_lint, "lint", lint)
    sdc = tmp_path / "constraint.sdc"
    sdc.write_text("create_clock -name clk -period 833\n")
    c = tmp_path / "sdc_lint.json"
    c.write_text(json.dumps(dict(CTX, **extra)))
    return signoff.run_sdc_lint(dict(sdc=str(sdc), sdc_lint_ctx=str(c), sdc_source="kit"), dict(clock_ports=["ck"], inputs=[], outputs=[]))


def stale_lint(text, period_ps=None, insertion_ps=None, insertion_tol_ps=None, clock_ports=None, inputs=None, outputs=None, **_unused):
    return []


def old_lint(text, period_ps=None, insertion_ps=None, insertion_tol_ps=None, clock_ports=None, inputs=None, outputs=None):    # no hold_out_min_applied_ps, no **kw
    return []


def test_a_stale_lint_without_the_kit_context_argument_is_not_run(tmp_path, monkeypatch):
    r = run(tmp_path, monkeypatch, old_lint, hold_out_min_applied_ps=12.0)
    assert r["verdict"] == "NOT RUN" and r["tool_error"] is True and "hold_out_min_applied_ps" in r["reason"] and "a stale sdc_lint.py" in r["reason"] and r["n_errors"] == 0


def test_a_tool_exception_is_not_run_a_parser_limit_and_real_errors_stay_fail(tmp_path, monkeypatch):
    def boom(text, **k):
        raise TypeError("lint() got an unexpected keyword argument 'x'")
    r = run(tmp_path, monkeypatch, boom)
    assert r["verdict"] == "NOT RUN" and "TypeError" in r["reason"]

    def limit(text, **k):
        raise sdc_lint.SdcLintError("unbalanced [ in: x")
    r = run(tmp_path, monkeypatch, limit)
    assert r["verdict"] == "FAIL" and "could not evaluate" in r["errors"][0]
    r = run(tmp_path, monkeypatch, lambda text, **k: ["period wrong"])
    assert r["verdict"] == "FAIL" and r["errors"] == ["period wrong"]


def test_a_clean_lint_with_an_accepting_signature_is_pass(tmp_path, monkeypatch):
    assert run(tmp_path, monkeypatch, lambda text, **k: [], hold_out_min_applied_ps=12.0)["verdict"] == "PASS"
    assert run(tmp_path, monkeypatch, old_lint)["verdict"] == "PASS"                      # an old lint is fine while the context carries nothing it does not know
