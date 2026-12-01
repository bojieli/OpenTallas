"""TRUNK-PIN x reach_balance (C-DIECLOCK-TRUNK-UNPINNED, HEAD clk_tile7 / clk_tile8 11-29: TRUNK-PIN 4844 violations
"inv_parity 1 != 0").  With --rep-reach-max the reach balance pads the legs beside a reach-fixed leg with a snake.  Under
clock_cell inv (no inv2 even rule) the snake could change the leg's stage count by an ODD number (node 117: 1 -> 2 stages,
added_stages 1), which flips the inverter parity of that node and of every node below it after tree_eco / fix_parity fixed
the parities of the tree of record: 19 such pads flipped 4844 pinned trunk nodes.  With a pinned set (tree_eco
meta.trunk_pin) and an inverting cell every pad keeps the stage-count parity of its leg (reach_balance keep_parity).
Fixture after HEAD-TILE-R4's diagnosis sub-lane."""
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import die_trial as D
from test_die_trial_rep_reach import _P


@pytest.fixture(autouse=True)
def _reset(monkeypatch):
    monkeypatch.setattr(D, "lef_top_layer", lambda _: None)
    monkeypatch.setattr(D, "REP_REACH_MAX_UM", 450.0)
    monkeypatch.setattr(D, "REP_REACH_BALANCE", True)
    monkeypatch.setattr(D, "REP_ON_LEG", False)


def _tree():
    """root (1000, 500): kid 1 across the core (reach-fixed), kid 2 clear of it (W) with the leaf 3 below it"""
    return {0: dict(id=0, x=1000.0, y=500.0, parent=None, level=0, kids=[1, 2], taps=[], feed=True),
            1: dict(id=1, x=1760.0, y=500.0, parent=0, level=1, kids=[], taps=[("p", "a", 1760.0, 500.0)], feed=True),
            2: dict(id=2, x=240.0, y=500.0, parent=0, level=1, kids=[3], taps=[], feed=True),
            3: dict(id=3, x=240.0, y=100.0, parent=2, level=2, kids=[], taps=[("p", "b", 240.0, 100.0)], feed=True)}


def _run(pinned=None, cell="inv"):
    n = _tree()
    out = D.tree_netlist(n, [], rep_um=250.0, site=D.SiteMap(_P()), clock_cell=cell, **({"pinned": pinned} if pinned else {}))
    return n, out


def _plain(monkeypatch):
    """the tree as tree_eco / fix_parity recorded it: reach-fixed, not padded"""
    monkeypatch.setattr(D, "REP_REACH_BALANCE", False)
    n, _ = _run()
    monkeypatch.setattr(D, "REP_REACH_BALANCE", True)
    return n


def _rec(n, ids):
    return dict(nodes={str(i): [n[i]["x"], n[i]["y"], n[i]["parent"], n[i]["level"], n[i]["inv_parity"]] for i in ids},
                pruned=[])


def _pads(n):
    return {i: n[i]["reach_pad"]["added_stages"] for i in n if n[i].get("reach_pad")}


def test_repro_unpinned_pad_adds_an_odd_stage_and_flips_parity_below(monkeypatch):
    # the defect, minimal: no pinned set -> the pad on the 0 -> 2 -> 3 branch adds an odd stage count, and the record of
    # the un-padded tree then fails exactly like clk_tile8 ("inv_parity a != b")
    plain = _plain(monkeypatch)
    n, _ = _run()
    pads = _pads(n)
    assert pads and any(a % 2 for a in pads.values())
    bad = D.trunk_pin_check(n, _rec(plain, (0, 2, 3)))
    assert bad and all("inv_parity" in b["why"] for b in bad)
    with pytest.raises(ValueError, match="TRUNK-PIN"):
        D.enforce_trunk_pin(n, _rec(plain, (0, 2, 3)))


@pytest.mark.parametrize("pinned", [{3}, {2}, {0, 2}, {0, 2, 3}])
def test_pads_keep_stage_parity_with_a_pinned_set(monkeypatch, pinned):
    # pinned node on the padded leg, below it, or both: no inv_parity of the tree of record moves, pinned or not
    plain = _plain(monkeypatch)
    n, _ = _run(pinned=pinned)
    assert n[0]["reach_balance"]["fixed_legs"] == 1
    pads = _pads(n)
    assert pads, "the branch beside the reach-fixed leg is still padded"
    assert all(a % 2 == 0 for a in pads.values())
    assert D.trunk_pin_check(n, _rec(plain, sorted(pinned))) == []
    assert [n[i]["inv_parity"] for i in sorted(n)] == [plain[i]["inv_parity"] for i in sorted(plain)]
    assert D.enforce_trunk_pin(n, _rec(plain, sorted(pinned)))["violations"] == 0


def test_buf_cell_is_unchanged_by_a_pinned_set():
    # a non-inverting cell has no parity to keep: pads and netlist are the same with and without pins
    n0, out0 = _run(cell="buf")
    n1, out1 = _run(pinned={0, 2, 3}, cell="buf")
    assert out0[0] == out1[0] and out0[1] == out1[1]
    assert _pads(n0) == _pads(n1) and _pads(n0)


def test_reach_balance_default_is_unchanged(monkeypatch):
    # keep_parity defaults off: an unpinned inv tree pads exactly as before (odd pads allowed, tap inverter by construction)
    n, _ = _run()
    assert any(a % 2 for a in _pads(n).values())
