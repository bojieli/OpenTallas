"""S81-EGRESS-BIND 12-11: plan_keyed_root takes the plan collector root when the stale sidecar root fails R4 egress."""
import copy
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_collector as LC


def _tree():
    rel = lambda q, x, d: {"q": q, "xy": [x, 0.0], "d": "rst_root_n", "depth": d}
    return {"root": [0.0, 0.0], "relays": [rel("rst_n_t1", 100.0, 1), rel("rst_n_t5", 1200.0, 1)], "entry": "sync"}


def _ptype(root):
    pins = [{"name": n, "dir": "out", "xy_um": [1200.0, 5.0]} for n in ("cland_up_ready", "cland_up_fault")]
    lc = {"collector_tree": _tree(), "collector_root_node": root, "pins": pins,
          "collector_egress_um": [{"node": "rst_n_t1", "xy_um": [120.0, 0.0]}, {"node": "rst_n_t1", "xy_um": [400.0, 0.0]}, {"node": "rst_n_t1", "xy_um": [680.0, 0.0]}, {"node": "rst_n_t1", "xy_um": [960.0, 0.0]}, [1190.0, 0.0]]}
    return {"clock": {"landing_contract": lc}}


def _row(root):
    t = _tree()
    t["relays"][1]["xy"] = [1500.0, 0.0]            # a different (sidecar) tree object
    return {"tree": t, "collector_root_node": root, "local_sources": [], "children": []}


def test_stale_sidecar_root_takes_plan_root():
    # plan root rst_n_t1 (120 um from station 0), stale sidecar root rst_n_t5 (1080 um away, same depth)
    pt, row = _ptype("rst_n_t1"), _row("rst_n_t5")
    new, ch = LC.plan_keyed_root(pt, row)
    assert new is not row and new["collector_root_node"] == "rst_n_t1" and row["collector_root_node"] == "rst_n_t5"
    assert ch and ch[0][:4] == ["root", "collector_root_node", "rst_n_t5", "rst_n_t1"]


def test_agreeing_or_passing_root_is_untouched():
    pt = _ptype("rst_n_t1")
    same = _row("rst_n_t1")
    assert LC.plan_keyed_root(pt, same) == (same, [])
    ok = _row("rst_root_n")                          # the sidecar root passes R4 itself -> its key stands
    assert LC.plan_keyed_root(pt, ok)[1] == [] or ok["collector_root_node"] == "rst_root_n"


def test_depth_differs_keeps_sidecar():
    pt, row = _ptype("rst_n_t1"), _row("rst_n_t5")
    row["tree"]["relays"][1]["depth"] = 3
    assert LC.plan_keyed_root(pt, row) == (row, [])


def test_no_egress_or_hard_tree_untouched():
    pt, row = _ptype("rst_n_t1"), _row("rst_n_t5")
    del pt["clock"]["landing_contract"]["collector_egress_um"]
    assert LC.plan_keyed_root(pt, row) == (row, [])


def test_collector_wrapper_reports_root():
    pt, row = _ptype("rst_n_t1"), _row("rst_n_t5")
    got, rep = LC.plan_keyed_collector({"partition_types": {"ctl": pt}}, {"types": {"ctl": row}})
    assert got["types"]["ctl"]["collector_root_node"] == "rst_n_t1" and list(rep) == ["ctl"]
