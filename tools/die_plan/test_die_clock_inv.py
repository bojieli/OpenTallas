"""die_clock.py electrical form (DIECLK 12-06): --cell inv (polarity by construction), --max-fanout (leaf sub-driver
tree), --hop-bays (no segment left over 1.15 rep_um), the pulse / violation readout, and the legacy default."""
import argparse
import json
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_clock as DC  # noqa: E402
import schema as S  # noqa: E402

PLAN = HERE / "examples" / "s81_pair" / "s81_pair_plan.json"
TINY = HERE / "examples" / "tiny_plan.json"
HAVE_STA = bool(shutil.which("sta") or Path("~/.local/opentallas-tools/bin/sta").expanduser().is_file())


@pytest.fixture(autouse=True)
def _mode():
    old = DC.CELL_MODE
    yield
    DC.CELL_MODE = old


def netlist(path):
    """-> ({inst: (lib, in net, out net)}, [output ports])"""
    cells, outs = {}, []
    for ln in Path(path).read_text().splitlines():
        m = re.fullmatch(r"  (\w+) (\w+) \(\.A\((\w+)\)(?:, \.Y\((\w+)\))?\);", ln)
        if m:
            cells[m[2]] = (m[1], m[3], m[4])
        m = re.fullmatch(r"  output (\w+);", ln)
        if m:
            outs.append(m[1])
    return cells, outs


def polarity(cells, outs):
    """{output port: inversions from root}"""
    drv = {y: (lib, a) for lib, a, y in cells.values() if y}
    out = {}
    for p in outs:
        n, inv = p, 0
        while n != "root":
            lib, a = drv[n]
            inv += lib == DC.CLK_INV
            n = a
        out[p] = inv
    return out


def test_default_is_the_buf_tree(tmp_path):
    P = S.Plan(json.loads(PLAN.read_text()))
    T, tree = DC.build(P, leaf_um=300.0, keep=[])
    DC.write_verilog(T, tmp_path / "ctree.v")
    cells, _ = netlist(tmp_path / "ctree.v")
    assert {c[0] for c in cells.values()} == {DC.BUF}
    assert not (tmp_path / "ctree.v.pol.json").exists()
    m = tree["meta"]
    assert m["cell_mode"] == "buf" and m["leaf_fanout"]["depth"] == 1 and m["hop_bays"]["cells"] == 0
    assert not m["root_inverter"] and m["buffer"] == DC.BUF
    assert not any(c["kind"] == "leafdrv" for c in T.cells.values())


@pytest.mark.parametrize("plan", [PLAN, TINY], ids=lambda p: p.stem)
@pytest.mark.parametrize("leaf", [300.0, 1000.0])
def test_inv_tree_has_root_polarity_at_every_tap(tmp_path, plan, leaf):
    P = S.Plan(json.loads(plan.read_text()))
    DC.CELL_MODE = "inv"
    T, tree = DC.build(P, leaf_um=leaf, keep=[], cell="inv", max_fanout=4, hop_bays=True)
    DC.write_verilog(T, tmp_path / "ctree.v")
    cells, outs = netlist(tmp_path / "ctree.v")
    assert len(outs) == len(tree["taps"])
    pol = polarity(cells, outs)
    assert all(v % 2 == 0 for v in pol.values())
    assert tree["meta"]["odd_parity_taps"] == 0, "no hop repeater here: every tap is even without a BUF driver"
    assert {c[0] for c in cells.values()} == {DC.CLK_INV}
    side = json.loads((tmp_path / "ctree.v.pol.json").read_text())
    assert side["buf_tap_drivers"] == 0
    # the sidecar's inverted nodes are exactly the nodes with an odd inversion count at their output
    drv = {y: (lib, a) for lib, a, y in cells.values() if y}
    for name, (lib, a, y) in cells.items():
        if re.fullmatch(r"n\d+_\d+", name) and y:
            n, inv = y, 0
            while n != "root":
                inv += drv[n][0] == DC.CLK_INV
                n = drv[n][1]
            assert (inv % 2 == 1) == (name in side["inverted_nodes"])


