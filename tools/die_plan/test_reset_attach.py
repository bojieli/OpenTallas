"""RST-NEAREST-1124 / PIN-REACH-1124: unreachable wavefront parts attach nearest-first; a pin out of hop is reported."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reset_tree as RT  # noqa: E402
import schema  # noqa: E402
import plan_gate_pre as G  # noqa: E402

TINY = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


def plan(pins, order="nearest"):
    raw = copy.deepcopy(TINY)
    raw.setdefault("reset", {}).update(release="wavefront", parent_pins=pins, attach_order=order)
    return schema.Plan(raw)


def test_unreachable_attach_is_nearest_first_not_alphabetical():
    # pa and pm1 are pinned to pb, out of hop: both unreachable.  pa sorts first; alphabetically it would take the nearest
    # part that is already reached (pm2 or pb, farther than pm1).  Nearest-first attaches pm1 to pm2, then pa to pm1 (117 um).
    P = plan({"pa": "pb", "pm1": "pb"})
    s = RT.wf_solve(P)
    assert s["unreachable"] == ["pa", "pm1"]
    assert s["parent"]["pm1"][0] == "pm2"
    assert s["parent"]["pa"][0] == "pm1" and s["parent"]["pa"][2] < s["parent"]["pm1"][2]
    assert s["est_rel"]["pa"] > s["est_rel"]["pm1"] > s["est_rel"]["pm2"]


def test_reachable_plan_unchanged():
    P = plan({})
    s = RT.wf_solve(P)
    assert s["unreachable"] == [] and s["parent"]["pa"][0] == "pm1" and s["parent"]["pb"][0] == "pm2"


def test_pinned_out_of_reach_is_reported():
    assert RT.pinned_out_of_reach(plan({})) == []
    rows = RT.pinned_out_of_reach(plan({"pa": "pb", "pm1": "pb"}))
    assert [(p, q) for p, q, _d in rows] == [("pa", "pb"), ("pm1", "pb")] and all(d > 275 for _p, _q, d in rows)
    assert RT.pinned_out_of_reach(plan({"pa": "pm1"})) == []


def test_pre_line_is_warn_only(tmp_path):
    raw = copy.deepcopy(TINY)
    raw.setdefault("reset", {}).update(release="wavefront", parent_pins={"pa": "pb"})
    p = tmp_path / "die_plan.json"
    p.write_text(json.dumps(raw))
    out = G.rstpin_findings(str(tmp_path), str(p))
    assert len(out) == 1 and out[0].startswith("WARN RSTPIN pa: pinned parent pb")
    raw["reset"].pop("parent_pins")
    p.write_text(json.dumps(raw))
    assert G.rstpin_findings(str(tmp_path), str(p)) == []
    assert "RSTPIN" in G.CLASSES


def test_default_attach_order_is_the_old_alphabetical_one():
    # knob absent / "alphabetical": pa (sorts first) attaches to the nearest part reached BEFORE it, not to pm1
    for order in ("alphabetical", None):
        raw = copy.deepcopy(TINY)
        raw.setdefault("reset", {}).update(release="wavefront", parent_pins={"pa": "pb", "pm1": "pb"})
        if order:
            raw["reset"]["attach_order"] = order
        s = RT.wf_solve(schema.Plan(raw))
        assert s["unreachable"] == ["pa", "pm1"] and s["parent"]["pa"][0] != "pm1"
    assert RT.wf_solve(plan({"pa": "pb", "pm1": "pb"}))["parent"]["pa"][0] == "pm1"


def test_rstnames_reports_a_parent_change_against_the_base(tmp_path):
    base = copy.deepcopy(TINY)
    base.setdefault("reset", {}).update(release="wavefront")
    new = copy.deepcopy(TINY)
    new.setdefault("reset", {}).update(release="wavefront", parent_pins={"pa": "pb", "pm1": "pb"}, attach_order="nearest")
    pb, pn = tmp_path / "base.json", tmp_path / "die_plan.json"
    pb.write_text(json.dumps(base))
    pn.write_text(json.dumps(new))
    out = G.rstnames_findings(str(tmp_path), str(pn), str(pb))
    assert len(out) == 1 and out[0].startswith("WARN RSTNAMES") and "pa" in out[0]
    assert G.rstnames_findings(str(tmp_path), str(pb), str(pb)) == []
    assert G.rstnames_findings(str(tmp_path), str(pn), None) == []
    assert "RSTNAMES" in G.CLASSES


def _free_site(P, q):
    """an rst_o face site of q that is not its own reset IN site"""
    choice = RT.wf_solve(P)["choice"]
    return next(j for j in range(len(RT.face_sites(P, P.parts[q]["type"]))) if not RT._is_in_site(P, q, j, choice))


def test_far_parent_pin_keeps_the_pinned_edge_only_with_the_key():
    # GROWTH-FARPIN-1222: a growth strip takes a pinned parent out of hop.  With reset.far_parent_pins the part keeps
    # exactly its pinned [parent, site] (the long hop is then a declared die-relay bridge); without the key, and for a
    # pin that names no site, the nearest-site fallback applies as before.
    j = _free_site(plan({}), "pb")
    pins = {"pa": ["pb", j], "pm1": ["pb", j]}
    old = RT.wf_solve(plan(pins))
    assert old["unreachable"] == ["pa", "pm1"] and old["parent"]["pm1"][0] == "pm2" and old["parent"]["pa"][0] == "pm1"
    raw = copy.deepcopy(TINY)
    raw.setdefault("reset", {}).update(release="wavefront", parent_pins=pins, attach_order="nearest", far_parent_pins=True)
    s = RT.wf_solve(schema.Plan(raw))
    assert s["unreachable"] == ["pa", "pm1"]                       # still named: the hop needs its die relays
    assert s["parent"]["pa"][:2] == ("pb", j) and s["parent"]["pm1"][:2] == ("pb", j)
    assert s["parent"]["pa"][2] > 275 and s["parent"]["pm1"][2] > 275
    assert s["est_rel"]["pa"] > s["est_rel"]["pb"] and s["est_rel"]["pm1"] > s["est_rel"]["pb"]
    assert s["outs"][schema.Plan(raw).parts["pb"]["type"]].count(j) == 1
    # every part that was reachable keeps its edge
    for p, pr in old["parent"].items():
        if p not in ("pa", "pm1"):
            assert s["parent"][p] == pr
    # a pin without a site is not a far pin: fallback as before
    raw["reset"]["parent_pins"] = {"pa": "pb", "pm1": "pb"}
    s2 = RT.wf_solve(schema.Plan(raw))
    assert s2["parent"]["pm1"][0] == "pm2" and s2["parent"]["pa"][0] == "pm1"


def test_far_parent_pin_chain_follows_a_far_parent():
    # the child of a far-pinned part is pinned to it and is attached once its parent is released
    P0 = plan({})
    ja, jb = _free_site(P0, "pa"), _free_site(P0, "pb")
    raw = copy.deepcopy(TINY)
    raw.setdefault("reset", {}).update(release="wavefront", attach_order="nearest", far_parent_pins=True,
                                       parent_pins={"pa": ["pb", jb], "pm1": ["pa", ja]})
    s = RT.wf_solve(schema.Plan(raw))
    assert s["parent"]["pa"][:2] == ("pb", jb) and s["parent"]["pm1"][:2] == ("pa", ja)
    assert s["est_rel"]["pm1"] > s["est_rel"]["pa"] > s["est_rel"]["pb"]


def _far(pins, order="nearest", **k):
    raw = copy.deepcopy(TINY)
    raw.setdefault("reset", {}).update(release="wavefront", parent_pins=pins, attach_order=order, far_parent_pins=True, **k)
    return raw


def test_far_parent_pins_key_is_a_schema_key():
    # the gate validates the plan before the solver runs (plan_gate_pre, gen_rtl): an unknown reset key stops it there
    raw = _far({"pa": ["pb", _free_site(plan({}), "pb")]})
    assert [e for e in schema.validate(raw) if "far_parent_pins" in e] == []
    raw["reset"]["far_parent_pins"] = "yes"
    assert [e for e in schema.validate(raw) if "far_parent_pins" in e]
    raw["reset"].pop("far_parent_pins")
    raw["reset"]["far_parent_pinz"] = True
    assert any("far_parent_pinz" in e for e in schema.validate(raw))


def test_far_pin_is_kept_when_the_fallback_releases_its_parent():
    # PR-REVIEW probe: pm1 pinned to pb without a site (fallback part), pa pinned to [pm1, site].  The far pass before
    # the fallback cannot seat pa (pm1 not released yet); it must be seated on exactly [pm1, site] afterwards, in
    # both attach orders, never on the fallback's nearest site.
    Pn = plan({"pa": "pb", "pm1": "pb"})
    sn = RT.wf_solve(Pn)                                        # the entry choice of this pin set, the fallback's site
    near0 = sn["parent"]["pa"]
    assert near0[0] == "pm1"
    j = next(x for x in range(len(RT.face_sites(Pn, Pn.parts["pm1"]["type"])))
             if x != near0[1] and not RT._is_in_site(Pn, "pm1", x, sn["choice"]))
    for order in ("nearest", "alphabetical"):
        s = RT.wf_solve(schema.Plan(_far({"pm1": "pb", "pa": ["pm1", j]}, order)))
        assert s["parent"]["pa"][:2] == ("pm1", j), order
        assert s["parent"]["pm1"][0] != "pb" and s["est_rel"]["pa"] > s["est_rel"]["pm1"]


def test_far_pin_chain_in_the_other_name_order_needs_a_second_pass():
    # pa (sorts first) hangs on pm1, pm1 on the far parent pb: pa can only be seated after pm1
    P0 = plan({})
    j1, jb = _free_site(P0, "pm1"), _free_site(P0, "pb")
    s = RT.wf_solve(schema.Plan(_far({"pm1": ["pb", jb], "pa": ["pm1", j1]})))
    assert s["parent"]["pm1"][:2] == ("pb", jb) and s["parent"]["pa"][:2] == ("pm1", j1)
    assert s["est_rel"]["pa"] > s["est_rel"]["pm1"] > s["est_rel"]["pb"]


def test_far_pin_that_cannot_be_kept_is_an_error_naming_the_part():
    import pytest
    P0 = plan({})
    tb = P0.parts["pb"]["type"]
    n = len(RT.face_sites(P0, tb))
    choice = RT.wf_solve(P0)["choice"]
    in_site = next(j for j in range(n) if RT._is_in_site(P0, "pb", j, choice))
    for pin, why in (["pb", n + 5], "no such site"), (["pb", in_site], "the parent's reset IN site"):
        with pytest.raises(RT.ResetError, match="far_parent_pins.*pa is pinned"):
            RT.wf_solve(schema.Plan(_far({"pa": pin, "pm1": "pb"}, in_sites={tb: list(choice[tb])})))
    # a parent that is never released (a cycle of two far pins)
    with pytest.raises(RT.ResetError, match="far_parent_pins.*2 pinned"):
        RT.wf_solve(schema.Plan(_far({"pa": ["pm1", _free_site(P0, "pm1")], "pm1": ["pa", _free_site(P0, "pa")]})))
    # without the key the same pins solve as before (pin dropped by the fallback, PIN-REACH reports it)
    raw = _far({"pa": ["pb", n + 5], "pm1": "pb"})
    raw["reset"].pop("far_parent_pins")
    assert RT.wf_solve(schema.Plan(raw))["parent"]["pa"][0] != "pb"


def test_far_pin_to_a_hard_parent_is_an_error():
    import pytest
    raw = _far({"pa": ["pb", 0], "pm1": "pb"})
    raw["partition_types"][next(p["type"] for p in raw["partitions"] if p["name"] == "pb")]["hard"] = True
    try:
        P = schema.Plan(raw)
        RT.wf_solve(P)
    except RT.ResetError as e:
        assert "far_parent_pins" in str(e) and "pa" in str(e)
    else:
        raise AssertionError("a far pin to a hard parent was accepted")


def test_far_parent_pins_does_not_take_a_strict_boundary_role():
    # a strict boundary role keeps its own rule (exact edge within the hop, else "not feasible"): the far pass must not
    # seat it over a longer hop
    import pytest
    import test_reset_wavefront as TW
    raw, child, _t = TW._named_boundary_fixture()
    span = RT.wf_solve(schema.Plan(copy.deepcopy(raw)))["parent"][child][2]
    raw["reset"]["far_parent_pins"] = True
    assert RT.wf_solve(schema.Plan(copy.deepcopy(raw)))["parent"][child][:2] == tuple(raw["reset"]["parent_pins"][child])
    raw["reset"]["hop_um"] = span + RT.MARGIN_UM - 1.0          # the role's edge is now 1 um over the hop
    with pytest.raises(RT.ResetError, match="exact parent edge is not feasible"):
        RT.wf_solve(schema.Plan(raw))
