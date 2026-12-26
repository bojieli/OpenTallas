"""die_pg_build: the pure geometry (no OpenROAD).  Numbers are the HEAD die lattice scaled to a few stripes."""
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_pg_build as P  # noqa: E402

W, H = 17280 * 4, 2160 * 20
WIDE, NARROW = (55, 66, 66, 59), (16, 27, 27, 20)


def reservations(n8=6, n9=3):
    obs = [("M8", 0, 2160 * (i + 1) - 240, W, 2160 * (i + 1) + 240) for i in range(n8)]
    return obs + [("M9", 17280 * (i + 1) - 6480, 0, 17280 * (i + 1) + 6480, H) for i in range(n9)]


def plan(nets=("VDD", "VSS"), off8=2.16):
    return {"die": {"pg": {"grid": [
        {"layer": "M8", "width_um": 0.48, "pitch_um": 4.32, "offset_um": off8, "nets": list(nets)},
        {"layer": "M9", "width_um": 12.96, "pitch_um": 34.56, "offset_um": 17.28, "nets": list(nets)}]}}}


def lattices():
    return P.derive_lattice(reservations(), W, H)[0]


def test_lattice_from_reservations():
    lat, used, kept = P.derive_lattice(list(reversed(reservations())), W, H)
    assert (lat["M8"].width, lat["M8"].half_pitch, lat["M8"].first, lat["M8"].count) == (480, 2160, 2160, 6)
    assert (lat["M9"].width, lat["M9"].half_pitch, lat["M9"].first, lat["M9"].count) == (12960, 17280, 17280, 3)
    assert used == list(range(9)) and kept == {}


def test_non_regular_lattice_fails():
    obs = reservations()
    del obs[2]                                                    # a missing M8 stripe
    with pytest.raises(P.PgError, match="not a regular lattice"):
        P.derive_lattice(obs, W, H)
    with pytest.raises(P.PgError, match="no die-tall"):
        P.derive_lattice(reservations(n9=0), W, H)
    with pytest.raises(P.PgError, match="several widths"):
        P.derive_lattice(reservations() + [("M8", 0, 40000, W, 41000)], W, H)


def test_other_obstructions_fail_unless_kept():
    obs = reservations() + [("M5", 0, 0, 100, 100), ("M8", 10, 10, 500, 490)]
    with pytest.raises(P.PgError, match="PG_KEEP_OTHER"):
        P.derive_lattice(obs, W, H)
    lat, used, kept = P.derive_lattice(obs, W, H, keep_other=True)
    assert used == list(range(9)) and kept == {"M5": 1, "M8": 1} and lat["M8"].count == 6
    # with a plan, die-long boxes of another width are "other", not an ambiguity
    obs = reservations() + [("M8", 0, 40000, W, 41000)]
    assert P.derive_lattice(obs, W, H, plan=plan(), keep_other=True)[2] == {"M8": 1}


def test_parity_default_and_plan():
    lat8 = lattices()["M8"]
    assert [lat8.net(i) for i in range(3)] == ["VDD", "VSS", "VDD"]
    assert list(lat8.of_net("VSS")) == [1, 3, 5]
    assert P.derive_lattice(reservations(), W, H, plan=plan())[0]["M8"].net(0) == "VDD"
    swapped = P.derive_lattice(reservations(), W, H, plan=plan(nets=("VSS", "VDD")))[0]["M8"]
    assert swapped.net(0) == "VSS" and list(swapped.of_net("VDD")) == [1, 3, 5]
    # a die whose lowest reservation is the plan's n = 1 stripe takes nets[1]
    assert P.derive_lattice(reservations(), W, H, plan=plan(off8=0.0))[0]["M8"].net(0) == "VSS"
    with pytest.raises(P.PgError, match="not on the plan lattice"):
        P.derive_lattice(reservations(), W, H, plan=plan(off8=1.0))
    bad = plan()
    bad["die"]["pg"]["grid"][0]["pitch_um"] = 8.64
    with pytest.raises(P.PgError, match="plan says"):
        P.derive_lattice(reservations(), W, H, plan=bad)


