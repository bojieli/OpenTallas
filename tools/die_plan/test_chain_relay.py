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
            assert max(man(a, c) for a, c in zip(p, p[1:])) <= 405.0 + 1e-6      # the hard bound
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
    assert k >= 1                     # the origin -> (500,50) hop (400 um, under the hard bound) is one trunk stage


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
    assert max(man(a, c) for a, c in zip(p, p[1:])) <= 405.0 + 1e-6


# ---- PR-REVIEW-4 on #845: guards that were inert
def test_bool_key_value_is_refused_as_a_bool():
    t = typ(True)
    with pytest.raises(ValueError, match="not a bool"):
        go(t)


def test_float_noise_does_not_add_a_stage():
    # 2 x relay plus 1e-13: the hop is within epsilon of 2 relays, no third relay (without the epsilon one more is added)
    assert len(CR.insert_points((0.0, 0.0), (680.0000000000001, 0.0), 340.0)) == 1


def test_pad_splits_the_last_hop_in_half():
    ch = [((0.0, 0.0), "r0"), ((100.0, 0.0), "r1")]
    out = CR.pad_to(ch, 3, None, free, 340.0)
    assert [c[0] for c in out] == [(0.0, 0.0), (50.0, 0.0), (100.0, 0.0)] and out[1][1] is None


def test_pad_of_a_one_stage_chain_splits_origin_to_stage_not_the_same_site():
    out = CR.pad_to([((200.0, 0.0), "r")], 2, None, free, 340.0, origin=(0.0, 0.0))
    assert out[0][0] == (100.0, 0.0) and out[1][0] == (200.0, 0.0)
    with pytest.raises(ValueError):
        CR.pad_to([((200.0, 0.0), "r")], 2, None, free, 340.0)                # no origin: refuse, never two relays on one xy
    with pytest.raises(ValueError):
        CR.pad_to([((200.0, 0.0), "r")], 2, None, free, 340.0, origin=(200.0, 0.0))   # zero-length hop


def test_empty_stages_list_is_refused_with_a_message():
    t = typ(340.0)
    t["clock"]["landing_reader_start"]["branches"]["z"] = {"stages": []}
    with pytest.raises(ValueError, match="empty stages"):
        go(t)
    with pytest.raises(ValueError, match="no stages"):
        CR.pad_to([], 2, None, free, 340.0)


def test_nearest_tap_and_tie_break():
    taps = [("a", 0.0, 0.0), ("b", 100.0, 0.0), ("c", 300.0, 0.0)]
    assert CR.nearest_tap(taps, "rr_t", (90.0, 5.0)) == "rr_t1"
    assert CR.nearest_tap(taps, "rr_t", (290.0, 0.0)) == "rr_t2"
    assert CR.nearest_tap(taps, "rr_t", (50.0, 0.0)) == "rr_t0"          # tie a / b: lowest index


def test_reader_ends_are_the_nearest_ring_band_points_and_reach_the_rewrite():
    br = {"a": {"stages": [{"xy_um": [100.0, 100.0], "raw_reset": "r"}]}, "n": {"stages": [{"xy_um": [1.0, 1.0], "raw_reset": "r"}]}}
    ends = CR.reader_ends(br, {"a": [300.0, 90.0, 400.0, 110.0]})
    assert ends == {"a": (300.0, 100.0)}                                   # bus without a band: no end
    t = {"clock": {CR.KEY: 340.0, "landing_reader_start": {"depth": 1, "branches": {"a": br["a"]}}}}
    calls = []
    CR.apply_type(t, "tt", None, {"reader": ends}, lambda p: (calls.append(p), tuple(p))[1], raw_of)
    assert len(t["clock"]["landing_reader_start"]["branches"]["a"]["stages"]) == 1       # 200 um end hop: no stage needed
    far = {"a": (900.0, 100.0)}
    CR.apply_type(t, "tt", None, {"reader": far}, lambda p: (calls.append(p), tuple(p))[1], raw_of)
    assert len(t["clock"]["landing_reader_start"]["branches"]["a"]["stages"]) == 3
    assert len(calls) == 2                                                  # free() ran on every inserted end-hop site


