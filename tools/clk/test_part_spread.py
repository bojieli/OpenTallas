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


def test_spread_is_per_part_model_arrival():
    assert PS.part_spread(_tree(20.0, 70.0)) == {"a": (50.0, 2), "b": (0.0, 1)}


def test_gate_fails_on_growth_over_base_only():
    base = _tree(20.0, 30.0)
    assert PS.gate(_tree(20.0, 45.0), base, 40.0)["verdict"] == "PASS"
    r = PS.gate(_tree(20.0, 400.0), base, 40.0)
    assert r["verdict"] == "FAIL" and r["worst_fails"][0][0] == "a"
    assert PS.gate(_tree(20.0, 400.0), None)["verdict"] == "REPORT"


def test_eco_fails_closed_on_part_without_target():
    b = base_tree()
    cur = [("z", "clk_t1", 120.0, 60.0)]          # a part the base never had: no matched, base or region arrival
    with pytest.raises(ValueError, match="ECO-TARGET-FAILCLOSED"):
        E.eco(b, cur, Site(), M, {"z": "rz"})
