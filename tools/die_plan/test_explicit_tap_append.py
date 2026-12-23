"""explicit_tap_append: new area gets taps clk_t<N>.. appended; old table untouched; no growth appends nothing."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explicit_tap_append as E

R, CLEAR = 100.0, 8.64


def cover_ok(pts, taps, r):
    return len(E.uncovered(pts, taps, r)) == 0


class Region(unittest.TestCase):
    def test_low_anchor_y_growth_is_the_top_strip(self):
        self.assertEqual(E.region_rects(1000, 1000, 1000, 2000, 0, 0), [(0.0, 1000, 1000, 2000)])

    def test_high_anchor_y_growth_is_the_bottom_strip(self):
        self.assertEqual(E.region_rects(1000, 1000, 1000, 2000, 0, 1000), [(0.0, 0.0, 1000, 1000)])

    def test_no_growth_is_empty(self):
        self.assertEqual(E.region_rects(1000, 1000, 1000, 1000, 0, 0), [])

    def test_xy_growth_two_strips_no_overlap(self):
        r = E.region_rects(1000, 1000, 1500, 1800, 0, 0)
        self.assertEqual(sorted(r), sorted([(0.0, 1000, 1500, 1800), (1000, 0, 1500, 1000)]))


class BaseTable(unittest.TestCase):
    def raw(self, mode):
        return {"partition_types": {"T": {"clock": dict(tap_mode=mode, taps=[dict(name="clk", xy=[1.0, 2.0]), dict(name="c0", kind="core", xy=[5.0, 5.0])])}}}

    def test_explicit_base_is_its_non_core_table(self):
        self.assertEqual(E.base_table(self.raw("explicit"), "T", sites_fn=lambda *_: self.fail("sites must not be read")), [dict(name="clk", xy=[1.0, 2.0])])

    def test_grid_explicit_base_is_its_sites_not_the_stale_taps_rows(self):
        got = E.base_table(self.raw("grid+explicit"), "T", sites_fn=lambda raw, tn: [("clk", 10.0, 20.0), ("clk_t1", 30.0, 40.0)])
        self.assertEqual(got, [dict(name="clk", xy=[10.0, 20.0]), dict(name="clk_t1", xy=[30.0, 40.0])])


class Append(unittest.TestCase):
    OLD = [(8.64 + 100 * i, 8.64 + 100 * j) for i in range(10) for j in range(10)]

    def run_(self, boxes=(), halo=(), W1=1000.0, H1=2000.0, old=None):
        return E.append_taps(1000.0, 1000.0, W1, H1, 0.0, 0.0, old if old is not None else self.OLD, list(boxes), list(halo), CLEAR, R)

    def test_far_sink_in_the_old_area_gets_a_tap_within_radius_and_without_it_none(self):
        old = [(8.64 + 100 * i, 8.64 + 100 * j) for i in range(10) for j in range(10)][:99]    # one tap gone: its corner is now far
        far = (958.0, 958.0)
        n0, _ = E.append_taps(1000.0, 1000.0, 1000.0, 1000.0, 0.0, 0.0, old, [], [], CLEAR, R)
        n1, bad = E.append_taps(1000.0, 1000.0, 1000.0, 1000.0, 0.0, 0.0, old, [], [], CLEAR, R, extra=[far])
        self.assertEqual((n0, bad), ([], [])); self.assertEqual(len(n1), 1)
        self.assertLessEqual(abs(n1[0][0] - far[0]) + abs(n1[0][1] - far[1]), R)

    def test_no_growth_appends_nothing(self):
        new, bad = E.append_taps(1000.0, 1000.0, 1000.0, 1000.0, 0.0, 0.0, self.OLD, [], [], CLEAR, R)
        self.assertEqual((new, bad), ([], []))

    def test_growth_covers_every_placeable_point_and_stays_in_new_area_or_legal(self):
        new, bad = self.run_()
        self.assertEqual(bad, []); self.assertTrue(new)
        S = E.samples(E.region_rects(1000, 1000, 1000, 2000, 0, 0), [], 5.0)
        self.assertTrue(cover_ok(S, self.OLD + new, R))
        for x, y in new:
            self.assertTrue(CLEAR <= x <= 1000 - CLEAR and CLEAR <= y <= 2000 - CLEAR)
            self.assertAlmostEqual(x / 0.054, round(x / 0.054), 2); self.assertAlmostEqual(y / 0.27, round(y / 0.27), 2)   # site/row lattice

    def test_sites_on_a_core_are_skipped_but_the_rest_stays_covered(self):
        core = (400.0, 1200.0, 600.0, 1400.0)
        halo = (core[0] - CLEAR, core[1] - CLEAR, core[2] + CLEAR, core[3] + CLEAR)
        new, bad = self.run_([core], [halo])
        self.assertEqual(bad, [])
        self.assertFalse(any(halo[0] + 1e-6 < x < halo[2] - 1e-6 and halo[1] + 1e-6 < y < halo[3] - 1e-6 for x, y in new))
        S = E.samples(E.region_rects(1000, 1000, 1000, 2000, 0, 0), [core], 5.0)
        self.assertTrue(cover_ok(S, self.OLD + new, R))

    def test_unreachable_point_is_reported_not_guessed(self):
        old = [(8.64, 8.64)]
        core = (0.0, 1000.0, 300.0, 1100.0)                      # placeable sliver y 1100..1110 above it
        halo = (-8.64, 991.36, 308.64, 1118.64)                  # tap legality: no tap may sit anywhere in or near the sliver
        new, bad = E.append_taps(300.0, 1000.0, 300.0, 1110.0, 0.0, 0.0, old, [core], [halo], CLEAR, R, sample_step=5.0)
        self.assertTrue(bad); self.assertTrue(all(1100.0 <= y <= 1110.0 for _, y in bad)); self.assertEqual(new, [])

    def test_area_already_covered_by_old_taps_gets_no_new_tap(self):
        old = [(8.64 + 50 * i, 8.64 + 50 * j) for i in range(20) for j in range(24)]      # old taps reach well into the new strip
        new, bad = E.append_taps(1000.0, 1000.0, 1000.0, 1060.0, 0.0, 0.0, old, [], [], CLEAR, R)
        self.assertEqual((new, bad), ([], []))

    def test_new_taps_keep_clear_to_old_and_to_each_other(self):
        new, _ = self.run_()
        allp = self.OLD + new
        for i, (x, y) in enumerate(new):
            for (a, b) in allp[:len(self.OLD) + i]:
                self.assertFalse(abs(x - a) < CLEAR - 1e-9 and abs(y - b) < CLEAR - 1e-9)


if __name__ == "__main__":
    unittest.main()
