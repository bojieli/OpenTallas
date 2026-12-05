"""Check the captured lane records and the 1:2 physical-pair to deck-edge mapping."""
from collections import Counter
import json
from pathlib import Path

root = Path(__file__).resolve().parent
def load(name):
    return json.loads((root / name).read_text())

pairs = load("a7_shape_pairs.json")
hits = load("a7_gds_hits.json")
edges = Counter(tuple(r["bbox_dbu"]) for r in hits)
paired = Counter(tuple(p[key]) for p in pairs for key in ("core_edge", "parent_edge"))
assert len(edges) == 40 and edges == paired
assert Counter((p["layer"], p["overlap_nm"]) for p in pairs) == {
    ("M4", 1): 17, ("M4", 35): 1, ("M5", 1): 1, ("M5", 22): 1}
for name, merged_count, timing, hold, bare, report in [
        ("a7", 40, 39.8, -202.14, 1, "a7-check_drc.rpt"),
        ("wp", 0, 49.01, 0, 26, "wp_final.rpt")]:
    timing_record = load(name + "_signoff.json")
    assert load(name + "_merged.json")["new_hardcore"] == merged_count
    assert load(name + "_route.json")["detailedroute__route__drc_errors"] == 1
    assert timing_record["corners"]["tt"]["std_wns_max"] == timing
    assert timing_record["internal_hold"]["wns_ps"] == hold
    assert (root / report).read_text().count("violation type:") == bare
print("PASS: 20 pairs, 40 distinct edges; both routed measurement records verified")
