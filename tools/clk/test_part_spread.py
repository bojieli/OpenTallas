"""PART-SPREAD gate (review-1 B1) and ECO-TARGET-FAILCLOSED."""
import pytest

import part_spread as PS
import tree_eco as E
from test_tree_eco import Site, M, base_tree


def _tree(d2, d3):
    leg = lambda d: dict(chain=[[0, 0], [0, 0]], stages=1, delay_ps=d, wire_um=0.0)
    N = {"0": dict(parent=None), "1": dict(parent=0, physical_leg=leg(30.0)),
         "2": dict(parent=1, physical_leg=leg(d2)), "3": dict(parent=1, physical_leg=leg(d3)),
         "4": dict(parent=0, physical_leg=leg(50.0))}
    T = [dict(part="a", node=2), dict(part="a", node=3), dict(part="b", node=4)]
    return dict(nodes=N, taps=T)


CAL0 = dict(leg=[8.8, 0.24, 0.0, 0.0], tap=[0.0, 0.0])


def test_spread_is_per_part_model_arrival():
    assert PS.part_spread(_tree(20.0, 70.0), CAL0) == {"a": (50.0, 2), "b": (0.0, 1)}


def test_model_adds_fanout_and_tap_wire():
    t = _tree(20.0, 20.0)
    for i, (x, y) in {"0": (0, 0), "1": (0, 0), "2": (0, 0), "3": (0, 0), "4": (0, 0)}.items():
        t["nodes"][i].update(x=x, y=y)
    t["nodes"]["1"]["kids"] = [2, 3]
    t["taps"][0]["xy"] = [10.0, 0.0]                 # 10 um tap wire on one tap of part a
    t["taps"][1]["xy"] = [0.0, 0.0]
    cal = dict(leg=[8.8, 0.24, 0.0, 10.0], tap=[1.0, 0.0])
    assert PS.part_spread(t, cal)["a"] == (10.0, 2)  # fanout term common to both legs, tap wire 10 ps on one


def test_routed_spread_from_edges_file():
    txt = "# OT_EDGES v1\nT t_a__clk_t1 100.0 90.0 5\nT t_a__clk_t2 130.0 120.0 5\nN b1 5 4\nT t_b__clk 50 40 3\n"
    assert PS.routed_spread(txt) == {"a": (30.0, 2), "b": (0.0, 1)}


def test_gate_fails_on_growth_over_base_only():
    base = _tree(20.0, 30.0)
    assert PS.gate(_tree(20.0, 45.0), base, 40.0, CAL0)["verdict"] == "PASS"
    r = PS.gate(_tree(20.0, 400.0), base, 40.0, CAL0)
    assert r["verdict"] == "FAIL" and r["worst_fails"][0][0] == "a"
    assert PS.gate(_tree(20.0, 400.0), None)["verdict"] == "REPORT"


def test_eco_fails_closed_on_part_without_target():
    b = base_tree()
    cur = [("z", "clk_t1", 120.0, 60.0)]          # a part the base never had: no matched, base or region arrival
    with pytest.raises(ValueError, match="ECO-TARGET-FAILCLOSED"):
        E.eco(b, cur, Site(), M, {"z": "rz"})
