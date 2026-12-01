import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import qc_colls_fltstage_row as R


def plan():
    return {"partition_types": {"coll_s": {"outline_um": [786.24, 803.52],
                                           "hard_cores": [{"inst": "m", "origin_um": [300.0, 200.0], "outline_um": [300.0, 200.0]}],
                                           "buses": [{"name": "flt_o", "width": 1, "window_um": [465.776, 466.176]},
                                                     {"name": "fltv_o", "width": 25, "window_um": [467.136, 472.336]}]}},
            "lanes": [{"id": "coll_s__fltk", "ports": ["a"]}, {"id": "coll_s__fltv", "ports": ["b"], "fixed_cycles": 1}]}


def test_leg_sites_even_hops_x_first():
    s = R.leg_sites((0, 0), (100, 300), 3)
    assert all(x <= 100.0 + 1e-9 for x, _ in s)
    hops = [R.l1(a, b) for a, b in zip([(0, 0)] + s, s + [(100, 300)])]
    assert max(hops) - min(hops) < 1e-6


def test_apply_adds_stations_and_fixed_cycles_and_is_idempotent():
    raw = plan()
    rep = R.apply(raw, check_lat=False)
    t = raw["partition_types"]["coll_s"]
    assert {e["conn"] for e in t["internal_stations"]} == {"bus:flt_o", "bus:fltv_o"}
    for bus, e in rep["buses"].items():
        assert e["stations"] >= 1 and max(e["hops_um"]) <= 380.0 + 1e-6
    lanes = {x["id"]: x for x in raw["lanes"]}
    assert lanes["coll_s__fltk"]["fixed_cycles"] == rep["buses"]["flt_o"]["stations"]
    assert lanes["coll_s__fltv"]["fixed_cycles"] == 1 + rep["buses"]["fltv_o"]["stations"]
    again = copy.deepcopy(raw)
    R.apply(again, check_lat=False)
    assert again == raw or [e for e in again["partition_types"]["coll_s"]["internal_stations"]] == t["internal_stations"]


def test_sites_clear_of_hard_core():
    raw = plan()
    R.apply(raw, check_lat=False, srcs=[(450.0, 250.0)])
    for e in raw["partition_types"]["coll_s"]["internal_stations"]:
        for x, y in e["regs_um"]:
            assert not (294.0 < x < 606.0 and 194.0 < y < 406.0)


def test_latency_table_stays_in_step():
    raw = plan()
    raw["latency"] = {"lanes": {"coll_s__fltk": dict(cycles=25, natural=21, pad=4, fixed=0),
                                "coll_s__fltv": dict(cycles=25, natural=22, pad=3, fixed=1)}}
    rep = R.apply(raw, check_lat=False)
    k1, k2 = rep["buses"]["flt_o"]["stations"], rep["buses"]["fltv_o"]["stations"]
    a, b = raw["latency"]["lanes"]["coll_s__fltk"], raw["latency"]["lanes"]["coll_s__fltv"]
    assert (a["fixed"], a["natural"], a["pad"], a["cycles"]) == (k1, 21 + k1, 4 - k1, 25)
    assert (b["fixed"], b["pad"], b["cycles"]) == (1 + k2, 3 - k2, 25)