def test_stripe_cut_and_drop_without_m9_crossing():
    lat = lattices()
    cuts = {}
    # block M8 metal over stripe 0 only, twice: leaves a piece between them that no M9 stripe of VDD crosses
    assert P.add_cut(cuts, lat["M8"], (30000, 2000, 31000, 2300)) == 1
    assert P.add_cut(cuts, lat["M8"], (40000, 2000, 41000, 2300)) == 1
    assert P.add_cut(cuts, lat["M8"], (0, 2700, 10, 3000)) == 0
    assert cuts == {0: [(29920, 31080), (39920, 41080)]}
    segs = {k: P.cut_stripe(cuts.get(k, ()), W, 480) for k in range(6)}
    assert segs[0] == [(0, 29920), (31080, 39920), (41080, W)] and segs[1] == [(0, W)]
    assert P.cut_stripe([(100, 200), (150, 900), (1000, 2000)], 2000, 480) == []
    v89, powered, dropped = P.crossings(lat["M8"], lat["M9"], segs)
    assert dropped == 1 and (0, 1) not in powered and {(0, 0), (0, 2), (1, 0)} <= powered
    assert all(lat["M9"].net(q) == n == lat["M8"].net(k) for _x, _y, n, k, _j, q in v89)
    assert P.grid_components(lat["M8"], lat["M9"], powered, v89) == {"VDD": 1, "VSS": 1}
    assert P.seg_of(segs[0], 31080, 39920) == 1 and P.seg_of(segs[0], 29000, 31000) == -1


def sites(rect, net="VDD", k=8):
    lat = lattices()
    segs = {i: [(0, W)] for i in range(6)}
    return P.via_sites(rect, net, lat["M8"], segs, {(i, 0) for i in range(6)}, WIDE, NARROW)


def test_via_site_selection():
    assert sites((1000, 0, 1200, 9000)) == [(1100, 2160, "VDD", True), (1100, 6480, "VDD", True)]    # full crossings
    assert sites((1000, 0, 1200, 9000), "VSS") == [(1100, 4320, "VSS", True), (1100, 8640, "VSS", True)]
    # pin ends inside the stripe: the 2x2 pad does not fit, the single cut does, moved inside the pin
    assert sites((1000, 0, 1200, 1990)) == [(1100, 1963, "VDD", False)]
    assert sites((1000, 0, 1040, 3000)) == [(1020, 2160, "VDD", False)]       # narrower than the 2x2 pad
    assert sites((1000, 0, 1031, 3000)) == []                                 # narrower than any via
    assert sites((1000, 2500, 1200, 3000)) == []                              # no same-net stripe


def test_subsampling_keeps_first_and_last():
    assert P.subsample([1], 8) == [1] and P.subsample([1, 2], 8) == [1, 2]
    assert P.subsample(list(range(20)), 8) == [0, 8, 16, 19]
    assert P.subsample(list(range(17)), 8) == [0, 8, 16]
    assert P.subsample([1, 2, 3], 8) == [1, 3]


@pytest.mark.parametrize("orient,want", [("R0", (101, 202, 103, 204)), ("MY", (107, 202, 109, 204)),
                                         ("MX", (101, 216, 103, 218)), ("R180", (107, 216, 109, 218))])
def test_orientation_transforms(orient, want):
    assert P.place_rect(orient, 100, 200, 10, 20, (1, 2, 3, 4)) == want


def test_unhandled_orientation():
    with pytest.raises(P.PgError, match="R90"):
        P.place_rect("R90", 0, 0, 1, 1, (0, 0, 1, 1))


def test_pin_pieces_without_via():
    rects = [(0, 0, 10, 10), (10, 0, 20, 10), (50, 0, 60, 10), (55, 5, 65, 30), (100, 0, 110, 10)]
    ids = P.pin_pieces(rects)
    assert ids[0] == ids[1] != ids[2] == ids[3] != ids[4]
    assert P.pieces_without_via(rects, [0, 1, 0, 0, 0]) == (3, [(50, 0, 65, 30), (100, 0, 110, 10)])


def test_via_half_extents():
    boxes = [("M7", -55, -66, 55, 66), ("M8", -66, -59, 66, 59), ("V7", 23, 23, 55, 55)]
    assert P.half_extents(boxes) == WIDE
    assert P.half_extents([("M8", -88, -88, 89, 89), ("M9", -88, -88, 89, 89)], "M8", "M9") == (89, 89, 89, 89)


def test_options_from_environment():
    env = {"PG_IN": "a", "PG_OUT": "b", "PG_STATS": "c", "PG_K": "4", "PG_EXTRA_CUTS": "x", "OT_DIE_PG_ARGS": "--plan p.json --keep-other"}
    a = P.options(env=env)
    assert (a.pg_in, a.pg_out, a.stats, a.k, a.extra_cuts, a.plan, a.keep_other) == ("a", "b", "c", 4, "x", "p.json", True)
    a = P.options(env={"PG_IN": "a", "PG_OUT": "b", "PG_STATS": "c"})
    assert (a.k, a.extra_cuts, a.plan, a.keep_other) == (8, None, None, False)
    with pytest.raises(SystemExit):
        P.options(env={"PG_IN": "a"})


