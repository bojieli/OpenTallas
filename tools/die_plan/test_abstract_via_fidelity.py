"""VIA FIDELITY (S81-COLMERGE-R2 12-16): an abstract may not omit a cut layer its own core has at a pin stack.

Cause, measured 12-15 on the 19 first-run S81 column merged decks: write_abstract_lef writes no cut layer, so 17 of 17 masters
carried no V4 at all while every core GDS has a V4 at each pin-access stack; the parent router put its own via 24 nm from the
core's (rule 33 nm), giving 447 V4.S.1-2-3 + 2 SHORT.V4 markers in 18 of 18 failing columns.  The cut OBS itself landed with
PR #31; what was still missing is that NOTHING FAILED when the cuts were absent: gen_phys printed "the views get no cut OBS"
and published the cut-blind view anyway, and no check compared a view's cut layers against its core's.

These tests cover the two holes:
  * form(--require-cuts) refuses when no cuts were offered, instead of publishing a view with no cut layer;
  * cut_lint() fails a view that omits a cut layer its core has at a pin, and the same check runs as form's post-condition.
"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_exact as AE  # noqa: E402
from test_abstract_exact_cuts import AT_PIN, BLANKET, CUTS, EXACT, FAR, files  # noqa: E402


def view_without_cuts(tmp_path, name="v.lef"):
    """a formed view with no cut layer at all: what every published S81 column master looked like before PR #31"""
    p = tmp_path / name
    p.write_text(BLANKET)
    return p


# ---------------------------------------------------------------- cut_lint

def test_lint_fails_a_view_that_omits_a_cut_layer_its_core_has_at_a_pin(tmp_path):
    miss = AE.cut_lint(view_without_cuts(tmp_path), CUTS)
    assert set(miss) == {"V4", "V5"}, miss                      # V3 is not a routing cut layer here
    assert miss["V4"]["view_obs"] == 0 and miss["V4"]["core_selected"] >= 1


def test_lint_passes_a_view_that_declares_them(tmp_path):
    b, d, c = files(tmp_path)
    out = tmp_path / "out.lef"
    assert AE.form(b, d, out, cuts=c) == 0
    assert AE.cut_lint(out, CUTS) == {}


def test_lint_passes_a_core_that_genuinely_has_no_cuts(tmp_path):
    assert AE.cut_lint(view_without_cuts(tmp_path), {}) == {}


def test_lint_ignores_cuts_far_from_any_pin(tmp_path):
    """the metal OBS already keeps the parent away there, so a view need not declare them (same rule as select_cuts)"""
    assert AE.cut_lint(view_without_cuts(tmp_path), {"V4": [list(FAR)]}) == {}


def test_lint_flags_the_pin_stack_cut(tmp_path):
    assert set(AE.cut_lint(view_without_cuts(tmp_path), {"V4": [list(AT_PIN)]})) == {"V4"}


def test_lint_refuses_a_lef_without_size(tmp_path):
    p = tmp_path / "nosize.lef"
    p.write_text("VERSION 5.8 ;\nMACRO core\n  CLASS BLOCK ;\nEND core\n")
    with pytest.raises(ValueError):
        AE.cut_lint(p, CUTS)


# ------------------------------------------------- form --require-cuts

def test_require_cuts_refuses_when_no_cuts_are_offered(tmp_path):
    b, d, _ = files(tmp_path)
    out, r = tmp_path / "out.lef", tmp_path / "r.json"
    assert AE.form(b, d, out, receipt=r, require_cuts=True) == 2
    assert not out.exists(), "a refused form must not publish a cut-blind view"
    rec = json.loads(r.read_text())
    assert rec["verdict"] == "REFUSED"
    assert any("--require-cuts" in p for p in rec["problems"]), rec["problems"]


def test_require_cuts_accepts_a_measured_empty_cut_file(tmp_path):
    """a core with no vias is legitimate: an EXPLICIT empty export is a measurement, not a missing one"""
    b, d, _ = files(tmp_path)
    empty = tmp_path / "empty.json"
    empty.write_text("{}")
    out = tmp_path / "out.lef"
    assert AE.form(b, d, out, cuts=empty, require_cuts=True) == 0
    assert out.exists()


def test_without_require_cuts_the_old_behaviour_is_unchanged(tmp_path):
    b, d, _ = files(tmp_path)
    out = tmp_path / "out.lef"
    assert AE.form(b, d, out) == 0
    assert out.exists()


# --------------------------------------------- form post-condition

def test_form_post_condition_fails_when_the_cuts_do_not_reach_the_view(tmp_path, monkeypatch):
    """add_cut_obs silently writing nothing (a future regression) must fail the form, not ship the view"""
    b, d, c = files(tmp_path)
    out, r = tmp_path / "out.lef", tmp_path / "r.json"
    monkeypatch.setattr(AE, "add_cut_obs", lambda src, dst, cuts: {})     # writes no cut OBS, raises nothing
    assert AE.form(b, d, out, receipt=r, cuts=c) == 2
    rec = json.loads(r.read_text())
    assert set(rec["cut_missing"]) == {"V4", "V5"}, rec.get("cut_missing")
    assert any("does not declare" in p for p in rec.get("problems", [])), rec.get("problems")


def test_form_records_a_clean_post_condition(tmp_path):
    b, d, c = files(tmp_path)
    out, r = tmp_path / "out.lef", tmp_path / "r.json"
    assert AE.form(b, d, out, receipt=r, cuts=c) == 0
    assert json.loads(r.read_text())["cut_missing"] == {}


# ------------------------------------------------------------- CLI

def test_cut_lint_cli_exits_2_and_names_the_layers(tmp_path, capsys):
    lef = view_without_cuts(tmp_path)
    c = tmp_path / "cuts.json"
    c.write_text(json.dumps(CUTS))
    assert AE.main(["cut-lint", "--lef", str(lef), "--cuts", str(c)]) == 2
    got = json.loads(capsys.readouterr().out)
    assert got["verdict"] == "FAIL" and set(got["missing"]) == {"V4", "V5"}
    assert got["lef_sha256"] and got["cuts_sha256"], "the report must pin the exact bytes it judged"


def test_cut_lint_cli_passes_a_faithful_view(tmp_path, capsys):
    b, d, c = files(tmp_path)
    out = tmp_path / "out.lef"
    assert AE.form(b, d, out, cuts=c) == 0
    assert AE.main(["cut-lint", "--lef", str(out), "--cuts", str(c)]) == 0
    assert json.loads(capsys.readouterr().out)["verdict"] == "PASS"
