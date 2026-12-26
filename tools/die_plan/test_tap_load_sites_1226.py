"""LOAD-SITES 12-26 (DIE-KV / KV-HG): the tap load checks count the registers the plan row seats; where density taps go does not change."""
import json
from pathlib import Path

import pytest

import check
import growth_tap_check as GT
import schema
import taps


def plan(n_added=1, **typ):
    r = json.loads((Path(__file__).parent / "examples/tiny_plan.json").read_text())
    t = r["partition_types"]["src"]
    w, h = t["outline_um"]
    t["clock"].update(tap_mode="grid+explicit", added_taps=[], tap_max_sinks=1000, tap_radius_um=200.0, **typ.pop("clock", {}))
    t.update(typ)
    return schema.Plan(r), w, h


def over(P):
    rows, st = check.tap_sink_loads(P)
    assert not st["uncomputable"], st
    return [r for r in rows if r[0] == "src" and r[2] > 1000]


def relays(n, w, h, name="u_d3_x_{}.r[0]"):
    return {name.format(i): [w / 2 + (i % 40) * 0.5, h / 2 + (i // 40) * 0.3] for i in range(n)}


def weight(P):
    return sum(p[2] for p in taps.load_sites(P, "src"))


def test_1200_seated_registers_at_one_tap_are_over_the_limit():
    P, w, h = plan()
    assert not over(P)
    Q, _, _ = plan(relay_sites=relays(1200, w, h))
    assert over(Q) and weight(Q) - weight(P) == 1200
    assert taps.sink_sites(Q, "src") == taps.sink_sites(P, "src")            # the list the taps are placed from is the old one


@pytest.mark.parametrize("conn", ["core:u_a.x|core:u_b.y", "bus"])
def test_1200_station_registers_are_over_the_limit(conn):
    P, w, h = plan()
    if conn == "bus":
        b = next(b for b in P.types["src"]["buses"])
        W = int(b["width"]) + 1
        ist = [{"conn": "bus:" + b["name"], "launch": "l", "capture": "c", "regs_um": [[w / 2, h / 2]] * (1200 // W + 1)}]
    else:
        ist = [{"conn": conn, "bits": 300, "launch": "l", "capture": "c", "regs_um": [[w / 2, h / 2]] * 4}]
    Q, _, _ = plan(internal_stations=ist)
    assert over(Q) and weight(Q) - weight(P) >= 1200


def test_nothing_counts_twice():
    P, w, h = plan()
    rel = relays(1200, w, h)
    # the same registers are in the measured list already
    inv = plan(relay_sites=rel, clock={"sink_sites_um": [[x, y] for x, y in rel.values()]})[0]
    assert weight(inv) - weight(P) == pytest.approx(1200)
    # the type's own bus registers are planned sinks, a station's or lane pad's name belongs to its row
    face = plan(relay_sites=relays(1200, w, h, "u_bin_b_i{}/q"))[0]
    assert weight(face) == weight(P)
    ist = [{"conn": "core:u_a.x|core:u_b.y", "bits": 300, "launch": "l", "capture": "c", "regs_um": [[w / 2, h / 2]] * 4}]
    both = plan(internal_stations=ist, relay_sites=relays(1200, w, h, "u_ist_x_{}/q"))[0]
    assert weight(both) - weight(P) == pytest.approx(1200)


def test_a_placed_netlists_list_is_complete(tmp_path):
    f = tmp_path / "bins.json"
    f.write_text(json.dumps({"bin_um": 10.8, "bins": [[50.0, 50.0, 700]]}))
    P, w, h = plan()
    Q = plan(relay_sites=relays(1200, w, h), clock={"sink_bins_file": str(f)})[0]
    assert taps.load_sites(Q, "src") == taps.sink_sites(Q, "src") and not over(Q)


def test_the_growth_check_uses_the_full_list():
    P, w, h = plan(relay_sites=None or {})
    Q = plan(relay_sites=relays(1200, w, h))[0]
    n = lambda X: sum(p[2] for p in GT._taps_and_sinks(X, "src")[1])
    assert n(Q) - n(P) == 1200


def test_lane_pads_count_and_a_hard_type_stays_computable():
    P, _, _ = plan()
    assert weight(P) - sum(p[2] for p in taps.sink_sites(P, "src")) == 17      # tiny plan: one pad stage of a 16-bit lane and its epoch bit
    for tn in P.types:
        taps.load_sites(P, tn)
