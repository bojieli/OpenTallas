"""Tests for the grown S81 feed-through perimeter row."""

import copy

import pytest

import rows_s81_leaf_perimeter as row
from test_ft_band import mk


def plan():
    leaf = mk(cfg=False, cores=((20, 20, 580, 480),))
    leaf["ft_slots"][0].update(stations=2, in_window_um=[270.0, 330.0],
                                out_window_um=[270.0, 330.0])
    return {
        "die": {"name": "s81", "outline_um": [3000, 3000], "reach_um": 405},
        "partition_types": {"leaf": leaf, "untouched": copy.deepcopy(leaf)},
        "partitions": [], "ports": [], "lanes": [],
    }


def test_grows_all_sides_and_emits_stations(monkeypatch):
    raw = plan()
    raw["clock"] = {
        "tap_offset": {"per_port_ps": {"leaf": {"clk_t0": 1}, "untouched": {"clk_t0": 2}}},
        "tap_window": {"per_port_ps": {"leaf": {"clk_t0": 25}}, "per_type_ps": {"leaf": 40}},
    }
    raw["partition_types"]["leaf"]["clock"] = {
        "reset_tree_anchor": {"relays": {"rst_rl_101": {"depth": 14, "xy": [48.0, 49.0]}}},
    }
    raw["partitions"] = [
        {"name": "a", "type": "leaf", "origin_um": [1500, 1600], "orient": "MY"},
        {"name": "b", "type": "leaf", "origin_um": [200, 200], "orient": "R0"},
    ]
    before = copy.deepcopy(raw)

    def pins(model, name):
        height = model.types[name]["outline_um"][1]
        return {
            (f"ft0_{port}", bit): (300 + bit, y)
            for port, y in (("i", height), ("o", 0))
            for bit in range(8)
        }

    import ft_spread
    monkeypatch.setattr(ft_spread, "_pins", pins)
    new, report = row.apply(raw, "^leaf$")
    leaf = new["partition_types"]["leaf"]
    assert raw == before
    assert new["partition_types"]["untouched"] == before["partition_types"]["untouched"]
    assert row.ft_band.usable_sides(leaf, row.WIDTH_UM) == "WSEN"
    assert all(growth > 0 for growth in report["leaf"]["growth_um"].values())
    assert "ft_band" not in leaf
    assert leaf["reset"]["wavefront_min_depth"] == 15
    assert report["leaf"]["reset_min_depth"] == 15
    dw = leaf["outline_um"][0] - before["partition_types"]["leaf"]["outline_um"][0]
    assert new["partitions"][0]["origin_um"] == [round(1500 - dw, 4), 1600]
    assert new["partitions"][1] == before["partitions"][1]
    assert new["clock"]["tap_offset"]["per_port_ps"] == {"untouched": {"clk_t0": 2}}
    assert new["clock"]["tap_window"]["per_port_ps"] == {}
    assert new["clock"]["tap_window"]["per_type_ps"] == {"leaf": 40}
    assert report["intended_drops"] == [
        "DROP clock.tap_offset.per_port_ps.leaf",
        "DROP clock.tap_window.per_port_ps.leaf",
    ]
    slot = leaf["ft_slots"][0]
    assert slot["stations"] > 2
    assert len(slot["bit_sites_um"]) == slot["stations"] - 1
    assert all(len(bank) == 8 for bank in slot["bit_sites_um"])
    assert len({tuple(site) for bank in slot["bit_sites_um"] for site in bank}) == 8 * (slot["stations"] - 1)
    assert slot["in_window_um"] == [270.0, 330.0]
    assert slot["out_window_um"] == [270.0, 330.0]
    assert max(report["leaf"]["slots"][0]["hops_um"]) <= row.ft_band.REACH
    w, h = leaf["outline_um"]
    for bank in slot["bit_sites_um"]:
        for x, y in bank:
            assert min(x, y, w - x, h - y) < row.WIDTH_UM + 2 * row.ft_band.MARGIN


def test_rejects_unmatched_type_and_invalid_width():
    raw = plan()
    with pytest.raises(ValueError, match="no feed-through leaf"):
        row.apply(raw, "^missing$")
    with pytest.raises(ValueError, match="band width"):
        row.apply(raw, "^leaf$", float("nan"))


def test_prices_every_occurrence_of_a_repeated_slot(monkeypatch):
    from types import SimpleNamespace

    raw = plan()
    new = copy.deepcopy(raw)
    new["partition_types"]["leaf"]["ft_slots"][0]["stations"] += 2
    new["latency"] = {"lanes": {
        "crossing": {"stations": 6, "cycles": 12, "natural": 10, "pad": 2, "word_cycles": 13},
        "unrelated": {"stations": 3, "cycles": 7},
    }}
    model = SimpleNamespace(
        lanes=new["latency"]["lanes"],
        parts={"a": {"type": "leaf"}, "b": {"type": "leaf"}, "c": {"type": "untouched"}},
        lane_crossings=lambda lane: (
            [("a", "ft0", None, None), ("b", "ft0", None, None)]
            if lane == "crossing" else [("c", "ft0", None, None)]
        ),
    )
    monkeypatch.setattr(row.schema, "Plan", lambda candidate, path: model)
    assert row.price_crossing_stations(raw, new) == {"crossing": 4}
    assert new["latency"]["lanes"] == {
        "crossing": {"stations": 10, "cycles": 16, "natural": 14, "pad": 2, "word_cycles": 17},
        "unrelated": {"stations": 3, "cycles": 7},
    }


def test_north_and_east_landing_rectangles_follow_grown_faces():
    leaf = {
        "outline_um": [803.2, 707.36],
        "buses": [{"name": "north", "face": "N"}, {"name": "west", "face": "W"}],
        "ft_slots": [{"name": "ft0", "in_face": "S", "out_face": "E"}],
        "clock": {
            "band_fixed_um": {"north": {"rect_um": [20, 470, 50, 480]},
                              "west": {"rect_um": [20, 20, 35, 50]}},
            "landing_contract": {"bands": {"ft0_o": {"rects_um": [[570, 40, 580, 60]]}}},
        },
    }
    row.rebase_landing_bands(leaf, [600, 500])
    assert leaf["clock"]["band_fixed_um"]["north"]["rect_um"] == [20, 677.36, 50, 687.36]
    assert leaf["clock"]["band_fixed_um"]["west"]["rect_um"] == [20, 20, 35, 50]
    assert leaf["clock"]["landing_contract"]["bands"]["ft0_o"]["rects_um"] == [[773.2, 40, 783.2, 60]]
