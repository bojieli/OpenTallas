"""tap_density_ports (COORD d34f1750 (2)).   python3 -m pytest -q tools/die_plan/test_tap_density_ports.py"""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tap_density_ports as T  # noqa: E402


def grid(x0, y0, nx, ny, step):
    return [(x0 + step * i, y0 + step * j) for j in range(ny) for i in range(nx)]


def test_bisect_keeps_every_sink_in_equal_compact_parts():
    pts = grid(0, 0, 40, 20, 5.0)
    parts = T.bisect(pts, 5)
    assert sorted(p for q in parts for p in q) == sorted(pts)
    assert [len(q) for q in parts] == [160] * 5


def test_only_heavy_wide_taps_are_cut():
    dense = grid(0, 0, 50, 40, 4.0)            # 2000 sinks, box 352 um
    small = grid(500, 500, 30, 30, 1.0)        # 900 sinks, box 58 um: fits as it is
    light = grid(900, 0, 10, 10, 30.0)         # 100 sinks: not heavy
    sinks = dense + small + light
    taps = ["a"] * len(dense) + ["b"] * len(small) + ["c"] * len(light)
    got = T.heavy_parts(sinks, taps, 1000)
    assert [g[0] for g in got] == ["a"]
    assert len(got[0][3]) >= 4 and min(len(q) for q in got[0][3]) >= T.MIN_FIT * 0.9


def test_sparse_heavy_tap_is_not_cut_into_tiny_parts():
    pts = grid(0, 0, 25, 24, 20.0)             # 600 sinks over 480 x 460 um
    got = T.heavy_parts(pts, ["a"] * len(pts), 1000)
    assert [len(q) for q in got[0][3]] == [200, 200, 200]


def test_ports_reuse_existing_budget_and_report_drops():
    parts = [("a", 600, 300.0, [grid(0, 0, 10, 10, 1.0), grid(200, 0, 10, 15, 1.0), grid(400, 0, 10, 20, 1.0)])]
    new, st = T.pick_ports(parts, [(5.0, 5.0)], lambda x, y, taken: (x, y))
    assert len(new) == 2 and st["served"] == 1 and st["wanted"] == 3
    new, st = T.pick_ports(parts, [], lambda x, y, taken: (x, y), budget=1)
    assert len(new) == 1 and new[0][0] == 405.0 and [d[3] for d in st["dropped"]] == ["budget", "budget"]

    def blocked(x, y, taken):
        raise ValueError("no legal site")

    new, st = T.pick_ports(parts, [], blocked)
    assert not new and len(st["dropped"]) == 3
    new, st = T.pick_ports(parts, [], lambda x, y, taken: (x + 100.0, y))
    assert not new and {d[3] for d in st["dropped"]} == {"snap"}


def test_eval_dump_replaces_ports_and_reassigns_sinks(tmp_path):
    src = tmp_path / "d.tsv"
    src.write_text("D\t10\t20\t110\t120\nT\told\t11\t21\nS\tu0\tDFF\t12\t22\told\nS\tu1\tDFF\t100\t110\told\nF\tk\told\n")
    dst = tmp_path / "e.tsv"
    T.write_eval_dump(src, dst, [["clk", 1.0, 1.0], ["clk_t1", 90.0, 90.0]])
    rows = [ln.split("\t") for ln in dst.read_text().splitlines()]
    assert [r[1] for r in rows if r[0] == "T"] == ["clk", "clk_t1"]
    assert rows[1][2:] == ["11.000", "21.000"]
    assert [r[5] for r in rows if r[0] == "S"] == ["clk", "clk_t1"]
    assert not [r for r in rows if r[0] == "F"]


@pytest.mark.parametrize("mode,key", [("grid+explicit", "added_taps"), ("grid", "added_taps"), ("explicit", "taps")])
def test_new_ports_are_appended_and_no_tap_is_renamed(tmp_path, monkeypatch, mode, key):
    import schema
    import tap_class_census
    import tap_split

    old = [{"name": "clk", "xy": [20.0, 20.0]}]
    clock = {"tap_mode": mode}
    if mode == "explicit":
        clock["taps"] = list(old) + [{"name": "clk_c0", "xy": [300.0, 300.0], "kind": "core"}]
    raw = {"partition_types": {"t": {"outline_um": [400.0, 400.0], "clock": clock}}}
    monkeypatch.setattr(schema, "Plan", lambda raw, path: None)
    monkeypatch.setattr(schema, "core_taps", lambda P, tn: [])
    monkeypatch.setattr(schema, "tap_grid", lambda P, tn: [("clk", 20.0, 20.0)])
    monkeypatch.setattr(schema, "tap_clear", lambda tile, x, y, taken, strict: (x, y))
    monkeypatch.setattr(tap_split, "explicit_legalize", lambda tile, x, y, taken: (x, y))
    monkeypatch.setattr(tap_class_census, "kit_gate", lambda tile: (1000, 1000))
    dump = tmp_path / "d.tsv"
    sinks = grid(0, 0, 50, 40, 8.0)
    dump.write_text("D\t0\t0\t400\t400\nT\tclk\t20\t20\n" + "".join(f"S\tu{i}\tDFF\t{x}\t{y}\tclk\n" for i, (x, y) in enumerate(sinks)))
    rep = T.add_ports(raw, tmp_path / "p.json", "t", dump)
    table = raw["partition_types"]["t"]["clock"][key]
    kept = 2 if mode == "explicit" else 0
    assert table[:kept] == (old + [{"name": "clk_c0", "xy": [300.0, 300.0], "kind": "core"}])[:kept]
    assert [r["name"] for r in table[kept:]] == [f"clk_t{i + 1}" for i in range(rep["ports_added"])]
    assert rep["ports_added"] >= 4
    assert raw["partition_types"]["t"]["clock"]["tap_mode"] == ("grid+explicit" if mode == "grid" else mode)


def test_dump_of_another_outline_is_refused(tmp_path, monkeypatch):
    import schema

    monkeypatch.setattr(schema, "Plan", lambda raw, path: None)
    raw = {"partition_types": {"t": {"outline_um": [400.0, 400.0], "clock": {"tap_mode": "grid"}}}}
    dump = tmp_path / "d.tsv"
    dump.write_text("D\t0\t0\t200\t400\n")
    with pytest.raises(ValueError, match="does not match"):
        T.add_ports(raw, tmp_path / "p.json", "t", dump, cap=1000)
