"""die_reset_solve: site numbers come from coordinates (S81 T28: leaf t3's relays started where the built block has no pin; the taller gunit
moved site 16 to another face)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_reset_solve as D


def S(*xy):
    return [{"xy": p} for p in xy]


def near(to):
    return lambda xy: D.dist(xy, to)


def test_a_built_parent_uses_its_real_pin_not_the_number():
    sites = S((100, 8), (1233, 2030), (8.16, 1146.464))
    j, why = D.pick(sites, [(8.16, 1146.464)], (1233, 2030), 1, near((1200, 2100)), None)
    assert j == 2 and "without a pin" in why
    assert D.pick(sites, [(100, 8), (8.16, 1146.464)], (100, 8), 0, near((0, 1146)), None) == (0, "built pin")
    with pytest.raises(SystemExit, match="has no site"):
        D.pick(sites[:2], [(8.16, 1146.464)], None, None, near((0, 0)), None)


def test_a_base_place_wins_over_the_nearest_site_but_never_is_the_parents_own_input():
    sites = S((1, 1), (50, 8), (90, 8))
    assert D.pick(sites, None, (50, 8), 1, near((90, 0)), None) == (1, "BASE place")
    assert D.pick(sites, None, None, None, near((90, 0)), None)[0] == 2
    assert D.pick(sites, None, None, None, near((90, 0)), (90, 8))[0] == 1
    with pytest.raises(SystemExit, match="own reset input"):
        D.pick(sites, None, (50, 8), 1, near((90, 0)), (50, 8))


def test_a_view_of_another_outline_is_no_built_parent():
    v = {"t": {"size": [10, 20], "pins": {"arst_n": [0, 0], "rst_o_10": [1, 1], "rst_o_2": [2, 2]}}, "old": {"size": [10, 20], "pins": {"arst_n": [0, 0]}}}
    assert D.built_outs(v, "t", [10, 20]) == [(2, 2), (1, 1)]
    assert D.built_outs(v, "t", [10, 30]) is None and D.built_outs(v, "old", [10, 20]) is None and D.built_outs(v, "x", [1, 1]) is None


def test_keep_outs_drops_an_output_only_when_nobody_has_it():
    sites = S((0, 0), (10, 0), (20, 0), (30, 0))
    assert D.keep_outs([(0, 0), (30, 0), (99, 0)], sites, {0}, [(10, 0)], [(20, 0)]) == ([0, 1, 2], [(30, 0), (99, 0)])
    assert D.keep_outs([(0, 0), (30, 0)], sites, {0}, None, None) == ([0, 3], [])                       # nothing known about the block: it stays
    assert D.keep_outs([(0, 0), (30, 0)], sites, {0}, None, None, same_outline=False) == ([0], [(30, 0)])
    assert D.keep_outs([(0, 0), (30, 0)], sites, {0}, None, []) == ([0], [(30, 0)])                      # solved rows without outputs are evidence


def plan():
    return {"partitions": [{"name": "a", "type": "t", "origin_um": [0, 0]}], "partition_types": {"t": {"outline_um": [10, 10]}},
            "reset": {"hop_um": 300, "parent_pins": {"a": ["b", 1]}, "keep_outs": {"t": [7]}}}


def test_apply_writes_only_the_four_keys_and_refuses_another_geometry(tmp_path):
    p, o, e = tmp_path / "p.json", tmp_path / "o.json", tmp_path / "e.json"
    p.write_text(json.dumps(plan()))
    e.write_text(json.dumps({"geo": D.geo(plan()), "set": {"root_part": "r", "parent_pins": {"a": ["r", 2]}, "die_relays": {}, "keep_outs": {}}}))
    D.apply(str(p), str(o), str(e))
    n = json.loads(o.read_text())
    assert n["reset"] == {"hop_um": 300, "root_part": "r", "parent_pins": {"a": ["r", 2]}, "die_relays": {}, "keep_outs": {}}
    assert n["partitions"] == plan()["partitions"]
    with pytest.raises(SystemExit, match="OUT exists"):
        D.apply(str(p), str(o), str(e))
    for change in (lambda d: d["partition_types"]["t"].update(outline_um=[10, 11]), lambda d: d["reset"].update(hop_um=200),
                   lambda d: d["partitions"][0].update(origin_um=[5, 0])):
        d = plan()
        change(d)
        p.write_text(json.dumps(d))
        with pytest.raises(SystemExit, match="run find again"):
            D.apply(str(p), str(tmp_path / "x.json"), str(e))


def F(face, *xy):
    return [dict(face=face, xy=p) for p in xy]


# lepw_mus_C t1 of S81 (row of 25 Dec): 1512 x 1226.88 grows to the right and to the top; 5, 16, 20 become 5, 20, 27
W0, W1 = [1512.0, 1226.88], [2332.8, 1589.76]
OLD = (F("S", *[(126 + 252 * i, 8.608) for i in range(5)], (1386.016, 8.608)) + F("E", *[(1503.4, 122 + 245 * i) for i in range(5)])
       + F("N", *[(126 + 252 * i, 1218.208) for i in range(5)], (1386.016, 1218.208)) + F("W", *[(8.16, 122 + 245 * i) for i in range(3)], (8.16, 858.784), (8.16, 1104)))
NEW = (F("S", *[(129 + 259 * i, 8.608) for i in range(5)], (1386.016, 8.608), *[(1685 + 259 * i, 8.608) for i in range(3)]) + F("E", *[(2324.6, 132 + 265 * i) for i in range(6)])
       + F("N", *[(129 + 259 * i, 1581.088) for i in range(5)], (1386.016, 1581.088), *[(1685 + 259 * i, 1581.088) for i in range(3)])
       + F("W", *[(8.16, 132 + 265 * i) for i in range(3)], (8.16, 858.784), (8.16, 1192), (8.16, 1457)))


def grown():
    def p(wh, name, clk, pins, ko):
        ports = [dict(name=f"fclk_out_{k}_o0", kind="clock", dir="out", xy_um=xy) for k, xy in clk]
        ed = [dict(kind="clock", src=dict(part="s", bus=f"fclk_out_{k}_o0"), dst=dict(part=q, bus="i")) for k, q in (("a", "x"), ("b", "y"))]
        return dict(partitions=[dict(name="s", type="t")] + [dict(name=n, type="u") for n in "xyz"],
                    partition_types=dict(t=dict(outline_um=wh, clock=dict(landing_contract=dict(pins=ports))), u=dict(outline_um=[10, 10])),
                    clock=dict(landing_network=dict(edges=ed)), reset=dict(parent_pins={n: ["s", j] for n, j in zip("xyz", pins)}, keep_outs=dict(t=ko)))
    return (p(W1, "new", (("a", (300.0, 1587.1)), ("b", (2.6, 400.0))), (5, 20, 27), [5, 20, 27]),
            p(W0, "old", (("a", (300.0, 1224.22)), ("b", (2.6, 400.0))), (5, 16, 20), [5, 16, 20]))


def run(d, bd, **k):
    return D.verify(d, bd, lambda i, t: ((OLD, NEW)[i] if t == "t" else F("S", (5, 5))), 25.0, **k)


def test_outputs_of_a_grown_block_follow_their_face():
    d, bd = grown()
    old = {j: OLD[j] for j in (5, 16, 20)}
    sh = D.shift_of("t", old, NEW, bd["partition_types"]["t"], d["partition_types"]["t"])
    assert sh == (0.0, 0.0)
    assert {j: v[0] for j, v in D.match(old, NEW, W0, W1, sh).items()} == {5: 5, 16: 20, 20: 27}
    rows, bad = run(d, bd)
    assert not bad
    assert [(r[1], r[2], r[4]) for r in rows if r[0] == "t"] == [(5, 5, "x"), (16, 20, "y"), (20, 27, "z"), ("fclk_out_a_o0", "fclk_out_a_o0", "x"), ("fclk_out_b_o0", "fclk_out_b_o0", "y")]


def test_a_block_that_grew_to_the_left_shifts_its_content():
    t0, t1 = dict(outline_um=[100, 50]), dict(outline_um=[160, 50])
    old = {0: F("S", (30, 8))[0], 1: F("W", (8, 25))[0]}
    new = F("S", (30, 8), (90, 8)) + F("W", (8, 25))
    with pytest.raises(SystemExit, match="which side grew"):
        D.shift_of("t", old, new, t0, t1)
    for t, x in ((t0, 40), (t1, 100)):
        t["hard_cores"] = [dict(inst="u", origin_um=[x, 20])]
    assert D.shift_of("t", old, new, t0, t1) == (60, 0.0)
    assert D.match(old, new, [100, 50], [160, 50], (60, 0.0)) == {0: (1, 0), 1: (2, 0)}
    assert D.shift_of("t", old, new, t0, t1, (0, 0)) == (0, 0)


@pytest.mark.parametrize("what, say", [
    (lambda d: d["reset"]["parent_pins"].update(x=["s", 20], y=["s", 5]), "is there"),                                     # two numbers swapped
    (lambda d: d["reset"]["parent_pins"].update(y=["s", 16]), "from its place"),                                           # the old number kept
    (lambda d: d["reset"]["keep_outs"].update(t=[5, 16, 20]), "without a keep_outs entry"),
    (lambda d: [p.update(name={"a": "fclk_out_b_o0", "b": "fclk_out_a_o0"}[p["name"][9]]) for p in d["partition_types"]["t"]["clock"]["landing_contract"]["pins"]], "sits where"),
    (lambda d: d["clock"]["landing_network"]["edges"][0]["dst"].update(part="z"), "feeds"),
    (lambda d: d["partition_types"]["t"]["clock"]["landing_contract"]["pins"].pop(), "no such pin"),
])
def test_red_controls_stop(what, say):
    d, bd = grown()
    what(d)
    rows, bad = run(d, bd)
    assert any(say in b for b in bad), bad


def test_a_far_place_needs_the_type_named_and_a_swap_stops_even_then():
    d, bd = grown()
    far = [dict(x, xy=(8.16, 920.0)) if k == 27 else x for k, x in enumerate(NEW)]
    go = lambda d, **k: D.verify(d, bd, lambda i, t: ((OLD, far)[i] if t == "t" else F("S", (5, 5))), 25.0, **k)[1]
    assert any("output 20 -> 27 is 61.2 um" in b for b in go(d))
    assert go(d, moved_ok=["t"]) == []
    d["reset"]["parent_pins"].update(x=["s", 20], y=["s", 5])
    assert len(go(d, moved_ok=["t"])) == 2


def test_a_built_blocks_real_pin_replaces_a_place_without_a_pin():
    d, bd = grown()
    d["reset"]["parent_pins"]["z"], d["reset"]["keep_outs"]["t"] = ["s", 28], [5, 20, 28]
    assert run(d, bd, built={"t": [NEW[28]["xy"]]})[1] == []
