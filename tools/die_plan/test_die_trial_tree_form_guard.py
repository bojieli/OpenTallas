"""DIE-QC2 12-22: QC kits 1-3 ran --tree-form htree on a plan whose clock.spine.topology is link_htree (regions_s29 + feed): the kit refuses a contradicting form."""
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as DT  # noqa: E402


def _P(topo):
    return SimpleNamespace(clock={"spine": {"topology": topo}} if topo else {})


def test_contradicting_form_is_refused_with_both_names():
    with pytest.raises(ValueError, match="contradicts.*link_htree"):
        DT.check_tree_form(_P("link_htree"), "htree", waiver="")


def test_matching_form_and_plan_without_topology_pass():
    assert DT.check_tree_form(_P("link_htree"), "link_htree", waiver="") is None
    assert DT.check_tree_form(_P(None), "htree", waiver="") is None


def test_waiver_by_name_passes_only_that_pair(monkeypatch):
    assert DT.check_tree_form(_P("link_htree"), "htree", waiver="link_htree:htree") == "link_htree:htree"
    with pytest.raises(ValueError):
        DT.check_tree_form(_P("link_htree"), "spine_fishbone", waiver="link_htree:htree")
    monkeypatch.setenv("OT_TREE_FORM_WAIVER", "link_htree:htree")
    assert DT.check_tree_form(_P("link_htree"), "htree") == "link_htree:htree"


def test_clock_kit_calls_the_guard():
    with pytest.raises(ValueError, match="contradicts"):
        DT.clock_kit(_P("link_htree"), "/nonexistent/out", 200.0, 250.0, tree_form="htree")
