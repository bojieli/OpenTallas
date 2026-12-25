"""unit tests for col_occupancy.py (C-STREET-COL occupancy model + fail-closed audit, QC-R3-SUL1ST 11-29) and the
street_lanes.py colfix parts that place through it: pure geometry, no plan file."""
import copy
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import col_occupancy as CO  # noqa: E402
import street_lanes as SL  # noqa: E402


class _SL:
    """the three street_lanes hooks Ctx uses, on a hand-made type (no gen_phys pins)"""
    core_rects = staticmethod(SL.core_rects)

    def __init__(self, pins):
        self.pins = pins

    def _pins(self, P, tn):
        return self.pins

    def pins_by_bus(self, P, tn):
        return {b: {k: (x, y, "E") for k, (x, y) in v.items()} for b, v in self.pins.items()}

    def chain_starts(self, P, tn, t, e, b, pins):
        bp = pins[b["name"]]
        return dict(bp), len(bp)


def _type(nbit=40):
    # su_l1 form: one lane core x 17-432, E strip to 622; bus a_i pins on the E face y 300..(300 + nbit * 0.2)
    t = dict(outline_um=[622.08, 1399.68],
             hard_cores=[dict(inst="u_lane4", origin_um=[17.28, 129.6], outline_um=[414.72, 267.84])],
             buses=[dict(name="a_i", face="E", dir="in", width=nbit)],
             internal_stations=[dict(conn="bus:a_i", bit_route="per_bit", bits=nbit, leaf_um=[500.0, 700.0], leg_order="channel",
                                     channel_um=[480.0, 484.0], regs_um=[[0, 0], [0, 0]], from_um=[622.0, 304.0], to_um=[500.0, 700.0])],
             ft_slots=[], clock=dict(taps=[dict(name="free", xy=[600.0, 900.0])]))
    pins = {"a_i": {k: (622.08, 300.0 + 0.2 * k) for k in range(nbit)}}
    return t, pins


def _ctx(t, pins):
    return CO.Ctx(_SL(pins), None, "T", t)


# ------------------------------------------------------------------ registry / rules
def test_registry_raises_on_unmodelled_coordinate_key():
    t, _ = _type()
    CO.check_keys(t)
    t["new_thing"] = dict(sites_um=[[10.0, 20.0]])
    try:
        CO.check_keys(t)
    except CO.UnmodelledKey as ex:
        assert "new_thing/sites_um[]" in str(ex)
    else:
        raise AssertionError("an unmodelled coordinate key must raise")
    t.pop("new_thing")
    t["clock"]["landing_contract"] = dict(bands=dict(any_name_i=dict(rect_um=[1.0, 2.0, 3.0, 4.0], mystery_um=[1.5, 2.5])))
    try:
        CO.check_keys(t)
    except CO.UnmodelledKey as ex:
        assert "mystery_um" in str(ex) and "rect_um" not in str(ex)
    else:
        raise AssertionError("an unmodelled key under a wildcard dict must raise")


def test_registry_ignores_non_coordinates():
    t, _ = _type()
    t["internal_stations"][0]["core_bits"] = [1, 2, 3]
    t["clock"]["insertion_ps"] = 250
    CO.check_keys(t)


def test_rules_matrix_is_complete_and_canon_is_forbid():
    for a in CO.SUBJECTS:
        for b in CO.OBJECTS:
            assert CO.rule(a, b) in (CO.FORBID, CO.CAPACITY, CO.ALLOW), (a, b)
    assert all(CO.RULES[p] == CO.FORBID for p in CO.CANON)
    try:
        CO.rule("leg", "nonsense")
    except KeyError:
        pass
    else:
        raise AssertionError("an unknown pair must raise")


# ------------------------------------------------------------------ raster
def _ft(owner, x, y, n=4):
    g = CO.Geom(owner, ftleg=True)
    g.add("ft", CO.cell_rects([[x + 2.16 * k, y] for k in range(n)]))
    return g


def test_leg_through_ft_cell_is_forbid_and_attributed():
    occ = CO.Occ(622.08, 1399.68)
    occ.pin(_ft("ft:a", 500.04, 400.14))
    g = CO.Geom("is0:x>leaf")
    g.add_legs(H=[[400.2, 450.0, 620.0]], V=[[470.0, 100.0, 900.0]])       # the H leg runs through the block, the V leg misses it
    v = occ.try_geom(g, capacity=False)
    assert v == {("leg x ft", CO.FORBID, "ft:a"): 1}
    g2 = CO.Geom("is1:y>leaf")
    g2.add_legs(H=[[401.5, 450.0, 620.0]], V=[[501.0, 100.0, 900.0]])      # H clear by a row, V through a cell
    assert occ.try_geom(g2, capacity=False) == {("leg x ft", CO.FORBID, "ft:a"): 1}


