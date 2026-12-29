"""die_clock.py --block-nodes: every tap of a street / bridge type hangs under one clock node of its own, and --tapwin stops the
build when a type leaves the window of the plan or was not measured."""
import argparse
import hashlib
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_clock as DC  # noqa: E402
import schema as S  # noqa: E402

PLAN = HERE / "examples" / "s81_pair" / "s81_pair_plan.json"


def grouped():
    """a type of the example with several taps, while other types keep taps on the die tree"""
    P = S.Plan(json.loads(PLAN.read_text()))
    n = defaultdict(int)
    for t in DC.plan_taps(P):
        n[P.parts[t[0]]["type"]] += 1
    return P, max((v, t) for t, v in n.items())[1]


def real_paths(T):
    up = {ld: n["drv"] for n in T.nets for _, _, ld, _ in n["branches"]}
    out = {}
    for kind, port in T.ports:
        if kind == "output":
            p, c = [], up["port:" + port]
            while c != "port:root":
                p.insert(0, c)
                c = up[c]
            out[port] = p
    return out


@pytest.mark.parametrize("bays", [False, True])
def test_one_common_node_per_block(bays):
    P, tn = grouped()
    keep = None
    if bays:                                                # a macro over the middle of the die: repeaters land in bays
        keep = [(P.W * .2, P.H * .2, P.W * .8, P.H * .8, "macro")]
    T, tree = DC.build(P, leaf_um=300.0, rep_um=150.0 if bays else 450.0, block_nodes=[tn], keep=keep, hop_bays=bays)
    if bays:
        assert tree["meta"]["hop_bays"]["bays"] == sum(1 for c in T.cells.values() if c.get("bay")) > 0
    want = {(p, port) for p, port, *_ in DC.plan_taps(P)}
    assert {(t["part"], t["tap"]) for t in tree["taps"]} == want and len(tree["taps"]) == len(want)
    paths = real_paths(T)
    for t in tree["taps"]:                          # the recorded path is the netlist's, but build leaves far-slide repeaters out
        real, rec = paths[t["port"]], set(t["path"])
        assert [c for c in real if c in rec] == t["path"] and all(T.cells[c]["kind"] == "rep" for c in real if c not in rec)
    names = [n["name"] for n in T.nets]
    assert len(names) == len(set(names)) and all(t["port"] in names for t in tree["taps"])
    assert all(ld in T.cells or ld.startswith("port:") for n in T.nets for _, _, ld, _ in n["branches"])
    blocks = {b["part"]: b for b in tree["meta"]["block_nodes"]}
    assert set(blocks) == {n for n, p in P.parts.items() if p["type"] == tn}
    for part, b in blocks.items():
        own = [t["path"] for t in tree["taps"] if t["part"] == part]
        other = [t["path"] for t in tree["taps"] if t["part"] != part]
        assert all(b["node"] in p for p in own) and not any(b["node"] in p for p in other)
    xy = {(t[0], t[1]): (t[2], t[3]) for t in DC.plan_taps(P)}
    assert all(abs(t["xy"][0] - xy[t["part"], t["tap"]][0]) + abs(t["xy"][1] - xy[t["part"], t["tap"]][1]) < .01 for t in tree["taps"])


def far_block(walls=(), rep=300.0, taps=None, size=None):
    """one block away from the die origin with walls in it, taps of another block all over the die"""
    P = S.Plan(json.loads(PLAN.read_text()))
    name = "pfb"
    a, b, c, d = P.rect(name)
    x0, y0, x1, y1 = a + 200.0, b + 900.0, c - 200.0, d - 1100.0
    x1, y1 = (x0 + size[0], y0 + size[1]) if size else (x1, y1)
    P.rect = lambda n, r=P.rect: (x0, y0, x1, y1) if n == name else r(n)
    keep = [(x0 + a, y0 + b, x0 + c, y0 + d, "wall") for a, b, c, d in walls]
    own = taps or [(30, 40), (980, 60), (45, 1610), (1000, 1580), (500, 90), (520, 1500)]
    rows = [(name, f"clk_t{i}", x0 + x, y0 + y, 0.0) for i, (x, y) in enumerate(own)]
    rows += [("pfa", f"clk_t{i}{j}", 60.0 + 330 * i, 100.0 + 430 * j, 0.0) for i in range(5) for j in range(9)]
    T, tree = DC.build(P, leaf_um=300.0, rep_um=rep, taps=rows, keep=keep, block_nodes=[P.parts[name]["type"]])
    return P, T, tree, keep, rows, (x0, y0, x1, y1)


