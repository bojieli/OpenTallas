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


def test_remedy_no_longer_advises_the_broad_tree_it_exists_to_prevent(tmp_path):
    """The regression this file is here for: `tools physical rtl` as the INSTRUCTION, not as the warning."""
    err = guard_error(tmp_path)
    assert "add tools physical rtl" not in err
    assert "set --cone tools physical rtl" not in err
    head = err.split("rather than widening it to")[0]       # the actionable half, before the caveat
    assert "physical rtl" not in head