ABS = {"VDD": [(100, 0, 388, 1000)], "VSS": [(484, 0, 772, 1000)]}


def test_real_pins_swap_case():
    # the real block has VSS where the abstract says VDD and the other way round
    new, basis = P.real_pin_rects(ABS, {"VDD": [[484, 0, 772, 1000]], "VSS": [[100, 0, 388, 1000]], "sha256": "ab" * 32})
    assert new == {"VDD": ABS["VSS"], "VSS": ABS["VDD"]} and basis == "real:abababababab"


def test_real_pins_clipped_to_abstract_footprint():
    new, _ = P.real_pin_rects(ABS, {"VDD": [[484, -50, 772, 700]], "VSS": [[200, 900, 300, 2000]]})
    assert new == {"VDD": [(484, 0, 772, 700)], "VSS": [(200, 900, 300, 1000)]}


def test_real_pins_stripe_without_footprint_dropped():
    new, _ = P.real_pin_rects(ABS, {"VDD": [[1000, 0, 1288, 1000], [484, 0, 772, 1000]], "VSS": [[388, 0, 484, 1000]]})
    assert new == {"VDD": [(484, 0, 772, 1000)], "VSS": []}        # VSS only abuts the footprints: no area


@pytest.mark.parametrize("entry", [None, {}, {"VDD": [], "VSS": []}, {"db": "x"}])
def test_real_pins_master_without_entry_is_swapped_estimate(entry):
    new, basis = P.real_pin_rects(ABS, entry)
    assert new == {"VDD": ABS["VSS"], "VSS": ABS["VDD"]} and basis == "ESTIMATE-swap-no-real-db"


def test_real_pins_env():
    env = {"PG_IN": "a", "PG_OUT": "b", "PG_STATS": "c"}
    assert P.options(env=env).real_pins is None
    assert P.options(env=dict(env, PG_REAL_PINS="r.json")).real_pins == "r.json"
    assert P.options(env=dict(env, PG_REAL_PINS="r.json")).real_mode == "verify"
    assert P.options(env=dict(env, PG_REAL_PINS="r.json", PG_REAL_PINS_MODE="override")).real_mode == "override"
    with pytest.raises(SystemExit):
        P.options(env=dict(env, PG_REAL_PINS_MODE="force"))


def real(vdd, vss):
    return {"VDD": [list(r) for r in vdd], "VSS": [list(r) for r in vss]}


def test_compare_matching_swapped_and_missing():
    ok = P.compare_pins(ABS, real(ABS["VDD"], ABS["VSS"]))
    assert ok == dict(same=2, other=0, no_real=0) and P.verify_failures({"m": ok}) == []
    swapped = P.compare_pins(ABS, real(ABS["VSS"], ABS["VDD"]))
    assert swapped == dict(same=0, other=2, no_real=0)
    partial = P.compare_pins(ABS, real([(100, 0, 388, 500)], [(388, 0, 484, 1000)]))     # VSS only abuts: no metal
    assert partial == dict(same=1, other=0, no_real=1)
    both = P.compare_pins({"VDD": [(0, 0, 100, 100)], "VSS": []}, real([(0, 0, 50, 100)], [(50, 0, 100, 100)]))
    assert both == dict(same=1, other=1, no_real=0)
    assert P.compare_pins(ABS, None) is None and P.compare_pins(ABS, {"db": "x"}) is None


def test_verification_fails_closed():
    good = dict(same=2, other=0, no_real=0)
    assert P.verify_failures({"a": good}) == []
    bad = P.verify_failures({"a": good, "b": dict(same=9, other=1, no_real=0), "c": None})
    assert len(bad) == 2 and bad[0].startswith("b:") and "OTHER" in bad[0] and bad[1] == "c: no real-pin entry"


def domain_plan():
    p = plan()
    p["die"]["pg"]["domains"] = [
        {"name": "phy_a", "nets": ["VDDPHY", "VSS"], "rect_um": [0, 0, 10, 10]},
        {"name": "phy_b", "nets": ["VDDPHY", "VSS"], "rect_um": [20, 0, 30, 10]},
        {"name": "phy_sw", "nets": ["VDDPHY_SW", "VSS"], "rect_um": [40, 0, 50, 10]},
        {"name": "core_island", "nets": ["VDD", "VSS"], "rect_um": [60, 0, 70, 10]}]
    return p


def test_plan_domain_nets():
    assert P.plan_domain_nets(domain_plan()) == {"VDDPHY": ["phy_a", "phy_b"], "VDDPHY_SW": ["phy_sw"]}
    assert P.plan_domain_nets(plan()) == {} and P.plan_domain_nets(None) == {}