def host_rule(tree, at, b, down):
    """the deepest die tree node from which feed + block tree is not longer than its ordinary way down, the nearest of them"""
    c, fit, alt = at[b["node"]], [], []
    for k, n in tree["nodes"].items():
        if n.get("path") and not n.get("block"):
            d = abs(n["xy"][0] - c[0]) + abs(n["xy"][1] - c[1])
            over = d + b["block_um"] - down[n["level"]]
            (fit if over <= 0 else alt).append((-n["level"], d, k) if over <= 0 else (over, d, k))
    assert min(fit or alt)[2] == b["host"]
    return len({f[0] for f in fit})


@pytest.mark.parametrize("walls", [(), ((300, 500, 700, 1100),), ((200, 300, 990, 1300),)])
def test_block_tree_geometry(walls):
    P, T, tree, keep, rows, r = far_block(walls)
    K = DC.KeepIndex(keep)
    at = {"port:" + t["port"]: t["xy"] for t in tree["taps"]}
    at.update({c: (v["x"], v["y"]) for c, v in T.cells.items()})
    assert {(t["part"], t["tap"], *t["xy"]) for t in tree["taps"]} == {(p, n, x, y) for p, n, x, y, _ in rows}
    for c, v in T.cells.items():
        assert not K.hit(v["x"], v["y"]), c
        if c.startswith("b0_") and not c.startswith(("b0_f",)):
            assert r[0] <= v["x"] <= r[2] and r[1] <= v["y"] <= r[3], c
    for n in T.nets:                                        # a wire is never shorter than its way, and runs on the layer of its direction
        if n["drv"] == "port:root":
            continue
        for L, la, ld, geo in n["branches"]:
            dx, dy = (abs(p - q) for p, q in zip(at[n["drv"]], at[ld]))
            assert min(L, max(geo, 1.0)) >= dx + dy - .01, (n["name"], ld)
            if min(dx, dy) < .001 and max(dx, dy) > 5 and not walls:
                assert la == ("M8" if dx > dy else "M9"), (n["name"], ld, dx, dy)
    b, = tree["meta"]["block_nodes"]                        # the feed leaves the deepest node from which the block is still in reach
    up = {ld: (n["drv"], L) for n in T.nets for L, _, ld, _ in n["branches"]}

    def way(c, top):
        s = 0.0
        while c != top:
            c, L = up[c]
            s += L
        return s
    block = max(way("port:" + t["port"], b["node"]) for t in tree["taps"] if t["part"] == "pfb")
    assert abs(b["block_um"] - block) < .1
    assert not any(v["kind"] == "trunk" for c, v in T.cells.items() if c.startswith("b0_"))      # the feed goes to the node, not past it
    block = b["block_um"]
    m = tree["meta"]
    down = {m["levels"]: sum(m["last_mile_pad_um"])}
    for lev in range(m["levels"], 0, -1):
        down[lev - 1] = down[lev] + m["level_segments"][lev]["std_um"] * m["level_segments"][lev]["cuts"]
    host_rule(tree, at, b, down)


def test_feed_leaves_the_deepest_node_in_reach():
    P, T, tree, keep, rows, r = far_block(size=(302.4, 302.4), taps=[(20, 30), (280, 40), (30, 270), (270, 280)])
    m, down = tree["meta"], {}
    down[m["levels"]] = sum(m["last_mile_pad_um"])
    for lev in range(m["levels"], 0, -1):
        down[lev - 1] = down[lev] + m["level_segments"][lev]["std_um"] * m["level_segments"][lev]["cuts"]
    b, = m["block_nodes"]
    v = T.cells[b["node"]]
    assert host_rule(tree, {b["node"]: (v["x"], v["y"])}, b, down) > 2 and b["host_level"] > 0 and b["block_um"] > 200


def test_node_moves_off_a_macro_and_stays_balanced():
    taps = [(30, 40), (980, 60), (45, 1610), (1000, 1580), (500, 90), (520, 1500)]
    K = DC.KeepIndex([(200, 300, 990, 1300, "wall")], die=(1034.0, 1673.0))
    far = lambda x, y: max(abs(x - X) + abs(y - Y) for X, Y in taps)
    x, y = DC.free_node((517.0, 836.0), taps, K, 1034.0, 1673.0)
    assert not K.hit(x, y) and far(x, y) <= min(far(4 * i, 4 * j) for i in range(259) for j in range(419) if not K.hit(4 * i, 4 * j)) + 8
    assert DC.free_node((100.0, 836.0), taps, K, 1034.0, 1673.0) == (100.0, 836.0)


