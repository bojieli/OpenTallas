"""VIA FIDELITY (#85 review fixes): macro scope of cut_lint, and the three pieces of wiring that had no test.

  * cut_lint / add_cut_obs on a two-MACRO LEF whose core is cut-blind and whose sibling declares a V4 OBS (the review's
    reproduction: cut_lint returned {} -> PASS);
  * kit_gen_lint.abstract_via_obs and its registration in lint();
  * the kit_wave rule that classes `GEN_LINT FAIL abstract_via_obs` as FLOW;
  * gen_phys passing --require-cuts to `abstract_exact.py form`, on every path (export failed or not).
"""
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "autopilot"))
import abstract_exact as AE  # noqa: E402
import kit_gen_lint as GL  # noqa: E402
from test_abstract_exact_cuts import AT_PIN, BLANKET, CUTS  # noqa: E402

SIBLING = ("MACRO other\n  CLASS BLOCK ;\n  SIZE 100 BY 50 ;\n  OBS\n    LAYER V4 ;\n     RECT  1 1 1.2 1.2 ;\n"
           "    LAYER V5 ;\n     RECT  1 1 1.2 1.2 ;\n  END\nEND other\n")


def two_macro_view(tmp_path, sibling=SIBLING):
    p = tmp_path / "two.lef"
    p.write_text(BLANKET + sibling)
    return p


# ------------------------------------------------------------ macro scope

def test_cut_lint_is_not_fooled_by_a_sibling_macro_that_declares_the_cut(tmp_path):
    """the review's reproduction: core cut-blind + sibling with V4/V5 OBS returned {} (PASS)"""
    one = tmp_path / "one.lef"
    one.write_text(BLANKET)
    assert set(AE.cut_lint(one, CUTS)) == {"V4", "V5"}, "baseline: the single-macro view is flagged"
    miss = AE.cut_lint(two_macro_view(tmp_path), CUTS)
    assert set(miss) == {"V4", "V5"}, miss
    assert miss["V4"]["view_obs"] == 0 and miss["V4"]["core_selected"] >= 1


def test_the_fixture_sibling_really_declares_the_cut_layers(tmp_path):
    """guard the guard: whole-file reading must see the sibling's cuts, or the test above is vacuous"""
    text = two_macro_view(tmp_path).read_text()
    assert text.count("MACRO ") == 2 and "LAYER V4 ;" in text.split("MACRO other")[1]
    assert "LAYER V4 ;" not in text.split("MACRO other")[0]


def test_add_cut_obs_still_writes_the_cores_cuts_when_a_sibling_declares_others(tmp_path):
    src, dst = two_macro_view(tmp_path), tmp_path / "out.lef"
    added = AE.add_cut_obs(src, dst, CUTS)
    assert set(added) == {"V4", "V5"}, added
    assert AE.cut_lint(dst, CUTS) == {}


# ------------------------------------------------------------ kit_gen_lint.abstract_via_obs

def kit(tmp_path, receipt=None, raw=None):
    if receipt is not None:
        (tmp_path / "abstract_exact_receipt.json").write_text(json.dumps(receipt))
    if raw is not None:
        (tmp_path / "abstract_exact_receipt.json").write_text(raw)
    return tmp_path


def test_lint_is_na_without_a_receipt(tmp_path):
    """pinned as-is: an absent receipt is NA ("no generated abstract"), reported as applies=False, never as a pass"""
    assert GL.abstract_via_obs(kit(tmp_path)) == ([], False)


def test_lint_fails_a_receipt_that_names_missing_cut_layers(tmp_path):
    errs, applies = GL.abstract_via_obs(kit(tmp_path, dict(cut_missing={"V4": dict(core_selected=3, view_obs=0)},
                                                           out_sha256="abc")))
    assert applies and len(errs) == 1 and "V4 core_selected=3" in errs[0] and "abc" in errs[0]


def test_lint_passes_a_clean_receipt(tmp_path):
    assert GL.abstract_via_obs(kit(tmp_path, dict(cut_missing={}, verdict="OK"))) == ([], True)


def test_lint_fails_a_require_cuts_refusal(tmp_path):
    errs, applies = GL.abstract_via_obs(kit(tmp_path, dict(verdict="REFUSED",
                                                           problems=["--require-cuts: no cuts offered"])))
    assert applies and len(errs) == 1 and "refused" in errs[0]


