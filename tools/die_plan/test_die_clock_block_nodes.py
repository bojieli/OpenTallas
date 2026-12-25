"""die_clock.py --block-nodes: every tap of a street / bridge type hangs under one clock node of its own, and --tapwin stops the
build when a type leaves the window of the plan or was not measured."""
import argparse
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
