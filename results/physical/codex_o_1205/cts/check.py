"""Validate the placed PG receipt, physical leaf edges, and the evidence used to resume CTS."""
import json
from pathlib import Path

base = Path(__file__).resolve().parent
pg = json.loads((base / "placed_pg.json").read_text())
assert pg["verdict"] == "PASS" and pg["macros"] == 71
assert pg["pin_shapes"] == 7508 and pg["unconnected_pin_shapes"] == 0
assert all(net["components"] == 1 for net in pg["nets"].values())
resume = json.loads((base / "placed_resume.json").read_text())
assert resume["start"] == "cts"
assert resume["placed_odb_sha256"] == "56219e2850b603fed3b026cb2f654e6ba61a63a7389745e685f316dfd578b2ab"
for corner in ("ff", "tt"):
    lines = (base / (corner + ".txt")).read_text().splitlines()
    assert lines[0].startswith("OT_TIMING_LIBS " + corner.upper() + " exact_count 15 ")
    assert lines[1:] == ["CONFIRMED u_ha clk_c0 rise", "CONFIRMED u_hb clk_c1 rise"]
    assert resume["half_edge_receipt"][corner]["arcs"] == 587
print("PASS: routed child clock edges and full-column legal-placement PG receipt")

rows = [line.split() for line in (base / "child_loads.txt").read_text().splitlines()]
assert rows == [
    ["WING_PORT", "clk", "0"], ["WING_PORT", "clk_t1", "0"],
    ["WING_PORT", "clk_c0", "1", "u_bound.u_ha/clk"],
    ["WING_PORT", "clk_c1", "1", "u_bound.u_hb/clk"],
    ["WING_PORT", "clk_c2", "1", "u_bound.u_c/clk"],
]
walk = (base / "parent_walk.txt").read_text().splitlines()
assert walk[-1] == "FULL_CLOCK_WALK_OK"
assert {l.split()[1] for l in walk[:-1]} == {
    f"u_bound.u_u_e13{side}.u_view/clk_c{tap}" for side in "ew" for tap in range(3)
}
print("PASS: five physical wing clock ports and six live parent core-clock endpoints")

import csv
import re
with (base / "seam_topology.tsv").open() as f:
    topo = list(csv.DictReader(f, delimiter="\t"))
for side, bus in (("e", "c1"), ("w", "c0")):
    pins = [row for row in topo if row["side"] == side]
    assert len(pins) == len({p["pin"] for p in pins}) == 776
    assert all(row["source"].startswith("u_bound.u_u_e13/" + bus + "[") for row in pins)
    assert sum(not row["through"] for row in pins) == 764
    assert all("HB" not in row["through"] for row in pins)
for name, ff, tt in (("hier_cts", 54.407, 389.030), ("hier_cts_ctrl", 59.195, 386.910)):
    for corner, mode, east, west in (("ff", "min", ff, 60.045), ("tt", "max", tt, 427.578)):
        log = (base / f"{name}_{corner}.log").read_text()
        assert "SO PERIOD clk 833.000000" in log and "HIERARCHY_COMPLETE" in log
        assert "SO PARASITICS parent_placement_child_extracted" in log
        for side, expected in (("e", east), ("w", west)):
            path = log.split(f"PHYSICAL_SEAM {side} {mode} DATA\n")[1].split("PHYSICAL_SEAM")[0]
            assert float(re.search(r"([-\d.]+)\s+slack \(", path)[1]) == expected
        if corner == "ff":
            assert "SO STD_NVIOL_MIN 6004" in log and "SO STD_WNS_MIN -76.54" in log
        else:
            assert "SO STD_NVIOL_MAX 0" in log
print("PASS: legal CTS wing seam paths and same-placement single-buffer control")
