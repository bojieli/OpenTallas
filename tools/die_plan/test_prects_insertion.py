"""PRECTS-INSERTION: the pre-CTS ideal tree latency is the type's bound insertion (the vclk number), not the die budget."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_phys as G  # noqa: E402


class _P:
    def __init__(self, type_clock):
        self.clock = dict(insertion_ps=250.0, insertion_tol_ps=40.0)
        self.types = {"t": dict(clock=type_clock)}


def _estimate(monkeypatch, type_clock):
    monkeypatch.setattr(G, "clock_pins", lambda P, tn: [("clk", 0, 0), ("clk_t1", 1, 1)])
    monkeypatch.setattr(G, "tap_window_ps", lambda P, tn: 0)
    P = _P(type_clock)
    line = next(x for x in G.clock_phase_tcl(P, "t").splitlines() if x.startswith("set_clock_latency"))
    return float(line.split()[3]), G.t_lib(G.insertion_binding(P, "t")["tt"])


def test_bound_type_insertion_wins(monkeypatch):
    got, vclk = _estimate(monkeypatch, dict(insertion_ps=450.0))
    assert got == vclk == G.t_lib(450.0)


def test_unbound_type_keeps_die_budget(monkeypatch):
    got, vclk = _estimate(monkeypatch, {})
    assert got == vclk == G.t_lib(250.0)