def test_ft_cells_on_foreign_legs_reserved_rows_and_pin_windows():
    occ = CO.Occ(622.08, 1399.68)
    g = CO.Geom("is0:x>leaf")
    g.add_legs(H=[[400.2, 450.0, 620.0]])
    occ.pin(g)
    occ.reserve_row("resv:is1:y>leaf", 600.0, 4.0, 440.0, 620.0)
    w = CO.Geom("pinwin:a_i")
    w.add("pinwin", [[432.0, 800.0, 622.08, 900.0]])
    occ.pin(w)
    assert ("ft x leg", CO.FORBID, "is0:x>leaf") in occ.try_geom(_ft("ft:a", 500.04, 400.14), capacity=False)
    assert ("ft x row", CO.FORBID, "resv:is1:y>leaf") in occ.try_geom(_ft("ft:a", 500.04, 599.94), capacity=False)
    assert ("ft x pinwin", CO.FORBID, "pinwin:a_i") in occ.try_geom(_ft("ft:a", 500.04, 850.5), capacity=False)
    assert not occ.try_geom(_ft("ft:a", 500.04, 700.11), capacity=False)
    assert occ.legs_in_rect((499.0, 399.0, 510.0, 401.0)) == {"is0:x>leaf": 1}
    assert not occ.legs_in_rect((499.0, 399.0, 510.0, 401.0), skip=("is0:x>leaf",))
    assert not occ.rect_clear((499.0, 399.0, 510.0, 401.0), ("ft",)) and occ.rect_clear((499.0, 410.0, 510.0, 420.0), ("ft", "row"))


def test_station_in_foreign_channel_and_point_under_band_are_counted_station_on_point_is_forbidden():
    occ = CO.Occ(622.08, 1399.68)
    a = CO.Geom("is0:x>leaf")
    a.add("vband", [[480.0, 300.0, 484.0, 700.0]])
    occ.pin(a)
    occ.reserve_row("resv:is1:y>leaf", 500.0, 2.0, 470.0, 620.0)
    b = CO.Geom("is1:y>leaf")
    b.add("sta", CO.pt_rects([[482.0, 500.0], [560.0, 500.0]]))
    assert not occ.try_geom(b, capacity=False)                               # U7 is a density question (RULES note) ...
    v = occ.try_geom(b, canon_only=True, capacity=False)                     # ... the audit counts it; its own reserved row is no hit
    assert v == {("sta x vband", CO.CAPACITY, "is0:x>leaf"): 1}
    p = CO.Geom("pt:rrl:r1")
    p.add("pt", CO.pt_rects([[482.0, 400.0]]))
    occ.pin(p)
    c = CO.Geom("is2:z>leaf")
    c.add("vband", [[481.0, 350.0, 483.0, 450.0]])
    c.add("sta", CO.pt_rects([[560.0, 600.0]]))
    c.add_legs(H=[[400.0, 470.0, 620.0]])                                     # wires over a point cell: demand, counted (U9)
    assert not occ.try_geom(c, capacity=False)
    assert ("vband x pt", CO.CAPACITY, "pt:rrl:r1") in occ.try_geom(c, canon_only=True, capacity=False)
    c.add("sta", CO.pt_rects([[482.3, 400.0]]))                               # a station ON the point cell: forbidden
    assert occ.try_geom(c, capacity=False) == {("sta x pt", CO.FORBID, "pt:rrl:r1"): 1}


def test_free_site_returns_shared_cells_and_demand():
    occ = CO.Occ(622.08, 1399.68)
    a, b = _ft("ft:a", 500.04, 400.14), _ft("ft:b", 502.2, 400.14)        # overlap on three columns
    a.add_legs(V=[[500.5, 100.0, 300.0]])
    occ.pin(a)
    occ.pin(b)
    assert occ.vdem.sum() > 0
    assert occ.free_site("ft:a") is a and "ft:a" not in occ.geoms
    assert abs(occ.vdem.sum()) < 1e-9
    probe = CO.Geom("is0:x>leaf")
    probe.add_legs(V=[[502.5, 399.0, 402.0]])
    assert occ.try_geom(probe, capacity=False) == {("leg x ft", CO.FORBID, "ft:b"): 1}
    assert occ.free_site("ft:none") is None


