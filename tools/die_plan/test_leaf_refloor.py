#!/usr/bin/env python3
"""tests for leaf_refloor.py (LEAF-REFLOOR 12-05): solver legality, monotone push, lattice, locks, kit transform."""
import json, os, re, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_refloor as R


def cores():
    mk = lambda i, x, y, w, h: dict(inst=i, x=x, y=y, w=w, h=h, orient="R0")
    return {"type": "ot_s81sl_leaf__tx", "outline_um": [600.0, 400.0], "cores": [
        mk("u_lf.u_vn.u_a", 20.16, 20.16, 100.0, 100.0), mk("u_lf.u_vq", 129.6, 20.16, 100.0, 100.0),
        mk("u_lf.u_vp.g_ln[0].u_l", 20.16, 129.6, 100.0, 100.0), mk("u_lf.u_vp.g_ln[1].u_l", 129.6, 129.6, 100.0, 100.0),
        mk("u_lf.u_vp.g_ln[2].u_l", 300.0, 20.16, 100.0, 100.0)]}


def sol(G, **k):
    d = cores(); fr = R.pareto(d, G, k.get("pg"), k.get("mode", "keep"), (0.0, 0.0))
    s = R.choose(fr, d, k.get("lw"), k.get("lh"))
    return d, fr, (R.mk_solution(d, s, G, k.get("pg"), k.get("mode", "keep")) if s else None)


