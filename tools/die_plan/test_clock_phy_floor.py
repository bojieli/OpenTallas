#!/usr/bin/env python3
"""clock_phy_floor: floor derivation, block PG region invariance, die SiteMap tap reach (synthetic plan)."""
import copy

import clock_phy_floor as F
import die_trial as D
import gen_phys

# one 1000 x 1200 type, PHY macro at y 900..1000, core SRAM at y 700..780; die PHY domain drawn from y 200 (stale floor)
TYPE = dict(outline_um=[1000.0, 1200.0], phy_pg_macros=["u_phy_m"], phy_pg_clip_um=10.0,
            contents=[dict(inst="u_phy_m", module="pm", origin_um=[100.0, 900.0], outline_um=[800.0, 100.0], lef="p.lef"),
                      dict(inst="u_sram", module="sm", origin_um=[400.0, 700.016], outline_um=[200.0, 80.0], lef="s.lef")])


class Plan:
    def __init__(self, raw):
        self.W, self.H = raw["die"]["outline_um"]
        self.die, self.types, self.parts = raw["die"], raw["partition_types"], raw["partitions"]

    def rect(self, n):
        (x, y), (w, h) = self.parts[n]["origin_um"], self.types[self.parts[n]["type"]]["outline_um"]
        return [x, y, x + w, y + h]

    def to_type(self, n, q):
        x, y = q[0] - self.parts[n]["origin_um"][0], q[1] - self.parts[n]["origin_um"][1]
        return [x, self.types[self.parts[n]["type"]]["outline_um"][1] - y if self.parts[n].get("orient") == "MX" else y]

    def to_die(self, n, q):
        h = self.types[self.parts[n]["type"]]["outline_um"][1]
        y = h - q[1] if self.parts[n].get("orient") == "MX" else q[1]
        return [self.parts[n]["origin_um"][0] + q[0], self.parts[n]["origin_um"][1] + y]


def raw(floor_y=200.0, orient="R0"):
    y = (floor_y, 1200.0) if orient == "R0" else (0.0, 1200.0 - floor_y)
    return dict(die=dict(outline_um=[1000.0, 1200.0], pg=dict(domains=[dict(
        name="phy_u", nets=["VDDPHY", "VSS"], rect_um=[0.0, y[0], 1000.0, y[1]])])),
        partition_types={"t": copy.deepcopy(TYPE)},
        partitions={"u": dict(type="t", origin_um=[0.0, 0.0], orient=orient)})


def run(r, monkeypatch):
    monkeypatch.setattr(F.schema, "Plan", Plan)
    return F.make_row(r)


def test_floor_is_block_region_when_sitemap_forbids_macros(monkeypatch):
    ops, recs = run(raw(), monkeypatch)
    assert ops[0]["value"] == 889.92 and recs["t"]["sitemap_forbids_macros"]
    r = raw()
    r["partition_types"]["t"]["phy_pg_floor_um"] = 889.92
    site = D.SiteMap(Plan(r))
    assert site.why((500.0, 740.0)) == "macro" and site.legal((500.0, 850.0)) and site.why((500.0, 950.0))


def test_floor_is_below_core_sram_and_block_region_unchanged(monkeypatch):
    monkeypatch.setattr(F, "sitemap_forbids_macros", lambda: False)            # a die_trial that does not forbid SRAMs
    for orient in ("R0", "MX"):
        r = raw(orient=orient)
        before = copy.deepcopy(r)
        ops, recs = run(r, monkeypatch)
        assert r == before                                   # the row command does not edit its input
        assert ops == [dict(op="add", path="/partition_types/t/phy_pg_floor_um", value=699.84)]
        assert recs["t"]["block_region_unchanged"] and recs["t"]["block_region_floor_um"] == 889.92
        p = Plan(r)
        a = gen_phys.phy_pg_domains(p, "t")
        p.types["t"]["phy_pg_floor_um"] = 699.84
        assert gen_phys.phy_pg_domains(p, "t") == a


def test_no_row_when_domain_floor_already_above(monkeypatch):
    monkeypatch.setattr(F, "sitemap_forbids_macros", lambda: False)
    ops, recs = run(raw(floor_y=750.0), monkeypatch)       # the core SRAM straddles the domain floor
    assert ops == [] and "not above" in recs["t"]["skip"]


def test_tap_reach_fails_on_stale_floor_and_passes_with_row(monkeypatch):
    monkeypatch.setattr(D, "CLOCK_TYPE_KEEPOUTS", False)
    taps = [("t_u__clk_t0", (500.0, 690.0))]
    monkeypatch.setattr(F, "sitemap_forbids_macros", lambda: False)
    r = raw()
    old = F.check_reach(D.SiteMap(Plan(r)), taps, 405.0)
    assert old["verdict"] == "FAIL" and old["over"][0]["forbidden_by"] == "phy"
    ops, _ = run(r, monkeypatch)
    r["partition_types"]["t"]["phy_pg_floor_um"] = ops[0]["value"]
    site = D.SiteMap(Plan(r))
    new = F.check_reach(site, taps, 405.0)
    assert new["verdict"] == "PASS" and new["over_count"] == 0
    assert not site.legal((500.0, 740.0))                    # on the core SRAM: still inside the forbidden domain
    assert not site.legal((500.0, 950.0))                    # on the PHY macro


def test_empty_tap_list_is_not_a_pass():
    assert F.check_reach(None, [], 405.0)["verdict"] == "FAIL"


def test_pin_regex_reads_ctree_tcl():
    m = F.PIN.search("place_pin -pin_name t_lk_ES0__clk_t18 -layer M9 -location {26106.848 869.984} -pin_size {0.04 0.32}")
    assert (m[1], m[2], m[3]) == ("t_lk_ES0__clk_t18", "26106.848", "869.984")
