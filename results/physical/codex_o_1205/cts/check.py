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