def test_lint_ignores_a_refusal_for_another_reason(tmp_path):
    assert GL.abstract_via_obs(kit(tmp_path, dict(verdict="REFUSED", problems=["something else"]))) == ([], True)


def test_lint_fails_a_cut_obs_error(tmp_path):
    errs, applies = GL.abstract_via_obs(kit(tmp_path, dict(cut_obs_error="OSError('x')")))
    assert applies and len(errs) == 1 and "OSError" in errs[0]


def test_lint_fails_an_unreadable_receipt(tmp_path):
    errs, applies = GL.abstract_via_obs(kit(tmp_path, raw="{not json"))
    assert applies and len(errs) == 1 and "not read" in errs[0]


@pytest.mark.parametrize("receipt, verdict", [(None, "NA"), (dict(cut_missing={}), "PASS"),
                                              (dict(cut_missing={"V4": dict(core_selected=1)}), "FAIL")])
def test_lint_registers_the_check_in_lint(tmp_path, receipt, verdict):
    """lint() must run abstract_via_obs and carry its verdict into checks (deleting the put() line must go red)"""
    (tmp_path / "config.mk").write_text("")
    kit(tmp_path, receipt)
    res = GL.lint(tmp_path, yosys=False)
    assert res["checks"]["abstract_via_obs"]["verdict"] == verdict, res["checks"].get("abstract_via_obs")


# ------------------------------------------------------------ kit_wave rule

def test_kit_wave_classes_the_abstract_via_obs_fail_as_flow():
    import kit_wave
    cls, reason = kit_wave.classify("gen_lint", "  - GEN_LINT FAIL abstract_via_obs: the generated view omits cut layers\n")
    assert cls == "FLOW" and "abstract_via_obs" in reason, (cls, reason)


# ------------------------------------------------------------ gen_phys wiring

def test_gen_phys_passes_require_cuts_to_every_form_call_after_the_export_attempt():
    src = (HERE / "gen_phys.py").read_text()
    form = [m.start() for m in re.finditer(r"abstract_exact\.py form ", src)]
    assert len(form) == 1, "expected exactly one abstract_exact form call in the kit shell, found %d" % len(form)
    export_ok = src.index('AC=\\"--cuts /work/abstract_exact_cuts.json\\"')
    req = [m.start() for m in re.finditer(r'AC=\\"\\\$AC --require-cuts\\"', src)]
    assert len(req) == 1, "AC must be given --require-cuts exactly once (found %d)" % len(req)
    assert export_ok < req[0] < form[0], "--require-cuts must be added AFTER the cut export attempt and BEFORE the form call"
    assert "\\$AC >> /work/abstract_exact.log" in src[form[0]:form[0] + 400], "form must be called with $AC"


# ------------------------------------------------------------ the CLI hop (main -> form)

def test_cli_form_require_cuts_refuses_a_cut_blind_view_with_rc_2(tmp_path):
    """dropping `a.require_cuts` from main()'s form() call kept every test green and the CLI published a cut-blind view rc 0"""
    from test_abstract_exact_cuts import files
    b, d, _ = files(tmp_path)
    out, r = tmp_path / "out.lef", tmp_path / "r.json"
    rc = AE.main(["form", "--base", str(b), "--detail", str(d), "--out", str(out), "--receipt", str(r), "--require-cuts"])
    assert rc == 2 and not out.exists()
    assert json.loads(r.read_text())["verdict"] == "REFUSED"


def test_cli_form_without_require_cuts_still_publishes(tmp_path):
    from test_abstract_exact_cuts import files
    b, d, _ = files(tmp_path)
    out = tmp_path / "out.lef"
    assert AE.main(["form", "--base", str(b), "--detail", str(d), "--out", str(out)]) == 0 and out.exists()


def test_cli_form_require_cuts_accepts_an_offered_cut_file(tmp_path):
    from test_abstract_exact_cuts import files
    b, d, c = files(tmp_path)
    out = tmp_path / "out.lef"
    assert AE.main(["form", "--base", str(b), "--detail", str(d), "--out", str(out), "--cuts", str(c), "--require-cuts"]) == 0
