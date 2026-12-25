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
    j, why = D.pick(sites, [(8.16, 1146.464)], (1233, 2030), True, near((1200, 2100)), None)
    assert j == 2 and "without a pin" in why
    assert D.pick(sites, [(100, 8), (8.16, 1146.464)], (100, 8), True, near((0, 1146)), None) == (0, "built pin")
    with pytest.raises(SystemExit, match="has no site"):
        D.pick(sites[:2], [(8.16, 1146.464)], None, True, near((0, 0)), None)


def test_same_outline_keeps_the_place_when_the_number_shifts():
    assert D.pick(S((1, 1), (50, 8), (90, 8)), None, (50, 8), True, near((90, 0)), None) == (1, "BASE coordinate")


def test_changed_outline_takes_the_nearest_site_but_never_the_parents_own_input():
    sites = S((50, 8), (300, 8), (300, 400))
    assert D.pick(sites, None, (50, 8), False, near((310, 390)), None)[0] == 2
    assert D.pick(sites, None, (50, 8), False, near((310, 390)), (300, 400))[0] == 1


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
