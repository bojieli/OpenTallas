"""STREET-LEG in clock_landing_verify: a -> street (three stations) -> b.  The whole-die check must accept the as-built form (no
ring at the street, one start relay per station, strap K with the stages) and still report every planted fault."""
from collections import defaultdict
from types import SimpleNamespace as N

import count_align_bind as CAB
import pytest
from clock_landing_verify import Verification
from test_street_leg import RING_LAT, STATIONS, street

TREE = dict(root=[0, 0], sync_stages=2, relays=[dict(name="u_rrl_0", q="rst_n_t0", d="rst_root_n", xy=[1, 0])])


def check(mutant=None):
    raw, table = street()
    table["regions"] = [dict(r, parts=[q]) for r, q in zip(table["regions"], ("a", "b", "s"))]
    off = dict(mask=dict(active=False), tree=TREE, children=[])
    table["collector"] = dict(root="a", edges=[], observer=dict(fault_port="f", ready_port="r"),
                              types=dict(A=dict(off, local_sources=[]), S=dict(off, local_sources=[]),
                                         B=dict(off, local_sources=[dict(name="y", tap=0)])))
    cells, drv, net = [], defaultdict(list), iter(range(100, 10000))

    def cell(path, module, inputs, outs, **params):
        c = N(path=path, module=module, kind="leaf", ytype=None, params=params,
              ports={**inputs, **{p: [next(net) for _ in range(n)] for p, n in outs.items()}})
        cells.append(c)
        for p in outs:
            for bit, n in enumerate(c.ports[p]):
                drv[n].append((len(cells) - 1, p, bit))
        return c

    clk = dict(a=1, s=2, b=3)
    raw_n, rst = {}, 4
    for q in clk:
        root = cell(f"{q}.u_rst_in", "ot_dp_rrelay", dict(clk=[clk[q]], d=[rst]), dict(q=1)).ports["q"]
        raw_n[q] = cell(f"{q}.u_rrl_0", "ot_dp_rrelay", dict(clk=[clk[q]], d=root), dict(q=1)).ports["q"]
        raw_n[q + "0"] = root
    ao = cell("a.u_cland_origin", "ot_dp_landing_root", dict(clk=[1], rst_raw_n=raw_n["a"]), dict(start=1, start_d=1))
    f = cell("a.u_cland_fstart_x", "ot_dp_landing_relay", dict(clk=[1], d=ao.ports["start_d"], rst_raw_n=raw_n["a"]), dict(q=1))
    d = f.ports["q"] if mutant != "wrong_source" else ao.ports["start"]
    for k in range(STATIONS - (mutant == "missing_stage")):
        d = cell(f"s.u_cland_leg_ft0_{k}", "ot_dp_landing_relay",
                 dict(clk=[clk["a" if mutant == "stage_clock" and k == 1 else "s"]], d=d,
                      rst_raw_n=raw_n["s0" if mutant == "stage_reset" and k == 1 else "s"]), dict(q=1)).ports["q"]
    bo = cell("b.u_cland_origin", "ot_dp_landing_origin_s", dict(clk=[3], rst_raw_n=raw_n["b"], p_start=ao.ports["start"]), dict(start=1, start_d=1))
    K = -2 + STATIONS + dict(strap_low=-1, strap_high=1, strap_street_writer=-STATIONS).get(mutant, 0)
    cell("b.u_cland_y", "ot_dp_clk_landing_cas",
         dict(clk=[3], fclk=[1 if mutant == "ring_clock" else 2], rst_n=bo.ports["start"],
              t_rst_n=f.ports["q"] if mutant == "start_past_street" else d, d=[10, 11, 12, 13, 14],
              strap_k=list(reversed(format(K & 63, "06b")))), dict(q=5, ready=1, fault=1), DEPTH=4)
    if mutant == "ring_at_street":
        cell("s.u_cland_ft0_i", "ot_dp_clk_landing_cas", {}, dict(q=4))
    F = N(cells=cells)
    G = N(drv=drv, top_in={1: ("clk_region_r0", 0), 2: ("clk_region_rs", 0), 3: ("clk_region_r1", 0), 4: ("rst_n", 0), 5: ("pst", 0)})
    v = Verification(F, G, raw, table, {}, reset_tree=lambda tn: TREE)
    v._check_all()
    return v.errors


def test_street_die_passes():
    assert check() == []


@pytest.mark.parametrize("mutant, text", [
    ("strap_low", "actual strap_k differs"), ("strap_high", "actual strap_k differs"),
    ("strap_street_writer", "actual strap_k differs"),             # the value the check itself expected before this change
    ("missing_stage", "missing infrastructure s.u_cland_leg_ft0_2"), ("wrong_source", "s.u_cland_leg_ft0_0.d"),
    ("stage_clock", "s.u_cland_leg_ft0_1.clk"), ("stage_reset", "s.u_cland_leg_ft0_1"),
    ("start_past_street", "b.u_cland_y.t_rst_n"), ("ring_clock", "b.u_cland_y.fclk"),
    ("ring_at_street", "unexpected/unpriced infrastructure s.u_cland_ft0_i")])
def test_planted_faults_are_reported(mutant, text):
    errs = check(mutant)
    assert any(text in e for e in errs), errs


def test_strap_equals_the_bind_rule():
    raw, table = street()
    ties = CAB.strap_ties(table["count_aligned"], raw)
    assert ties["instances"]["b"]["values"]["strap_ca_k_y"] % 64 == (-2 + STATIONS) % 64 and RING_LAT == 2