def test_max_fanout_builds_equal_leaf_subtrees():
    P = S.Plan(json.loads(PLAN.read_text()))
    T0, tree0 = DC.build(P, leaf_um=1000.0, keep=[])
    F = tree0["meta"]["tap_drivers_per_leaf"]
    assert F > 4
    T, tree = DC.build(P, leaf_um=1000.0, keep=[], max_fanout=4)
    lf = tree["meta"]["leaf_fanout"]
    assert lf["depth"] >= 2 and lf["fanout"] <= 4 and lf["fanout"] ** lf["depth"] >= F
    assert max(len(n["branches"]) for n in T.nets) <= 4
    # every net of the leaf trees has the same pin count; every tap has the same number of cells to the root
    fo = Counter(len(n["branches"]) for n in T.nets
                 if T.cells.get(n["drv"], {}).get("kind") == "leafdrv" or re.fullmatch(r"w_n%d_\d+" % tree["meta"]["levels"], n["name"]))
    assert set(fo) == {lf["fanout"]}
    assert len({len(t["path"]) for t in tree["taps"]}) == 1
    assert len(tree["taps"]) == len(tree0["taps"])
    # paths are real: consecutive path cells are driver -> load
    up = {ld: n["drv"] for n in T.nets for _, _, ld, _ in n["branches"]}
    for t in tree["taps"]:
        for a, b in zip(t["path"], t["path"][1:]):
            assert up[b] == a
        assert up["port:" + t["port"]] == t["path"][-1]
    assert sum(1 for c in T.cells.values() if c["kind"] == "dummy") < \
        sum(1 for c in T0.cells.values() if c["kind"] == "dummy") or F <= 8


def test_hop_bays_leave_no_long_segment_and_record_bays(tmp_path):
    P = S.Plan(json.loads(PLAN.read_text()))
    keep = [(200.0, 1200.0, 2600.0, 2500.0, "k")]          # a macro band across the tree: hops no free site can cut
    Tl, treel = DC.build(P, leaf_um=300.0, keep=keep)
    lim = DC.MAX_SEG_X * 450.0
    assert max(g for n in Tl.nets for *_, g in n["branches"]) > lim, "the vehicle must have a hop the legacy split leaves"
    DC.CELL_MODE = "inv"
    T, tree = DC.build(P, leaf_um=300.0, keep=keep, hop_bays=True, cell="inv")
    assert max(g for n in T.nets for *_, g in n["branches"]) <= lim + 1e-6
    hb = tree["meta"]["hop_bays"]
    assert hb["cells"] > 0 and hb["bays"] == sum(1 for c in T.cells.values() if c.get("bay")) > 0
    names = [n["name"] for n in T.nets]
    assert len(names) == len(set(names))
    drv = [n["drv"] for n in T.nets]
    assert len(drv) == len(set(drv))
    assert all(n["name"] == ld[5:] for n in T.nets for _, _, ld, _ in n["branches"] if ld.startswith("port:"))
    up = {ld: n["drv"] for n in T.nets for _, _, ld, _ in n["branches"]}
    for t in tree["taps"]:
        assert up["port:" + t["port"]] in T.cells
        for net, bi in t["pad_nets"]:
            assert net in names
    # polarity still holds at every tap; a tap behind an odd number of extra repeaters has a BUF last driver
    DC.write_verilog(T, tmp_path / "ctree.v")
    cells_, outs = netlist(tmp_path / "ctree.v")
    assert all(v % 2 == 0 for v in polarity(cells_, outs).values())
    side = json.loads((tmp_path / "ctree.v.pol.json").read_text())
    assert side["buf_tap_drivers"] == tree["meta"]["odd_parity_taps"]
    assert sum(1 for c in cells_.values() if c[0] == DC.BUF) == side["buf_tap_drivers"]


def test_inv_delay_stages_come_in_pairs():
    T = DC.Tree()
    T.ports = [("input", "root"), ("output", "t_a__clk")]
    T.cell("n0_0", 0.0, 0.0, "node", 0)
    T.cell("c_a", 100.0, 0.0, "chain", 1)
    T.nets = [dict(name="root", drv="port:root", branches=[(10.0, "M8", "n0_0", 10.0)]),
              dict(name="w_n0_0", drv="n0_0", branches=[(100.0, "M8", "c_a", 100.0)]),
              dict(name="t_a__clk", drv="c_a", branches=[(200.0, "M8", "port:t_a__clk", 200.0)])]
    pads = {("w_n0_0", 0): 1500.0 + DC.SNAKE_UM, ("t_a__clk", 0): 1000.0}
    _, st_buf = DC.expand_pads(T, pads)
    DC.CELL_MODE = "inv"
    E, st = DC.expand_pads(T, pads)
    per = [sum(1 for c in E.cells if c.endswith("_" + nm)) for nm in ("w_n0_0", "t_a__clk")]
    assert all(v > 0 and v % 2 == 0 for v in per) and st == sum(per)
    # the pad beyond the segment cap sits on the stages in equal parts: no segment longer than the cap / one snake
    assert max(b[0] for n in E.nets for b in n["branches"]) <= max(DC.PAD_CAP_UM, DC.SNAKE_UM) + 1e-6
    assert st_buf > 0
    # a pad of one odd snake count keeps a pair (the BUF rule would leave it all on one wire)
    E1, st1 = DC.expand_pads(T, {("w_n0_0", 0): DC.PAD_CAP_UM - 100.0 + DC.SNAKE_UM * 1.5})
    assert st1 == 2 and max(b[0] for n in E1.nets for b in n["branches"]) <= DC.PAD_CAP_UM + 1e-6
    tot = sum(b[0] for n in E.nets for b in n["branches"])
    assert abs(tot - (10 + 100 + 200 + sum(pads.values()))) < 1e-6


