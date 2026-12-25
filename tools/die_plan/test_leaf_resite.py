import copy, os, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_resite as R


def row(sig, ln, regs, a, b):
    """vn-side link as the plan lists it (from = vn pin, to = lane pin): hq_* = hi class, hw_* = ho class"""
    vn, lane = f"core:u_lf.u_vn.u_a.{sig}", f"u_lf.u_vp.g_ln[{ln}].u_l"
    return dict(bits=256, conn=f"{vn}|core:{lane}", launch=vn, capture=lane, from_um=a, to_um=b, regs_um=regs)


def bank(ln, c, j, x, y, n=40):
    return dict(id=f"g_u_lf0_u_vp_g_ln_{ln}_u_cst_{c}_gd_s_{j}_u", cell_glob=f"*ln_{ln}_{c}_{j}*", source="t",
                bit_site_cell_um=[1.08, 0.27], bit_sites_um=[[round(x + (k % 4) * 1.08, 3), round(y + (k // 4) * 0.27, 3)] for k in range(n)])


def tiny():
    core = lambda i, x, y, w, h: dict(inst=i, origin_um=[x, y], outline_um=[w, h], orient="R0")   # noqa: E731
    t = dict(outline_um=[1296.0, 864.0], hard_cores=[core("u_lf.u_vn.u_a", 86.4, 302.4, 345.6, 172.8),
             core("u_lf.u_vp.g_ln[0].u_l", 496.8, 302.4, 114.48, 114.48)], clock={}, ft_slots=[])
    a, b = [432.0, 360.0], [496.8, 360.0]
    t["internal_stations"] = [row("hq_d", 0, [[448.0, 360.0], [464.0, 360.0]], a, b),
                              row("hw_d", 0, [[448.0, 365.4], [464.0, 365.4]], a, b)]
    t["clock"]["soft_reg_banks"] = [bank(0, "hi", 0, 446.04, 358.56), bank(0, "ho", 1, 446.04, 365.58)]
    return t


class Resite(unittest.TestCase):
    def test_court(self):
        t = tiny()
        rect = R.court_rect(t)
        self.assertEqual(rect[0], 432.0)
        self.assertEqual(R.intruders(t, rect), ["u_lf.u_vp.g_ln[0].u_l"])
        sl, left = R.court_slots(t, rect, R.intruders(t, rect))
        self.assertFalse(left)
        x, y = sl["u_lf.u_vp.g_ln[0].u_l"]
        self.assertFalse(R.hit((x, y, x + 114.48, y + 114.48), rect))

    def test_sel_covers_kv_leaf(self):
        P = dict(partition_types={n: tiny() for n in ("ot_s81sl_leaf__t4", "ot_s81sl_kv_leaf__t4", "ot_s81sl_col__t4")})
        self.assertEqual([n for n, _ in R.sel(P, "t4")], ["ot_s81sl_leaf__t4"])
        self.assertEqual([n for n, _ in R.sel(P, "kv_leaf__t4")], ["ot_s81sl_kv_leaf__t4"])
        self.assertEqual(len(R.sel(P, r"^ot_s81sl_(kv_)?leaf__t")), 2)

    def test_xform_mirror(self):
        """an orientation change carries a rider by the mirrored map, not by the origin delta (non-lane cores)"""
        old = dict(origin_um=[100.0, 200.0], outline_um=[140.4, 140.4], orient="R0", track_offset_um=[0.108, 0.012])
        new = dict(origin_um=[500.0, 300.0], outline_um=[140.4, 140.4], orient="MY", track_offset_um=[0.132, 0.012])
        p = R.xform(old, new)([100.108, 250.012])          # a pin on the old west face
        self.assertAlmostEqual(p[0], 500.132 + 140.4, 3)    # now on the east face
        self.assertAlmostEqual(p[1], 350.012, 3)

    def test_layout_names_and_lane_pick(self):
        t = dict(outline_um=[1000.0, 800.0], hard_cores=[])
        sizes = dict(vn_a=("u_lf.u_vn.u_a", 356.4, 164.16), vn_b=("u_lf.u_vn.u_b", 356.4, 172.8), ve_m=("u_lf.u_ve.u_m", 172.8, 345.6),
                     ve_s=("u_lf.u_ve.u_s", 172.8, 345.6), vsw=("u_lf.u_vsw", 224.64, 224.64), vs=("u_lf.u_vs", 172.8, 172.8),
                     vq=("u_lf.u_vq", 172.8, 129.6), rxsf=("u_lf.u_rxsf", 140.4, 140.4), rxsb=("u_lf.u_rxsb", 140.4, 140.4),
                     b0=("u_lf.u_vp.u_b0", 169.368, 29.16), b1=("u_lf.u_vp.u_b1", 169.368, 29.16))
        cores = {}
        for n, (i, w, h) in sizes.items():
            t["hard_cores"].append(dict(inst=i, origin_um=[0.0, 0.0], outline_um=[w, h]))
            cores[n] = dict(kind=n, x=0.0, y=0.0, w=w, h=h, orient="MY")
        for k, y in ((0, 500.0), (1, 100.0)):
            t["hard_cores"].append(dict(inst=f"u_lf.u_vp.g_ln[{k}].u_l", origin_um=[700.0, y], outline_um=[114.48, 114.48]))
        cores["ln0"] = dict(kind="lane", x=700.0, y=90.0, w=114.48, h=114.48, orient="R0")
        cores["ln1"] = dict(kind="lane", x=700.0, y=510.0, w=114.48, h=114.48, orient="R0")
        out = R.layout_insts(t, dict(cores=cores))
        self.assertEqual(out["u_lf.u_vp.g_ln[0].u_l"][3], "ln1")     # least move, not the name
        self.assertEqual(out["u_lf.u_vn.u_a"][3], "vn_a")
        del cores["b1"]
        with self.assertRaises(ValueError):
            R.layout_insts(t, dict(cores=cores))

    def test_station_seats_in_core_fail(self):
        base = tiny()
        t = copy.deepcopy(base)
        t["internal_stations"][0]["bit_sites_um"] = [[[200.0, 400.0]], [[464.0, 360.0]]]
        c = R.check_type("t", t, base)
        self.assertTrue(any(f.startswith("station_in_core") for f in c["fail"]), c["fail"])

    def test_xform_all_orients_round_trip(self):
        old = dict(origin_um=[100.0, 200.0], outline_um=[224.64, 224.64], orient="MY", track_offset_um=[0.132, 0.012])
        new = dict(origin_um=[43.2, 69.12], outline_um=[224.64, 224.64], orient="R180", track_offset_um=[0.132, 0.012])
        p = R.xform(old, new)([110.0, 205.0])
        q = R.xform(new, old)(p)
        self.assertAlmostEqual(q[0], 110.0, 3)
        self.assertAlmostEqual(q[1], 205.0, 3)
        self.assertEqual(set(R.TRACK_OFF), {"R0", "MY", "MX", "R180"})

    def test_relax_sites_min_max(self):
        sites = {"r": [10.0, 10.0]}
        n = R.relax_sites(sites, ["r"], None, lambda k: [(100.0, 100.0), (500.0, 100.0)], lambda q: True, [1000.0, 1000.0])
        self.assertEqual(n, 1)
        self.assertLessEqual(max(abs(sites["r"][0] - x) + abs(sites["r"][1] - y) for x, y in ((100, 100), (500, 100))), 405.0)

    def test_reset_chains_follow_the_type(self):
        keys = ["u_y_xd_lpad_leafdn_i0_d_0_%d.q" % j for j in range(6)]
        keys += ["u_y_xd_lpad_leafdn_i0_d_0_%d.q__rs%d" % (j, n) for j in (3, 4, 5) for n in (1, 2)]
        keys += ["u_y_xd_u_lf0_u_vp_u_rr_rst_n_in_0_%d.q" % j for j in range(3)] + ["u_y_xd_u_lf0_u_vp_u_rr_rst_n_in_0_2.q__rs%d" % n for n in (1, 2)]
        common, branch, tails, stem, clones = R.reset_chains(dict.fromkeys(keys))
        self.assertEqual([len(common), len(branch), tails, len(stem), len(clones)], [3, 3, ["rs1", "rs2"], 3, 2])

    def test_face_bit_from_soft_logic_is_carried_not_refused(self):
        base = tiny()
        base["internal_stations"] = [dict(conn="bus:up", bits=2, from_um=[600.0, 864.0], to_um=[600.0, 360.0], regs_um=[[300.0, 700.0], [450.0, 780.0]],
                                          bit_sites_um=[[[300.0, 700.0], [500.0, 360.0]], [[450.0, 780.0], [500.0, 360.0]]], bit_site_cell_um=[1.404, 0.27])]
        t = copy.deepcopy(base)
        X = {h["inst"]: (lambda p: list(p)) for h in t["hard_cores"]}
        rep, ref, _ = R.place_stations(t, base, X, (700.0, 400.0), {("up", 0): (600.0, 864.0), ("up", 1): (601.0, 864.0)})
        self.assertFalse(ref, ref)
        row = next(r for r in rep if r["cls"] == "face-per-bit")
        self.assertEqual([s["bit"] for s in row["soft_sourced"]], [0])

    def test_bare_move_is_stale(self):
        """a lane moved without its riders: banks left off their station / under the core fail the check"""
        base = tiny()
        t = copy.deepcopy(base)
        R.H.move_lanes(t, {"u_lf.u_vp.g_ln[0].u_l": dict(origin_um=[900.72, 302.4])}, 0)
        R.resite_lane_rows(t, {"u_lf.u_vp.g_ln[0].u_l"})
        c = R.check_type("t", t, base)
        self.assertFalse(c["pass"])
        self.assertTrue(any(f.startswith("bank_stale") for f in c["fail"]), c["fail"])

    def test_bank_under_core_fails(self):
        base = tiny()
        t = copy.deepcopy(base)
        t["hard_cores"][1]["origin_um"] = [436.32, 302.4]
        c = R.check_type("t", t, base)
        self.assertTrue(any(f.startswith("bank_in_core") for f in c["fail"]), c["fail"])

    def test_station_under_core_fails(self):
        base = tiny()
        t = copy.deepcopy(base)
        t["internal_stations"][0]["regs_um"][0] = [200.0, 400.0]
        self.assertTrue(any(f.startswith("station_in_core") for f in R.check_type("t", t, base)["fail"]))

    def test_apply_moves_resites(self):
        P = dict(partition_types=dict(t=tiny()), budgets={})
        base = copy.deepcopy(P["partition_types"]["t"])
        r = R.apply_moves(P, "t", {"u_lf.u_vp.g_ln[0].u_l": (777.6, 302.4)})
        self.assertEqual(r["result"], "moved", r)
        t = P["partition_types"]["t"]
        self.assertTrue(R.check_type("t", t, base)["pass"])
        self.assertLess(max(R.bank_drift(t).values()), R.DRIFT)
        self.assertNotEqual(t["clock"]["soft_reg_banks"], base["clock"]["soft_reg_banks"])

    def test_lane_without_station_rows_refused(self):
        P = dict(partition_types=dict(t=tiny()), budgets={})
        P["partition_types"]["t"]["internal_stations"] = []
        P["partition_types"]["t"]["clock"]["soft_reg_banks"] = []
        r = R.apply_moves(P, "t", {"u_lf.u_vp.g_ln[0].u_l": (777.6, 302.4)})
        self.assertIn("without hi and ho station rows", r["result"])

    def test_refused_move_keeps_base(self):
        P = dict(partition_types=dict(t=tiny()), budgets={})
        base = copy.deepcopy(P["partition_types"]["t"])
        r = R.apply_moves(P, "t", {"u_lf.u_vp.g_ln[0].u_l": (172.8, 302.4)})     # onto vn
        self.assertTrue(r["result"].startswith("REFUSED"), r)
        self.assertEqual(P["partition_types"]["t"], base)



class AddStage(unittest.TestCase):
    """S81-WIDEN-BIND 12-08 (OWNER rule 3: data paths add register stages): t25__cl431c660f / t36 refused 'hop 531 / 589 um > 405 on hi',
    t24__cl81374cd8 refused 'bank_stale: 1 soft banks off their station'"""

    def _one_stage(self):
        t = tiny()
        for e in t["internal_stations"]:
            e["regs_um"] = e["regs_um"][:1]
        t["clock"]["soft_reg_banks"] = [bank(0, "hi", 0, 446.04, 358.56), bank(0, "ho", 0, 446.04, 365.58)]
        return t

    def test_long_lane_refuses_without_the_option(self):
        P = dict(partition_types=dict(t=self._one_stage()), budgets={})
        base = copy.deepcopy(P["partition_types"]["t"])
        r = R.apply_moves(P, "t", {"u_lf.u_vp.g_ln[0].u_l": (1123.2, 691.2)}, add_stage=False)
        self.assertIn("> 405", r["result"], r)
        self.assertEqual(P["partition_types"]["t"], base)

    def test_long_lane_gets_one_stage_per_class(self):
        P = dict(partition_types=dict(t=self._one_stage()), budgets={})
        r = R.apply_moves(P, "t", {"u_lf.u_vp.g_ln[0].u_l": (1123.2, 691.2)}, add_stage=True)
        self.assertEqual(r["result"], "moved", r)
        t = P["partition_types"]["t"]
        for e in t["internal_stations"]:
            self.assertEqual(len(e["regs_um"]), 2, e)
            self.assertLessEqual(max(R.LR._hops(e)), R.HOP + 1e-6)
            self.assertIn("+1 per-lane", e["note"])
        self.assertTrue(all(x.get("add_stage") == 1 for x in r["lane_rows"]), r["lane_rows"])
        self.assertIn("CS_HI_D", r["cycles"])

    def test_short_move_adds_nothing_with_the_option(self):
        P = dict(partition_types=dict(t=tiny()), budgets={})
        r = R.apply_moves(P, "t", {"u_lf.u_vp.g_ln[0].u_l": (777.6, 302.4)}, add_stage=True)
        self.assertEqual(r["result"], "moved", r)
        self.assertNotIn("cycles", r)
        self.assertTrue(all(len(e["regs_um"]) == 2 for e in P["partition_types"]["t"]["internal_stations"]))
    def test_two_stages_when_one_is_not_enough(self):
        t = self._one_stage()
        t["outline_um"] = [2592.0, 864.0]
        P = dict(partition_types=dict(t=t), budgets={})
        r = R.apply_moves(P, "t", {"u_lf.u_vp.g_ln[0].u_l": (1512.0, 691.2)}, add_stage=True)
        self.assertEqual(r["result"], "moved", r)
        n = {x["cls"]: x["add_stage"] for x in r["lane_rows"]}
        self.assertGreaterEqual(min(n.values()), 2, r["lane_rows"])
        for e in P["partition_types"]["t"]["internal_stations"]:
            self.assertLessEqual(max(R.LR._hops(e)), R.HOP + 1e-6)

    def test_base_over_reach_row_is_reseated_on_a_zero_move(self):
        t = tiny()
        t["outline_um"] = [1296.0, 1296.0]
        t["hard_cores"].append(dict(inst="u_lf.u_vq", origin_um=[900.0, 1000.0], outline_um=[100.0, 100.0], orient="R0"))
        far = dict(bits=8, conn="core:u_lf.u_vn.u_a.zz|core:u_lf.u_vq.zz", launch="core:u_lf.u_vn.u_a.zz", capture="u_lf.u_vq",
                   from_um=[432.0, 400.0], to_um=[900.0, 1050.0], regs_um=[[440.0, 410.0]])
        t["internal_stations"].append(far)
        self.assertGreater(max(R.LR._hops(far)), R.HOP)
        P = dict(partition_types=dict(t=t), budgets={})
        r = R.apply_moves(P, "t", {"u_lf.u_vq": (900.0, 1000.0)}, add_stage=True)
        self.assertEqual(r["result"], "moved", r)
        e = P["partition_types"]["t"]["internal_stations"][-1]
        self.assertLessEqual(max(R.LR._hops(e)), R.HOP + 1e-6, e)
        r0 = R.apply_moves(dict(partition_types=dict(t=copy.deepcopy(t)), budgets={}), "t", {"u_lf.u_vq": (900.0, 1000.0)}, add_stage=False)
        self.assertEqual(r0.get("hop_fix", {}).get("resited", 0), 0, r0)


    def test_seat_pushing_a_station_over_reach_adds_a_stage(self):
        t = self._one_stage()
        P = dict(partition_types=dict(t=t), budgets={})
        real = R.LR.seat
        calls = []
        def pushy(tt):
            out = real(tt)
            if not calls:                                   # first seating: throw the hi station far off its path
                calls.append(1)
                for e in tt["internal_stations"]:
                    if "hq_" in e["conn"]:
                        e["regs_um"][0] = [e["from_um"][0], e["from_um"][1] + 420.0]
            return out
        R.LR.seat = pushy
        try:
            r = R.apply_moves(P, "t", {"u_lf.u_vp.g_ln[0].u_l": (777.6, 302.4)}, add_stage=True)
        finally:
            R.LR.seat = real
        self.assertEqual(r["result"], "moved", r)
        hi = [e for e in P["partition_types"]["t"]["internal_stations"] if "hq_" in e["conn"]][0]
        self.assertEqual(len(hi["regs_um"]), 2, hi)
        self.assertLessEqual(max(R.LR._hops(hi)), R.HOP + 1e-6)


    def test_station_follows_a_bank_seated_off_it(self):
        t = tiny()
        base = copy.deepcopy(t)
        b = t["clock"]["soft_reg_banks"][0]
        b["bit_sites_um"] = [[x, round(y + 64.8, 3)] for x, y in b["bit_sites_um"]]
        self.assertGreater(R.bank_drift(t)[b["id"]], R.DRIFT)
        mv = R.stations_to_banks(t, base)
        self.assertEqual([m["bank"] for m in mv], [b["id"]])
        self.assertLess(R.bank_drift(t)[b["id"]], 1.0)
        self.assertEqual(R.stations_to_banks(t, base), [])


class FaceBusDepth(unittest.TestCase):
    """LEAF-REFUSED 12-08: --add-stage grew the face-bus row leafdn_i0 of t7 and the die bind refused the lane's fixed cycles"""

    def test_add_stage_keeps_a_face_bus_row_already_over_reach(self):
        t = tiny()
        t["outline_um"] = [1296.0, 1296.0]
        t["hard_cores"].append(dict(inst="u_lf.u_vq", origin_um=[900.0, 1000.0], outline_um=[100.0, 100.0], orient="R0"))
        t["internal_stations"].append(dict(conn="bus:leafdn_i0", bits=1, from_um=[600.0, 1296.0], to_um=[700.0, 500.0], regs_um=[[650.0, 960.0]]))
        P = dict(partition_types=dict(t=t), budgets={})
        r = R.apply_moves(P, "t", {"u_lf.u_vq": (900.0, 1000.0)}, add_stage=True)
        self.assertEqual(r["result"], "moved", r)
        self.assertEqual(len(P["partition_types"]["t"]["internal_stations"][-1]["regs_um"]), 1)


class MacroOnBand(unittest.TestCase):
    """t61 12-08: only lanes were checked against the clock landing bands"""

    def _t(self):
        t = tiny()
        t["clock"]["band_fixed_um"] = dict(ft=dict(rect_um=[600.0, 600.0, 700.0, 700.0]))
        return t

    def test_moved_macro_newly_on_a_band_fails(self):
        base = self._t()
        t = copy.deepcopy(base)
        t["hard_cores"][0]["origin_um"] = [400.0, 560.0]
        self.assertTrue(any(f.startswith("macro_on_band") for f in R.check_type("t", t, base)["fail"]))

    def test_overlap_the_base_had_is_not_new(self):
        base = self._t()
        base["hard_cores"][0]["origin_um"] = [400.0, 560.0]
        t = copy.deepcopy(base)
        t["hard_cores"][0]["origin_um"] = [404.32, 560.0]
        self.assertFalse(any(f.startswith("macro_on_band") for f in R.check_type("t", t, base)["fail"]))


class FaceBus(unittest.TestCase):
    """REDESIGN-LEAF 12-04: t74 face-bus stations 298 / 299 stood inside a moved vn_b and `move` refused station_in_core"""
    def _t(self):
        t = tiny()
        sites = [[200.0 + k * 1.08, 400.0] for k in range(8)]                      # stage 0 under vn_a (86.4..432 x 302.4..475.2)
        t["internal_stations"].append(dict(conn="bus:leafup_o0", bits=8, from_um=[200.0, 0.0], to_um=[200.0, 600.0],
                                           regs_um=[[200.0, 400.0]], bit_sites_um=[sites], bit_site_cell_um=[1.08, 0.27]))
        return t

    def test_stage_under_moved_core_is_reseated(self):
        t = self._t()
        out = R.reseat_face_bus(t, [R.corebox(t)["u_lf.u_vn.u_a"]])
        self.assertEqual(len(out), 1)
        e = t["internal_stations"][-1]
        B = [b[1:] for b in R.H.boxes(t)]
        for p in e["bit_sites_um"][0] + e["regs_um"]:
            self.assertFalse(any(b[0] < p[0] < b[2] and b[1] < p[1] < b[3] for b in B), p)

    def test_stage_clear_of_cores_is_untouched(self):
        t = self._t()
        t["internal_stations"][-1]["bit_sites_um"] = [[[200.0 + k * 1.08, 700.0] for k in range(8)]]
        t["internal_stations"][-1]["regs_um"] = [[200.0, 700.0]]
        self.assertEqual(R.reseat_face_bus(t, [R.corebox(t)["u_lf.u_vn.u_a"]]), [])

    def test_no_room_refuses(self):
        t = self._t()
        with self.assertRaises(ValueError):
            R.reseat_face_bus(t, [R.corebox(t)["u_lf.u_vn.u_a"]], reach=1.0)

class OpenChannels(unittest.TestCase):
    """LEAF-REFUSED 12-08: 12 types refused after leaf_refloor gave them up to 18 core moves for 0-3 short channels"""
    TG = {("ve_m", "vs"): (60.0, True), ("vq", "vs"): (15.0, False)}

    def _boxes(self):
        return {"u_lf.u_vs": (100.0, 100.0, 200.0, 200.0), "u_lf.u_ve.u_m": (100.0, 217.28, 200.0, 400.0),
                "u_lf.u_vp.g_ln[0].u_l": (600.0, 100.0, 700.0, 200.0)}

    def test_roles_of_both_name_forms(self):
        for a, b in (("u_bound.u_u_lf4_u_ve_u_m", "u_lf.u_ve.u_m"), ("u_bound.u_u_vp_g_ln_3_u_l", "u_lf.u_vp.g_ln[3].u_l")):
            self.assertEqual(R.core_role(a), R.core_role(b))

    def test_only_short_rows_are_targets_and_unlisted_unit_takes_the_family(self):
        tab = dict(pairs=[dict(unit="a", inst_a="u_lf.u_vs", inst_b="u_lf.u_ve.u_m", target_um=60, short=True),
                          dict(unit="a", inst_a="u_lf.u_vs", inst_b="u_lf.u_vq", target_um=90, short=False)])
        self.assertEqual(R.role_targets(tab, "a")[("vq", "vs")], (90.0, False))
        self.assertEqual(R.role_targets(tab, "b"), {("ve_m", "vs"): (60.0, True)})

    def test_one_core_moves_for_one_short_channel(self):
        B = self._boxes()
        cands, pairs = R.open_candidates(B, set(B), [1000.0, 800.0], self.TG)
        self.assertEqual(len(pairs), 1)
        self.assertEqual(len(cands[0]), 1, cands[:3])
        for mv in cands:
            self.assertNotIn("u_lf.u_vp.g_ln[0].u_l", mv)
            S = {n: (b[0] + mv.get(n, (0, 0))[0], b[1] + mv.get(n, (0, 0))[1], b[2] + mv.get(n, (0, 0))[0], b[3] + mv.get(n, (0, 0))[1])
                 for n, b in B.items()}
            self.assertFalse(R.short_pairs(S, set(S), self.TG), mv)

    def test_no_short_channel_is_legs_only(self):
        B = self._boxes()
        self.assertEqual(R.open_candidates(B, set(B), [1000.0, 800.0], {("ve_m", "vs"): (10.0, True)})[0], [{}])

    def test_push_refuses_reserved_band_and_fixed_core(self):
        B = self._boxes()
        mv, why = R.push(B, set(B), [1000.0, 800.0], self.TG, [("u_lf.u_ve.u_m", 1, 1, 40.0)], avoid=[(100.0, 410.0, 200.0, 450.0)])
        self.assertIsNone(mv)
        self.assertIn("band", why)
        mv, why = R.push(B, {"u_lf.u_vs"}, [1000.0, 800.0], self.TG, [("u_lf.u_ve.u_m", 1, 1, 40.0)])
        self.assertIsNone(mv)

    def test_open_applies_the_smallest_move(self):
        t = tiny()
        t["hard_cores"] += [dict(inst="u_lf.u_vs", origin_um=[900.0, 100.0], outline_um=[100.0, 100.0], orient="R0"),
                            dict(inst="u_lf.u_ve.u_m", origin_um=[900.0, 217.28], outline_um=[100.0, 100.0], orient="R0")]
        P = dict(partition_types=dict(t=t), budgets={})
        tab = dict(pairs=[dict(unit="t", inst_a="u_lf.u_vs", inst_b="u_lf.u_ve.u_m", target_um=60, short=True)])
        r = R.apply_open(P, "t", tab, add_stage=True)
        self.assertEqual(r["result"], "moved", r)
        B = R.corebox(P["partition_types"]["t"])
        self.assertGreaterEqual(R._gap(B["u_lf.u_vs"], B["u_lf.u_ve.u_m"]), 60.0 - 0.05)


class HopRepairs(unittest.TestCase):
    def test_trim_closes_a_row_just_over_reach(self):
        """t36 row 97: a seated hi register left a 405.08 um hop"""
        t = tiny()
        base = copy.deepcopy(t)
        e = dict(bits=8, conn="x", from_um=[432.0, 600.0], to_um=[900.0, 600.0], regs_um=[[837.08, 600.0]])
        base["internal_stations"].append(copy.deepcopy(e))
        base["internal_stations"][-1]["regs_um"] = [[666.0, 600.0]]
        t["internal_stations"].append(e)
        self.assertGreater(max(R.LR._hops(e)), R.HOP)
        self.assertEqual(len(R.trim_hops(t, base)), 1)
        self.assertLessEqual(max(R.LR._hops(t["internal_stations"][-1])), R.HOP + 1e-6)

    def test_unbury_takes_a_new_register_out_of_a_core(self):
        """t7 leafdn_i0: the added station landed inside vn.u_b"""
        t = tiny()
        e = dict(bits=1, conn="bus:x", from_um=[100.0, 600.0], to_um=[100.0, 200.0], regs_um=[[100.0, 520.0]])
        t["internal_stations"].append(e)
        base = copy.deepcopy(t)
        e["regs_um"] = [[200.0, 400.0]]
        self.assertEqual(len(R.unbury(t, base)), 1)
        self.assertFalse(R.stale_items(t)["station_in_core"])





# ---- DIE-S81-KV 12-09 lane-mover fixes 1 and 2 (default OFF) ------------------------------------------------------------------------------
def wide_rows(y1, y2):
    t = tiny()
    a1, a2, b = [432.0, y1], [432.0, y2], [496.8, 360.0]
    t["internal_stations"] = [row("hq_d", 0, [[448.0, 360.0], [464.0, 360.0]], a1, b), row("hq_e", 0, [[448.0, 365.4], [464.0, 365.4]], a2, b),
                              row("hw_d", 0, [[448.0, 360.0], [464.0, 360.0]], a1, b)]
    return t


def worst_hop(t):
    w = 0.0
    for e in t["internal_stations"]:
        ch = [e["from_um"]] + e["regs_um"] + [e["to_um"]]
        w = max(w, max(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(ch, ch[1:])))
    return w


class LaneMoverFixes(unittest.TestCase):
    def setUp(self):
        self._env = {k: os.environ.pop(k, None) for k in ("OT_RESITE_ENDSTAGE", "OT_RESITE_CLONEROWS")}

    def tearDown(self):
        for k, v in self._env.items():
            os.environ.pop(k, None)
            if v is not None:
                os.environ[k] = v

    def move(self, t, lane, x):
        R.H.move_lanes(t, {lane: dict(origin_um=[x, 302.4])}, 0)
        return R.resite_lane_rows(t, {lane})

    def test_pin_spread_over_300um_is_refused_by_default_and_closed_by_the_end_stage_flag(self):
        lane = "u_lf.u_vp.g_ln[0].u_l"
        t = wide_rows(200.0, 780.0)                                   # pins 580 um apart: the shared station near the mean is > HOP from each pin
        rep, refusal = self.move(t, lane, 700.0)[:2]
        self.assertIn("hop", refusal or "")                           # default off: unchanged behaviour (refused, hop 424 um > 405)
        os.environ["OT_RESITE_ENDSTAGE"] = "1"
        t = wide_rows(200.0, 780.0)
        rep, refusal = self.move(t, lane, 700.0)[:2]
        self.assertFalse(refusal, refusal)
        self.assertLessEqual(worst_hop(t), R.HOP)

    def test_end_stage_flag_changes_nothing_when_no_hop_is_over_the_limit(self):
        lane = "u_lf.u_vp.g_ln[0].u_l"
        a = wide_rows(330.0, 640.0)
        self.move(a, lane, 700.0)
        os.environ["OT_RESITE_ENDSTAGE"] = "1"
        b = wide_rows(330.0, 640.0)
        self.move(b, lane, 700.0)
        self.assertEqual(a["internal_stations"], b["internal_stations"])

    def two_lane(self):
        t = tiny()
        t["hard_cores"].append(dict(inst="u_lf.u_vp.g_ln[1].u_l", origin_um=[640.0, 302.4], outline_um=[114.48, 114.48], orient="R0"))
        return t

    def test_clone_rows_gives_a_stationless_lane_the_rows_of_the_staged_lane(self):
        t = self.two_lane()
        cl, n = R.clone_rows(t)
        self.assertEqual((cl, n), (["u_lf.u_vp.g_ln[1].u_l"], 2))
        rows = [e for e in t["internal_stations"] if "g_ln[1]" in e["conn"]]
        self.assertEqual(len(rows), 2)
        src = {e["conn"].replace("g_ln[0]", "g_ln[1]"): e for e in t["internal_stations"] if "g_ln[0]" in e["conn"]}
        for e in rows:
            o = src[e["conn"]]
            self.assertEqual(len(e["regs_um"]), len(o["regs_um"]))
            self.assertAlmostEqual(e["to_um"][0], o["to_um"][0] + 143.2, 3)       # lane-side end shifted by the lane-origin delta (640 - 496.8)
            self.assertEqual(e["from_um"], o["from_um"])                             # vn-side end is the template's
        self.assertEqual(R.clone_rows(t), ([], 0))                                   # a second pass finds nothing stationless

    def test_clone_rows_is_off_by_default_and_a_stationless_lane_is_refused(self):
        P = dict(partition_types=dict(t=self.two_lane()), budgets={})
        r = R.apply_moves(P, "t", {"u_lf.u_vp.g_ln[1].u_l": (777.6, 302.4)})
        self.assertIn("without hi and ho station rows", r["result"])
        self.assertEqual(sum("g_ln[1]" in e["conn"] for e in P["partition_types"]["t"]["internal_stations"]), 0)

    def test_clone_rows_flag_lets_the_stationless_lane_move(self):
        os.environ["OT_RESITE_CLONEROWS"] = "1"
        P = dict(partition_types=dict(t=self.two_lane()), budgets={})
        r = R.apply_moves(P, "t", {"u_lf.u_vp.g_ln[1].u_l": (777.6, 302.4)})
        self.assertNotIn("without hi and ho station rows", r["result"], r)
        self.assertEqual(r.get("cloned_rows"), 2, r)

    def _bus_station(self, nreg, nbits=4):
        regs = [[100.0 + 16.0 * j, 50.0] for j in range(nreg)]
        sites = [[[round(100.0 + 16.0 * j + 1.08 * b, 3), 50.0] for b in range(nbits)] for j in range(nreg)]
        return dict(bits=nbits, conn="bus:ft2", from_um=[84.0, 50.0], to_um=[100.0 + 16.0 * nreg, 50.0], regs_um=regs, bit_sites_um=sites,
                    bit_site_cell_um=[1.08, 0.27])

    def test_reach_added_register_leaves_bit_sites_check_fails_then_resync(self):
        """reach_fix class 4 adds a register: the per-bit stage sites must follow, and `check` must catch a station left behind"""
        base = tiny()
        base["internal_stations"].append(self._bus_station(2))
        t = copy.deepcopy(base)
        e = t["internal_stations"][-1]
        e["regs_um"].append([e["regs_um"][-1][0] + 16.0, 50.0])      # what add_station_regs does: regs_um only
        c = R.check_type("t", t, base)
        self.assertFalse(c["pass"])
        self.assertTrue(any(x.startswith("station_bits") for x in c["fail"]), c["fail"])
        self.assertEqual(R.sync_station_bits(t), [(len(t["internal_stations"]) - 1, 2, 3)])
        self.assertEqual(len(e["bit_sites_um"]), 3)
        for j, blk in enumerate(e["bit_sites_um"]):
            self.assertEqual(len(blk), e["bits"])
            self.assertAlmostEqual(sum(p[0] for p in blk) / len(blk), e["regs_um"][j][0], 3)
        c = R.check_type("t", t, base)
        self.assertFalse([x for x in c["fail"] if x.startswith("station_bits")], c["fail"])

    def test_resync_noop_when_consistent_and_stage_removal(self):
        t = tiny()
        t["internal_stations"].append(self._bus_station(3))
        self.assertEqual(R.sync_station_bits(t), [])
        t["internal_stations"][-1]["regs_um"].pop()
        self.assertEqual(len(R.sync_station_bits(t)), 1)
        self.assertEqual(R.station_bit_errors(t), {})


if __name__ == "__main__":
    unittest.main()