class T(unittest.TestCase):
    def test_gaps_met_and_inside(self):
        for G in (20, 60, 120):
            _, _, s = sol(G)
            with tempfile.TemporaryDirectory() as t:
                p = Path(t) / "s.json"; json.dump(s, open(p, "w"))
                self.assertEqual(R.main(["check", str(p)]), 0)
            self.assertGreaterEqual(s["min_gap_new"], G - 1e-6)

    def test_keep_mode_monotone_and_lattice(self):
        _, _, s = sol(80)
        for c in s["cores"]:
            self.assertGreaterEqual(c["dx"], -1e-9); self.assertGreaterEqual(c["dy"], -1e-9)
            self.assertAlmostEqual((c["dx"] / R.LATTICE) % 1 if c["dx"] else 0, 0, places=3) if abs(c["dx"] / R.LATTICE - round(c["dx"] / R.LATTICE)) < 1e-3 else self.fail("off lattice")

    def test_outline_never_shrinks_and_grows_with_gap(self):
        _, _, a = sol(40); _, _, b = sol(120)
        self.assertGreaterEqual(a["outline_um"][0], 600.0); self.assertGreaterEqual(a["outline_um"][1], 400.0)
        self.assertGreaterEqual(b["outline_um"][0] * b["outline_um"][1], a["outline_um"][0] * a["outline_um"][1])

    def test_lock_forces_other_axis(self):
        d, fr, s = sol(120, lw=600.0)
        if s: self.assertLessEqual(s["outline_um"][0], 600.0)
        _, _, s2 = sol(120, lw=10.0); self.assertIsNone(s2)

    def test_pair_gap_rule(self):
        _, _, s = sol(20, pg={"vn_a|vq": 90})
        g = {(a, b): d for d, a, b in R.gaps([dict(inst=c["inst"], x=c["nx"], y=c["ny"], w=c["w"], h=c["h"]) for c in s["cores"]])}
        self.assertGreaterEqual(g[("u_lf.u_vn.u_a", "u_lf.u_vq")], 90 - 1e-6)

    def test_role(self):
        self.assertEqual(R.role("u_lf.u_vp.g_ln[3].u_l"), "ln3"); self.assertEqual(R.role("u_lf.u_vn.u_a"), "vn_a")
        self.assertEqual(R.role("u_bound.u_u_lf1_u_vp_g_ln_12_u_l"), "ln12")

    def test_kit_transform(self):
        _, _, s = sol(80)
        W0, H0 = s["outline_old_um"]
        with tempfile.TemporaryDirectory() as t:
            K = Path(t)
            (K / "config.mk").write_text("export DIE_AREA = 0 0 600 400\nexport CORE_AREA = 4.32 4.32 595.68 395.68\n")
            (K / "macro_place.tcl").write_text("".join("place_macro -macro_name {u_bound.u_u_lf1_%s} -location {%.4f %.4f} -orientation R0 -exact\n" % (
                c["inst"].replace("u_lf.", "").replace(".", "_").replace("[", "_").replace("]", ""), c["x"], c["y"]) for c in s["cores"]))
            (K / "io.tcl").write_text("place_pin -pin_name {a[0]} -layer M7 -location {599.9 100.0} -pin_size {0.03 0.19}\nplace_pin -pin_name b -layer M5 -location {100.0 399.9} -pin_size {0.03 0.19}\nplace_pin -pin_name c -layer M5 -location {100.0 0.1} -pin_size {0.03 0.19}\n")
            log = []; R.apply_kit(s, str(K), False, log)
            cfg = (K / "config.mk").read_text(); self.assertIn("0 0 %s %s" % (R.tcl_fix(s["outline_um"][0]), R.tcl_fix(s["outline_um"][1])), cfg)
            io = (K / "io.tcl").read_text()
            self.assertIn("%.4f 100.0000" % (599.9 + s["dW"]), io); self.assertIn("100.0000 %.4f" % (399.9 + s["dH"]), io); self.assertIn("100.0000 0.1000", io)
            first = [l for l in (K / "macro_place.tcl").read_text().splitlines()][2]
            c = s["cores"][2]; self.assertIn("%.4f %.4f" % (c["nx"], c["ny"]), first)
            self.assertTrue((K / "config.mk.orig").exists())
            self.assertTrue(any("macros moved" in l for l in log))

    def test_rigid_refloor_shift_frame_accepts_flat_and_staged_bit_sites(self):
        import rigid_refloor as RR
        o = {"bit_sites_um": [[[1.0, 2.0], [3.0, 4.0]], [5.0, 6.0]]}
        RR._shift_frame(o, 10.0, 20.0)
        self.assertEqual(o["bit_sites_um"], [[[11.0, 22.0], [13.0, 24.0]], [15.0, 26.0]])

    def test_survey_stacks(self):
        d = cores(); plan = {"die": {"outline_um": [5000, 5000]}, "partition_types": {"ot_s81sl_leaf__tx": {"outline_um": d["outline_um"], "hard_cores": [
            {"inst": c["inst"], "origin_um": [c["x"], c["y"]], "outline_um": [c["w"], c["h"]], "orient": "R0"} for c in d["cores"]]}},
            "partitions": [{"name": "s_1N_L0", "type": "ot_s81sl_leaf__tx", "origin_um": [0, 0]}, {"name": "s_1N_L1", "type": "ot_s81sl_leaf__tx", "origin_um": [0, 400]}]}
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "p.json"; json.dump(plan, open(p, "w")); o = Path(t) / "o.json"
            self.assertEqual(R.main(["survey", "--plan", str(p), "--gap", "80", "--json", str(o)]), 0)
            r = json.load(open(o)); self.assertEqual(r["leaf_tiles"], 2); self.assertEqual(r["stacks"]["s_1N"]["tiles"], 2)
            self.assertGreater(r["stacks"]["s_1N"]["sum_dH"], 0); self.assertGreaterEqual(r["stacks"]["s_1N"]["max_dW"], 0)

    def test_fixed_faces_do_not_follow_nearest_macro_off_die(self):
        for dx, dy, box in [(90, 0, [570, 240, 575, 245]), (0, 90, [280, 390, 285, 395])]:
            core = dict(inst="macro", x=250, y=150, w=120, h=120, dx=dx, dy=dy, nx=250+dx, ny=150+dy)
            plan = dict(outline_um=[600, 400], outline_old_um=[600, 400], cores=[core])
            with self.subTest(box=box), tempfile.TemporaryDirectory() as t:
                lp = Path(t, "landing_placement.tcl")
                band = " {u_start {%d %d %d %d} reader-start:ft1}" % tuple(box)
                lp.write_text(band)
                ct = Path(t, "landing_contract.json")
                ct.write_text(json.dumps({"rect_um": box}))
                R.kit_landing(t, plan, lambda f: Path(t, f).read_text(),
                              lambda f, v: Path(t, f).write_text(v), [])
                self.assertEqual(lp.read_text(), band)
                self.assertEqual(json.loads(ct.read_text())["rect_um"], box)

    def test_fixed_face_band_blocked_by_moved_macro(self):
        # Like the T72 FT1 ring, the old band is now covered by the macro.
        # A full translation would put its far edge outside the die.
        core = dict(inst="macro", x=360, y=150, w=120, h=120, dx=50, dy=0, nx=410, ny=150)
        plan = dict(outline_um=[600, 400], outline_old_um=[600, 400], cores=[core])
        with tempfile.TemporaryDirectory() as t:
            lp = Path(t, "landing_placement.tcl")
            lp.write_text(" {u_start {510 240 570 245} reader-start:ft1}")
            R.kit_landing(t, plan, lambda f: Path(t, f).read_text(),
                          lambda f, v: Path(t, f).write_text(v), [])
            self.assertIn("{540.00000 240.00000 600.00000 245.00000}", lp.read_text())

    def test_kit_face_anchored_landing_follows_face(self):
        _, _, s = sol(80)
        W0, H0 = s["outline_old_um"]
        with tempfile.TemporaryDirectory() as t:
            K = Path(t)
            (K / "config.mk").write_text("export DIE_AREA = 0 0 600 400\nexport CORE_AREA = 4.32 4.32 595.68 395.68\n")
            (K / "macro_place.tcl").write_text("")
            (K / "io.tcl").write_text("")
            (K / "landing_placement.tcl").write_text("set g {\n  {a {300.00000 350.00000 310.00000 390.00000} x}\n  {b {10.00000 10.00000 20.00000 20.00000} y}\n}\n")
            (K / "landing_contract.json").write_text(json.dumps({"bands": {"u": {"rect_um": [300.0, 350.0, 310.0, 390.0]}, "w": {"rect_um": [10.0, 10.0, 20.0, 20.0]}}}))
            (K / "reset_taps.tcl").write_text("set t {{225.696 395.0}}\n")
            log = []
            try:
                R.apply_kit(s, str(K), False, log)
            except AssertionError:
                pass
            # macros absent: apply_kit stops at the macro step; call the landing step directly
            R.kit_landing(str(K), s, lambda f: (K / f).read_text(), lambda f, v: (K / f).write_text(v), log)
            lp = (K / "landing_placement.tcl").read_text(); c = json.loads((K / "landing_contract.json").read_text())
            self.assertIn("%.5f" % (350.0 + s["dH"]), lp); self.assertIn("10.00000 10.00000 20.00000 20.00000", lp)
            self.assertEqual(c["bands"]["w"]["rect_um"], [10.0, 10.0, 20.0, 20.0])
            self.assertAlmostEqual(c["bands"]["u"]["rect_um"][1], 350.0 + s["dH"], places=3)

    # ---- fixed records under moved macros (S81-LEAF-OVF 12-16) -------------------------------------------------------------
    @staticmethod
    def _sol():
        """a solution as the cut tools write it: x, y, w, h, dx, dy only (no nx / ny); core B moves +100 in y onto the records"""
        return {"outline_old_um": [600.0, 400.0], "outline_um": [600.0, 400.0], "cores": [
            {"inst": "u_lf.u_vn.u_a", "x": 300.0, "y": 100.0, "w": 100.0, "h": 100.0, "dx": 0.0, "dy": 0.0},
            {"inst": "u_lf.u_vq", "x": 100.0, "y": 100.0, "w": 100.0, "h": 100.0, "dx": 0.0, "dy": 100.0}]}

    def _kit(self, K):
        """records standing in the OLD free room that core vq (100..200 x 100..200 -> 200..300 in y) now covers"""
        ft = "dict set ff_bit_site_cells {ft0} {1.404 0.27}\n"
        for st in (1, 2, 3):                       # stage 2 sits under the moved core, stages 1 and 3 are clear
            for b in range(4):
                ft += "dict set ff_bit_sites {ft0,%d,%d} {%.3f %.3f}\n" % (st, b, 140.0 + 1.5 * b, {1: 380.0, 2: 250.0, 3: 390.0}[st])
        (K / "ft_bit_sites.tcl").write_text(ft)
        (K / "vpw_bank_sites.tsv").write_text("inst\tx_um\ty_um\tbank_distance_um\n" + "".join(
            "u.g_r\\[0\\].c%d$_DFF_\t%.3f\t250.0\t2.1\n" % (i, 120.0 + 2.8 * i) for i in range(6))
            + "u.g_r\\[1\\].c0$_DFF_\t500.0\t50.0\t2.1\n")
        ist = "# istations\nproc is_exact_bank {a} {}\n"
        ist += "is_exact_bank {xb0} 3 {{150.0 250.0} {152.0 250.0} {154.0 250.0}} 1.404 0.27 ist:x 0\n"
        ist += "is_packed_exact_banks {pk0} 2 2 {{{140.0 380.0} {141.0 380.0} {142.0 380.0}} {{140.0 250.0} {141.0 250.0} {142.0 250.0}}} 1.404 0.27 ist:y 0\n"
        ist += "is_soft_cs_banks {{{g_x_s_0_u} {*g_x_s_0_u_*} {{160.0 250.0} {161.0 250.0}} 1.08 0.27} {{g_x_s_1_u} {*g_x_s_1_u_*} {{160.0 390.0} {161.0 390.0}} 1.08 0.27}}\n"
        ist += "rs_place_all [dict create {n.q[0]} {170.0 250.0} {n.q[0]__rs1} {500.0 50.0}]\n"
        (K / "istations.tcl").write_text(ist)
        (K / "config.mk").write_text("export DIE_AREA = 0 0 600 400\nexport CORE_AREA = 4.32 4.32 595.68 395.68\n")
        (K / "macro_place.tcl").write_text(
            "place_macro -macro_name {u_bound.u_u_lf1_u_vn_u_a} -location {300.0000 100.0000} -orientation R0 -exact\n"
            "place_macro -macro_name {u_bound.u_u_lf1_u_vq} -location {100.0000 100.0000} -orientation R0 -exact\n")
        (K / "io.tcl").write_text("")

    @staticmethod
    def _mp(K, sol):
        """macro_place.tcl listing every core of the solution at its solution position"""
        (K / "macro_place.tcl").write_text("".join(
            "place_macro -macro_name {u_bound.u_u_lf1_%s} -location {%.4f %.4f} -orientation R0 -exact\n" % (
                re.sub(r"^u_lf_", "", c["inst"].replace("].", "_").replace("[", "_").replace("]", "").replace(".", "_")), c["x"], c["y"]) for c in sol["cores"]))

    def _stranded(self, K, sol, pre=False):
        """pre: the kit's macro_place.tcl is not rewritten yet, so score against the solution's own geometry"""
        if pre:
            mp = K / "macro_place.tcl"; keep = mp.read_text(); mp.unlink()
            try:
                return self._stranded(K, sol)
            finally:
                mp.write_text(keep)
        r = []
        for f in ("kitcheck",):
            p = K / "sol.json"; json.dump(sol, open(p, "w"))
            r.append(R.main([f, str(p), str(K)]))
        return r[0]

    def test_kit_relocates_fixed_records_rigidly_without_nx(self):
        import re
        sol = self._sol()
        with tempfile.TemporaryDirectory() as t:
            K = Path(t); self._kit(K)
            self.assertEqual(self._stranded(K, sol, pre=True), 1)              # the unmoved kit has stranded records
            log = []
            R.apply_kit(sol, str(K), False, log)                      # no KeyError 'nx'
            self.assertEqual(self._stranded(K, sol), 0)
            ft = dict(re.findall(r"ff_bit_sites \{(ft0,\d,\d)\} \{([\d. ]+)\}", (K / "ft_bit_sites.tcl").read_text()))
            xy = {k: tuple(map(float, v.split())) for k, v in ft.items()}
            for b in range(1, 4):                                     # the bits of stage 2 moved together: spacing kept
                self.assertAlmostEqual(xy["ft0,2,%d" % b][0] - xy["ft0,2,0"][0], 1.5 * b, 3)
                self.assertAlmostEqual(xy["ft0,2,%d" % b][1], xy["ft0,2,0"][1], 3)
            for b in range(4):                                        # hop to the next stage within 405 um (per bit)
                for s1, s2 in ((1, 2), (2, 3)):
                    a, c = xy["ft0,%d,%d" % (s1, b)], xy["ft0,%d,%d" % (s2, b)]
                    self.assertLessEqual(abs(a[0] - c[0]) + abs(a[1] - c[1]), 405.0)
            self.assertEqual(xy["ft0,1,0"], (140.0, 380.0))           # clear records are untouched
            self.assertTrue(any("relocated" in l for l in log))
            self.assertTrue((K / "istations.tcl.orig").exists())

    def test_kit_cell_box_not_site_point(self):
        """a site whose point is outside the macro but whose cell box reaches into it is stranded too"""
        sol = self._sol()                                             # vq now covers y 200..300, x 100..200
        with tempfile.TemporaryDirectory() as t:
            K = Path(t); self._kit(K)
            (K / "ft_bit_sites.tcl").write_text("dict set ff_bit_site_cells {ft0} {4.0 0.27}\ndict set ff_bit_sites {ft0,1,0} {197.0 250.0}\n")
            self.assertEqual(self._stranded(K, sol, pre=True), 1)
            (K / "ft_bit_sites.tcl").write_text("dict set ff_bit_site_cells {ft0} {4.0 0.27}\ndict set ff_bit_sites {ft0,1,0} {195.0 250.0}\n")
            (K / "vpw_bank_sites.tsv").write_text("inst\tx_um\ty_um\tbank_distance_um\n")
            (K / "istations.tcl").write_text("")
            self.assertEqual(self._stranded(K, sol, pre=True), 1)
            R.apply_kit(sol, str(K), False, [])
            self.assertEqual(self._stranded(K, sol), 0)

    def test_kit_refusal_writes_nothing(self):
        """a record that cannot be cleared refuses BEFORE any file is rewritten (no half-applied kit)"""
        sol = self._sol()
        sol["cores"].append({"inst": "u_lf.u_vs", "x": 0.0, "y": 0.0, "w": 600.0, "h": 400.0, "dx": 0.0, "dy": 0.0})   # no free room anywhere
        with tempfile.TemporaryDirectory() as t:
            K = Path(t); self._kit(K)
            self._mp(K, sol)
            before = {f.name: f.read_text() for f in K.iterdir()}
            with self.assertRaises(RuntimeError) as cm:
                R.apply_kit(sol, str(K), False, [])
            self.assertIn("nothing written", str(cm.exception))
            self.assertEqual({f.name: f.read_text() for f in K.iterdir()}, before)

    def test_kit_hop_limit_refuses(self):
        """the only clear spot would stretch the stage hop past max(limit, current hop): refused, not stretched"""
        import leaf_refloor_fixed as LF
        sol = self._sol()
        sol["cores"][1]["h"] = 100.0                                                 # vq covers y 200..300 after its move
        sol["cores"].append({"inst": "u_lf.u_vs", "x": 0.0, "y": 300.0, "w": 600.0, "h": 100.0, "dx": 0.0, "dy": 0.0})   # roof: nothing above
        with tempfile.TemporaryDirectory() as t:
            K = Path(t); self._kit(K)
            (K / "ft_bit_sites.tcl").write_text("dict set ff_bit_site_cells {ft0} {1.404 0.27}\n" + "".join(
                "dict set ff_bit_sites {ft0,%d,0} {%s}\n" % (st, xy) for st, xy in ((1, "150.0 380.0"), (2, "150.0 250.0"), (3, "150.0 390.0"))))
            (K / "vpw_bank_sites.tsv").write_text("inst\tx_um\ty_um\tbank_distance_um\n")
            (K / "istations.tcl").write_text("")
            self._mp(K, sol)
            old = LF.HOP_MAX
            try:
                LF.HOP_MAX = 10.0
                with self.assertRaises(RuntimeError) as cm:
                    R.apply_kit(sol, str(K), False, [])
                self.assertIn("hop", str(cm.exception))
            finally:
                LF.HOP_MAX = old
            R.apply_kit(sol, str(K), False, [])                                      # with the real 405 um limit it is fine
            self.assertEqual(self._stranded(K, sol), 0)

    def _plain(self, K, ft, ist="", cfg=None):
        (K / "ft_bit_sites.tcl").write_text(ft)
        (K / "istations.tcl").write_text(ist)
        (K / "config.mk").write_text(cfg or "export DIE_AREA = 0 0 600 400\nexport CORE_AREA = 4.32 4.32 595.68 395.68\n")
        (K / "macro_place.tcl").write_text(
            "place_macro -macro_name {u_bound.u_u_lf1_u_vn_u_a} -location {300.0000 100.0000} -orientation R0 -exact\n"
            "place_macro -macro_name {u_bound.u_u_lf1_u_vq} -location {100.0000 100.0000} -orientation R0 -exact\n")
        (K / "io.tcl").write_text("")

    def test_kit_relocated_record_never_stacks_on_another_record(self):
        """a record group pushed out of a macro must not land on another record (any file), moved or not"""
        import leaf_refloor_fixed as LF
        sol = self._sol()                                        # vq covers x 100..200, y 200..300 after its move
        with tempfile.TemporaryDirectory() as t:
            K = Path(t)
            # exact bank stranded under vq; the nearest clear row above (y 300.0) is held by a packed bank of another file section
            ist = "is_packed_exact_banks {pk0} 2 1 {{{150.0 300.0} {151.5 300.0} {153.0 300.0}}} 1.404 0.27 ist:y 0\n"
            ist += "is_exact_bank {xb0} 3 {{150.0 250.0} {151.5 250.0} {153.0 250.0}} 1.404 0.27 ist:x 0\n"
            self._plain(K, "dict set ff_bit_site_cells {ft0} {1.404 0.27}\ndict set ff_bit_sites {ft0,1,0} {150.0 301.0}\n", ist)
            R.apply_kit(sol, str(K), False, [])
            g = LF.parse_ft((K / "ft_bit_sites.tcl").read_text()) + LF.parse_ist((K / "istations.tcl").read_text())[0]
            E = LF.Engine(sol, (4.32, 4.32, 595.68, 395.68), g)
            self.assertEqual(len(E.overlap_pairs()), 0)
            self.assertEqual([x for x in g if E.stranded(x)], [])

    def test_kit_stays_inside_core_area(self):
        """the die box is not the limit: a relocated cell stays inside CORE_AREA"""
        sol = self._sol()
        sol["cores"] += [{"inst": "u_lf.u_vs", "x": 0.0, "y": 200.0, "w": 100.0, "h": 100.0, "dx": 0.0, "dy": 0.0},
                         {"inst": "u_lf.u_vsw", "x": 200.0, "y": 200.0, "w": 400.0, "h": 100.0, "dx": 0.0, "dy": 0.0}]      # flanks: only up / down is free
        with tempfile.TemporaryDirectory() as t:
            K = Path(t)
            # vq covers y 200..300; CORE_AREA stops at y 300.2, so the only clear rows are below the macro
            self._plain(K, "dict set ff_bit_site_cells {ft0} {1.404 0.27}\ndict set ff_bit_sites {ft0,1,0} {150.0 250.0}\n", "",
                        "export DIE_AREA = 0 0 600 400\nexport CORE_AREA = 4.32 4.32 595.68 300.2\n")
            self._mp(K, sol)
            R.apply_kit(sol, str(K), False, [])
            import re
            x, y = map(float, re.search(r"\{ft0,1,0\} \{([\d.]+) ([\d.]+)\}", (K / "ft_bit_sites.tcl").read_text()).groups())
            self.assertLessEqual(y + 0.27, 300.2 + 1e-6)
            self.assertLess(y, 200.0)

    def test_kit_vpw_bank_sites_untouched(self):
        sol = self._sol()
        with tempfile.TemporaryDirectory() as t:
            K = Path(t); self._kit(K)
            v = "inst\tx_um\ty_um\tbank_distance_um\nu.g_r\\[0\\].c0$_DFF_\t150.0\t250.0\t2.1\n"
            (K / "vpw_bank_sites.tsv").write_text(v)
            R.apply_kit(sol, str(K), False, [])
            self.assertEqual((K / "vpw_bank_sites.tsv").read_text(), v)
            self.assertFalse((K / "vpw_bank_sites.tsv.orig").exists())

    def test_kit_exact_bank_chain_hop_enforced(self):
        """exact banks u_ist_x_<k> form a chain: moving stage 1 far from stage 0 / 2 is refused (hop limit lowered to make it small)"""
        import leaf_refloor_fixed as LF
        sol = self._sol()
        sol["cores"].append({"inst": "u_lf.u_vs", "x": 0.0, "y": 300.0, "w": 600.0, "h": 100.0, "dx": 0.0, "dy": 0.0})    # roof
        sol["cores"][1]["h"] = 100.0
        with tempfile.TemporaryDirectory() as t:
            K = Path(t)
            ist = "".join("is_exact_bank {u_ist_x_%d} 2 {{%s} {%s}} 1.404 0.27 ist:x 0\n" % (k, xy, xy.replace(".0 ", ".5 ", 1))
                          for k, xy in ((0, "150.0 380.0"), (1, "150.0 250.0"), (2, "150.0 390.0")))
            self._plain(K, "", ist)
            self._mp(K, sol)
            old = LF.HOP_MAX
            try:
                LF.HOP_MAX = 10.0
                with self.assertRaises(RuntimeError) as cm:
                    R.apply_kit(sol, str(K), False, [])
                self.assertIn("hop", str(cm.exception))
            finally:
                LF.HOP_MAX = old
            R.apply_kit(sol, str(K), False, [])
            g = LF.parse_ist((K / "istations.tcl").read_text())[0]
            self.assertEqual(sorted((x.chain, x.order) for x in g), [(("xb", "u_ist_x"), k) for k in (0, 1, 2)])
            E = LF.Engine(sol, (4.32, 4.32, 595.68, 395.68), g)
            self.assertLessEqual(max(E.hop(x, x.pts) for x in g), 405.0)

    def test_kit_macro_boxes_come_from_snapped_macro_place_with_margin(self):
        """the kit's macro_place.tcl sits 0.108 / 0.024 um off the solution's x / y: a record in that sliver, or within one site of the
        snapped edge, must be moved clear (the real place-time check refuses it)"""
        import re
        import leaf_refloor_fixed as LF
        sol = self._sol()                                    # vq: x 100..200, moves +100 in y -> y 200..300 (solution geometry)
        with tempfile.TemporaryDirectory() as t:
            K = Path(t)
            ft = "dict set ff_bit_site_cells {ft0} {1.404 0.27}\n"
            ft += "dict set ff_bit_sites {ft0,1,0} {200.15 250.0}\n"       # right of the solution box (x 200), inside the snapped box (to 200.108)+margin
            ft += "dict set ff_bit_sites {ft0,2,0} {150.0 300.04}\n"       # above the solution box (y 300) but under the snapped top 300.024 + margin
            self._plain(K, ft)
            (K / "macro_place.tcl").write_text(
                "place_macro -macro_name {u_bound.u_u_lf1_u_vn_u_a} -location {300.1080 100.0240} -orientation R0 -exact\n"
                "place_macro -macro_name {u_bound.u_u_lf1_u_vq} -location {100.1080 100.0240} -orientation R0 -exact\n")
            R.apply_kit(sol, str(K), False, [])
            mp = (K / "macro_place.tcl").read_text()
            x0, y0 = map(float, re.search(r"u_vq\} -location \{([\d.]+) ([\d.]+)\}", mp).groups())
            self.assertAlmostEqual(y0, 200.024, 3)
            g = LF.parse_ft((K / "ft_bit_sites.tcl").read_text())
            for grp in g:
                for (x, y) in grp.pts:
                    inside = (x0 - 0.054 < x + 1.404 and x < x0 + 100.0 + 0.054 and y0 - 0.27 < y + 0.27 and y < y0 + 100.0 + 0.27)
                    self.assertFalse(inside, (grp.key, x, y))
            self.assertEqual(R.main(["kitcheck", str(K / "sol.json") if (K / "sol.json").exists() else (json.dump(sol, open(K / "sol.json", "w")) or str(K / "sol.json")), str(K)]), 0)

    def test_kit_landing_band_rides_with_nearest_macro(self):
        """a reserved landing band that stands by a moved macro (but not inside its box + 3 um) rides with it, else it ends up under the macro"""
        sol = self._sol()
        with tempfile.TemporaryDirectory() as t:
            K = Path(t); self._kit(K); self._mp(K, sol)
            (K / "landing_placement.tcl").write_text("set cland_groups {\n  {u_cland_a {150.00000 205.00000 155.00000 210.00000} ring:ft0_i}\n  {u_cland_b {500.00000 50.00000 505.00000 55.00000} ring:x}\n}\n")
            R.apply_kit(sol, str(K), False, [])
            txt = (K / "landing_placement.tcl").read_text()
            self.assertIn("{150.00000 305.00000 155.00000 310.00000}", txt)      # rode +100 with vq
            self.assertIn("{500.00000 50.00000 505.00000 55.00000}", txt)        # the band by an unmoved macro stays
            json.dump(sol, open(K / "sol.json", "w"))
            self.assertEqual(R.main(["kitcheck", str(K / "sol.json"), str(K)]), 0)

    def test_kit_landing_band_left_under_moved_macro_refuses(self):
        sol = self._sol()
        sol["cores"].append({"inst": "u_lf.u_vs", "x": 156.0, "y": 205.0, "w": 4.0, "h": 5.0, "dx": 0.0, "dy": 0.0})   # unmoved neighbour: the band rides with it
        with tempfile.TemporaryDirectory() as t:
            K = Path(t); self._kit(K); self._mp(K, sol)
            (K / "landing_placement.tcl").write_text("set cland_groups {\n  {u_cland_a {150.00000 205.00000 155.00000 210.00000} ring:ft0_i}\n}\n")
            before = {f.name: f.read_text() for f in K.iterdir()}
            with self.assertRaises(RuntimeError) as cm:
                R.apply_kit(sol, str(K), False, [])
            self.assertIn("landing rect", str(cm.exception))
            self.assertEqual({f.name: f.read_text() for f in K.iterdir()}, before)

    # ---- the kitcheck gate: label and exit code are one decision (LEAF-REFLOOR-GATE 12-16) -----------------------------------
    def _refloored_kit(self, K, band="{110.00000 110.00000 120.00000 120.00000}"):
        """a kit put through the REAL apply_kit, with a landing band that rides inside a moved macro's box + 3 um.
        -> the solution path.  (band at 110..120: inside vq's old box + 3, so it rides +100 in y with vq and, at the new position,
        overlaps vq's NEW footprint while no longer touching its OLD one -- the shape of every false flag on armH / armW.)"""
        sol = self._sol()
        self._kit(K); self._mp(K, sol)
        (K / "landing_placement.tcl").write_text("set cland_groups {\n  {u_cland_writer_start_ft1_o_0 %s ring:ft0_i}\n}\n" % band)
        R.apply_kit(sol, str(K), False, [])              # the real generator emits the bytes the gate then reads
        p = K / "sol.json"; json.dump(sol, open(p, "w"))
        return p

    @staticmethod
    def _run(argv):
        """-> (exit code, stdout) of the real CLI"""
        import contextlib, io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = R.main(argv)
        return rc, buf.getvalue()

    def test_kitcheck_passes_a_correctly_refloored_kit_whose_band_rode_with_its_macro(self):
        """a band that rode correctly with its macro is not a defect: on the kit apply_kit really wrote, kitcheck must print PASS and
        exit 0.  Before this fix the old-box test flagged it (landing_rects), so the gate printed PASS and exited 1."""
        with tempfile.TemporaryDirectory() as t:
            K = Path(t); p = self._refloored_kit(K)
            lp = (K / "landing_placement.tcl").read_text()
            self.assertIn("{110.00000 210.00000 120.00000 220.00000}", lp)          # it did ride +100 with vq
            rc, out = self._run(["kitcheck", str(p), str(K)])
            self.assertIn("PASS", out, out)
            self.assertEqual(rc, 0, out)
            self.assertNotIn("landing_rects ", out)                                  # the old-box test is gone, not merely silenced
            self.assertIn("landing_rects_read", out)                                 # its input is still counted

    def test_kitcheck_label_and_exit_code_can_never_disagree(self):
        """the gate's two outputs come from one decision.  Over every combination of the scan result's fields, and end to end on real
        emitted kits on both sides of the verdict, the printed label and the exit code agree."""
        import itertools
        keys = ("stranded", "rec_overlaps", "outside_core", "max_hop_um", "input_errors")
        for vals in itertools.product((0, 3), repeat=len(keys)):
            r = dict(zip(keys, vals), by_file={}, examples=[], sizes={})
            r["input_errors"] = ["x"] * r["input_errors"]
            fail, bad = R.kitcheck_verdict(r)
            lab = R.kitcheck_label(r)
            self.assertEqual("FAIL" in lab, fail, (r, lab))
            self.assertEqual("PASS" in lab, not fail, (r, lab))
            self.assertEqual(fail, bool(r["stranded"] or r["input_errors"]), (r, lab))   # advisory keys never gate
            for k, _ in bad:
                self.assertIn(k, lab, (r, lab))                                          # the label names every gate it failed on
        with tempfile.TemporaryDirectory() as t:                                         # end to end, verdict PASS
            K = Path(t); rc, out = self._run(["kitcheck", str(self._refloored_kit(K)), str(K)])
            self.assertEqual(("FAIL" in out, "PASS" in out), (rc == 1, rc == 0), out)
            self.assertEqual(rc, 0, out)
        with tempfile.TemporaryDirectory() as t:                                         # end to end, verdict FAIL (kit not applied)
            K = Path(t); sol = self._sol(); self._kit(K)
            (K / "macro_place.tcl").unlink()
            p = K / "sol.json"; json.dump(sol, open(p, "w"))
            rc, out = self._run(["kitcheck", str(p), str(K)])
            self.assertEqual(("FAIL" in out, "PASS" in out), (rc == 1, rc == 0), out)
            self.assertEqual(rc, 1, out)

    def test_kitcheck_fails_when_macro_place_was_never_rewritten(self):
        """a kit whose macro_place.tcl still holds the PRE-move locations has nothing stranded by construction.  Reporting PASS there
        is the 'nothing to check looks like nothing wrong' failure, so the gate fails on the input instead."""
        with tempfile.TemporaryDirectory() as t:
            K = Path(t); sol = self._sol(); self._kit(K); self._mp(K, sol)       # _mp writes the cores at their PRE-move positions
            p = K / "sol.json"; json.dump(sol, open(p, "w"))
            rc, out = self._run(["kitcheck", str(p), str(K)])
            self.assertEqual(rc, 1, out)
            self.assertIn("FAIL", out); self.assertIn("input_errors", out); self.assertIn("not rewritten", out)
            R.apply_kit(sol, str(K), False, [])                                  # once really applied, the same kit passes
            rc, out = self._run(["kitcheck", str(p), str(K)])
            self.assertEqual(rc, 0, out); self.assertIn("PASS", out)

    def test_kitcheck_fails_on_empty_or_unreadable_inputs_and_reports_their_size(self):
        """per input, not per run: the gate prints how much it read and fails when an input it rests on yielded nothing"""
        import leaf_refloor_fixed as LF
        sol = self._sol()
        with tempfile.TemporaryDirectory() as t:
            K = Path(t); self._kit(K); self._mp(K, sol)
            R.apply_kit(sol, str(K), False, [])
            p = K / "sol.json"; json.dump(sol, open(p, "w"))
            rc, out = self._run(["kitcheck", str(p), str(K)])
            self.assertEqual(rc, 0, out)
            n = sum(len(g.pts) for g in LF.parse_ft((K / "ft_bit_sites.tcl").read_text())
                    + LF.parse_ist((K / "istations.tcl").read_text())[0])          # the real parsers, not a hand-counted number
            self.assertGreater(n, 0)
            self.assertIn("'record_cells': %d" % n, out)                           # the size of what it examined, not just a verdict
            self.assertIn("'moved_macros': 1", out)
            (K / "ft_bit_sites.tcl").write_text("")                               # both record files now hold nothing
            (K / "istations.tcl").write_text("")
            rc, out = self._run(["kitcheck", str(p), str(K)])
            self.assertEqual(rc, 1, out); self.assertIn("FAIL", out); self.assertIn("nothing to check", out)
        with tempfile.TemporaryDirectory() as t:                                  # a landing file whose rects the reader cannot see
            K = Path(t); self._kit(K); self._mp(K, sol)
            R.apply_kit(sol, str(K), False, [])
            (K / "landing_placement.tcl").write_text("set cland_groups {\n}\n")
            p = K / "sol.json"; json.dump(sol, open(p, "w"))
            rc, out = self._run(["kitcheck", str(p), str(K)])
            self.assertEqual(rc, 1, out); self.assertIn("no rectangle", out)
        self.assertEqual(LF.landing_rect_count(""), 0)
        self.assertEqual(LF.landing_rect_count(" {1 2 3 4} {5 6 7 8}"), 2)

    def test_kitcheck_reports_a_macro_match_failure_as_a_verdict_not_a_traceback(self):
        """cores_of raises when a core matches no macro: the gate must turn that into a printed FAIL, not an uncaught exception that
        prints no label at all"""
        with tempfile.TemporaryDirectory() as t:
            K = Path(t); sol = self._sol(); self._kit(K); self._mp(K, sol)
            R.apply_kit(sol, str(K), False, [])
            sol["cores"].append({"inst": "u_lf.u_vs", "x": 0.0, "y": 0.0, "w": 10.0, "h": 10.0, "dx": 0.0, "dy": 0.0})
            p = K / "sol.json"; json.dump(sol, open(p, "w"))
            rc, out = self._run(["kitcheck", str(p), str(K)])
            self.assertEqual(rc, 1, out)
            self.assertIn("FAIL", out); self.assertIn("macro_place.tcl", out)

    def test_kit_macro_not_unique_in_macro_place_refuses(self):
        sol = self._sol()
        with tempfile.TemporaryDirectory() as t:
            K = Path(t); self._kit(K)
            sol["cores"].append({"inst": "u_lf.u_vs", "x": 0.0, "y": 0.0, "w": 10.0, "h": 10.0, "dx": 0.0, "dy": 0.0})   # unmoved core with no macro_place entry
            with self.assertRaises(RuntimeError) as cm:
                R.apply_kit(sol, str(K), False, [])
            self.assertIn("macro_place.tcl", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
