"""die-owned clock taps / cells (CLKBAY): file forms, region of the nearest block tap, tree and netlist carry them"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import die_owned as O
import die_trial as D
import schema as S


def plan():
    f = Path(__file__).parent / "examples/tiny_plan.json"
    return S.Plan(S.load(f), f)


def tsv(tmp_path, rows):
    f = tmp_path / "taps.tsv"
    f.write_text("tap_port\tkind\tstage\tx_um\ty_um\tflops\n" + "".join(
        f"{p}\tstage\ts\t{x}\t{y}\t{n}\n" for p, x, y, n in rows))
    return f


def test_load_and_refusals(tmp_path):
    P = plan()
    got = O.load_extra_taps(tsv(tmp_path, [("t_st_b0__clk", 10.0, 12.0, 8)]), P)
    assert got == [dict(part="st_b0", tap="clk", port="t_st_b0__clk", x=10.0, y=12.0, flops=8)]
    name = sorted(P.parts)[0]
    for rows in ([("st_b0", 1, 1, 1)], [(f"t_{name}__clk", 1, 1, 1)], [("t_st_a__clk", 1, 1, 1)] * 2,
                 [("t_st_a__clk", P.W + 1, 1, 1)], []):
        with pytest.raises(ValueError):
            O.load_extra_taps(tsv(tmp_path, rows), P)


def test_region_of_the_nearest_block_tap():
    block = [("a", "clk", 0.0, 0.0), ("b", "clk", 1000.0, 0.0)]
    extra = [dict(part="st_x", x=900.0, y=300.0), dict(part="st_y", x=10.0, y=3000.0)]
    r = O.assign_regions(block, extra, {"a": "A", "b": "B"})
    assert r["st_x"] == "B" and r["st_y"] == "A" and r["a"] == "A"


def test_die_cells(tmp_path):
    f = tmp_path / "s.json"
    f.write_text(json.dumps(dict(stages=[dict(id="b0", flop_rects_um=[[0, 0, 1.08, 0.27]],
                                              reset_relays=[dict(id="rr1", rect_um=[5, 0, 6.08, 0.27])])])))
    assert O.load_die_cells(f) == [("b0/0", 0.0, 0.0, 1.08, 0.27), ("rr1", 5.0, 0.0, 6.08, 0.27)]


def test_clock_tree_carries_the_die_owned_tap(tmp_path, monkeypatch):
    P = plan()
    part, port, x, y = D.clock_taps(P)[0]
    f = tsv(tmp_path, [("t_st_b0__clk", round(min(x + 3.0, P.W), 3), y, 5)])
    D.clock_kit(P, tmp_path / "base", 200.0, 250.0)
    monkeypatch.setattr(D, "EXTRA_TAPS", str(f))
    D.clock_kit(P, tmp_path / "own", 200.0, 250.0)
    base, own = (json.loads((tmp_path / d / "tree.json").read_text()) for d in ("base", "own"))
    assert len(own["taps"]) == len(base["taps"]) + 1 and own["meta"]["extra_taps"]["flops"] == 5
    t = next(t for t in own["taps"] if t["port"] == "t_st_b0__clk")
    assert t["die_owned"] and t["part"] == "st_b0"
    assert "output t_st_b0__clk;" in (tmp_path / "own/ctree.v").read_text()
    assert "t_st_b0__clk" in (tmp_path / "own/ctree.tcl").read_text()
    assert not any(t.get("die_owned") for t in base["taps"])
