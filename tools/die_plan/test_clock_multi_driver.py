"""several drivers per net of a stamped die clock tree: netlist, placement, loader, and a check that names every fault"""
import copy
import json
import re
import pytest
import die_trial as D
import clock_multi_driver as C

INV = "CKINVDCx20_ASAP7_75t_R"
ISL = [("a", 100., 100., 109.72, 102.16), ("b", 143.2, 100., 152.92, 102.16), ("c", 500., 100., 509.72, 102.16)]


def tree():
    """root b0 (buffer) -> b1 (inverter, 1 driver) -> b2 (inverter, 6 drivers in two islands) -> b3 with the taps"""
    n = lambda x, y, p, kids, **k: dict(x=x, y=y, parent=p, kids=kids, taps=[], level=0, **k)
    N = {0: n(10., 10., None, [1]), 1: n(50., 50., 0, [2], cell=INV), 3: n(500.54, 100.54, 2, [])}
    N[2] = n(100.54, 100.54, 1, [3], cell=INV, wire_um=1.08, drivers=[[102.7, 100.54], [104.86, 100.54], [107.02, 100.54], [143.74, 100.54], [145.9, 100.54]])
    N[3]["taps"] = [("p", "clk_t0", 600., 100.), ("p", "clk_t1", 610., 100.)]
    return N


def build(N):
    v, place, ports, buf, parent = D.tree_netlist(N, [], rep_um=5000.)
    return v, place, [t[0] for t in ports], buf, parent


def test_six_drivers_share_input_and_output_and_the_check_passes():
    v, place, ports, _, parent = build(tree())
    c = re.findall(r"(\S+) (b2\S*) \(\.A\((\S+)\), \.Y\((\S+)\)\)", v)
    assert [x[1] for x in c] == ["b2"] + [f"b2_p{k}" for k in range(1, 6)] and {(x[0], x[2], x[3]) for x in c} == {(INV, "n1", "n2")}
    assert dict((i, (x, y)) for i, x, y in place)["b2_p4"] == (143.74, 100.54) and parent["b2_p4"] == "b1"
    assert C.check(v, place, ports, ISL, inversions=2) == [] == C.check(v, place, ports, ISL)
    assert C.ndr_groups(tree()) == {1.08: ["n2"]}


def test_tree_without_the_keys_is_unchanged():
    N = tree()
    for nd in N.values():
        for k in C.KEYS:
            nd.pop(k, None)
    M = copy.deepcopy(N)
    M[2]["drivers"] = []
    assert build(N) == build(M) and not C.used(M)
    assert "_p1" not in build(N)[0]


def test_the_check_names_every_fault():
    v, place, ports, *_ = build(tree())
    bad = lambda v=v, place=place, isl=ISL, **k: C.check(v, place, ports, isl, inversions=2, **k)
    assert any("different input nets" in x for x in bad(v.replace("b2_p3 (.A(n1)", "b2_p3 (.A(n0)")))
    assert any("different cell types" in x for x in bad(v.replace(f"{INV} b2_p3", f"{D.BUF} b2_p3")))
    assert any("output not connected" in x for x in bad(re.sub(r"(b2_p3 \(\.A\(n1\), \.Y\()n2", r"\1", v)))
    assert any("no load" in x for x in bad(v.replace("b2_p3 (.A(n1), .Y(n2))", "b2_p3 (.A(n1), .Y(nx))")))
    assert any("has no driver" in x for x in bad(v.replace("b2_p3 (.A(n1)", "b2_p3 (.A(zz)")))
    assert any("not placed" in x for x in bad(place=[p for p in place if p[0] != "b2_p3"]))
    move = lambda i, x, y: [p if p[0] != i else (i, x, y) for p in place]
    assert any("overlap" in x for x in bad(place=move("b2_p3", 106.0, 100.54)))
    assert any("um apart" in x for x in bad(place=move("b2_p5", 300., 100.54)))
    assert bad(place=move("b2_p5", 100.54 + 129., 100.54)) == []
    assert any("island a: 5 drivers" in x for x in bad(place=move("b2_p5", 101.5, 101.5)))
    assert any("not legal" in x for x in bad(legal=lambda q: q[0] < 500))
    f = C.check(v.replace(f"{INV} b1 ", f"{D.BUF} b1 "), place, ports, ISL, inversions=2)
    assert len(f) == 2 and all("1 inversions" in x for x in f)
    assert len(C.check(v.replace(f"{INV} b1 ", f"{D.BUF} b1 "), place, ports, ISL)) == 2          # odd: always a finding
    buf = v.replace(INV, D.BUF)
    assert C.check(buf, place, ports, ISL) == [] and len(C.check(buf, place, ports, ISL, inversions=2)) == 2


def test_more_than_twelve_drivers():
    N = tree()
    N[2]["drivers"] = [[100.54 + 2.16 * (k % 4) + 43.2 * (k // 4), 100.54 + (k // 12) * .54] for k in range(1, 13)]
    v, place, ports, *_ = build(N)
    assert any("13 drivers, at most 12" in x for x in C.check(v, place, ports, inversions=2))


def write(tmp_path, N, **meta):
    taps = [dict(node=i, part=p, tap=t, xy=[x, y]) for i, nd in N.items() for p, t, x, y in nd["taps"]]
    f = tmp_path / "t.json"
    f.write_text(json.dumps(dict(meta=meta, nodes={str(i): {k: v for k, v in nd.items() if k != "taps"} for i, nd in N.items()}, taps=taps)))
    return f


def test_loader_keeps_the_keys_and_refuses_bad_forms(tmp_path, monkeypatch):
    nodes, taps = D.load_stamped_tree(write(tmp_path, tree(), inversions=2))
    assert len(taps) == 2 and len(nodes[2]["drivers"]) == 5 and D.STAMPED_INFO["inversions"] == 2
    for k, v in (("drivers", [[1, 2, 3]]), ("drivers", "x"), ("cell", "BUFx4_ASAP7_75t_R"), ("wire_um", 0), ("snake", [[60, 60]])):
        N = tree()
        N[2][k] = v
        with pytest.raises(ValueError):
            D.load_stamped_tree(write(tmp_path, N))
    monkeypatch.setattr(D, "legalize_stamped_nodes", lambda n, s: dict(nodes=len(n), moved=1, chains_dropped=0))
    with pytest.raises(ValueError, match="stay behind"):
        D.load_stamped_tree(write(tmp_path, tree()), site=object())


def test_refused_with_passes_that_move_cells(monkeypatch):
    monkeypatch.setattr(D, "DME_ACTUAL_MAX_UM", 405.)
    with pytest.raises(ValueError, match="moves cells"):
        D.tree_netlist(tree(), [], rep_um=5000.)
    monkeypatch.setattr(D, "DME_ACTUAL_MAX_UM", None)
    with pytest.raises(ValueError, match="moves cells"):
        D.tree_netlist(tree(), [], rep_um=5000., clock_cell="inv")


def test_islands_come_from_the_plan():
    P = type("P", (), dict(die=dict(channels=[dict(name="isl_0001", reason="clock island", clock_channel=True, rect_um=[1, 2, 3, 4]),
                                              dict(reason="clock island reserve", clock_channel=True, rect_um=[0, 0, 9, 9]), dict(reason="seal ring", rect_um=[0, 0, 9, 1])])))
    assert C.islands_of(P) == [("isl_0001", 1, 2, 3, 4)]
