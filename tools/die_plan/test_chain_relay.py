"""CHAIN-RELAY-1 (DIE-KV 12-23): clock.landing_chain_relay_um.  Geometry core of chain_relay.py (no plan loader needed)."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pytest  # noqa: E402
import chain_relay as CR  # noqa: E402

ORIGIN = (100.0, 50.0)


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def raw_of(xy):
    return "rr_t%d" % int(xy[0] // 500)          # any deterministic tap name by site


def free(p):
    return tuple(p)


def stage(x, y, raw="rr_t0"):
    return {"xy_um": [x, y], "raw_reset": raw}


def typ(um=340.0):
    return {"clock": {CR.KEY: um,
                      "landing_reader_start": {"depth": 2, "origin_rect_um": [90, 40, 110, 60], "share_trunk": True, "branches": {
                          "a": {"stages": [stage(500.0, 50.0), stage(1200.0, 50.0)]},
                          "b": {"stages": [stage(500.0, 50.0), stage(1250.0, 80.0)]}}},
                      "landing_writer_start": {"depth": 1, "branches": {"x": {"stages": [stage(300.0, 50.0)]}}}}}


def go(t, ends=None):
    ends = ends or {"reader": {"a": (1200.0, 60.0), "b": (1250.0, 90.0)}, "writer": {"x": (900.0, 50.0)}}
    return CR.apply_type(t, "tt", ORIGIN, ends, free, raw_of)


def pts(t, key, b, origin=ORIGIN):
    return [origin] + [tuple(s["xy_um"]) for s in t["clock"][key]["branches"][b]["stages"]]


def test_absent_key_changes_nothing():
    t = typ()
    del t["clock"][CR.KEY]
    before = copy.deepcopy(t)
    rep = go(t)
    assert t == before and rep["changed"] is False and rep["keys"] == []


def test_every_hop_within_limit_and_depth_follows():
    t = typ(340.0)
    rep = go(t)
    assert rep["changed"] is True
    for key, bs in (("landing_reader_start", "ab"), ("landing_writer_start", "x")):
        cfg = t["clock"][key]
        for b in bs:
            p = pts(t, key, b)
            assert max(man(a, c) for a, c in zip(p, p[1:])) <= 340.0 + 1e-6
            assert len(cfg["branches"][b]["stages"]) == cfg["depth"]


def test_equal_stage_count_across_buses():
    t = typ(340.0)
    go(t)
    n = {len(v["stages"]) for v in t["clock"]["landing_reader_start"]["branches"].values()}
    assert len(n) == 1


def test_new_stage_has_its_own_raw_reset_tap_and_old_stages_keep_theirs():
    t = typ(340.0)
    old = {tuple(s["xy_um"]): s["raw_reset"] for s in t["clock"]["landing_reader_start"]["branches"]["a"]["stages"]}
    go(t)
    for s in t["clock"]["landing_reader_start"]["branches"]["a"]["stages"]:
        assert s.get("raw_reset"), s
        xy = tuple(s["xy_um"])
        assert s["raw_reset"] == (old[xy] if xy in old else raw_of(xy))


def test_share_trunk_prefix_stays_equal():
    t = typ(340.0)
    go(t)
    a = t["clock"]["landing_reader_start"]["branches"]["a"]["stages"]
    b = t["clock"]["landing_reader_start"]["branches"]["b"]["stages"]
    k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]:
        k += 1
    assert k >= 2                     # origin -> (500,50) hop and its inserted stage are one trunk


def test_idempotent():
    t = typ(340.0)
    go(t)
    once = copy.deepcopy(t)
    rep = go(t)
    assert t == once and rep["changed"] is False


def test_writer_reuse_origin_counts_the_reused_stage():
    t = typ(340.0)
    t["clock"]["landing_writer_start"]["reuse_relay_origin"] = True
    go(t)
    w = t["clock"]["landing_writer_start"]
    assert w["depth"] == len(w["branches"]["x"]["stages"]) + 1


def test_short_chain_untouched_and_depth_unchanged():
    t = typ(405.0)
    t["clock"]["landing_reader_start"] = {"depth": 1, "branches": {"a": {"stages": [stage(300.0, 50.0)]}}}
    t["clock"].pop("landing_writer_start")
    before = copy.deepcopy(t)
    rep = go(t, {"reader": {"a": (300.0, 60.0)}, "writer": {}})
    assert t == before and rep["changed"] is False


def test_unreachable_site_fails_closed():
    t = typ(340.0)
    with pytest.raises(ValueError):
        CR.rewrite_key(t["clock"]["landing_reader_start"], "reader", ORIGIN, {}, 340.0, lambda p: (p[0], p[1] + 5000.0), raw_of)


def test_bad_key_value_rejected():
    for v in (10.0, 500.0, True):
        t = typ(v)
        with pytest.raises(ValueError):
            go(t)


def test_schema_has_the_key_and_disk_copy_agrees():
    import schema
    p = schema.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"][CR.KEY]
    disk = json.loads((HERE / "die_plan.schema.json").read_text())
    d = disk["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"][CR.KEY]
    assert p == d and d["maximum"] == 405 and d["minimum"] == 50


def test_short_bus_is_padded_to_the_longest_chain():
    t = typ(340.0)
    br = t["clock"]["landing_reader_start"]["branches"]
    br["c"] = {"stages": [stage(500.0, 50.0), stage(600.0, 50.0)]}          # short chain: no new stage needed
    go(t, {"reader": {"a": (1200.0, 60.0), "b": (1250.0, 90.0), "c": (610.0, 50.0)}, "writer": {"x": (900.0, 50.0)}})
    counts = {b: len(v["stages"]) for b, v in t["clock"]["landing_reader_start"]["branches"].items()}
    assert len(set(counts.values())) == 1 and counts["c"] > 2
    assert t["clock"]["landing_reader_start"]["depth"] == counts["c"]
    p = pts(t, "landing_reader_start", "c")
    assert max(man(a, c) for a, c in zip(p, p[1:])) <= 340.0 + 1e-6
