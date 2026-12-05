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
