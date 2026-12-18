"""TEST-FIX 12-16: the sparse-checkout guard in conftest.py must advise the MINIMAL cone, not a wider one.

conftest.pytest_sessionstart computes `missing` from REQUIRED_DIRS -- the exact directories the suite needs -- and
then has to put that answer in its own error message.  It used to discard it and hardcode `tools physical rtl`
instead, which pulls in physical/die_plan (206 MB of plan artefacts) and hands back most of the space a sparse
checkout saves, while still reading as "you have complied".

These tests drive the guard against throwaway roots rather than re-narrowing a real worktree, so nothing here
depends on how the checkout running them is configured.
"""
import importlib.util
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent


def load_conftest(root):
    """A private copy of conftest.py with ROOT pointed at a throwaway tree (never the live checkout)."""
    spec = importlib.util.spec_from_file_location("die_plan_conftest_under_test", HERE / "conftest.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.ROOT = Path(root)
    return mod


def guard_error(tmp_path, present=()):
    """The UsageError text for a root holding only `present` of REQUIRED_DIRS, or None when the guard passes."""
    mod = load_conftest(tmp_path)
    for d in present:
        (tmp_path / d).mkdir(parents=True, exist_ok=True)
    try:
        mod.pytest_sessionstart(session=None)
    except pytest.UsageError as e:
        return str(e)
    return None


def test_required_dirs_is_not_empty():
    """COORD-RULE-VACUOUS-CHECK-1216: an empty requirement would make the guard pass by examining nothing."""
    mod = load_conftest(HERE)
    assert mod.REQUIRED_DIRS, "REQUIRED_DIRS is empty: the guard would never fail and never check anything"


def test_guard_fires_when_every_required_dir_is_absent(tmp_path):
    err = guard_error(tmp_path)
    assert err is not None
    for d in load_conftest(tmp_path).REQUIRED_DIRS:
        assert d in err                                     # it names what is missing, not just that something is


def test_guard_passes_only_when_all_required_dirs_are_present(tmp_path):
    mod = load_conftest(tmp_path)
    assert guard_error(tmp_path, present=mod.REQUIRED_DIRS[:1]) is not None   # a partial cone still fails
    assert guard_error(tmp_path, present=mod.REQUIRED_DIRS) is None


def test_remedy_names_exactly_the_missing_dirs_and_nothing_wider(tmp_path):
    """The point of the fix: the remedy is built from `missing`, so it can never advise a wider cone again."""
    mod = load_conftest(tmp_path)
    err = guard_error(tmp_path, present=mod.REQUIRED_DIRS[:1])
    still_missing = [d for d in mod.REQUIRED_DIRS if d not in mod.REQUIRED_DIRS[:1]]
    assert "sparse-checkout add %s" % " ".join(still_missing) in err
    # the directory already present is NOT re-suggested, which is what proves the remedy tracks `missing`
    assert "add %s" % mod.REQUIRED_DIRS[0] not in err


def test_remedy_says_add_not_set_so_an_existing_cone_is_not_replaced(tmp_path):
    err = guard_error(tmp_path)
    assert "sparse-checkout add " in err
    assert "sparse-checkout set " not in err                # `set` would silently drop the lane's existing paths


def test_remedy_never_advises_replacing_the_cone_with_the_broad_tree(tmp_path):
    """The original defect: `tools physical rtl` as a wholesale REPLACEMENT cone."""
    err = guard_error(tmp_path)
    assert "add tools physical rtl" not in err
    assert "set --cone tools physical rtl" not in err


def test_full_suite_requirement_is_in_the_raised_text_not_only_the_docstring(tmp_path):
    """The blocker on the first revision: naming only REQUIRED_DIRS left a full-suite lane still red.

    A lane that hits this error does not read the module docstring -- the raised text is all that reaches it -- so
    the run-time directories must be named HERE even though the guard cannot detect their absence.
    """
    mod = load_conftest(tmp_path)
    err = guard_error(tmp_path)
    assert mod.FULL_SUITE_DIRS, "FULL_SUITE_DIRS is empty: the suite advice would name nothing"
    for d in mod.FULL_SUITE_DIRS:
        assert d in err, d
    assert "physical/die_plan" in err and "rtl/common" in err     # the two that dominate the 45 failures


def test_the_two_answers_are_distinguishable_not_merged_into_one_cone(tmp_path):
    """A lane running ONE test and a lane running the SUITE need different cones; the message gives both."""
    mod = load_conftest(tmp_path)
    err = guard_error(tmp_path)
    this_run, _, full = err.partition("For the FULL")
    assert full, "the message does not separate the full-suite answer"
    assert "For THIS test run" in this_run
    # the immediate answer offers only what the guard measured; the suite extras live on the other side
    for d in mod.FULL_SUITE_DIRS:
        assert d not in this_run, d
    for d in mod.REQUIRED_DIRS:
        assert d in this_run, d


def test_suite_advice_is_dropped_when_those_dirs_are_already_present(tmp_path):
    """No noise: a lane that already has the wide cone and is only missing a REQUIRED_DIR is not told to re-add."""
    mod = load_conftest(tmp_path)
    for d in mod.FULL_SUITE_DIRS:
        (tmp_path / d).mkdir(parents=True, exist_ok=True)
    err = guard_error(tmp_path, present=mod.FULL_SUITE_DIRS)
    assert err is not None and "For the FULL" not in err
    assert "physical/die_plan" not in err


def test_the_suite_command_includes_both_sets_so_one_paste_fixes_both(tmp_path):
    mod = load_conftest(tmp_path)
    err = guard_error(tmp_path)
    want = " ".join(list(mod.REQUIRED_DIRS) + list(mod.FULL_SUITE_DIRS))
    assert "sparse-checkout add %s" % want in err

def test_shipped_cones_are_pinned_literally_not_read_back_from_the_module(tmp_path):
    """#99 review: every other test derives its expectation from mod.REQUIRED_DIRS / FULL_SUITE_DIRS, so widening them
    (the original defect: advising `physical`, 206 MB) stayed green.  Pin the shipped values as literals here."""
    mod = load_conftest(tmp_path)
    assert mod.REQUIRED_DIRS == ("physical/common_flow", "tools/autopilot")
    assert mod.FULL_SUITE_DIRS == ("physical/die_plan", "rtl/common", "tools/fleet", "tools/dft", "tools/qwen_static_kv")
    err = guard_error(tmp_path)
    # the minimal remedy never carries a bare `physical` / `tools` / `rtl` path component
    this_run = err.partition("For the FULL")[0]
    for bare in ("physical", "tools", "rtl"):
        assert " %s " % bare not in this_run and not this_run.rstrip(". ").endswith(" " + bare), bare
    assert "sparse-checkout add physical/common_flow tools/autopilot" in this_run
