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


def test_existing_cut_obs_reads_only_the_first_macro():
    """DELIBERATELY UPDATED by the #85 fix: first-macro scope.  A sibling's cut is NOT credited to a core that has none;
    before the fix this asserted {"V4": {CUT_NM}} and a two-MACRO LEF defeated cut_lint and add_cut_obs."""
    one = AE.existing_cut_obs(F.one_macro_no_cut().splitlines(keepends=True))
    two = AE.existing_cut_obs(F.two_macros_only_sibling_has_the_cut().splitlines(keepends=True))
    assert one == {}, "the core alone declares no cut OBS"
    assert two == {}, "the sibling macro's cut must not be credited to the core"


def test_existing_cut_obs_still_reads_the_cuts_of_the_first_macro():
    """the other side: a core that DOES declare the cut keeps it, with a sibling after it"""
    core = F.macro("core", pins=[F.pin("a", "M2", F.PIN_BOX)], obs_section=F.obs(("V4", [F.CUT_BOX])))
    text = F.lef(core, F.sibling_with_cut(cut="V5"))
    assert AE.existing_cut_obs(text.splitlines(keepends=True)) == {"V4": {CUT_NM}}


def test_non_pg_pin_rects_reads_only_the_first_macro():
    """CURRENT behaviour: first-macro scope, because the scan stops at the first OBS."""
    one = AE.non_pg_pin_rects(F.one_macro_no_cut().splitlines(keepends=True))
    two = AE.non_pg_pin_rects(F.two_macros_only_sibling_has_the_cut().splitlines(keepends=True))
    assert one == two, "adding a second macro must not change the pin set under first-macro scope"
    assert one == {"M2": [CUT_NM]}, one


def test_the_two_scanners_agree_about_scope():
    """DELIBERATELY UPDATED by the #85 fix (was ..._disagree_...): both scanners are first-macro scoped, so adding a
    sibling changes neither.  If existing_cut_obs is widened back to the whole file this fails and cut_lint is blind again."""
    lines = F.two_macros_only_sibling_has_the_cut().splitlines(keepends=True)
    one = F.one_macro_no_cut().splitlines(keepends=True)
    assert AE.non_pg_pin_rects(lines) == AE.non_pg_pin_rects(one), "pin scan is first-macro scoped"
    assert AE.existing_cut_obs(lines) == AE.existing_cut_obs(one), "OBS scan is first-macro scoped"
