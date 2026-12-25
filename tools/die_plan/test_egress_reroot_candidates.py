"""S81-EGRESS-BIND 12-11: egress_remap.reroot_candidates lists same-depth roots on which R4 egress passes, edits nothing."""
import copy
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import egress_remap as ER


def _contract(root):
    rel = lambda q, x, y, d: {"q": q, "xy": [x, y], "d": "rst_root_n", "depth": d}
    tree = {"root": [0.0, 0.0], "entry": "sync",
            "relays": [rel("rst_n_t1", 600.0, 10.0, 5), rel("rst_n_t2", 900.0, 170.0, 5), rel("rst_n_t3", 880.0, 100.0, 6)]}
    pins = [{"name": n, "dir": "out", "xy_um": [1300.0, 5.0]} for n in ("cland_up_ready", "cland_up_fault")]
    eg = [{"node": "rst_n_t3", "xy_um": [870.0, 100.0]}, [1150.0, 100.0]]
    return {"collector_tree": tree, "collector_root_node": root, "pins": pins, "collector_egress_um": eg}


def test_far_root_gets_same_depth_candidates_only():
    c = _contract("rst_n_t1")                       # t1 is 350 um from the first station: R4 fails
    before = copy.deepcopy(c)
    got = ER.reroot_candidates(c)
    assert [q for _, q in got] == ["rst_n_t2"]       # t3 is in reach but depth 6 != 5; t2 depth 5, 100 um
    assert c == before                               # report only
    assert got[0][0] <= 300.0


def test_no_egress_or_unknown_root_gives_nothing():
    c = _contract("rst_n_t1"); del c["collector_egress_um"]
    assert ER.reroot_candidates(c) == []
    assert ER.reroot_candidates(dict(_contract("rst_n_zz"))) == []


def test_root_source_reach_edges_depth_and_unknown():
    c = _contract("rst_n_t1")
    c["collector_local_sources"] = [{"name": "a", "node": "rst_n_t2", "xy_um": [900.0, 170.0]}]
    r = ER.root_source_reach(c, "rst_n_t2")
    assert r["depth"] == 0 and r["max_edge_um"] == 0.0 and r["source_hop_um"] == 0.0     # the source sits at the root
    r1 = ER.root_source_reach(c, "rst_n_t1")
    assert r1["depth"] == 2 and r1["max_edge_um"] == 1070.0 and r1["n_active"] == 3     # t2 -> rst_root_n (1070) -> t1 (610)
    assert r1["over300"] and ER.root_source_reach(c, "rst_nope") is None
    c["collector_local_sources"][0]["node"] = "rst_n_zz"
    assert ER.root_source_reach(c, "rst_n_t1") is None