def test_capacity_overflow_and_base_limit():
    occ = CO.Occ(622.08, 1399.68)
    n = int(CO.CAPV * CO.DB * 2)                                             # twice the tracks of one bin column
    g = CO.Geom("is0:x>leaf")
    g.add_legs(V=[[500.5, 100.0, 300.0]] * n)
    assert occ.try_geom(g).get(("vdem", CO.CAPACITY, "*"), 0) > 50
    occ.lim_v = occ._dem(g.V, g.H)[0]                                        # the base already carried it: not worse
    occ.lim_h, occ.lim_d = np.zeros_like(occ.hdem), np.zeros_like(occ.dens)
    assert not occ.try_geom(g)
    spread = CO.Geom("is0:x>leaf")
    spread.add_legs(V=[[440.0 + 0.1 * k, 100.0, 300.0] for k in range(n)])
    occ.lim_v = None
    assert not occ.try_geom(spread)


# ------------------------------------------------------------------ geometry from the plan
def test_chain_geom_channel_route_stations_and_leaf_row_thickness():
    t, pins = _type(40)
    ctx = _ctx(t, pins)
    g = ctx.chain_geom(0)
    assert g.owner == "is0:a_i>leaf" and g.info["modelled"]
    assert len(g.sites["sta"]) == 40 * 2                                     # 2 stations per bit
    L = (622.08 - 482.0) + (700.0 - 304.0) + (500.0 - 482.0)
    assert abs(g.info["hop"] - (L + 4.0) / 3) < 3.0 and g.info["lp"] == 0.0
    tail = g.H[np.abs(g.H[:, 0] - 700.0) < 2.0]                              # the leaf row: 40 bits spread to their thickness
    th = 40 / (CO.FILL * CO.CAPH)
    assert len(tail) == 40 and abs(np.ptp(tail[:, 0]) - th * 39 / 40) < 1e-6
    assert g.sites["vband"].shape == (1, 4) and abs(g.sites["vband"][0][0] - 480.05) < 0.1    # the channel is exclusive
    assert "row" in g.sites


def test_unique_owner_names_for_twin_chains():
    t, pins = _type()
    t["internal_stations"].append(copy.deepcopy(t["internal_stations"][0]))
    ctx = _ctx(t, pins)
    assert ctx.chain_name(0) != ctx.chain_name(1)


def test_audit_reports_base_violation_and_compare_is_fail_closed():
    t, pins = _type()
    base = CO.audit(_ctx(t, pins))
    assert not base["viol"] and CO.compare(base, base)["ok"]
    # an ft block seated on the chain's pin rows: new FORBID pair -> reject
    t2 = copy.deepcopy(t)
    t2["ft_slots"] = [dict(name="f", in_face="N", out_face="S", bit_site_cell_um=[1.404, 0.27],
                           bit_sites_um=[[[550.8 + 2.16 * k, 302.4] for k in range(4)]], regs_um=[[550, 1399], [551, 302], [550, 0]])]
    out = CO.audit(_ctx(t2, pins), base)
    c = CO.compare(base, out)
    assert not c["ok"] and any(r["rule"] in ("leg x ft", "ft x pinwin") and "NEW" in r["flag"] for r in c["reject"])
    # the same plan as its own base: the violation is a kept one, reported, not a reject
    b2 = CO.audit(_ctx(t2, pins))
    c2 = CO.compare(b2, CO.audit(_ctx(t2, pins), b2))
    assert c2["ok"] and c2["kept"] and not c2["moved"]
    # the chain moves to another channel while the collision stays: it involves a moved owner -> reject
    t3 = copy.deepcopy(t2)
    t3["internal_stations"][0]["channel_um"] = [470.0, 474.0]
    c3 = CO.compare(b2, CO.audit(_ctx(t3, pins), b2))
    assert not c3["ok"] and "is0:a_i>leaf" in c3["moved"] and any("MOVED" in r["flag"] for r in c3["reject"])


def test_compare_rejects_moved_owner_over_hop_limit_and_keeps_tap_nudge():
    t, pins = _type()
    base = CO.audit(_ctx(t, pins))
    t2 = copy.deepcopy(t)
    t2["internal_stations"][0]["regs_um"] = [[0, 0]]                          # one station: hop ~ 277 > 200
    c = CO.compare(base, CO.audit(_ctx(t2, pins), base), hop_limit=200.0)
    assert not c["ok"] and any(r["rule"] == "hop" for r in c["reject"])
    t3 = copy.deepcopy(t)
    t3["clock"]["taps"][0]["xy"] = [600.108, 900.0]                           # a 0.108-um tap nudge is not a moved owner
    c3 = CO.compare(base, CO.audit(_ctx(t3, pins), base))
    assert c3["ok"] and not c3["moved"]


