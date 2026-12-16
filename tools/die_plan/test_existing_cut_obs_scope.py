"""Pin the CURRENT scope of abstract_exact's OBS and pin scanners on a multi-MACRO LEF.

These tests assert what the code does TODAY. They do not assert that it is right, and merging them changes no
behaviour. They exist because the behaviour is currently incidental: no fixture in this directory had more than
one MACRO, so nothing recorded which scanner reads which part of the file, and a reader had to infer it from the
loop bodies.

WHAT THEY RECORD. The two scanners disagree about scope:

  * non_pg_pin_rects stops at the first OBS, so it reads the FIRST macro's pins only.
  * existing_cut_obs scans every OBS section in the file, so it reads EVERY macro's cut metal.

add_cut_obs takes the macro name and SIZE from the first MACRO, the pins from non_pg_pin_rects, and the
already-present set from existing_cut_obs -- so a sibling macro's cut rect lands in the "already have" set for a
core that does not declare it. The ingredient is demonstrated below. An end-to-end suppression case was NOT
demonstrated during the 12-16 mutation sweep: in the shape tried, select_cuts selected nothing in either arm, so
there was nothing to suppress. That is why this file pins the scope and stops there, rather than asserting a
defect. Whether the two scanners SHOULD agree is a behavioural call for the abstract_exact owner, and if the
answer is yes, these tests are the ones to update -- deliberately, with the diff showing what changed.

Reproduce the ingredient in one command:

    python3 -I -c "import sys; sys.path.insert(0,'tools/die_plan'); \
import lef_fixture as F, abstract_exact as AE; \
print(AE.existing_cut_obs(F.one_macro_no_cut().splitlines(keepends=True))); \
print(AE.existing_cut_obs(F.two_macros_only_sibling_has_the_cut().splitlines(keepends=True)))"

Context: the 12-16 fleet mutation sweep (COORD-RULE-MUTATE-GUARDS-1216) found that a two-MACRO view defeats
several cut/OBS guards in this tree while their suites stay green, and that the single cause was the absence of
any multi-MACRO fixture to test them against. lef_fixture.py is that fixture; this is its first consumer.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_exact as AE  # noqa: E402
import lef_fixture as F  # noqa: E402

CUT_NM = (1000, 1000, 1200, 1200)


def test_the_fixture_really_builds_two_macros_and_only_the_sibling_has_the_cut():
    """Guard the guard: if the fixture stopped producing two macros, every test below would pass vacuously."""
    one, two = F.one_macro_no_cut(), F.two_macros_only_sibling_has_the_cut()
    assert one.count("\nMACRO ") + one.startswith("MACRO ") == 1, one
    assert two.count("MACRO ") == 2, two
    assert "LAYER V4 ;" in two and "LAYER V4 ;" not in one
    # and the cut sits in the SIBLING's body, not the core's
    core_body, sibling_body = two.split("MACRO other")[0], "MACRO other" + two.split("MACRO other")[1]
    assert "LAYER V4 ;" not in core_body, "fixture broken: the core must not declare the cut"
    assert "LAYER V4 ;" in sibling_body


def test_existing_cut_obs_reads_every_macro_in_the_file():
    """CURRENT behaviour: whole-file scope. A sibling's cut is reported for a core that has none."""
    one = AE.existing_cut_obs(F.one_macro_no_cut().splitlines(keepends=True))
    two = AE.existing_cut_obs(F.two_macros_only_sibling_has_the_cut().splitlines(keepends=True))
    assert one == {}, "the core alone declares no cut OBS"
    assert two == {"V4": {CUT_NM}}, (
        "existing_cut_obs credits the view with the SIBLING macro's cut; it does not stop at the first macro")


def test_non_pg_pin_rects_reads_only_the_first_macro():
    """CURRENT behaviour: first-macro scope, because the scan stops at the first OBS."""
    one = AE.non_pg_pin_rects(F.one_macro_no_cut().splitlines(keepends=True))
    two = AE.non_pg_pin_rects(F.two_macros_only_sibling_has_the_cut().splitlines(keepends=True))
    assert one == two, "adding a second macro must not change the pin set under first-macro scope"
    assert one == {"M2": [CUT_NM]}, one


def test_the_two_scanners_disagree_about_scope():
    """The asymmetry itself, stated in one place so a future reader does not have to derive it from two loops.

    This is the record of the thing the mutation sweep found. If someone macro-scopes existing_cut_obs, this test
    fails and that is correct -- update it, do not delete it.
    """
    lines = F.two_macros_only_sibling_has_the_cut().splitlines(keepends=True)
    pins_scope_changed = AE.non_pg_pin_rects(lines) != AE.non_pg_pin_rects(
        F.one_macro_no_cut().splitlines(keepends=True))
    obs_scope_changed = AE.existing_cut_obs(lines) != AE.existing_cut_obs(
        F.one_macro_no_cut().splitlines(keepends=True))
    assert not pins_scope_changed, "pin scan is first-macro scoped"
    assert obs_scope_changed, "OBS scan is whole-file scoped"
