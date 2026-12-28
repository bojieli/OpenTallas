"""Tool-free tests of the register-strip generator; each check has a planted mutant that must turn it red."""
import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check
import ot_regstrip as G


def netlist(info, cells):
    return {c[0]: (c[1], dict(c[2])) for c in cells}


class Strip(unittest.TestCase):
    def test_pins_opposite_and_in_order(self):
        for bits, pitch, rev in ((1, 0.096, False), (70, 0.096, False), (512, 0.096, False), (64, 0.384, True)):
            info, cells, pins = G.plan(bits, pitch, reverse=rev)
            p = {n: (x, y) for n, _, _, x, y in pins}
            for i in range(bits):
                self.assertEqual(p["d[%d]" % i][1], p["q[%d]" % i][1])
                self.assertEqual((p["d[%d]" % i][0], p["q[%d]" % i][0]), (0.0, info["width_um"]))
            if bits > 1:
                step = p["d[1]"][1] - p["d[0]"][1]
                self.assertAlmostEqual(step, -pitch if rev else pitch)

    def test_no_overlap_and_inside(self):
        for reset in ((), range(0, 512, 7)):
            info, cells, _ = G.plan(512, 0.096, reset_bits=reset)
            rows = {}
            for inst, typ, _, x, r in cells:
                self.assertTrue(0 <= r < info["rows"], inst)
                rows.setdefault(r, []).append((x, x + G.WIDTH[typ], inst))
            for r in rows.values():
                r.sort()
                for a, b in zip(r, r[1:]):
                    self.assertLessEqual(a[1], b[0] + 1e-6, (a, b))
                self.assertLessEqual(r[-1][1], info["width_um"] - G.MARGIN + 1e-6)

    def test_connectivity_and_mutants(self):
        info, cells, _ = G.plan(300, 0.096, reset_bits=[0, 17, 299])
        self.assertEqual(check.connectivity(info, netlist(info, cells)), [])
        for mutate in (lambda n: n["u_inv3"][1].update(A="qn4"), lambda n: n["u_ff5"][1].update(D="d[6]"),
                       lambda n: n["u_and17"][1].update(B="d[1]"), lambda n: n["u_ff9"][1].update(CLK="d[0]")):
            n = netlist(info, cells)
            mutate(n)
            self.assertNotEqual(check.connectivity(info, n), [])

    def test_axis_v(self):
        for bits, pitch, rev, reset in ((70, 0.096, False, ()), (512, 0.096, True, range(0, 512, 5))):
            info, cells, pins = G.plan(bits, pitch, "V", reset, rev)
            p = {n: (l, x, y) for n, _, l, x, y in pins}
            for i in range(bits):
                self.assertEqual(p["d[%d]" % i][:2], p["q[%d]" % i][:2])
                self.assertEqual((p["d[%d]" % i][2], p["q[%d]" % i][2]), (0.0, info["height_um"]))
            self.assertAlmostEqual(p["d[1]"][1] - p["d[0]"][1], -pitch if rev else pitch)
            self.assertEqual(check.connectivity(info, netlist(info, cells)), [])
            rows = {}
            for inst, typ, _, x, r in cells:
                self.assertTrue(0 <= r < info["rows"], inst)
                rows.setdefault(r, []).append((x, x + G.WIDTH[typ], inst))
            for r in rows.values():
                r.sort()
                for a, b in zip(r, r[1:]):
                    self.assertLessEqual(a[1], b[0] + 1e-6, (a, b))

    def test_parent_connectivity_and_mutant(self):
        import tempfile
        import parent_trial as P
        text = P.verilog()
        with tempfile.TemporaryDirectory() as d:
            def run(v):
                path = os.path.join(d, "v.v")
                with open(path, "w") as fh:
                    fh.write(v)
                return P.connectivity(path)
            self.assertEqual(run(text), [])
            self.assertNotEqual(run(text.replace(".q(ft5_b)", ".q(ft6_b)")), [])
            self.assertNotEqual(run(text.replace(".d(ft7_a)", ".d(d_ft7)")), [])
            routed = text.replace(".d(ft5_a)", ".d({%s})" % ",\n    ".join("ft5_a[%d]" % i for i in range(69, -1, -1)))
            self.assertEqual(run(routed), [])
            self.assertNotEqual(P.mutate(routed), routed)
            self.assertNotEqual(run(P.mutate(routed)), [])

    def test_drc_excuse_is_narrow(self):
        self.assertTrue(check.excused("V1.S.4", "DFFHQNx1_ASAP7_75t_R"))
        self.assertTrue(check.excused("V4.M5.AUX.2", "VIA_VIA45_1_2_58_58"))
        for cat, cell in (("V1.S.4", "ot_regstrip_h8"), ("M4.S.3", "DFFHQNx1_ASAP7_75t_R"), ("V4.M5.AUX.2", "top")):
            self.assertFalse(check.excused(cat, cell))

    def test_bad_requests_refused(self):
        for kw in (dict(bits=513, pitch=0.096), dict(bits=8, pitch=0.048), dict(bits=8, pitch=0.1),
                   dict(bits=8, pitch=0.096, axis="D"), dict(bits=8, pitch=0.096, reset_bits=[8])):
            with self.assertRaises(ValueError):
                G.plan(**kw)


if __name__ == "__main__":
    unittest.main()