def test_a_block_full_of_macro_is_refused_by_name():
    with pytest.raises(ValueError, match=r"block pfb \(fb\): no free place for the clock node: wall"):
        far_block(((-50, -50, 3000, 3000),))


@pytest.mark.parametrize("tt, ff", [(90.0, 40.0), (40.0, 90.0)])
def test_the_worst_corner_is_the_window(monkeypatch, tt, ff):
    import dieclock_arrivals as DA
    import die_sta_related as R
    monkeypatch.setattr(DA, "export", lambda out, c: (dict(taps=[dict(part="p", port=q) for q in "ab"], cppr_node_range_ps={"c": c}), 0))
    monkeypatch.setattr(R, "kit_port_needs", lambda pairs, tp, rng: {("p", "a"): tt if rng["c"] == "TT" else ff})
    assert DC.measured_windows(Path("."), ["TT", "FF"]) == {"p": {"a": 90.0}}


def test_thick_tree(monkeypatch, tmp_path):
    """--thick: tap drivers of a leaf on their own M12 tracks, the delay of a pad in stages, one balance pass closes the gaps it saw"""
    monkeypatch.setattr(DC, "THICK", True)
    P, T, tree, keep, rows, r = far_block(size=(302.4, 302.4), taps=[(20, 30), (280, 40), (30, 270), (270, 280), (60, 50), (90, 35)])
    by = defaultdict(list)
    for t in tree["taps"]:
        by[t["leaf"]].append(next(T.cells[c]["y"] for c in t["path"] if T.cells[c]["kind"] == "tapdrv"))
    assert max(map(len, by.values())) > 1
    for ys in by.values():
        assert len(set(ys)) == len(ys) and all(round((y - 2.16) % 4.32, 2) in DC.TAP_TRACKS for y in ys)
    assert DC.layer_rc("M8") == DC.layer_rc("M9", 3000.0, 1) == (6.11e-5, .2) and DC.layer_rc("MS")[0] > 1e-3
    assert DC.tap_rows_y(10.0, 500.0, 5, DC.KeepIndex([]), 1.5) == [y - 1.5 for y in DC.tap_rows_y(10.0, 501.5, 5, DC.KeepIndex([]))]
    leaf = max(by, key=lambda k: len(by[k]))
    ports = [t["port"] for t in tree["taps"]]
    late = next(t["port"] for t in tree["taps"] if t["leaf"] == leaf)
    arr = {p: 1000.0 for p in ports}
    arr[late] = 1300.0
    pads = {}
    assert DC.pad_step(T, tree, [(arr, {})], pads, damp=1.0) == 300.0
    legs = {t["port"]: sum(pads.get(tuple(q), 0.0) for q in t["pad_nets"]) for t in tree["taps"] if t["leaf"] == leaf}
    assert legs.pop(late) == 0 and legs and all(abs(v - 300.0) < 1e-6 for v in legs.values())
    E, n = DC.expand_pads(T, pads)
    names = [x["name"] for x in E.nets]
    assert n >= len(legs) * 4 and len(names) == len(set(names)) and set(real_paths(E)) == set(ports)
    DC.write_spef(E, tmp_path / "c.spef")
    assert (tmp_path / "c.spef").read_text().count("*D_NET") == len(E.nets)
    p = next(iter(legs))
    snakes = [c for c in real_paths(E)[p] if E.cells[c]["kind"] == "snake"]
    assert len(snakes) == 4 and abs(DC.detour_um(75.0) - 380.5) < 1


def test_off_is_unchanged():
    P, _ = grouped()
    a, b = DC.build(P, leaf_um=300.0), DC.build(P, leaf_um=300.0, block_nodes=["no_such_type"])
    assert a[0].nets == b[0].nets and a[0].cells == b[0].cells and a[1]["taps"] == b[1]["taps"]


@pytest.mark.parametrize("kw", [dict(pad="leg"), dict(cell="inv"), dict(max_fanout=8)])
def test_unsupported_forms_are_refused(kw):
    P, tn = grouped()
    with pytest.raises(ValueError, match="block_nodes needs"):
        DC.build(P, leaf_um=300.0, block_nodes=[tn], **kw)


def test_taps_in_one_line_build():
    P = S.Plan(json.loads(PLAN.read_text()))
    part = sorted(P.parts)[0]
    y = P.H / 2
    T, tree = DC.build(P, leaf_um=1e5, taps=[(part, "clk", P.W / 2 - 50, y, 0.0), (part, "clk_t1", P.W / 2 + 50, y, 0.0)], keep=[])
    assert len(tree["taps"]) == 2


