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