def test_domain_with_two_power_nets_is_refused():
    p = domain_plan()
    p["die"]["pg"]["domains"][0]["nets"] = ["VDDPHY", "VDDIO", "VSS"]
    with pytest.raises(P.PgError, match="one power net"):
        P.plan_domain_nets(p)
    p["die"]["pg"]["domains"][0]["nets"] = ["VDDPHY"]
    with pytest.raises(P.PgError, match="one power net"):
        P.plan_domain_nets(p)


def test_supply_class():
    dn = P.plan_domain_nets(domain_plan())
    assert P.supply_class("m", "VDD", dn) == "core" and P.supply_class("m", "VSS", dn) == "core"
    assert P.supply_class("kv3_sys_SD_v1_part", "VDDPHY", dn) == "domain"
    with pytest.raises(P.PgError, match="nor a die.pg.domains net"):
        P.supply_class("m", "VDDX", dn)
    with pytest.raises(P.PgError, match="give the plan"):          # without a plan a domain pin still stops the run
        P.supply_class("kv3_sys_SD_v1_part", "VDDPHY", {})


def test_verification_fails_on_pins_without_real_metal():
    ft = dict(same=0, other=0, no_real=447)                          # KV kv3_io_ft_v1_part: 447 of 447
    bad = P.verify_failures({"ft": ft})
    assert bad == ["ft: 447 pin rects with no real metal under them (allowed 0)"]
    assert P.verify_failures({"ft": dict(ft, no_real=1)}) != []
    assert P.verify_failures({"ft": ft}, max_no_metal=447) == [] and P.verify_failures({"ft": ft}, max_no_metal=446) != []
    both = P.verify_failures({"m": dict(same=0, other=2, no_real=3)})
    assert len(both) == 1 and "OTHER" in both[0] and "no real metal" in both[0]
    assert "OTHER" in P.verify_failures({"m": dict(same=0, other=1, no_real=9)}, max_no_metal=100)[0]    # never waives a wrong net


def test_max_no_metal_env():
    env = {"PG_IN": "a", "PG_OUT": "b", "PG_STATS": "c"}
    assert P.options(env=env).real_max_no_metal == 0
    assert P.options(env=dict(env, PG_REAL_PINS_MAX_NO_METAL="5")).real_max_no_metal == 5
    with pytest.raises(SystemExit):
        P.options(env=dict(env, PG_REAL_PINS_MAX_NO_METAL="-1"))


def test_override_keeps_domain_supply_pins():
    pg = {"VDD": [("M7", (0, 0, 1, 1))], "VDDPHY": [("M7", (2, 0, 3, 1))], "VSS": []}
    got = P.override_pins(pg, {"VDD": [], "VSS": [(0, 0, 1, 1)]})
    assert got == {"VDD": [], "VSS": [("M7", (0, 0, 1, 1))], "VDDPHY": [("M7", (2, 0, 3, 1))]}
    assert pg["VDD"] == [("M7", (0, 0, 1, 1))]                       # the cached master geometry is not changed


def test_m9_stripe_cut_over_bridge_and_planted_violation():
    lat = lattices()
    lat8, lat9 = lat["M8"], lat["M9"]
    H = 60000
    x = lat9.centre(1)
    wire = (x - 20, 20000, x + 20, 40000)                    # a block M9 signal wire under stripe 1
    assert P.m9_hits(lat9, {q: [(0, H)] for q in range(lat9.count)}, [wire])      # planted: the whole stripe is red
    cuts9 = {}
    assert P.add_m9_cut(cuts9, lat9, wire) == 1
    seg9 = {q: P.cut_stripe(v, H, lat9.width) for q, v in cuts9.items()}
    assert seg9 == {1: [(0, 20000 - P.CLR), (40000 + P.CLR, H)]}
    assert P.m9_hits(lat9, seg9, [wire]) == []
    assert P.m9_hits(lat9, {1: [(0, 20001)]}, [wire])        # a piece that still reaches into the wire is red


def test_m9_side_clearance():
    lat9 = lattices()["M9"]
    edge = lat9.centre(1) + lat9.half_width
    near, far = {}, {}
    assert P.add_m9_cut(near, lat9, (edge + 500, 0, edge + 540, 9000)) == 1
    assert P.add_m9_cut(far, lat9, (edge + P.M9_SIDE_CLR, 0, edge + P.M9_SIDE_CLR + 40, 9000)) == 0 and not far


