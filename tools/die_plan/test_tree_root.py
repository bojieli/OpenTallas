"""die_trial.tree_root: the root of a clock tree is found by its missing parent, not by the number 0.
python3 -m pytest -q tools/die_plan/test_tree_root.py"""
import inspect
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as D  # noqa: E402


def tree(root):
    return {root: dict(parent=None, x=1.0, y=2.0), 7: dict(parent=root, x=3.0, y=4.0)}


@pytest.mark.parametrize("root", [0, 45110])
def test_root_with_any_number(root):
    n = tree(root)
    assert D.tree_root(n) is n[root]


def test_two_roots_or_none_stop():
    with pytest.raises(ValueError, match="2 roots"):
        D.tree_root({0: dict(parent=None), 1: dict(parent=None)})
    with pytest.raises(ValueError, match="0 roots"):
        D.tree_root({1: dict(parent=2), 2: dict(parent=1)})


def test_clock_kit_uses_it():
    src = inspect.getsource(D.clock_kit)
    assert "tree_root(nodes)" in src and "nodes[0]" not in src