def test_pin_window_runs_from_the_face_to_the_reach_of_the_pin_rows():
    t, pins = _type()
    ctx = _ctx(t, pins)
    r = ctx.build().geoms["pinwin:a_i"].sites["pinwin"][0]
    # channel chain: the pin rows turn into the channel (its first column, bit 0 of 40 in the band 480..484), not at the stack edge 432
    assert abs(r[0] - 480.05) < 1e-6 and abs(r[2] - 622.08) < 1e-6 and abs(r[1] - 300.0) < 1e-6
    # the reservation while ft blocks are placed before the chains: the whole span to the stack
    assert abs(ctx.pinwin_rects(full=True)["a_i"][0] - 432.0) < 1e-6
    # a chain not placed yet has no reach; a trial entry moves it; along_first has no pin row; normal_first reaches the leaf
    assert abs(ctx.pinwin_rects(skip=[0])["a_i"][0] - 622.08) < 1e-6
    e = t["internal_stations"][0]
    assert abs(ctx.pinwin_rects(over={0: dict(e, channel_um=[520.0, 530.0])})["a_i"][0] - 520.125) < 1e-6
    assert abs(ctx.pinwin_rects(over={0: dict(e, leg_order="along_first")})["a_i"][0] - 622.08) < 1e-6
    assert abs(ctx.pinwin_rects(over={0: dict(e, leg_order="normal_first")})["a_i"][0] - 500.0) < 1e-6


def test_leaf_to_core_pin_window_is_charged_to_the_hop(tmp=None):
    import json
    import tempfile
    t, pins = _type(8)
    d = Path(tempfile.mkdtemp())
    (d / "p.json").write_text(json.dumps(dict(pins=[dict(name=f"c_i[{k}]", x=414.62, y=60.0 + 0.5 * k) for k in range(32)])))
    t["hard_cores"][0]["pins_file"] = "p.json"
    e = t["internal_stations"][0]
    e.update(core="u_lane4", core_bits=list(range(7)), capture="u_lane4.c_i", leaf_um=[433.0, 195.0], channel_um=[480.0, 482.0])
    ctx = CO.Ctx(_SL(pins), None, "T", t, pins_dirs=[d])
    g = ctx.chain_geom(0)
    # window = the 7 consecutive E-face pins nearest the leaf y (129.6 + 60 + 0.5 k); worst leg ~ 1.1 + 1.5
    assert g.info["lp"] is not None and 1.0 < g.info["lp"] < 4.0 and abs(g.info["hop_total"] - g.info["hop"] - g.info["lp"]) < 1e-6
    far = ctx.chain_geom(0, dict(e, leaf_um=[433.0, 500.0]))
    assert far.info["lp"] > 290.0                                             # a leaf moved away pays the whole leg
    ctx2 = CO.Ctx(_SL(pins), None, "T", t, pins_dirs=[])
    assert ctx2.chain_geom(0).info["hop_total"] is None                      # pins unresolved: never silently zero


def test_bound_bitmap_gives_exact_pin_per_bit():
    import tempfile
    d = Path(tempfile.mkdtemp())
    (d / "T.sv").write_text("module T;\n  lane_m u_lane4 (.clk(clk), .c_i({a_i_q[0], a_i_q[2], a_i_q[1]}), .c_o({w[1], w[0]}));\n"
                            "  ot_bout u_bout_b_o (.clk(clk), .d({w[0], w[1]}));\nendmodule\n")
    m = CO.bound_bitmap("T", [d])
    assert m["u_lane4"][0] == {("a_i", 0): 2, ("a_i", 2): 1, ("a_i", 1): 0}
    assert m["u_lane4"][1] == {("b_o", 1): 0, ("b_o", 0): 1}
    assert CO.bound_bitmap("none", [d]) is None


# ------------------------------------------------------------------ street_lanes parts on the model
def test_ft_station_membership_is_by_cluster_not_centroid():
    strip = (436.32, 617.76)
    inside = [[500.0 + 2.16 * k, 400.0] for k in range(6)]
    split = [[10.0 + 2.16 * k, 400.0] for k in range(3)] + [[600.0 + 2.16 * k, 400.0] for k in range(9)]   # centroid x 455: in the strip
    assert SL._ft_movable(inside, strip) and not SL._ft_movable(split, strip)


