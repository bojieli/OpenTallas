"""rows_kv_pvlanefix descent on a synthetic slot: the hop comes back under reach, registers and their bit sites move together, in
whole site / row steps, never onto a core."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pvlanefix as F  # noqa: E402


def test_descend():
    core = dict(inst="c", module="m", origin_um=[500.0, 0.0], outline_um=[100.0, 90.0], orient="R0")
    t = dict(outline_um=[2160.0, 1520.64], hard_cores=[core])
    slot = dict(regs_um=[[4.32, 100.17], [450.576, 100.17]], bit_sites_um=[[[450.576, 100.17]]])

    def hops():
        a, b = slot["regs_um"]
        return [abs(a[0] - b[0]) + abs(a[1] - b[1])]

    before, after = F.descend([(t, slot)], hops)
    assert before == pytest.approx(41.256) and after == 0.0
    q = slot["regs_um"][1]
    assert slot["bit_sites_um"][0][0] == pytest.approx(q) or slot["regs_um"][0] != [4.32, 100.17]
    assert not (500.0 <= q[0] <= 600.0 and q[1] <= 90.0)


def test_descend_passes_excess_along_a_chain():
    """the middle hop is over and both neighbours are almost full: registers further along have to move too"""
    t = dict(outline_um=[2160.0, 1520.64], hard_cores=[])
    slot = dict(regs_um=[[4.32, 4.32], [400.0, 4.32], [847.0, 4.32], [1200.0, 4.32]])
    ends = (0.0, 1500.0)

    def hops():
        x = [ends[0]] + [r[0] for r in slot["regs_um"]] + [ends[1]]
        return [abs(b - a) for a, b in zip(x, x[1:])]

    before, after = F.descend([(t, slot)], hops)
    assert before == pytest.approx(42.0) and after == 0.0


def test_a_point_beside_a_core_may_slide_along_it():
    core = [(100.0, 100.0, 200.0, 200.0)]
    assert not F._onto([200.1, 150.0], 0.0, 10.0, core)          # already in the clearance: slides along the side
    assert not F._onto([199.5, 150.0], 0.0, 10.0, core)          # already under the edge: may move
    assert F._onto([230.0, 150.0], -40.0, 0.0, core)             # onto the core
    assert F._onto([230.0, 150.0], -29.9, 0.0, core)             # newly into the clearance
    assert F._onto([99.0, 150.0], 43.2, 0.0, core)               # beside the core edge: never into the core


def test_soft_bands_leave_the_cores():
    """the old behaviour (no band step) left a band under a core: G0 landing_band_core ERROR"""
    core = dict(inst="pvg1_p0", module="kv3_pv_pair", origin_um=[100.0, 100.0], outline_um=[380.0, 190.0], orient="R0")
    own = dict(inst="cl_ft1_i", module="kv_cland_w64_ns", origin_um=[600.0, 100.0], outline_um=[50.0, 50.0], orient="R0")
    bands = dict(ft0_i=dict(rect_um=[200.0, 150.0, 260.0, 180.0]), ft2_i=dict(rect_um=[20.0, 20.0, 60.0, 40.0]),
                 ft1_i=dict(rect_um=[600.0, 100.0, 650.0, 150.0], hard_core="cl_ft1_i"))
    t = dict(outline_um=[2160.0, 1520.64], hard_cores=[core, own], clock=dict(landing_contract=dict(bands=bands)))
    boxes = [(100.0, 100.0, 480.0, 290.0), (600.0, 100.0, 650.0, 150.0)]
    assert any(F._ov(bands["ft0_i"]["rect_um"], b) for b in boxes)
    assert F.clear_bands(t, boxes) == (1, 0)
    r = bands["ft0_i"]["rect_um"]
    assert not any(F._ov(r, b) for b in boxes) and (r[2] - r[0], r[3] - r[1]) == (60.0, 30.0)
    assert bands["ft2_i"]["rect_um"] == [20.0, 20.0, 60.0, 40.0] and bands["ft1_i"]["rect_um"][0] == 600.0
