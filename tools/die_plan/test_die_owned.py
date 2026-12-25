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


def _nodes():
    return {0: dict(parent=None, kids=[1, 2], taps=[], x=0.0, y=0.0, region_root="A"),
            1: dict(parent=0, kids=[], taps=[("p", "c", 10.0, 0.0)], x=10.0, y=0.0),
            2: dict(parent=0, kids=[3], taps=[], x=100.0, y=0.0, region_root="B"),
            3: dict(parent=2, kids=[], taps=[("q", "c", 100.0, 20.0)], x=100.0, y=20.0)}


def test_attach_late_nearest_leaf_of_the_region():
    n = _nodes()
    ex = [dict(part="st_a", tap="clk", port="t_st_a__clk", x=60.0, y=0.0), dict(part="st_b", tap="clk", port="t_st_b__clk", x=15.0, y=0.0)]
    st, at = O.attach_late(n, ex, {"st_a": "B", "st_b": "A"})
    assert at == {"t_st_a__clk": 3, "t_st_b__clk": 1}                # nearest is node 1 for st_a, but its region is B
    assert n[3]["taps"][-1] == ("st_a", "clk", 60.0, 0.0) and st["region_fallbacks"] == 0 and st["leaves_used"] == 2
    assert [k for k in n if n[k]["kids"] != _nodes()[k]["kids"]] == []     # the tree itself is unchanged
    assert O.node_regions(_nodes()) == {0: "A", 1: "A", 2: "B", 3: "B"}


def test_attach_late_guard_and_fallback():
    with pytest.raises(ValueError, match="own leg"):
        O.attach_late(_nodes(), [dict(part="st_x", tap="clk", port="t_st_x__clk", x=900.0, y=0.0)], {"st_x": "B"})
    st, at = O.attach_late(_nodes(), [dict(part="st_x", tap="clk", port="t_st_x__clk", x=12.0, y=3.0)], {"st_x": "NOPE"})
    assert at["t_st_x__clk"] == 1 and st["region_fallbacks"] == 1


def test_late_mode_leaves_the_block_tree_exactly_as_it_was(tmp_path, monkeypatch):
    P = plan()
    part, port, x, y = D.clock_taps(P)[0]
    f = tsv(tmp_path, [("t_st_b0__clk", round(min(x + 3.0, P.W), 3), y, 5)])
    D.clock_kit(P, tmp_path / "base", 200.0, 250.0)
    monkeypatch.setattr(D, "EXTRA_TAPS", str(f))
    D.clock_kit(P, tmp_path / "late", 200.0, 250.0)
    monkeypatch.setattr(D, "EXTRA_TAPS_MODE", "solve")
    D.clock_kit(P, tmp_path / "solve", 200.0, 250.0)
    base, late, solve = (json.loads((tmp_path / d / "tree.json").read_text()) for d in ("base", "late", "solve"))
    strip = lambda t: ({k: v for k, v in t["nodes"].items()}, t["parent_of"], t["sites"])
    assert strip(base)[1:] == strip(late)[1:] and all(
        {k: v for k, v in base["nodes"][i].items() if k != "ntaps"} == {k: v for k, v in late["nodes"][i].items() if k != "ntaps"}
        for i in base["nodes"])
    assert [t for t in late["taps"] if not t.get("die_owned")] == base["taps"]
    own = next(t for t in late["taps"] if t.get("die_owned"))
    assert own["node"] in {t["node"] for t in base["taps"]} and late["meta"]["extra_taps"]["mode"] == "late"
    assert solve["meta"]["extra_taps"]["mode"] == "solve" and len(solve["taps"]) == len(late["taps"])
