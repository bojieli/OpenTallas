"""FROZEN-VIEW-TREE 12-22: a type with a counted view is a built block; its interior reset tree must not follow a neighbour's
view.  HEAD kit 2c: installing the view of hd_spn_wshim_tx turned the reset column of hd_spn_wshim_rx (axis x -> y) and its
tree went from 209 to 163 relays while the counted database holds 209."""
import copy
import json
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_trial as DT  # noqa: E402
import reset_tree as RT  # noqa: E402
import schema as S  # noqa: E402


def plan(cols=("sink",), **reset):
    raw = json.loads((HERE / "examples/tiny_plan.json").read_text())
    raw.setdefault("reset", {}).update(release="wavefront", start="broadcast", **reset)
    for tn in cols:
        raw["partition_types"][tn].setdefault("reset", {})["column"] = {}
    return S.Plan(raw)


@pytest.fixture(scope="module")
def views(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("views")
    p = plan()
    out = {}
    for tn in p.types:
        text, _ = DT.abstract_lef(p, tn, reset_infra=True)
        f = tmp / tn / f"{p.types[tn]['module']}.lef"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text)
        out[tn] = f
    return out


def sig(T):
    return (sorted((r["name"], tuple(round(v, 3) for v in r["xy"])) for r in T["relays"]),
            [tuple(round(v, 3) for v in o) for o in T.get("outs", ())])


def installed(views, names, mid_out=None):
    """the plan with the views of `names` installed; mid_out = the real rst_o site of the neighbour 'mid' (type frame)"""
    P = plan()
    RT.install_counted_view_pins(P, {k: views[k] for k in names})
    if mid_out is not None and "mid" in names:
        P._counted_view_reset_pins["mid"]["rst_o"] = [list(mid_out)]
        P.__dict__.pop("_reset_tree_cache", None)
    return P


MID_OUT = (854.9, 324.0)


def mid_site(views):
    P = plan()
    return next(tuple(s["xy"]) for s in RT.face_sites(P, "mid") if abs(s["xy"][0] - 854.88) < 0.1 and abs(s["xy"][1] - 324.0) < 0.1)


def test_neighbour_view_does_not_move_a_counted_type(views, monkeypatch):
    """the pair: while the tree of a counted type is solved, only ITS OWN view is installed (a neighbour's real exit /
    entry pins cannot enter its column).  Spy on the solver: the installed view set at the moment the type tree is built.
    (The geometry of the HEAD pair, hd_spn_wshim_rx 209 relays vs 163 with hd_spn_wshim_tx's view, needs the HEAD plan and
    views; the tiny plan has no column whose tree depends on a neighbour.)"""
    seen = {}
    orig = RT._wf_type_tree0

    def spy(P, tn):
        seen.setdefault(tn, set()).update(getattr(P, "_counted_view_reset_pins", {}) or {})
        return orig(P, tn)
    monkeypatch.setattr(RT, "_wf_type_tree0", spy)
    P = installed(views, list(views))
    RT.wf_solve(P)
    RT.for_type(P, "sink")
    assert seen["sink"] == {"sink"}
    # and the die-level state is untouched afterwards: all views stay installed
    assert set(P._counted_view_reset_pins) == set(views)


def test_a_type_without_view_still_sees_the_neighbour_views(views, monkeypatch):
    seen = {}
    orig = RT._wf_type_tree0

    def spy(P, tn):
        seen.setdefault(tn, set()).update(getattr(P, "_counted_view_reset_pins", {}) or {})
        return orig(P, tn)
    monkeypatch.setattr(RT, "_wf_type_tree0", spy)
    P = installed(views, ["mid"])
    RT.wf_solve(P)
    RT.for_type(P, "sink")
    assert seen["sink"] == {"mid"}


def test_the_neighbour_really_moves_an_unfrozen_column(views):
    """control: the neighbour's real exit does move the column of a type that has NO view (it still follows its parent)"""
    site = mid_site(views)
    P0 = installed(views, ["mid"])
    P1 = installed(views, ["mid"], site)
    RT.wf_solve(P0)
    RT.wf_solve(P1)
    assert RT.column_spec(P1, "sink")["at"] == pytest.approx(324.0)
    assert RT.column_spec(P0, "sink")["at"] != pytest.approx(324.0)
    assert sig(RT.for_type(P1, "sink")) != sig(RT.for_type(P0, "sink"))


def test_every_type_all_views_equals_own_view_only(views):
    site = mid_site(views)
    allp = installed(views, list(views), site)
    RT.wf_solve(allp)
    for tn in sorted(views):
        po = installed(views, [tn], site if tn == "mid" else None)
        RT.wf_solve(po)
        own = RT.for_type(po, tn)
        assert sig(RT.for_type(allp, tn)) == sig(own), tn


def test_tree_does_not_depend_on_the_call_order(views):
    """wf_solve before or after the first for_type call: same tree for a counted type"""
    a = installed(views, ["sink"])
    b = installed(views, ["sink"])
    RT.wf_solve(b)
    assert sig(RT.for_type(a, "sink")) == sig(RT.for_type(b, "sink"))


def test_plan_without_views_is_untouched():
    P = plan()
    assert RT._own_view_tree(P, "sink") is None
    assert sig(RT.for_type(P, "sink")) == sig(RT.for_type_uncached(P, "sink"))
