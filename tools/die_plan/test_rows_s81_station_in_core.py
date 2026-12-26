"""rows_s81_station_in_core: every class of move, the ruled exception, and the refusal when nothing is free."""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as G
import rows_s81_station_in_core as R

BOXES = [("a", 100.0, 100.0, 200.0, 200.0), ("b", 300.0, 100.0, 400.0, 200.0)]


@pytest.fixture(autouse=True)
def boxes(monkeypatch):
    monkeypatch.setattr(G, "core_boxes", lambda t: BOXES if t.get("cores") else [])


def plan(**kw):
    return dict(partition_types=dict(t=dict(dict(outline_um=[500, 300], cores=True), **kw)))


def test_a_chain_under_a_row_of_cores_moves_to_one_y_inside_the_window():
    p = plan(ft_slots=[dict(in_window_um=[190.0, 260.0], regs_um=[[450, 180], [350, 180], [150, 180]])])
    R.fix(p)
    assert p["partition_types"]["t"]["ft_slots"][0]["regs_um"] == [[450, 202.0], [350, 202.0], [150, 202.0]]


def test_a_single_hit_in_a_chain_moves_along_x_only():
    p = plan(ft_slots=[dict(regs_um=[[50, 150], [110, 150], [250, 150]])])
    R.fix(p)
    assert p["partition_types"]["t"]["ft_slots"][0]["regs_um"] == [[50, 150], [98.0, 150], [250, 150]]


def test_a_group_point_becomes_the_nearest_free_bit_site_and_the_sites_stay():
    sites = [[[90, 150], [150, 205]]]
    p = plan(internal_stations=[dict(regs_um=[[150, 190]], bit_sites_um=copy.deepcopy(sites))])
    R.fix(p)
    s = p["partition_types"]["t"]["internal_stations"][0]
    assert s["regs_um"] == [[150, 205]] and s["bit_sites_um"] == sites


def test_a_real_point_moves_over_the_nearest_edge():
    p = plan(internal_stations=[dict(conn="x", regs_um=[[350, 101]])])
    R.fix(p)
    assert p["partition_types"]["t"]["internal_stations"][0]["regs_um"] == [[350, 98.0]]


def test_a_ruled_station_stays_and_is_named():
    p = plan(internal_stations=[dict(conn="x", regs_um=[[150, 150]], note="R3 inside cores (coordinator ruling 10-24 (a)): why")])
    R.fix(p)
    t = p["partition_types"]["t"]
    assert t["internal_stations"][0]["regs_um"] == [[150, 150]]
    (e,), = [t[G.GEOM_EXC_KEY]]
    assert (e["core"], e["xy"]) == ("a", [150.0, 150.0]) and "10-24" in e["reason"]
    assert list(G.geom_exceptions(t)[0]) == [(e["site"], "a")] and not G.geom_exceptions(t)[1]


def test_types_limits_the_edit_and_no_free_place_is_an_error(monkeypatch):
    p = plan(internal_stations=[dict(conn="x", regs_um=[[150, 150]])])
    before = copy.deepcopy(p)
    assert R.fix(p, {"other"}) == [] and p == before
    p["partition_types"]["t"]["outline_um"] = [201, 201]
    monkeypatch.setattr(G, "core_boxes", lambda t: [("a", 0.0, 0.0, 201.0, 201.0)])
    with pytest.raises(ValueError, match="no free"):
        R.fix(p)
