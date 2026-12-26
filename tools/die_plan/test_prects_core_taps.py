"""PRECTS-CORE-TAPS (KV-PV 12-25): before the clock step a hard core on its own core tap gets the ideal tree latency too."""
import re

import pytest

import core_clock_comp as CCC
import gen_phys as G
from test_core_tap_corner import plan_with_core


@pytest.fixture(autouse=True)
def grid(monkeypatch):               # the grid taps need a placed core outline; they are not the subject
    monkeypatch.setattr(G, "clock_pins", lambda P, tn: [("clk", 0, 0), ("clk_t1", 1, 1)])


TT = 250.0           # pair_with_core's die budget


def latencies(text):
    out = {}
    for ln in text.splitlines():
        m = re.match(r"set_clock_latency -clock clk (\S+) \[get_ports \{([^}]*)\}\]", ln)
        for p in (m[2].split() if m else []):
            assert p not in out, p
            out[p] = float(m[1])
    return out


def test_core_registers_arrive_with_all_others():
    # short core: the clock step pads it to the target; long core: the spine delivers its port 180 ps ahead (source latency), its registers still arrive at the target
    assert latencies(G.clock_phase_tcl(plan_with_core(180, 150), "fa"))["clk_c0"] == TT
    long = latencies(G.clock_phase_tcl(plan_with_core(430, 350), "fa"))
    assert long["clk_c0"] == TT + 180 and long["clk"] == TT


def test_declared_later_target_is_kept(monkeypatch):
    p = plan_with_core(180, 150)
    row = G.core_tap_rows(p, "fa")[0]
    monkeypatch.setattr(G, "core_tap_schedule", lambda P, tn: [(row[1], row[2], 40.0)])
    assert latencies(G.clock_phase_tcl(p, "fa"))["clk_c0"] == TT + 40


def test_nothing_survives_into_the_clock_step():
    p = plan_with_core(430, 350)
    est, pre = G.clock_phase_tcl(p, "fa"), G.clock_phase_tcl(p, "fa", before_cts=True)
    gone = re.search(r"^unset_clock_latency -clock clk \[get_ports \{([^}]*)\}\]$", pre, re.M)
    assert set(gone[1].split()) == set(latencies(est)) >= {"clk", "clk_c0"}
    assert gone.start() < pre.index("source /work/clock_taps.tcl")
    assert "-source" not in est          # the source latency of the golden SDC is not touched


def test_type_without_core_taps_is_unchanged(monkeypatch):
    p = plan_with_core(430, 350)
    monkeypatch.setattr(G, "core_tap_rows", lambda *a, **k: [])
    est, pre = G.clock_phase_tcl(p, "fa"), G.clock_phase_tcl(p, "fa", before_cts=True)
    assert est.count("set_clock_latency") == 1 and "clk_c" not in est + pre


def test_the_kit_report_that_named_the_gap_is_clean(tmp_path):
    p = plan_with_core(430, 350)
    (tmp_path / "core_taps.txt").write_text("# port inst pin\nclk_c0 u_c clk 180 430\n")
    assert CCC.prects(tmp_path)["without_latency"] == ["clk_c0"]
    (tmp_path / "prects_estimate.tcl").write_text(G.clock_phase_tcl(p, "fa"))
    assert CCC.prects(tmp_path)["without_latency"] == []