def test_out_plan_must_not_exist_and_is_not_touched(tmp_path):
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_text("{}")
    out.write_text("keep")
    with pytest.raises(SystemExit):
        CR.run(str(src), str(out))
    assert out.read_text() == "keep"


def test_plan_without_the_key_is_copied_byte_for_byte(tmp_path):
    src, out = tmp_path / "p.json", tmp_path / "o.json"
    src.write_bytes(b'{"partition_types":{"t":{"clock":{}}},   "x":1}')
    reports, bad = CR.run(str(src), str(out))
    assert out.read_bytes() == src.read_bytes() and reports == [] and bad == []


# ---- #845 review 2: 340 is the TARGET, 405 the HARD BOUND; a second run changes nothing
def macro_free(p):
    """a free() that nudges: every site with 350 <= x < 450 is moved to x = 450 (a macro on the route)"""
    return (450.0, p[1]) if 350.0 <= p[0] < 450.0 else tuple(p)


def long_type():
    return {"clock": {CR.KEY: 340.0, "landing_reader_start": {"depth": 1, "branches": {
        "a": {"stages": [stage(1000.0, 50.0)]}}}}}


def test_hop_over_the_target_but_under_the_bound_is_not_rebuilt():
    t = long_type()
    t["clock"]["landing_reader_start"]["branches"]["a"]["stages"] = [stage(480.0, 50.0)]     # origin -> stage 380 um: > 340, <= 405
    before = copy.deepcopy(t)
    rep = CR.apply_type(t, "tt", ORIGIN, {"reader": {"a": (800.0, 50.0)}}, free, raw_of)       # stage -> end 320 um
    assert t == before and rep["changed"] is False


def test_nudged_sites_second_run_changes_nothing():
    t = long_type()
    ends = {"reader": {"a": (1700.0, 50.0)}}
    rep = CR.apply_type(t, "tt", ORIGIN, ends, macro_free, raw_of)
    assert rep["changed"] is True
    p = pts(t, "landing_reader_start", "a") + [ends["reader"]["a"]]
    hops = [man(a, c) for a, c in zip(p, p[1:])]
    assert max(hops) <= 405.0 + 1e-6 and max(hops) > 340.0 + 1e-6       # the nudge pushed a hop over the target, not the bound
    once = copy.deepcopy(t)
    rep2 = CR.apply_type(t, "tt", ORIGIN, ends, macro_free, raw_of)
    assert t == once and rep2["changed"] is False


def test_max_um_lowers_the_bound_and_is_checked():
    t = long_type()
    t["clock"]["landing_reader_start"]["branches"]["a"]["stages"] = [stage(480.0, 50.0)]
    rep = CR.apply_type(t, "tt", ORIGIN, {"reader": {"a": (800.0, 50.0)}}, free, raw_of, 350.0)
    assert rep["changed"] is True                                    # the 380 um hop is over an explicit 350 bound
    for bad in (339.0, 406.0, True):
        with pytest.raises(ValueError):
            CR.apply_type(long_type(), "tt", ORIGIN, {"reader": {"a": (1700.0, 50.0)}}, free, raw_of, bad)


def test_nudge_over_the_bound_fails_closed():
    t = long_type()
    with pytest.raises(ValueError, match="after the rewrite"):
        CR.apply_type(t, "tt", ORIGIN, {"reader": {"a": (1700.0, 50.0)}}, lambda p: (p[0] + 200.0, p[1]), raw_of)


# ---- #845 review 2: the plan-file helpers and the free() of pad_to
def test_dump_like_keeps_the_input_indent():
    raw = {"a": {"b": [1, 2]}}
    for ind in (None, 1, 2, 4):
        text = json.dumps(raw, indent=ind) + "\n"
        assert CR.dump_like(raw, text) == text


def test_rewrite_wanted_copy_rule():
    plain = {"partition_types": {"x": {"clock": {}}, "y": {}}}
    keyed = {"partition_types": {"x": {"clock": {CR.KEY: 340.0}}}}
    assert CR.rewrite_wanted(plain, None) is False
    assert CR.rewrite_wanted(keyed, None) is True
    assert CR.rewrite_wanted(plain, 340.0) is True