def test_gap_rows_keep_order_and_move_least():
    t, pins = _type()
    t["hard_cores"].append(dict(inst="u_lane5", origin_um=[17.28, 500.0], outline_um=[414.72, 267.84]))   # gap y 397.44 .. 500
    mk = lambda y, n: dict(conn="bus:a_i", bit_route="per_bit", bits=n, leaf_um=[300.0, y], regs_um=[[0, 0]])  # noqa: E731
    t["internal_stations"] = [mk(450.0, 300), mk(450.0, 200), mk(470.0, 20), mk(700.0, 500)]
    rows = SL.col_gap_rows(_ctx(t, pins))
    assert 3 not in rows and 2 not in rows                                    # outside the gap / already clear: not moved
    th = lambda n: (n + 1) / (CO.FILL * SL.COL_CAPH) + SL.COL_GAP             # noqa: E731
    y0, y1 = rows.get(0, 450.0), rows.get(1, 450.0)
    assert abs(abs(y1 - y0) - (th(300) + th(200)) / 2) < 1e-3                 # un-stacked by exactly their thickness
    assert max(abs(y0 - 450.0), abs(y1 - 450.0)) < th(300) + th(200)
    assert 397.44 + SL.COL_EDGE <= min(y0, y1) and max(y0, y1) <= 500.0 - SL.COL_EDGE


def test_tap_nudge_updates_from_root():
    t = dict(outline_um=[622.08, 1399.68], hard_cores=[dict(inst="u_lane5", origin_um=[17.28, 440.65], outline_um=[414.72, 267.84])],
             clock=dict(tap_um=[224.616, 300.0], taps=[dict(name="u_lane5.clk", xy=[224.616, 440.654477], from_root_um=140.654)]))
    assert SL.core_tap_nudge(t, []) == 1
    tp = t["clock"]["taps"][0]
    assert tp["xy"][1] < 440.65 and abs(tp["from_root_um"] - (tp["xy"][1] - 300.0)) < 2e-3


def test_core_move_refused_when_footprint_meets_an_owner():
    t, pins = _type()
    t["hard_cores"].append(dict(inst="cl_x", origin_um=[527.04, 187.92], outline_um=[77.76, 89.856]))
    t["clock"]["taps"].append(dict(name="cl_x.clk", xy=[527.094, 232.4]))
    ctx = _ctx(t, pins)
    occ = ctx.build()
    log = []
    # the chain's pin rows (y 300-308, x 482-622) are clear of the abutted footprint: the move is taken on the model
    assert SL.col_abut(t, "E", SL.col_strip(t, "E"), log, occ=occ, ctx=ctx) == ["cl_x"]
    t2, pins2 = _type()
    t2["hard_cores"].append(dict(inst="cl_x", origin_um=[527.04, 250.0], outline_um=[77.76, 89.856]))      # y 250-340: on the pin rows
    ctx2 = _ctx(t2, pins2)
    log2 = []
    assert SL.col_abut(t2, "E", SL.col_strip(t2, "E"), log2, occ=ctx2.build(), ctx=ctx2) == []
    assert any(r.get("result") == "KEPT" and "is0:a_i>leaf" in str(r.get("first")) for r in log2)


