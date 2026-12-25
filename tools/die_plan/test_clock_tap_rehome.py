#!/usr/bin/env python3
"""die_trial: soft-content macros are no die clock site; a local H-tree leaf past the tap reach is re-sited (S81CLK)."""
import die_trial as D


class Plan:
    """one 1000 x 1000 type: a macro body (content with a LEF) in the middle, a hard core, one soft region"""
    W = H = 1000.0

    def __init__(self):
        self.die = {}
        self.types = {"t": dict(outline_um=[1000.0, 1000.0],
                                contents=[dict(inst="u_ram", module="r", lef="r.lef", origin_um=[400.0, 400.0],
                                               outline_um=[200.0, 100.0]),
                                          dict(inst="u_soft", module="s", origin_um=[0.0, 0.0],
                                               outline_um=[100.0, 100.0])],
                                hard_cores=[dict(inst="u_c", module="c", origin_um=[700.0, 700.0],
                                                 outline_um=[100.0, 100.0])])}
        self.parts = {"u": dict(type="t", origin_um=[0.0, 0.0])}

    def to_die(self, n, q):
        return list(q)


def test_soft_macro_is_forbidden_hard_core_once_soft_region_legal():
    s = D.SiteMap(Plan())
    assert s.why((500.0, 450.0)) == "macro"
    assert not s.legal((399.0, 450.0))                    # halo
    assert s.why((750.0, 750.0)) == "core"
    assert s.legal((50.0, 50.0))
    assert [r[4] for r in s.forb].count("core") == 1
    assert D.soft_macro_boxes(Plan().types["t"]) == [(400.0, 400.0, 600.0, 500.0)]


def leaf(x, y, taps):
    return {0: dict(id=0, x=500.0, y=0.0, parent=None, kids=[1], taps=[], req_xy=[500.0, 0.0]),
            1: dict(id=1, x=x, y=y, parent=0, kids=[], req_xy=[500.0, 300.0],
                    taps=[("u", f"clk_t{k}", a, b) for k, (a, b) in enumerate(taps)])}


def test_far_leaf_moves_within_reach_of_every_tap():
    site = D.SiteMap(Plan())
    nodes = leaf(500.0, 900.0, [(300.0, 300.0), (650.0, 350.0)])
    st = D.tap_reach_rehome(nodes, site, 405.0)
    q = (nodes[1]["x"], nodes[1]["y"])
    assert not st["unfixed"] and len(st["moved"]) == 1 and site.legal(q)
    assert max(abs(q[0] - a) + abs(q[1] - b) for _, _, a, b in nodes[1]["taps"]) <= 405.0 - D.TAP_REHOME_PACK_UM
    assert st["moved"][0]["worst_before_um"] > 405.0


def test_leaf_within_reach_and_dme_leaf_unchanged():
    site = D.SiteMap(Plan())
    ok = leaf(500.0, 300.0, [(300.0, 300.0)])
    dme = leaf(500.0, 900.0, [(300.0, 100.0)])
    dme[1]["physical_leg"] = dict(chain=[])
    for nodes in (ok, dme):
        before = {i: (n["x"], n["y"]) for i, n in nodes.items()}
        assert D.tap_reach_rehome(nodes, site, 405.0)["moved"] == []
        assert {i: (n["x"], n["y"]) for i, n in nodes.items()} == before


def test_no_common_site_is_reported_not_hidden():
    nodes = leaf(500.0, 900.0, [(0.0, 0.0), (1000.0, 1000.0)])
    st = D.tap_reach_rehome(nodes, D.SiteMap(Plan()), 405.0)
    assert st["moved"] == [] and st["unfixed"][0]["node"] == 1 and nodes[1]["y"] == 900.0
