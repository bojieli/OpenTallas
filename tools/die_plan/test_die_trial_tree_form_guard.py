"""DIE-QC2 12-22: QC kits 1-3 ran --tree-form htree on a plan whose clock.spine.topology is link_htree (regions_s29 + feed): the kit refuses a contradicting form."""
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as DT  # noqa: E402


def _P(topo, **spine):
    return SimpleNamespace(clock={"spine": dict(topology=topo, **spine)} if topo else {})


@pytest.mark.parametrize("topo,form", [("htree", "htree"), ("link_htree", "link_htree"), ("fishbone", "spine_fishbone")])
def test_every_schema_topology_accepts_its_own_form(topo, form):
    assert DT.check_tree_form(_P(topo), form, waiver="") is None


@pytest.mark.parametrize("topo,form", [("htree", "link_htree"), ("htree", "spine_fishbone"), ("link_htree", "htree"), ("link_htree", "spine_fishbone"),
                                       ("fishbone", "htree"), ("fishbone", "link_htree"), ("mesh", "htree"), ("mesh", "link_htree"),
                                       ("mesh", "spine_fishbone"), ("unknown_form", "htree")])
def test_every_other_pair_is_refused_incl_the_default_htree(topo, form):
    with pytest.raises(ValueError, match="contradicts"):
        DT.check_tree_form(_P(topo), form, waiver="")


def test_fishbone_allows_link_fishbone_only_with_region_map_and_feed():
    with pytest.raises(ValueError):
        DT.check_tree_form(_P("fishbone"), "link_fishbone", waiver="")
    with pytest.raises(ValueError):
        DT.check_tree_form(_P("fishbone", region_map={"path": "r"}), "link_fishbone", waiver="")
    assert DT.check_tree_form(_P("fishbone", region_map={"path": "r"}, feed={"path": "f"}), "link_fishbone", waiver="") is None


def test_tree_of_record_used_directly_is_not_judged(monkeypatch):
    monkeypatch.setattr(DT, "STAMPED_TREE_JSON", "tree.json")
    assert DT.check_tree_form(_P("link_htree"), "htree", waiver="") is None


def test_clock_kit_default_form_is_compared():
    with pytest.raises(ValueError, match="contradicts"):
        DT.clock_kit(_P("link_htree"), "/nonexistent/out", 200.0, 250.0)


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


def test_a_plan_object_without_clock_is_not_judged():
    """the 12-22 guard read P.clock directly: 7 tests with minimal SimpleNamespace plans (cell_paths, slice_balance, tap_pad_paths) died on AttributeError"""
    assert DT.check_tree_form(SimpleNamespace(), "htree") is None
    assert DT.check_tree_form(SimpleNamespace(clock=None), "link_htree") is None
