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
