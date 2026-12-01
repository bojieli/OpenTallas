"""ECO-RELAY-REACH: a leg that reaches the export with no physical chain (tree_eco relaid it) is laid as a physical leg,
so a keepout between its ends cannot leave a hop over the reach bound."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as D


class Site:
    """open 1200 x 1200 with one keepout x 100..700, y 201..899; nearest() snaps out of it to the east edge (the pile-up)"""
    W, H = 1200., 1200.
    def legal(self, q):
        return 0 <= q[0] <= self.W and 0 <= q[1] <= self.H and not (100 < q[0] < 700 and 201 < q[1] < 899)
    def nearest(self, q, axis=None):
        if self.legal(q): return q
        return (700.6, q[1])
    def hits(self, q):
        return not self.legal(q)


def _chain(placed, parents, leaf):
    xy = {i: (x, y) for i, x, y in placed}
    p = [leaf]
    while p[-1] in parents:
        p.append(parents[p[-1]])
    return [xy[i] for i in reversed(p)]


def _tree(**leaf):
    return {0: dict(id=0, x=400., y=900., parent=None, level=0, kids=[1], taps=[]),
            1: dict(dict(id=1, x=400., y=200., parent=0, level=1, kids=[], taps=[]), **leaf)}


@pytest.mark.parametrize("cell,even", [("inv2", True), ("buf", False)])
def test_relaid_leg_without_physical_chain_keeps_reach(monkeypatch, cell, even):
    monkeypatch.setattr(D, "DME_ACTUAL_MAX_UM", 405.)
    monkeypatch.setattr(D, "EVEN_LEGS", even)
    n = _tree()
    _, placed, _, _, parents = D.tree_netlist(n, [], rep_um=250., site=Site(), clock_cell=cell)
    ch = _chain(placed, parents, "b1")
    assert max(D._man(a, b) for a, b in zip(ch, ch[1:])) <= 405 + 1e-6
    assert n[1]["physical_leg"]["repairs"]


def test_planned_physical_leg_and_default_mode_are_untouched(monkeypatch):
    monkeypatch.setattr(D, "DME_ACTUAL_MAX_UM", 405.)
    monkeypatch.setattr(D, "EVEN_LEGS", True)
    pl = D.physical_leg(Site(), (400., 900.), (400., 200.), 250.)
    n = _tree(physical_leg=pl)
    out = D.tree_netlist(n, [], rep_um=250., site=Site(), clock_cell="inv2")
    # the planned chain is emitted (the post-pack re-measure snaps it to the body grid: same stages, homes within 8.64 um)
    assert n[1]["physical_leg"]["stages"] == pl["stages"]
    assert "ECO-RELAY-REACH" not in str(out)
    OpenSite = Site
    monkeypatch.setattr(D, "DME_ACTUAL_MAX_UM", None)
    n = _tree()
    try:
        D.tree_netlist(n, [], rep_um=250., site=OpenSite(), clock_cell="buf")
    except (AttributeError, TypeError):
        pass                        # the old layout path may need more of a real site; only the relay step is under test
    assert "physical_leg" not in n[1]


def test_stale_over_bound_snake_is_relaid(monkeypatch):
    # tree_eco moved the node but kept the base snake points at the parent: hop 830 um > 405 -> dropped and relaid
    monkeypatch.setattr(D, "DME_ACTUAL_MAX_UM", 405.)
    monkeypatch.setattr(D, "EVEN_LEGS", False)
    class Open(Site):
        def legal(self, q):
            return 0 <= q[0] <= self.W and 0 <= q[1] <= self.H
    n = {0: dict(id=0, x=100., y=100., parent=None, level=0, kids=[1], taps=[]),
         1: dict(id=1, x=930., y=100., parent=0, level=1, kids=[], taps=[], snake=[[100., 110.], [100., 120.]])}
    _, placed, _, _, parents = D.tree_netlist(n, [], rep_um=250., site=Open(), clock_cell="buf")
    ch = _chain(placed, parents, "b1")
    assert max(D._man(a, b) for a, b in zip(ch, ch[1:])) <= 405 + 1e-6
    assert "snake" not in n[1] and n[1]["stale_snake"]
    # an in-bound snake is the plan's chain and stays
    n = {0: dict(id=0, x=100., y=100., parent=None, level=0, kids=[1], taps=[]),
         1: dict(id=1, x=300., y=100., parent=0, level=1, kids=[], taps=[], snake=[[100., 150.], [300., 150.]])}
    D.tree_netlist(n, [], rep_um=250., site=Open(), clock_cell="buf")
    assert n[1]["snake"] == [[100., 150.], [300., 150.]]


def test_relaid_leg_keeps_plain_stage_parity_and_pinned_legs_stay(monkeypatch):
    monkeypatch.setattr(D, "DME_ACTUAL_MAX_UM", 405.)
    monkeypatch.setattr(D, "EVEN_LEGS", False)
    site = Site()
    n = _tree()
    plain = D._leg_layout(1, dict(n[1]), n[0], site, 250., False)[1]
    D.tree_netlist(n, [], rep_um=250., site=site, clock_cell="buf")
    assert (n[1]["physical_leg"]["stages"] - plain - 1) % 2 == 0
    n = _tree()
    try:
        D.tree_netlist(n, [], rep_um=250., site=site, clock_cell="buf", pinned={1})
    except (ValueError, AttributeError):
        pass                    # the plain layout may fail later on this keepout; only the relay decision is under test
    assert "physical_leg" not in n[1] or n[1]["physical_leg"].get("prepack_delay_ps") is not None