def test_pad_site_goes_through_free():
    chain = [((500.0, 50.0), "rr_t0"), ((900.0, 50.0), "rr_t1")]
    out = CR.pad_to(chain, 3, None, lambda p: (p[0], p[1] + 8.0), 340.0, ORIGIN)
    assert [c[0] for c in out] == [(500.0, 50.0), (700.0, 58.0), (900.0, 50.0)] and out[1][1] is None


# ---- COORD ruling on #845: 405 is the hard bound, the key is only the target for a stage that must be placed anyway
def one_stage(x):
    return {"clock": {CR.KEY: 250.0, "landing_reader_start": {"depth": 1, "branches": {"a": {"stages": [stage(x, 50.0)]}}}}}


def test_main_max_um_300_rebuilds_a_350_hop(monkeypatch, tmp_path):
    seen = {}
    monkeypatch.setattr(CR, "run", lambda plan, out, rx, set_um, max_um: seen.update(max_um=max_um, set_um=set_um) or ([], []))
    assert CR.main(["in.json", str(tmp_path / "o.json"), "--set-um", "250", "--max-um", "300"]) == 0
    assert seen == {"max_um": 300.0, "set_um": 250.0}
    t = one_stage(450.0)                                              # origin (100,50) -> stage: a 350 um hop
    end = {"reader": {"a": (700.0, 50.0)}}
    assert CR.apply_type(copy.deepcopy(t), "tt", ORIGIN, end, free, raw_of, 405.0)["changed"] is False
    rep = CR.apply_type(t, "tt", ORIGIN, end, free, raw_of, 300.0)
    p = pts(t, "landing_reader_start", "a") + [end["reader"]["a"]]
    assert rep["changed"] is True and max(man(a, c) for a, c in zip(p, p[1:])) <= 300.0 + 1e-6


def test_nudge_landing_between_the_bound_and_405_is_stable():
    t = one_stage(1000.0)
    t["clock"][CR.KEY] = 250.0
    end = {"reader": {"a": (1700.0, 50.0)}}
    nudge = lambda p: (p[0] + 120.0, p[1]) if 340.0 <= p[0] < 360.0 else tuple(p)       # noqa: E731
    CR.apply_type(t, "tt", ORIGIN, end, nudge, raw_of, 300.0)
    p = pts(t, "landing_reader_start", "a") + [end["reader"]["a"]]
    worst = max(man(a, c) for a, c in zip(p, p[1:]))
    assert worst <= 300.0 + 1e-6
    once = copy.deepcopy(t)
    assert CR.apply_type(t, "tt", ORIGIN, end, nudge, raw_of, 300.0)["changed"] is False and t == once
    # the same chain read with the 405 bound is not touched either
    assert CR.apply_type(t, "tt", ORIGIN, end, nudge, raw_of, 405.0)["changed"] is False and t == once


def test_hop_of_exactly_the_bound_is_untouched_and_one_over_is_rebuilt():
    t = one_stage(505.0)                                              # origin x 100 -> 505 = 405 um exactly
    before = copy.deepcopy(t)
    assert CR.apply_type(t, "tt", ORIGIN, {"reader": {"a": (800.0, 50.0)}}, free, raw_of, 405.0)["changed"] is False and t == before
    t = one_stage(505.5)
    assert CR.apply_type(t, "tt", ORIGIN, {"reader": {"a": (800.0, 50.0)}}, free, raw_of, 405.0)["changed"] is True


def test_final_check_uses_the_lowered_bound_not_405():
    t = one_stage(1000.0)
    t["clock"][CR.KEY] = 250.0
    nudge = lambda p: (p[0] + 100.0, p[1]) if 300.0 <= p[0] < 360.0 else tuple(p)       # noqa: E731
    with pytest.raises(ValueError, match="after the rewrite"):
        CR.apply_type(t, "tt", ORIGIN, {"reader": {"a": (1700.0, 50.0)}}, nudge, raw_of, 300.0)


def test_main_max_um_defaults_to_405(monkeypatch, tmp_path):
    seen = {}
    monkeypatch.setattr(CR, "run", lambda plan, out, rx, set_um, max_um: seen.update(max_um=max_um) or ([], []))
    assert CR.main(["in.json", str(tmp_path / "o.json")]) == 0 and seen == {"max_um": 405.0}