sta = pytest.mark.skipif(not (shutil.which("sta") or Path("~/.local/opentallas-tools/bin/sta").expanduser().is_file()), reason="OpenSTA not installed")


@sta
def test_window_gate_stops_the_build(tmp_path, capsys):
    try:
        libdir = DC.find_libdir()
    except SystemExit:
        pytest.skip("no ASAP7 libs")
    P, tn = grouped()
    raw = json.loads(PLAN.read_text())
    raw["clock"]["tap_window"] = dict(window_ps=200.0, per_type_ps={tn: 100.0})
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(raw))
    out = tmp_path / "run"
    a = argparse.Namespace(plan=str(plan), out=str(out), leaf_um=300.0, rep_um=450.0, core_early="off", window=DC.SPLIT_WINDOW,
                           aware_levels=DC.AWARE_LEVELS, corner=["TT", "FF"], libdir=libdir, iters=15, stop_ps=2.0, pad="sta",
                           block_nodes=tn, tapwin=True)
    assert DC.cmd_run(a) == 0
    tree = json.loads((out / "tree.json").read_text())
    assert tree["meta"]["balance"][-1]["tap_skew_ps"] is not None
    port = next(t["port"] for t in tree["taps"] if P.parts[t["part"]]["type"] == tn)
    f = out / "arr_TT.txt"
    good = f.read_text()

    def move(ps):
        def g(m):
            v = m.group(0).split()
            return " ".join(v[:2] + [f"{float(v[2]) + ps:.4f}", f"{float(v[3]) + ps:.4f}"] + v[4:])
        s, n = re.subn(rf"(?m)^T {re.escape(port)} .*$", g, good)
        assert n == 1
        f.write_text(s)
    move(150.0)                                             # one tap of the block arrives 150 ps later
    assert DC.tapwin_gate(a, out) == 1
    assert f"TAPWIN RED {tn} " in capsys.readouterr().out
    f.write_text(good)
    assert DC.tapwin_gate(a, out) == 0
    raw["partitions"].append(dict(raw["partitions"][0], name="unmeasured", type="never_measured"))
    plan.write_text(json.dumps(raw))
    assert DC.tapwin_gate(a, out) == 1                      # a type without a measurement
    assert "TAPWIN RED never_measured" in capsys.readouterr().out
    a.tapwin = False
    assert DC.tapwin_gate(a, out) == 0


@pytest.mark.parametrize("cmd", ["cmd_run", "cmd_balance"])
def test_run_and_balance_end_with_the_gate(tmp_path, monkeypatch, cmd):
    (tmp_path / "tree.json").write_text(json.dumps(dict(meta={})))
    a = argparse.Namespace(out=str(tmp_path), dir=str(tmp_path), tapwin=True)
    monkeypatch.setattr(DC, "cmd_build", lambda a: 0)
    for bal, gate, want in ((0, 1, 1), (0, 0, 0), (3, 0, 3)):
        monkeypatch.setattr(DC, "balance", lambda *x, r=bal: r)
        monkeypatch.setattr(DC, "tapwin_gate", lambda *x, r=gate: r)
        assert getattr(DC, cmd)(a) == want


WALL = [(200.0, 1200.0, 2600.0, 2500.0, "k")]          # covers the middle of the taps


def digest(T, tree):
    r = lambda v: [r(x) for x in v] if isinstance(v, (list, tuple)) else {k: r(x) for k, x in v.items()} if isinstance(v, dict) else round(v, 3) if isinstance(v, float) else v
    d = r([T.cells, T.nets, T.ports, tree["taps"], tree["nodes"], tree["meta"]["hop_bays"]])
    return hashlib.sha256(json.dumps(d, sort_keys=True).encode()).hexdigest()[:16]


# taken with die_clock.py of main 3a4e4b37a6c, before the block nodes.  A change here changes the clock tree of every die: only on purpose
MAIN = [(dict(), "9d00babc16317451"), (dict(keep=WALL), "ca9a2dae773256ed"), (dict(keep=WALL, hop_bays=True), "0753ec0f453664cc"),
        (dict(keep=WALL, hop_bays=True, cell="inv"), "0753ec0f453664cc"), (dict(keep=WALL, pad="leg"), "89066ef471d37e58")]


@pytest.mark.parametrize("kw, want", MAIN)
def test_without_the_new_options_the_tree_is_the_one_of_main(monkeypatch, kw, want):
    monkeypatch.setattr(DC, "CELL_MODE", kw.get("cell", "buf"))
    assert digest(*DC.build(S.Plan(json.loads(PLAN.read_text())), leaf_um=300.0, **kw)) == want