def test_crossings_and_components_with_cut_m9():
    lat = lattices()
    lat8, lat9 = lat["M8"], lat["M9"]
    segs = {k: [(0, 60000)] for k in range(lat8.count)}
    whole, _p, _d = P.crossings(lat8, lat9, segs)
    q = whole[0][5]
    seg9 = {q: []}
    cut, powered, _d = P.crossings(lat8, lat9, segs, seg9)
    assert len(cut) < len(whole) and all(v[5] != q for v in cut)
    assert P.grid_components(lat8, lat9, powered, cut, seg9)[lat9.net(q)] >= 1


def test_m9_cut_default_is_the_phy_bridges_only():
    env = {"PG_IN": "a", "PG_OUT": "b", "PG_STATS": "c"}
    pat = P.options([], env).m9_cut
    for n in ("EN_0__1", "WN_0__1", "ES_4__3", "WS_4__3", "ES_3__2"):
        assert re.fullmatch(pat, "dp_kv3_bb_phy_" + n)
    for other in ("dp_kv3_bb_hg_EN_0__1", "dp_kv3_bb_pc_ES_3__2", "dp_kv3_bb_phy_EN_0__1_x", "kv3_pc"):
        assert not re.fullmatch(pat, other)
    assert P.options([], dict(env, PG_M9_CUT="none")).m9_cut is None
    with pytest.raises(SystemExit):
        P.options([], dict(env, PG_M9_CUT="("))


def bridge():
    """a block over M9 stripe 1 with a full-width M8 wire on every M8 stripe: today each stripe is cut over it"""
    w, h = 100000, 60000
    obs = [("M8", 0, 2160 * (i + 1) - 240, w, 2160 * (i + 1) + 240) for i in range(6)]
    obs += [("M9", 17280 * (i + 1) - 6480, 0, 17280 * (i + 1) + 6480, h) for i in range(5)]
    lat = P.derive_lattice(obs, w, h)[0]
    lat8, lat9 = lat["M8"], lat["M9"]
    x = lat9.centre(2)                                          # both nets keep a stripe beside the block
    box = (x - 8640, 0, x + 8640, 30000)
    wires = [(box[0], lat8.centre(k) - 20, box[2], lat8.centre(k) + 20) for k in range(lat8.count)]
    return lat8, lat9, box, wires


def clear(e, wires, lat8):
    _n, y, h, x0, x1 = e
    other = wires + [(0, lat8.centre(k) - lat8.half_width, 10 ** 9, lat8.centre(k) + lat8.half_width) for k in range(lat8.count)]
    return all(not (r[0] < x1 and r[2] > x0 and r[1] < y + h + P.CLR and r[3] > y - h - P.CLR) for r in other)


def test_m8_bypass_moves_the_stripe_into_the_gap():
    lat8, lat9, box, wires = bridge()
    by, none = P.plan_bypasses(lat8, lat9, [(box, wires)], wires, {}, 10 ** 6)
    assert not none and len(by) == lat8.count
    for k, e in enumerate(by):
        assert e[0] == lat8.net(k) and e[2] == lat8.half_width and abs(e[1] - lat8.centre(k)) <= lat8.half_pitch
        assert e[3] <= box[0] and e[4] >= box[2] and clear(e, wires, lat8)
    # planted: the unmoved stripe is red
    assert not clear((lat8.net(0), lat8.centre(0), lat8.half_width, box[0], box[2]), wires, lat8)


def test_m8_bypass_narrows_and_reports_no_band():
    lat8, lat9, box, wires = bridge()
    yk = lat8.centre(2)
    hp, hw = lat8.half_pitch, lat8.half_width
    walls = [(box[0], yk + hw + P.CLR + 500, box[2], yk + hp), (box[0], yk - hp, box[2], yk - hw - P.CLR)]
    by, none = P.plan_bypasses(lat8, lat9, [(box, wires[2:3])], wires[2:3] + walls, {}, 10 ** 6)
    assert not none and by[0][2] < hw and clear(by[0], wires[2:3] + walls, lat8)
    full = [(box[0], yk - hp, box[2], yk + hp)]
    by, none = P.plan_bypasses(lat8, lat9, [(box, full)], full, {}, 10 ** 6)
    assert (2, 0) in none and all(clear(e, full, lat8) for e in by)


def test_bypass_takes_vias_in_y_order():
    lat8, lat9, box, wires = bridge()
    by, _ = P.plan_bypasses(lat8, lat9, [(box, wires)], wires, {}, 10 ** 6)
    ext = P.Bypassed(lat8, by)
    ys = [ext.centre(k) for k in ext.index_range(0, 30000)]
    assert ys == sorted(ys) and ext.count == lat8.count + len(by)
