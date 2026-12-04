import copy, sys, unittest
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

if __name__ == "__main__":
    unittest.main()
