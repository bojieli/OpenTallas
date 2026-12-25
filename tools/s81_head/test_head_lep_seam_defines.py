import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import head_lep_seam_defines as S  # noqa: E402


def plan():
    parts = [dict(name="h", type=S.HUB), dict(name="r", type=S.RING), dict(name="w", type=S.WEST)]
    ports, lanes, n = [], {}, 0
    def add(src, bus, dst, cyc):
        nonlocal n
        n += 1
        ports.append(dict(id="L%d_0" % n, src=dict(part=src, bus=bus), dst=dict(part=dst, bus="i")))
        lanes["L%d" % n] = dict(cycles=cyc)
    for i in (0, 3):
        add("h", "o_h2r%d_p" % i, "r", 6); add("r", "o_r2h%d_p" % i, "h", 5); add("h", "o_rs%d_p" % i, "r", 9)
    for i in (1, 2):
        add("h", "o_h2r%d_p_p" % i, "r", 2); add("r", "o_h2r%d_p" % i, "w", 4)
        add("w", "o_r2h%d_p" % i, "r", 2); add("r", "o_r2h%d_p_p" % i, "h", 4)
    return dict(partitions=parts, ports=ports, latency=dict(lanes=lanes))


def test_path_cycles_sum_over_the_ring_piece():
    d = S.seams(plan())
    assert d["SEAM_H2R1"] == 6 and d["SEAM_R2H2"] == 6 and d["SEAM_H2R0"] == 6 and d["SEAM_R2H3"] == 5 and d["SEAM_RS3"] == 9


def test_missing_bus_fails():
    p = plan()
    p["ports"] = p["ports"][1:]
    with pytest.raises(SystemExit):
        S.seams(p)