# ------------------------------------------------------------------ FT-LANE lever (kept-reason census 11-29)
def _lane_type():
    """su_l1 form with the 11-29 census blockers: an N/S ft bundle whose blocks stand in the middle of the strip, a fixed
    (split) N/S slot at the stack edge, a wide chain whose leaf lies beside its own pin rows"""
    t, pins = _type(160)
    t["internal_stations"][0].update(bits=160, leaf_um=[443.8, 385.0], leg_order="normal_first")
    t["internal_stations"][0].pop("channel_um")
    pins["a_i"] = {k: (622.08, 300.0 + 0.5 * k) for k in range(160)}             # pin rows y 300 .. 379.5, the leaf just above
    blk = lambda x, y, n=40: [[x + 2.16 * (k % 10), y + 0.27 * (k // 10)] for k in range(n)]    # noqa: E731
    t["ft_slots"] = [dict(name="mv", in_face="N", out_face="S", bit_site_cell_um=[1.404, 0.27], bit_sites_um=[blk(520.56, 900.18), blk(520.56, 500.04)],
                          regs_um=[[530, 1399], [530, 900], [530, 500], [530, 0]]),
                     dict(name="fx", in_face="S", out_face="N", bit_site_cell_um=[1.404, 0.27],
                          bit_sites_um=[blk(8.64, 600.21, 20) + blk(440.64, 600.21, 20)], regs_um=[[450, 0], [450, 600], [450, 1399]])]
    for s in ("mv", "fx"):
        for sfx in ("_i", "_o"):
            pins[s + sfx] = {k: (520.0 + k * 0.5, 1399.68 if (sfx == "_i") == (s == "mv") else 0.0) for k in range(40)}
    return t, pins


def test_ft_lane_splits_the_strip_past_the_fixed_blocks_with_a_bay_for_the_local_chain():
    t, pins = _lane_type()
    ctx = _ctx(t, pins)
    strip = SL.col_strip(t, "E")
    items = SL.col_items(ctx, "E", strip)
    assert sorted(it["name"] for it in items) == ["ft:mv", "is0:a_i>leaf"]            # the split slot fx is fixed geometry
    ft_hull, ch_hull, bay, bay_names = SL.col_lanes(ctx, "E", strip, items)
    fx_hi = 440.64 + 9 * 2.16 + 1.404
    assert abs(bay[0] - (fx_hi + SL.FT_LANE_GAP)) < 1e-6                              # past the fixed block at the stack edge
    assert bay_names == ["is0:a_i>leaf"] and bay[1] - bay[0] >= 160 * SL.CH_FLOOR_PER_BIT
    assert abs(ft_hull[0] - bay[1]) < 1e-6 and ft_hull[1] - ft_hull[0] >= 40 * SL.CH_FLOOR_PER_BIT
    assert ch_hull[0] > ft_hull[1] and abs(ch_hull[1] - strip[1]) < 1e-6
    # no bay asked, or the local chain kept: lane right past the fixed block
    assert SL.col_lanes(ctx, "E", strip, items, bay=False)[2] is None
    assert abs(SL.col_lanes(ctx, "E", strip, [it for it in items if it["kind"] == "ft"])[0][0] - (fx_hi + SL.FT_LANE_GAP)) < 1e-6
    # every ft item kept: no lane (the chains get the whole strip again)
    assert SL.col_lanes(ctx, "E", strip, [it for it in items if it["kind"] == "is"]) is None


def test_any_face_ft_slot_is_an_item_only_for_the_lane_orders():
    t, pins = _lane_type()
    t["ft_slots"][0]["out_face"] = "E"
    ctx = _ctx(t, pins)
    strip = SL.col_strip(t, "E")
    assert "ft:mv" not in [it["name"] for it in SL.col_items(ctx, "E", strip)]
    assert "ft:mv" in [it["name"] for it in SL.col_items(ctx, "E", strip, any_face=True)]


def test_fan_is_its_own_owner_and_stays_unmoved_when_only_the_channel_moves():
    import json
    import tempfile
    t, pins = _type(8)
    d = Path(tempfile.mkdtemp())
    (d / "p.json").write_text(json.dumps(dict(pins=[dict(name=f"c_i[{k}]", x=414.72, y=60.0 + 0.5 * k) for k in range(32)])))
    t["hard_cores"][0]["pins_file"] = "p.json"
    e = t["internal_stations"][0]
    e.update(core="u_lane4", core_bits=list(range(7)), capture="u_lane4.c_i", leaf_um=[465.4, 250.0], channel_um=[480.0, 482.0])
    # an ft block of another slot stands on the fan (between the leaf column and the core pins)
    t["ft_slots"] = [dict(name="f", in_face="N", out_face="S", bit_site_cell_um=[1.404, 0.27],
                          bit_sites_um=[[[440.64 + 2.16 * k, 190.08 + 0.27 * r] for k in range(6) for r in range(64)]], regs_um=[[450, 1399], [450, 192], [450, 0]])]
    mk = lambda tt: CO.Ctx(_SL(pins), None, "T", tt, pins_dirs=[d])                   # noqa: E731
    g = mk(t).chain_geom(0)
    assert g.fan is not None and g.fan.owner == "is0:a_i>u_lane4" + CO.FAN and len(g.fan.H)
    assert not any(h[1] < 440.0 for h in g.H) and any(h[1] < 440.0 for h in g.fan.H)  # the route owner carries no fan leg
    base = CO.audit(mk(t))
    assert any(a == g.fan.owner and b == "ft:f" for (_rl, _k, a, b) in base["viol"])  # the base defect is seen, on the fan owner
    t2 = copy.deepcopy(t)
    t2["internal_stations"][0]["channel_um"] = [500.0, 502.0]                         # the channel moves, the leaf stays
    c = CO.compare(base, CO.audit(mk(t2), base))
    assert "is0:a_i>u_lane4" in c["moved"] and g.fan.owner not in c["moved"]
    assert c["ok"] and any(r["a"] == g.fan.owner for r in c["kept"])                 # kept row, reported, no reject
    t3 = copy.deepcopy(t)
    t3["internal_stations"][0]["leaf_um"] = [465.4, 252.0]                            # the leaf moves: the fan is a moved owner -> reject
    c3 = CO.compare(base, CO.audit(mk(t3), base))
    assert not c3["ok"] and g.fan.owner in c3["moved"]


def test_pin_window_follows_its_chains_and_is_never_the_mover():
    t, pins = _type()
    # a kept ft block inside the base window (between face and channel 480): as planned, a kept row
    t["ft_slots"] = [dict(name="f", in_face="N", out_face="S", bit_site_cell_um=[1.404, 0.27],
                          bit_sites_um=[[[600.48 + 2.16 * k, 290.25] for k in range(4)]], regs_um=[[600, 1399], [601, 290], [600, 0]])]
    base = CO.audit(_ctx(t, pins))
    t2 = copy.deepcopy(t)
    t2["internal_stations"][0]["leaf_um"] = [500.0, 702.0]                            # the chain moves (its window with it, same reach)
    c = CO.compare(base, CO.audit(_ctx(t2, pins), base))
    assert "pinwin:a_i" not in [r["b"] for r in c["reject"]]


def test_gap_rows_use_the_whole_street_and_keep_centre_lines_off_the_halos():
    t, pins = _type()
    t["hard_cores"].append(dict(inst="u_lane5", origin_um=[17.28, 440.64], outline_um=[414.72, 267.84]))   # street y 397.44 .. 440.64 (43.2)
    mk = lambda y, n: dict(conn="bus:a_i", bit_route="per_bit", bits=n, leaf_um=[300.0, y], regs_um=[[0, 0]])  # noqa: E731
    t["internal_stations"] = [mk(436.3, 504), mk(436.3, 257), mk(436.3, 164)]       # slw_su_l1 gap y 1019.5-1062.7: 925 bits on one line
    rows = SL.col_gap_rows(_ctx(t, pins))
    assert len(rows) == 3                                                             # 37.3 um of rows fit the 43.2-um street
    ys = [rows[i] for i in range(3)]
    assert ys == sorted(ys) and ys[1] - ys[0] > 10.0 and ys[2] - ys[1] > 5.0
    assert all(397.44 + CO.HALO < y < 440.64 - CO.HALO for y in ys)


def test_channel_band_of_a_bus_slice_is_sized_by_the_bus_and_banded_per_run():
    # a chain that carries bits 0..39 of a 160-bit bus plus the epoch bit 159 (kit: core_bits + the top bit)
    t, pins = _type(160)
    pins["a_i"] = {k: (622.08, 300.0 + 0.5 * k) for k in range(160)}

    class _Slice(_SL):
        def chain_starts(self, P, tn, t, e, b, pins):
            bp = pins[b["name"]]
            return {k: bp[k] for k in list(range(40)) + [159]}, len(bp)
    t["internal_stations"][0].update(bits=40, leaf_um=[500.0, 700.0])
    ctx = CO.Ctx(_Slice(pins), None, "T", t)
    it = [x for x in SL.col_items(ctx, "E", SL.col_strip(t, "E")) if x["kind"] == "is"][0]
    w = it["bits"] * 0.05 / it["span"]
    assert abs(w - 160 * 0.05) < 1e-6                       # band = 0.05 um x the whole bus: the slice then has 0.05 um / bit
    assert abs(it["f0"]) < 1e-9 and abs(it["f1"] - 40 / 160) < 1e-9
    g = ctx.chain_geom(0, dict(t["internal_stations"][0], channel_um=[480.0, 480.0 + w]))
    vb = g.sites["vband"]
    assert len(vb) == 1 and vb[0][2] - vb[0][0] < 40 * 0.05 + 0.1      # one band over the slice; the epoch leg 6 um away is no band
    assert len(g.V) == 41 and float(g.V[:, 0].max()) > 480.0 + w - 0.1


def test_self_bunch_density_moves_with_its_chain_and_never_grows():
    occ = CO.Occ(622.08, 1399.68)
    cap = float(occ.caps()[2][46, 60])
    n = int(cap) + 40

    def bunch(owner, y, m):
        g = CO.Geom(owner)
        g.add("sta", [[500.0, y, 500.5, y + 0.27]] * m)
        return g
    g0 = bunch("is0:x>leaf", 650.0, n)
    assert occ.try_geom(g0).get(("density", CO.CAPACITY, "*"), 0) == 1        # over the bin capacity by itself
    occ.lim_v, occ.lim_h, occ.lim_d = np.zeros_like(occ.vdem), np.zeros_like(occ.hdem), occ._dens(g0)
    assert not occ.try_geom(g0)                                              # where the base had it
    g1 = bunch("is0:x>leaf", 662.0, n)                                       # the leaf slid one bin: a new bin for the raster
    assert occ.try_geom(g1).get(("density", CO.CAPACITY, "*"), 0) == 1
    occ.self_pk = {"is0:x>leaf": dict(vdem=0.0, hdem=0.0, density=float(occ._dens(g0).max()))}
    assert not occ.try_geom(g1)                                              # ... its own bunch of the base, carried along
    assert occ.try_geom(bunch("is0:x>leaf", 662.0, n + 8))                   # never denser than it was
    assert occ.try_geom(bunch("is1:y>leaf", 662.0, n))                       # and no other owner's licence
    occ.pin(bunch("is1:y>leaf", 662.0, 30))
    assert occ.try_geom(g1)                                                  # nor on top of another owner's cells
    occ.free_site("is1:y>leaf")
    # the audit side: the same comparison, and the carried bins are reported
    d0 = occ._dens(g0)
    z = np.zeros_like(occ.vdem)
    capd = occ.caps()[2]
    b = dict(vdem=z, hdem=z, dens=d0, capv=z + 1e9, caph=z + 1e9, capd=capd, self_pk=occ.self_pk)
    occ.pin(g1)
    o = dict(vdem=z, hdem=z, dens=occ.dens.copy(), capv=z + 1e9, caph=z + 1e9, capd=capd, occ=occ)
    carried = []
    assert not CO._cap_new(b, o, carried) and carried == [("is0:x>leaf", "density", 1, float(n))]
    assert CO._cap_new(b, dict(o, dens=o["dens"] + 30.0 * (o["dens"] > 0)), [])["dens"][0] == 1


def test_self_bunch_of_the_leaf_end_legs_is_carried_with_the_leaf_for_route_and_fan_together():
    occ = CO.Occ(622.08, 1399.68)
    n = int(CO.CAPV * CO.DB * 1.5)

    def chain(y):
        g, f = CO.Geom("is0:x>leaf"), CO.Geom("is0:x>leaf" + CO.FAN)
        g.add_legs(H=[[y, 440.0, 500.0]] * (n // 2))
        f.add_legs(H=[[y, 440.0, 460.0]] * (n - n // 2))
        return g, f
    g0, f0 = chain(650.0)
    occ.pin(f0)
    assert occ.try_geom(g0).get(("hdem", CO.CAPACITY, "*"), 0) > 0           # route + fan over the row capacity
    occ.pin(g0)
    pk = {k: float(a.max()) for k, a in CO.own_use(occ, "is0:x>leaf").items()}
    assert pk["hdem"] >= n - 1e-6
    occ.lim_v, occ.lim_h, occ.lim_d = occ.vdem.copy(), occ.hdem.copy(), occ.dens.copy()
    occ.free_site("is0:x>leaf"), occ.free_site("is0:x>leaf" + CO.FAN)
    g1, f1 = chain(660.0)
    occ.pin(f1)
    assert occ.try_geom(g1)                                                  # a new row for the raster ...
    occ.self_pk = {"is0:x>leaf": pk}
    assert not occ.try_geom(g1)                                              # ... the chain's own leaf end, carried
    more = CO.Geom("is0:x>leaf")
    more.add_legs(H=[[660.0, 440.0, 500.0]] * (n // 2 + 6))
    assert occ.try_geom(more)                                                # never fuller than it was
    # the column demand has no such licence: a face-line stack of the base is no capacity for a channel
    occ.self_pk["is0:x>leaf"]["vdem"] = 1e6
    col = CO.Geom("is0:x>leaf")
    col.add_legs(V=[[470.5, 100.0, 300.0]] * (n * 2))
    assert occ.try_geom(col).get(("vdem", CO.CAPACITY, "*"), 0) > 0


def test_narrow_bound_bus_sizes_channel_columns_like_the_kit(tmp_path):
    tn = "narrow_t"
    t = {"buses": [{"name": "x_o", "width": 8, "dir": "out", "face": "E"}]}
    (tmp_path / f"{tn}.sv").write_text("  ot_dp_st #(.W(4)) u_bout_x_o (.clk(clk));\n")
    pins = {"x_o": {k: (100.0, float(k)) for k in range(9)}}
    e = {"core": "u", "core_bits": [0, 1, 2, 3], "conn": "bus:x_o"}
    SL.register_bound_widths(tn, t, [str(tmp_path)])
    st, nb = SL.chain_starts(None, tn, t, e, t["buses"][0], pins)
    assert (sorted(st), nb) == ([0, 1, 2, 3, 4], 5)
    SL.register_bound_widths(tn, t, [])
    st, nb = SL.chain_starts(None, tn, t, e, t["buses"][0], pins)
    assert (sorted(st), nb) == ([0, 1, 2, 3, 8], 9)