def longest(T):
    return max(g for n in T.nets for *_, g in n["branches"])


@pytest.mark.parametrize("cell", ["buf", "inv"])
def test_hop_bays_cuts_the_trunk_from_the_clock_entry(monkeypatch, cell):
    """clock entry in a corner, a macro between it and the first place for a repeater"""
    monkeypatch.setattr(DC, "CELL_MODE", cell)
    P = S.Plan(json.loads(PLAN.read_text()))
    P.clock = dict(P.clock, spine=dict(root_um=[400.0, 5.0]))
    keep = [(1.0, 1.0, P.W - 1, P.H * .45, "k")]
    lim = DC.MAX_SEG_X * 450.0
    T, tree = DC.build(P, leaf_um=300.0, keep=keep, cell=cell)
    root = next(n for n in T.nets if n["name"] == "root")
    assert root["branches"][0][3] > lim, "the case needs a long first hop"
    T, tree = DC.build(P, leaf_um=300.0, keep=keep, hop_bays=True, cell=cell)
    assert longest(T) <= lim + 1e-6
    paths, at = real_paths(T), {c: (v["x"], v["y"]) for c, v in T.cells.items()}
    at["port:root"] = (400.0, 5.0)
    assert [n["name"] for n in T.nets if n["drv"] == "port:root"] == ["root"]
    for t in tree["taps"]:                                  # build leaves far-slide repeaters out of the recorded path, never one of these
        real, rec = paths[t["port"]], set(t["path"])
        assert [c for c in real if c in rec] == t["path"] and not any(c.startswith("hb") for c in real if c not in rec)
    for n in T.nets:                                        # the wire of each hop is as long as its way
        for _, _, ld, g in n["branches"]:
            if n["drv"] in at and ld in at and T.cells[ld]["kind"] != "dummy" and g > DC.STUB_UM:
                assert g >= abs(at[n["drv"]][0] - at[ld][0]) + abs(at[n["drv"]][1] - at[ld][1]) - .01


def test_block_node_beside_a_macro_leaves_no_long_hop():
    """block in a corner with a macro over its middle: feed, moved node and block tree stay within the hop limit"""
    P = S.Plan(json.loads(PLAN.read_text()))
    a, b, c, d = P.rect("pfb")
    P.rect = lambda n, r=P.rect: (a + 200.0, b + 900.0, c - 200.0, d - 1100.0) if n == "pfb" else r(n)
    x0, y0, x1, y1 = P.rect("pfb")
    keep = [(x0 + 100, y0 + 200, x1 - 20, y1 - 200, "wall")] + WALL
    rows = [("pfb", f"clk_t{i}", x0 + x, y0 + y, 0.0) for i, (x, y) in enumerate([(30, 40), (980, 60), (45, 1610), (1000, 1580), (500, 90)])]
    rows += [("pfa", f"clk_t{i}{j}", 60.0 + 330 * i, 100.0 + 430 * j, 0.0) for i in range(5) for j in range(9)]
    T, tree = DC.build(P, leaf_um=300.0, taps=rows, keep=keep, block_nodes=[P.parts["pfb"]["type"]], hop_bays=True)
    n = T.cells[tree["meta"]["block_nodes"][0]["node"]]
    assert not DC.KeepIndex(keep).hit(n["x"], n["y"]) and longest(T) <= DC.MAX_SEG_X * 450.0 + 1e-6


def test_a_long_hop_stops_the_build_by_name():
    T = DC.Tree()
    T.nets = [dict(name="root", drv="port:root", branches=[(900.0, "M8", "tr0", 900.0)])]
    with pytest.raises(ValueError, match="900.0 um from port:root to tr0"):
        DC.check_hops(T, 517.5)
    DC.check_hops(T, 900.0)


def test_every_hop_bays_build_is_checked(monkeypatch):
    P, tn = grouped()
    seen = []
    monkeypatch.setattr(DC, "check_hops", lambda T, lim: seen.append((T, lim)))
    T, _ = DC.build(P, leaf_um=300.0, hop_bays=True)
    assert seen == [(T, DC.MAX_SEG_X * 450.0)]
    seen.clear()
    T, _ = DC.build(P, leaf_um=300.0, hop_bays=True, block_nodes=[tn])
    assert seen[-1][0] is T and len(seen) == 2 + sum(p["type"] == tn for p in P.parts.values())      # die tree, each block, and all together
    seen.clear()
    DC.build(P, leaf_um=300.0)
    assert not seen
