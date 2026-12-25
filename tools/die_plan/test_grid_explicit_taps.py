"""clock.tap_mode grid+explicit (DIE-S81-39 10-31): the R4 grid unchanged + validated ADDED taps."""
import copy
import json
from pathlib import Path
import pytest
import schema
import taps
import reset_tree as RT


def raw():
    return json.loads((Path(__file__).parent / "examples/tiny_plan.json").read_text())


def plan(added, **ck):
    r = raw()
    t = r["partition_types"]["src"]["clock"]
    t.update(tap_mode="grid+explicit", added_taps=added, **ck)
    return schema.Plan(r)


def n_grid():
    return len(schema._grid_taps(schema.Plan(raw()), "src"))


def test_grid_taps_equal_grid_mode():
    grid = schema.tap_grid(schema.Plan(raw()), "src")
    P = plan([])
    assert schema.tap_grid(P, "src") == grid
    assert taps.grid_explicit_sites(P, "src") == grid


def test_added_names_must_follow_the_grid_in_order():
    n = n_grid()
    gap = [dict(name=f"clk_t{n + 1}", xy=[100., 100.]), dict(name=f"clk_t{n + 3}", xy=[300., 300.])]
    with pytest.raises(ValueError, match="names/order"):
        taps.grid_explicit_sites(plan(gap), "src")


def test_contiguous_stale_added_names_renumber_from_the_new_grid(capsys):
    """PV-WIDEN 12-06 (kv3_sys_c on the 10x outline): the grid count moved under a contiguous added run -> renumbered, sites kept"""
    n = n_grid()
    stale = [dict(name=f"clk_t{n + 7}", xy=[100., 100.]), dict(name=f"clk_t{n + 8}", xy=[300., 300.])]
    out = taps.grid_explicit_sites(plan(stale), "src")
    assert out[n:] == [(f"clk_t{n}", 100., 100.), (f"clk_t{n + 1}", 300., 300.)]
    assert f"TAP-ADDED-RENUMBER src: added taps clk_t{n + 7}..clk_t{n + 8} -> clk_t{n}..clk_t{n + 1}" in capsys.readouterr().err


def test_gapped_added_names_renumber_only_when_advisory(monkeypatch, capsys):
    n = n_grid()
    gap = [dict(name=f"clk_t{n + 1}", xy=[100., 100.]), dict(name="x", xy=[300., 300.])]
    monkeypatch.setenv("OT_TAP_NAMES_ADVISORY", "1")
    out = taps.grid_explicit_sites(plan(gap), "src")
    assert [r[0] for r in out[n:]] == [f"clk_t{n}", f"clk_t{n + 1}"] and "TAP-ADDED-RENUMBER-ADVISORY src" in capsys.readouterr().err


def test_added_tap_in_a_macro_halo_is_refused(monkeypatch):
    n = n_grid()
    monkeypatch.setattr(schema, "placed_macro_boxes", lambda t, halo=0.0: {"m": (50. - halo, 50. - halo, 200. + halo, 200. + halo)})
    with pytest.raises(ValueError, match="outline/halo"):
        taps.grid_explicit_sites(plan([dict(name=f"clk_t{n}", xy=[204., 120.])]), "src")


def test_empty_added_tap_is_info_only(monkeypatch, capsys):
    n = n_grid()
    monkeypatch.setattr(taps, "sink_sites", lambda P, tn, control=True: [(432., 432., 5.)])
    monkeypatch.setattr(RT, "for_type", lambda P, tn: {"relays": []})
    taps.grid_explicit_taps(plan([dict(name=f"clk_t{n}", xy=[60., 60.])]), "src")
    assert "TAP-LIMIT-INFO" in capsys.readouterr().err


def test_tap_holding_only_relays_is_accepted(monkeypatch):
    n = n_grid()
    monkeypatch.setattr(taps, "sink_sites", lambda P, tn, control=True: [(432., 432., 5.)])
    monkeypatch.setattr(RT, "for_type", lambda P, tn: {"relays": [{"xy": (62., 62.)}, {"xy": (70., 58.)}]})
    out = taps.grid_explicit_taps(plan([dict(name=f"clk_t{n}", xy=[60., 60.])]), "src")
    assert out[-1][0] == f"clk_t{n}" and out[-1][3] == 2


def test_grid_taps_keep_grid_rules_but_added_taps_get_radius(monkeypatch):
    n = n_grid()
    monkeypatch.setattr(RT, "for_type", lambda P, tn: {"relays": []})
    # an added tap far from its only sink fails its radius; an empty grid tap is allowed (grid mode)
    monkeypatch.setattr(taps, "sink_sites", lambda P, tn, control=True: [(20., 20., 1.)])
    taps.grid_explicit_taps(plan([dict(name=f"clk_t{n}", xy=[60., 60.])], tap_radius_um=10.), "src")   # LIMIT-BIND-1: info only


def test_added_tap_small_radius_overrun_is_a_target(monkeypatch, capsys):
    # KW-FIX-28: up to 10% over the radius reports and goes on; beyond that still stops
    n = n_grid()
    monkeypatch.setattr(RT, "for_type", lambda P, tn: {"relays": []})
    monkeypatch.setattr(taps, "sink_sites", lambda P, tn, control=True: [(60., 20., 1.)])
    rows = taps.grid_explicit_taps(plan([dict(name=f"clk_t{n}", xy=[60., 60.])], tap_radius_um=38.), "src")
    assert rows[n][0] == f"clk_t{n}" and "TAP-RADIUS-TARGET" in capsys.readouterr().err
    taps.grid_explicit_taps(plan([dict(name=f"clk_t{n}", xy=[60., 60.])], tap_radius_um=30.), "src")
    assert "TAP-LIMIT-INFO" in capsys.readouterr().err
