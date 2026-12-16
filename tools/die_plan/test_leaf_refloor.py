#!/usr/bin/env python3
"""tests for leaf_refloor.py (LEAF-REFLOOR 12-05): solver legality, monotone push, lattice, locks, kit transform."""
import json, os, sys, tempfile, unittest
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

    def _ft_kit(self, K, s, extra=()):
        W0, H0 = s["outline_old_um"]
        (K / "config.mk").write_text("export DIE_AREA = 0 0 600 400\nexport CORE_AREA = 4.32 4.32 595.68 395.68\n")
        (K / "macro_place.tcl").write_text("".join("place_macro -macro_name {u_bound.u_u_lf1_%s} -location {%.4f %.4f} -orientation R0 -exact\n" % (
            c["inst"].replace("u_lf.", "").replace(".", "_").replace("[", "_").replace("]", ""), c["x"], c["y"]) for c in s["cores"]))
        (K / "io.tcl").write_text("")
        # fixed sites standing in the OLD footprint of every moved core, and a clear one
        pts = [(c["x"] + c["w"] / 2, c["y"] + c["h"] / 2) for c in s["cores"] if c["dx"] or c["dy"]]
        pts += list(extra)
        (K / "ft_bit_sites.tcl").write_text("".join("dict set ff_bit_sites {f%d} {%.4f %.4f}\n" % (i, x, y) for i, (x, y) in enumerate(pts)))
        return len(pts)

    def test_kit_fixed_sites_not_stranded_under_moved_macro(self):
        import re
        _, _, s = sol(80)
        self.assertTrue(any(c["dx"] or c["dy"] for c in s["cores"]))
        with tempfile.TemporaryDirectory() as t:
            K = Path(t)
            # a site in the NEW footprint of a moved core (it stands in free room of the old floorplan)
            c = next(c for c in s["cores"] if c["dx"] or c["dy"])
            n = self._ft_kit(K, s, extra=[(c["nx"] + c["w"] / 2, c["ny"] + c["h"] / 2)])
            R.apply_kit(s, str(K), False, [])
            txt = (K / "ft_bit_sites.tcl").read_text()
            sites = [(float(a), float(b)) for a, b in re.findall(r"\{([\d.]+) ([\d.]+)\}\n", txt)]
            self.assertEqual(len(sites), n)
            for x, y in sites:
                for q in s["cores"]:
                    self.assertFalse(q["nx"] + 1e-6 < x < q["nx"] + q["w"] - 1e-6 and q["ny"] + 1e-6 < y < q["ny"] + q["h"] - 1e-6, (x, y, q["inst"]))
            self.assertEqual(len(set(sites)), len(sites))
            p = K / "sol.json"; json.dump(s, open(p, "w"))
            self.assertEqual(R.main(["kitcheck", str(p), str(K)]), 0)

    def test_kitcheck_flags_site_under_macro_and_refuses_when_boxed_in(self):
        _, _, s = sol(80)
        c = s["cores"][0]
        with tempfile.TemporaryDirectory() as t:
            K = Path(t)
            (K / "ft_bit_sites.tcl").write_text("dict set ff_bit_sites {a} {%.4f %.4f}\n" % (c["nx"] + 1, c["ny"] + 1))
            p = K / "sol.json"; json.dump(s, open(p, "w"))
            self.assertEqual(R.main(["kitcheck", str(p), str(K)]), 1)
        box = [(0.0, 0.0, 600.0, 400.0)]
        _, n, stuck = R.ft_resolve("dict set ff_bit_sites {a} {10.0 10.0}\n", box, 600.0, 400.0)
        self.assertEqual((n, len(stuck)), (0, 1))


if __name__ == "__main__":
    unittest.main()