def test_pulse_and_violation_readout(tmp_path):
    f = tmp_path / "arr_TT.txt"
    f.write_text("# OT_EDGES v1 x\nT t_a__clk 100.0 90.0 12.0\nF t_a__clk 130.0 115.0 13.0\n"
                 "T t_b__clk 100.0 90.0 12.0\nF t_b__clk 700.0 600.0 13.0\nN n0_0 1 1\n")
    e = DC.read_edges(f)
    assert e["t_a__clk"]["rise"] == (100.0, 90.0, 12.0) and e["t_a__clk"]["fall"][0] == 130.0
    pw = DC.pulse_widths(e, 833.0)
    assert pw["taps"] == 2
    assert pw["high_min_ps"] == round(416.5 + 115.0 - 100.0, 3) and pw["high_min_tap"] == "t_a__clk"
    assert pw["low_min_ps"] == round(416.5 + 90.0 - 700.0, 3) and pw["nonpositive"] == 1
    assert DC.pulse_widths({"t": {"rise": (1, 1, 1)}}) is None
    log = tmp_path / "sta_TT.log"
    log.write_text("max slew\n\nPin   Limit  Slew  Slack\n-----\nx/A  320.00  4366.10  -4046.10 (VIOLATED)\n"
                   "y/A  320.00  400.00  -80.00 (VIOLATED)\n\nmax capacitance\n\nz/Y  737.28  900.00  -162.72 (VIOLATED)\n")
    v = DC.read_violations(log)
    assert v == dict(max_slew_violations=2, max_slew_worst_ps=4366.1, max_cap_violations=1, max_cap_worst_ff=900.0)
    assert DC.read_violations(tmp_path / "none.log") is None


@pytest.mark.skipif(not HAVE_STA, reason="OpenSTA not installed")
def test_sta_inv_tree_keeps_the_pulse_and_balances(tmp_path):
    try:
        libdir = DC.find_libdir()
    except SystemExit:
        pytest.skip("no ASAP7 libs")
    a = argparse.Namespace(plan=str(PLAN), out=str(tmp_path), leaf_um=300.0, rep_um=450.0, core_early="off",
                           window=DC.SPLIT_WINDOW, aware_levels=DC.AWARE_LEVELS, corner=["TT", "FF"], libdir=libdir,
                           iters=10, stop_ps=2.0, pad="sta", cell="inv", max_fanout=8, hop_bays=True)
    assert DC.cmd_run(a) == 0
    rep = json.loads((tmp_path / "clock_report.json").read_text())
    for c in ("TT", "FF"):
        cr = rep["corners"][c]
        assert cr["tap_skew_ps"] < DC.TARGET_PS
        assert cr["pulse"]["nonpositive"] == 0
        assert min(cr["pulse"]["high_min_ps"], cr["pulse"]["low_min_ps"]) > 0.45 * DC.PERIOD_PS
        assert cr["electrical"] == dict(max_slew_violations=0, max_slew_worst_ps=0.0, max_cap_violations=0,
                                        max_cap_worst_ff=0.0)
        assert rep["verdict"][c]["gate"] == "PASS"


@pytest.mark.skipif(not HAVE_STA, reason="OpenSTA not installed")
def test_balance_subcommand_resumes_a_built_tree(tmp_path):
    try:
        libdir = DC.find_libdir()
    except SystemExit:
        pytest.skip("no ASAP7 libs")
    assert DC.main(["build", str(PLAN), "--out", str(tmp_path), "--leaf-um", "300", "--cell", "inv", "--max-fanout", "8",
                    "--hop-bays"]) == 0
    built = (tmp_path / "nets.json").read_bytes()
    DC.CELL_MODE = "buf"                                # the mode comes back from tree.json
    assert DC.main(["balance", str(tmp_path), "--plan", str(PLAN), "--libdir", libdir, "--iters", "2",
                    "--max-step-um", "20000"]) == 0
    assert DC.CELL_MODE == "inv" and (tmp_path / "nets.json").read_bytes() == built
    rep = json.loads((tmp_path / "clock_report.json").read_text())
    h = rep["meta"]["balance"]
    assert h[0]["iter"] == 0 and h[0]["pads"] == 0
    assert rep["corners"]["TT"]["pulse"]["nonpositive"] == 0
    assert rep["corners"]["TT"]["electrical"]["max_slew_violations"] == 0
    pads = json.loads((tmp_path / "pads.json").read_text())
    assert DC.main(["balance", str(tmp_path), "--plan", str(PLAN), "--libdir", libdir, "--iters", "0", "--resume"]) == 0
    rep2 = json.loads((tmp_path / "clock_report.json").read_text())
    assert rep2["meta"]["balance"][0]["pads"] == len(pads)
