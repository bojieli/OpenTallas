"""DIE-S81-A 12-25: a core clock pin given by the counted view (clock.view_core_taps) keeps its place; S81 eng__t1 clk_c0 was moved
0.64 um off its metal by the plan's pin grid, and the die kit's port check then stops.
    python3 -m pytest -q tools/die_plan/test_view_core_taps_exact_1225.py"""
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G  # noqa: E402

PIN = (1028.64, 639.584)          # eng__t1 clk_c0 in the counted database


@pytest.fixture
def plan(monkeypatch):
    monkeypatch.setattr(G, "entry_block_boxes", lambda *a, **k: [])
    monkeypatch.setattr(G, "_snap_tap", lambda P, x, y, **k: (x, y - 0.64))

    def make(view):
        ck = dict(core_taps="early", taps=[dict(kind="core", name="u_c.clk", xy=[1000.0, 600.0])])
        if view:
            ck["view_core_taps"] = [["clk_c0", *PIN]]
        return SimpleNamespace(types={"t": dict(outline_um=[1486.08, 1226.88], clock=ck)}, parts={})
    return make


def test_a_pin_of_the_view_is_not_moved(plan):
    assert G.core_tap_pins(plan(True), "t") == [("clk_c0", *PIN)]


def test_without_a_view_the_plan_place_is_snapped_as_before(plan):
    assert G.core_tap_pins(plan(False), "t") == [("clk_c0", 1000.0, 599.36)]


def test_a_core_tap_the_view_lacks_still_stops(plan):
    P = plan(True)
    P.types["t"]["clock"]["view_core_taps"] = [["clk_c1", *PIN]]
    with pytest.raises(ValueError, match="clk_c0"):
        G.core_tap_pins(P, "t")
